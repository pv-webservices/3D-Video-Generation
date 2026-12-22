"""Decode and inspect the final MP4s and the separate voice, score and effects tracks."""
import json,os,subprocess as sp,wave
import numpy as np
from pathlib import Path
os.chdir(Path(__file__).parent)
report=json.loads(Path('work/verified.json').read_text())
for file,item in report.items():
 data=sp.check_output(['ffmpeg','-threads','2','-v','error','-xerror','-i',file,'-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'])
 frames=np.frombuffer(data,'uint8').reshape(-1,96,54)
 assert len(frames)==2376
 mean=frames.mean((1,2));diff=np.abs(np.diff(frames.astype(np.int16),axis=0)).mean((1,2))
 static=np.where(diff<.035)[0]
 item['pictureCheck']={'low':float(mean.min()),'bright':float(mean.max()),'similar':len(static),'worstJump':float(diff.max())}
 assert mean.min()>5 and mean.max()<230
 assert not any(len(run)>12 for run in np.split(static,np.where(np.diff(static)>1)[0]+1))
 data=sp.check_output(['ffmpeg','-v','error','-xerror','-i',file,'-vn','-ac','2','-ar','24000','-f','s16le','-'])
 y=np.frombuffer(data,'<i2').reshape(-1,2)/32768.
 assert abs(len(y)/24000-99)<.06
 assert item['levels']['peak']<-.6 and -17.5<=item['levels']['lufs']<=-14.7
 print(file,item,flush=True)
for stem in ['score','effects','narration']:
 with wave.open('work/'+stem+'.wav') as w:
  assert w.getnframes()==2376000
  samples=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f')/32768
  rms=np.sqrt(np.mean(samples.reshape(99,-1)**2,axis=1))
  print(stem,rms.min(),rms.max(),np.sum(rms>.001))
  if stem=='narration':
   for i,(cue,start,end,pace) in enumerate(json.loads(Path('work/timing.json').read_text())):
    values=samples[int(start*24000):int(end*24000)]
    assert np.max(np.abs(values))>.025,i
   assert rms[0]>.02 and max(rms[-2:])>.005
  else:assert np.sum(rms>.001)>68
Path('work/verified.json').write_text(json.dumps(report,indent=2))


# Check that visible caption intervals reproduce every spoken Hindi cue.
cues=Path("captions.txt").read_text(encoding="utf8").splitlines()
spoken=Path("lines.txt").read_text(encoding="utf8").splitlines()
def tidy(s):
 return ''.join(s.replace('|',' ').split())
assert tidy(''.join(line.split(" ",1)[1].split(' / ')[0] for line in cues[:-1]))==tidy(''.join(spoken))
starts=[float(x.split(" ",1)[0]) for x in cues]
assert starts[0]==0 and starts[-1]==99
timings=json.loads(Path("work/timing.json").read_text())
assert [c[0] for c in timings]==list(range(1,len(spoken)+1))
for (_,start,end,pace),nextCue in zip(timings,timings[1:]+[[0,99]]):
 assert start<end<=nextCue[1]
 assert min(abs(start-t) for t in starts)<.14
for lang in ['Hindi','English']:
 assert len(Path(lang+'.srt').read_text(encoding='utf-8-sig').strip().split('\n\n'))==len(cues)-1
with wave.open('work/effects.wav') as w:
 fx=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f').reshape(-1,2)/32768
events={}
for key,marks in [('plate',[56.375,57.125,59.25]),('bell',[75.25,76,79.125])]:
 peaks=[]
 for mark in marks:
  k=round(mark*24000)
  peaks.append(round(float(abs(fx[k:k+1920]).max()),4))
 assert peaks[2]>max(peaks[:2]) and min(peaks)>.025
 events[key]={'frames':[int(24*t) for t in marks],'peaks':peaks}
print('Verified',len(timings),'takes and',len(cues)-1,'cues per language',events)
Path('work/sync.json').write_text(json.dumps(dict(voices=len(timings),captions=len(cues)-1,events=events),indent=2))
