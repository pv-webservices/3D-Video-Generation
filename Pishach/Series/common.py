"""Paths, the episode plan and small signal helpers. Run every script from PartN/Director."""
from pathlib import Path
from hashlib import sha256
import json,re,runpy,sys
import numpy as np
from scipy import signal
from scipy.io import wavfile as wav
sys.stdout.reconfigure(encoding='utf8')
SERIES=Path(__file__).resolve().parent;ROOT=SERIES.parents[1]
PART=Path.cwd();W=PART/'work';R=24000
if PART.name!='Director' or not re.fullmatch(r'Part[2-8]',PART.parent.name):sys.exit('Run this from Pishach/PartN/Director, Parts 2 to 8')
NUMBER=int(PART.parent.name[4:]);W.mkdir(exist_ok=True)
PLAN=runpy.run_path(str(PART/'plan.py'))
LINES=(PART/'lines.txt').read_text(encoding='utf8').splitlines()
SILENT=PLAN.get('SILENT',{}) # Cues that hold the picture without a voice, in seconds.
AMMA=[int(k) for k in json.loads((PART/'speakers.json').read_text())]
def speaker(n):
 """Who is heard on a cue. The boy tells the story, so his narration is the default."""
 return 'ma' if n in AMMA else PLAN.get('VOICE',{}).get(n,'narrator')
def take_file(n):
 """The recorded take of a line, wherever in the series that line was first spoken. PLAN TAKE borrows words from another line, and CUT then picks them out."""
 line=PLAN.get('TAKE',{}).get(n,LINES[n-1])
 key=sha256((sha256((ROOT/'voice/hm_psi.mp3').read_bytes()).hexdigest()+line).encode()).hexdigest()[:10]
 found=sorted((ROOT/'Pishach').glob(f'Part[1-8]/work/*-{key}.wav'))+sorted(W.glob(f'*-{key}.wav'))
 if not found:raise FileNotFoundError(f'No take for cue {n}: {line} ({key})')
 return found[0]
def natural(n):
 """Amma's own recording of a cue, in the voice approved for Part 1. It keeps its pitch, pace and tone."""
 f=SERIES/'amma'/f'{NUMBER}-{n}.wav'
 return f if n in AMMA and f.exists() else None
def rms(x):return float(np.sqrt(np.mean(np.square(x))))
def write(name,x):
 assert np.isfinite(x).all(),name+' holds invalid samples'
 wav.write(str(W/(name+'.wav')),R,np.int16(np.clip(x,-1,1)*32760))
def read(name):return wav.read(W/(name+'.wav'))[1].astype('f')/32768
def cues():return json.loads((W/'cues.json').read_text())
