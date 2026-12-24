"""Paths, the episode script and small signal helpers. Run every script from Dadi/PartN."""
from pathlib import Path
import json,re,sys
import subprocess as sp
import numpy as np
from scipy import signal
from scipy.io import wavfile as wav
sys.stdout.reconfigure(encoding='utf8')
SERIES=Path(__file__).resolve().parent;HOME=SERIES.parent;ROOT=HOME.parent
PART=Path.cwd();W=PART/'work';R=24000;FPS=24
if PART.parent!=HOME or not re.fullmatch('Part[1-5]',PART.name):sys.exit('Run this from Dadi/PartN, Parts 1 to 5')
NUMBER=int(PART.name[4:]);W.mkdir(exist_ok=True)
STORY=PART/'sound'/'story.wav';BASE=59.75 if NUMBER==1 else 0. # Part 1 keeps the supplied track up to here; its close is made here.
SERIES_NAME='दादी के पाँच नियम';DIGITS='०१२३४५'
sys.path.append(str(ROOT/'Chhutki'))
from subs import stamp,header,event,save
def parse():
 """script.tsv: '#' titles, '@ root mood' opens a music section, then role, Hindi, English, lead, hold, sounds."""
 cues=[];sections=[];title=None
 for raw in (PART/'script.tsv').read_text(encoding='utf8').splitlines():
  if raw.startswith('#'):title=raw[1:].strip().split('\t');continue
  if raw.startswith('@'):
   root,mood=raw[1:].split();sections.append([len(cues)+1,float(root),mood]);continue
  role,hi,en,lead,hold,*rest=raw.split('\t');chunks=[[h.strip() for h in s.split(' / ')] for s in (hi,en)]
  assert len(chunks[0])==len(chunks[1]),raw
  sounds=[re.fullmatch(r'(\w+)@([eu]?-?[\d.]+)(?:\*([\d.]+))?',s).groups() for s in (rest[0].split() if rest else [])]
  cues.append(dict(role=role,hindi=chunks[0],english=chunks[1],text=' '.join(chunks[0]),lead=float(lead),hold=float(hold),sounds=sounds))
 return title,cues,sections
TITLE,CUES,SECTIONS=parse()
def story():
 """Captions of the supplied track: start, end of speech, speaker, Hindi, English."""
 f=PART/'captions.tsv';rows=[r.split('\t') for r in f.read_text(encoding='utf8').splitlines() if not r.startswith('#')] if BASE else []
 return [(float(a),float(b),*rest) for a,b,*rest in rows]
def rms(x):return float(np.sqrt(np.mean(np.square(x))))
def write(name,x):
 assert np.isfinite(x).all(),name+' holds invalid samples'
 wav.write(str(W/(name+'.wav')),R,np.int16(np.clip(x,-1,1)*32760))
def read(name):return wav.read(W/(name+'.wav'))[1].astype('f')/32768
def decode(f,fx='anull',channels=1):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(f),'-af',fx,'-f','f32le','-ar',str(R),'-ac',str(channels),'-']),np.float32).copy()
def cues():return json.loads((W/'cues.json').read_text(encoding='utf8'))
clock=cues
