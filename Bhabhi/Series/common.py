"""Paths, the episode plan and small signal helpers. Run every script from a part's folder."""
from pathlib import Path
import json,runpy,sys
import numpy as np
from scipy import signal
from scipy.io import wavfile as wav
sys.stdout.reconfigure(encoding='utf8')
SERIES=Path(__file__).resolve().parent
PART=Path.cwd();W=PART/'work';R=24000
if not PART.name.startswith('Part'):sys.exit('Run this from a Part folder')
NUMBER=int(PART.name[4:])
PLAN=runpy.run_path(str(PART/'plan.py'))
LINES=(PART/'lines.txt').read_text(encoding='utf8').splitlines()
SPEAKERS={int(k):v['role'] for k,v in json.loads((PART/'speakers.json').read_text()).items()}
VOICE=PLAN.get('VOICE',{})
def speaker(n):
 """Who is heard on a cue. The narrator's quoted lines are marked boy in the plan."""
 return VOICE.get(n) or {'female':'ghost','amma':'ma'}.get(SPEAKERS.get(n),'narrator')
def rms(x):return float(np.sqrt(np.mean(np.square(x))))
def write(name,x):wav.write(str(W/(name+'.wav')),R,np.int16(np.clip(x,-1,1)*32760))
def read(name):return wav.read(W/(name+'.wav'))[1].astype('f')/32768
def cues():return json.loads((W/'cues.json').read_text())
