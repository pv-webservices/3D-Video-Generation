"""Decode and inspect the final MP4s and the separate voice, score and effects tracks."""
import json,os,subprocess as sp,wave
import numpy as np
from pathlib import Path
os.chdir(Path(__file__).parent)
report=json.loads(Path('work/verified.json').read_text())
for file,item in report.items():
 data=sp.check_output(['ffmpeg','-threads','2','-v','error','-xerror','-i',file,'-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'])
 frames=np.frombuffer(data,'uint8').reshape(-1,96,54)
 assert len(frames)==2208
 mean=frames.mean((1,2));diff=np.abs(np.diff(frames.astype(np.int16),axis=0)).mean((1,2))
 static=np.where(diff<.035)[0]
 item['pictureCheck']={'low':float(mean.min()),'bright':float(mean.max()),'similar':len(static),'worstJump':float(diff.max())}
 assert mean.min()>5 and mean.max()<230
 assert not any(len(run)>12 for run in np.split(static,np.where(np.diff(static)>1)[0]+1))
 data=sp.check_output(['ffmpeg','-v','error','-xerror','-i',file,'-vn','-ac','2','-ar','24000','-f','s16le','-'])
 y=np.frombuffer(data,'<i2').reshape(-1,2)/32768.
 assert abs(len(y)/24000-92)<.06
 assert item['levels']['peak']<-.6 and -17.5<=item['levels']['lufs']<=-14.7
 print(file,item,flush=True)
for stem in ['score','effects','narration']:
 with wave.open('work/'+stem+'.wav') as w:
  assert w.getnframes()==2208000
  samples=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f')/32768
  rms=np.sqrt(np.mean(samples.reshape(92,-1)**2,axis=1))
  print(stem,rms.min(),rms.max(),np.sum(rms>.001))
  if stem=='narration':
   for i,(cue,start,end,pace) in enumerate(json.loads(Path('work/timing.json').read_text())):
    values=samples[int(start*24000):int(end*24000)]
    assert np.max(np.abs(values))>.025,i
   assert rms[0]>.02 and max(rms[-2:])>.005
  else:assert np.sum(rms>.001)>68
Path('work/verified.json').write_text(json.dumps(report,indent=2))


