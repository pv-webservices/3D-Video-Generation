from pathlib import Path
import json,subprocess as sp
import numpy as np
from scipy.io import wavfile as wav
from scipy import signal
W=Path('work')
a=[0,1.83,4.5,7.78,10.32,12.78,15.5,19.36,22.78,25.91,28.59,31.06,35.53,38.16,39.76,43.7,47,49.88,53.1,56.16,62.21,65.13,67.56,70,73,76.41,81.05,82.95,85.6,88.75]
a=[round(x*24)/24 for x in a]
R=24000;N=int(a[-1]*R)
def rms(x):return np.sqrt(np.mean(x*x))
def write(f,x):wav.write(str(W/(f+'.wav')),R,np.int16(np.clip(x,-1,1)*32760))
def read(f):return wav.read(f)[1].astype('f')/32768
# Audible syllable windows. Keep gasps and laughs ahead of the dialogue cut.
spans=[(.51,1.45),(2,4.14),(4.84,7.34),(7.91,10.03),(10.72,12.38),(12.94,15.07),(15.85,18.54),(19.77,22.54),(22.87,25.34),(26.19,28.15),(29.04,30.96),(31.3,35.21),(36.43,37.95),(38.31,39.56),(39.85,43.62),(44.31,46.72),(47.23,49.58),(50.73,52.64),(53.81,55.84),(56.57,61.76),(63.21,64.76),(65.36,67.18),(67.92,69.62),(70.43,72.14),(73.04,76.12),(76.52,80.73),(81.28,82.71),(83.17,85.03),(85.73,87.44)]
def lips(x,windows):
 y=signal.sosfilt(signal.butter(3,[240,3300],fs=R,output='sos',btype='bandpass'),x)
 env=np.sqrt(np.mean(y.reshape(-1,1000)**2,axis=1))
 spoken=np.zeros_like(env)
 for l,r in windows:
  p=slice(round(l*24),round(r*24))
  v=env[p];v=np.clip((v/max(.01,np.quantile(v,.92))-.12)*1.125,0,1)
  spoken[p]=np.convolve(v,[.14,.72,.14],'same')
 return np.round(spoken,3).tolist()
if __name__=='__main__':
 (W/'cues.json').write_text(json.dumps(dict(starts=a,total=a[-1])))
 (W/'timing.json').write_text(json.dumps([dict(id=i+1,at=l,end=r) for i,(l,r) in enumerate(spans)],indent=2))
 source=Path.home()/'Downloads/story-2.mp4'
 sp.run(['ffmpeg','-v','error','-y','-i',source,'-ar','24000','work/source.wav'],check=True)
 x=read('work/source.wav')
 # Keep the centre performance and a low level of the stereo ambience.
 mono=x.mean(axis=1);mono=signal.sosfilt(signal.butter(2,68,'highpass',fs=R,output='sos'),mono)
 mono[-1800:]*=np.linspace(1,0,1800)
 mono=np.pad(mono,(0,N-len(x)))
 write('performance',mono)
 (W/'lips.json').write_text(json.dumps(lips(mono,spans)))
 # Refit the previously cast Hindi performance. Use the same pause before the first snap.
 dry=read('../work/performance.wav')
 track=np.zeros(N,'f');new=[]
 for j,row in enumerate(json.load(open('../work/timing.json'))):
  L,H=spans[j];L=max(a[j]+.035,L-.12);H=min(a[j+1]-.05,H+.16)
  if j==6:L=16.35
  if j==11:L=32.54
  if j==2:L,H=row['at'],row['end']
  p=dry[round(row['at']*R):round(row['end']*R)]
  rate=np.clip(len(p)/(R*(H-L)),.88,1.35)
  if abs(rate-1)>.023:
   p=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af','atempo='+str(rate),'-f','f32le','-'],input=p.tobytes()),'f').copy()
  i=round(L*R);assert i+len(p)<=round(a[j+1]*R),j
  p[:240]*=np.linspace(0,1,240);p[-240:]*=np.linspace(1,0,240)
  track[i:i+len(p)]=p*(1.14 if j in [13,14,16,20,25] else .84 if j in [0,2,17,21,23,28] else 1)
  new.append((L,L+len(p)/R))
 write('cast',track)
 (W/'castLips.json').write_text(json.dumps(lips(track,new)))
