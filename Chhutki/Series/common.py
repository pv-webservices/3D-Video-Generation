"""Paths, the episode script and small signal helpers. Run every script from Chhutki/PartN."""
from pathlib import Path
import json,re,sys
import numpy as np
from scipy import signal
from scipy.io import wavfile as wav
sys.stdout.reconfigure(encoding='utf8')
SERIES=Path(__file__).resolve().parent;HOME=SERIES.parent;ROOT=HOME.parent
PART=Path.cwd();W=PART/'work';R=24000;FPS=24
if PART.parent!=HOME or not re.fullmatch('Part[2-7]',PART.name):sys.exit('Run this from Chhutki/PartN, Parts 2 to 7')
NUMBER=int(PART.name[4:]);W.mkdir(exist_ok=True)
sys.path.insert(0,str(HOME))
import os
from subs import stamp,header,event,save
def parse():
 """script.tsv: '#' titles, '@ root mood' opens a music section, then role, Hindi, English, lead, hold, sounds."""
 cues=[];sections=[];title=None
 for raw in (PART/'script.tsv').read_text(encoding='utf8').splitlines():
  if raw.startswith('#'):title=raw[1:].strip().split('\t');continue
  if raw.startswith('@'):
   root,mood=raw[1:].split();sections.append([len(cues)+1,float(root),mood]);continue
  role,hi,en,lead,hold,*rest=raw.split('\t')
  chunks=[[h.strip() for h in s.split(' / ')] for s in (hi,en)]
  assert len(chunks[0])==len(chunks[1]),raw
  cast,_,borrowed=role.partition(':')
  sounds=[re.fullmatch(r'(\w+)@([eu]?-?[\d.]+)(?:\*([\d.]+))?',s).groups() for s in (rest[0].split() if rest else [])]
  cues.append(dict(role=cast,voice=borrowed or {'narr':'noori','false':'aapa'}.get(cast,cast),hindi=chunks[0],english=chunks[1],text=' '.join(chunks[0]),lead=float(lead),hold=float(hold),sounds=sounds))
 return title,cues,sections
TITLE,CUES,SECTIONS=parse()
def rms(x):return float(np.sqrt(np.mean(np.square(x))))
def write(name,x):
 assert np.isfinite(x).all(),name+' holds invalid samples'
 wav.write(str(W/(name+'.wav')),R,np.int16(np.clip(x,-1,1)*32760))
def read(name):return wav.read(W/(name+'.wav'))[1].astype('f')/32768
def clock():return json.loads((W/'cues.json').read_text(encoding='utf8'))
def cues():
 """The view of the clock that the shared score reads."""
 return clock()
