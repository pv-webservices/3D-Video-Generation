"""Check the real outlined text after shaping. Make one still per cue for inspection."""
from pathlib import Path
import subprocess as sp, numpy as np, json, os, sys
os.chdir(Path(__file__).parent)
times=[float(x.split()[0]) for x in Path("captions.txt").read_text(encoding='utf8').splitlines()]
assert times==sorted(set(times)) and times[-1]<=99
def run(*args):
 return sp.check_output(['ffmpeg','-nostdin','-y','-loglevel','error','-threads','2','-filter_threads','2',*args])
report={}
for lang in ['Hindi','English']:
 frames=run('-f','lavfi','-i','color=black:s=720x1280:r=2:d=99','-vf','ass=work/'+lang+'.ass:shaping=complex,scale=360:640,format=gray','-f','rawvideo','-')
 a=np.frombuffer(frames,'uint8').reshape(-1,640,360)
 bounds=[]
 for t,u in zip(times,times[1:]):
  y,x=np.where(a[round(t+u)]>42)
  assert len(x),(lang,t)
  bounds.append([t,int(x.min()*2),int(y.min()*2),int(x.max()*2),int(y.max()*2)])
 report[lang]=bounds
 print(lang, 'tightest', sorted(bounds,key=lambda b:min(b[1],720-b[3]))[:4],flush=True)
Path("work/text-bounds.json").write_text(json.dumps(report))
if 'preview' in sys.argv:
 nums=[round((t+u)*12) for t,u in zip(times,times[1:])]+[2368]
 sel='select='+'+'.join('eq(n\\,%d)'%n for n in nums)
 run('-i','work/clean0.mp4','-vf',sel+',ass=work/Hindi.ass:shaping=complex,scale=174:310,tile=7x8:padding=2','-frames:v','1','-q:v','2','work/subtitles.jpg')
for lang,v in report.items():
 assert min(min(b[1],720-b[3]) for b in v)>=22,lang

