"""Check video streams, the unchanged mix before the tag, and the active Part 6 mix in isolation."""
import json,sys,subprocess as sp,shutil,os
from pathlib import Path
import numpy as np
from scipy.io import wavfile as wav
os.chdir(Path(__file__).resolve().parent)
def digest(p,channel):
 return sp.check_output(['ffmpeg','-loglevel','error','-i',str(p),'-map',f'0:{channel}:0','-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
def read(p):
 r,y=wav.read(p)
 assert r==24000
 return y
checks={}
for n in (4,5):
 root=Path(f'../Part{n}')
 old=Path('original')/root.name
 cues=json.loads((root/'work/cues.json').read_text())
 start=cues['starts'][-2]+cues['lead']
 prev=read(old/'work/mix.wav')
 new=read(root/'work/mix.wav')
 assert np.array_equal(prev[:round(start*24000)],new[:round(start*24000)])
 assert not np.array_equal(prev,new)
 checks[str(n)]={'changedAfter':start,'unchangedVideo':{}}
 for p in root.glob('*.mp4'):
  a=digest(p,'v')
  assert a==digest(old/p.name,'v')
  checks[str(n)]['unchangedVideo'][p.name]=a
 assert len(checks[str(n)]['unchangedVideo'])==2
 assert len(set(digest(p,'a') for p in root.glob('*.mp4')))==1
 print('Unchanged picture and preceding mix',n,flush=True)
# Smoke-test the live Part 6 cue path without touching another running render.
root=Path('../Part6')
test=Path('check6')
(test/'work').mkdir(exist_ok=True,parents=True)
for file in ['mix.py','takes.py','lines.txt','work/cues.json']:
 shutil.copy2(root/file,test/file)
for file in (root/'work').glob('35-*.wav'):shutil.copy2(file,test/'work'/file.name)
# Relative folder names mimic the production directory structure.
folder=test/'Part6'
(folder/'work').mkdir(exist_ok=True,parents=True)
(test/'Signoff').mkdir(exist_ok=True)
for path in [*test.glob('*.py'),test/'lines.txt',*list((test/'work').glob('*'))]:
 shutil.copy2(path,folder/path.relative_to(test))
for file in ['voice6.wav','air6.wav']:shutil.copy2(file,test/'Signoff'/file)
sp.run([sys.executable,str(folder/'mix.py'),'--partial'],check=True)
timing=json.loads((folder/'work/timing.json').read_text())[-1]
cues=json.loads((folder/'work/cues.json').read_text())
assert timing[0]==35 and timing[3]==1 and timing[2]<cues['drawn']
checks['6']={'testOnly':True,'voiceSeconds':timing[2]-timing[1],'secondsToReveal':cues['drawn']-timing[2]}
print(checks['6'])
Path('match.json').write_text(json.dumps(checks,indent=2))
