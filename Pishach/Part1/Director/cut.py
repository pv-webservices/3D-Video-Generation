from pathlib import Path
import json,subprocess as sp
import numpy as np
from scipy.io import wavfile
from scipy import signal
W=Path('work')
R=24000
N=R*101
def get(f):
 sr,x=wavfile.read(str(f))
 assert sr==R
 return x.astype('f')/32768
def put(f,x):wavfile.write(str(W/(f+'.wav')),R,np.int16(np.clip(x,-1,1)*32766))
def rms(x):return max(np.sqrt((x*x).mean()),.00001)
def idx(t):return int(round(t*R))
def cut(a,b):return slice(idx(a),idx(b))
def ramp(n,r=.012):return np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(R*r),0,1)
def speed(x,tempo,pitch=1):
 if abs(tempo-1)<.018 and pitch==1:return x
 af='atempo='+str(tempo) if pitch==1 else f'rubberband=tempo={tempo}:pitch={pitch}:formant=preserved:pitchq=quality'
 return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',af,'-f','f32le','-'],input=x.astype('f').tobytes()),'f')
# Each anchor pairs the earlier camera time with the corresponding breath, word or action.
anchors=[(0,0),(2.13,2.34),(4.7,4.91),(6.51,6.88),(8.55,8.45),(10.04,9.69),(11.55,11.54),(13.6,13.47),(15.48,15.56),(18.9,18.53),(20.97,20.97),(23.87,23.39),(25.12,24.71),(27.6,27.14),(30.08,29.9),(33.55,32.98),(34.54,34.05),(35.47,35.25),(36.36,36.4),(39.15,39.18),(40.88,40.96),(42.95,43.57),(44.16,45.08),(44.89,45.58),(45.94,46.88),(47.77,48.67),(49.39,49.87),(51.42,51.54),(53.88,54.01),(56.96,57.38),(58.458,58.96),(59.39,59.6),(60.63,61.65),(62.05,63.28),(64.31,65.65),(66.38,67.36),(67.72,68.68),(70.22,70.46),(71.64,72.17),(74.14,74.68),(75.97,76.25),(79.32,79.03),(81.15,80.87),(81.64,81.17),(82.63,82.26),(84.71,84.45),(85.92,85.84),(89.2,89.21),(91.9,91.98),(94.62,94.56),(97.55,97.99),(99.02,99.26),(100.16,100.09),(101,101)]
old,new=np.array(anchors).T
def moved(t):return float(np.interp(t,old,new))
def retime(x):
 # Use constant-speed-cut ambience around the cue so hard hits land on the new frame.
 xx=np.arange(len(x))/R
 clock=np.interp(xx,new,old)*R
 return np.stack([np.interp(clock,np.arange(len(y)),y) for y in x.T],axis=-1).astype('f')
def envelopes(x):
 y=signal.sosfilt(signal.butter(3,[230,3300],'bandpass',fs=R,output='sos'),x)
 v=np.sqrt((y.reshape(-1,1000)**2).mean(1))
 z=np.zeros_like(v)
 for a,b in [(6.84,8.32),(27.15,29.83),(33,36.1),(40.98,43.22),(45.6,46.65),(49.87,51.48),(65.63,70.42),(71.22,72.03),(76.34,78.96),(89.25,91.94)]:
  i=slice(round(a*24),round(b*24));h=v[i];z[i]=np.clip((h/np.quantile(h,.93)-.135)*1.17,0,1)
 return np.round(np.convolve(z,[.17,.68,.15],'same'),3).tolist()
if __name__=='__main__':
 source=Path.home()/'Downloads/part-2.mp4'
 if not (W/'source.wav').exists():sp.run(['ffmpeg','-v','error','-i',source,'-ar','24000',W/'source.wav'],check=True)
 src=get(W/'source.wav')[:N];mono=src.mean(axis=1)
 mono=signal.sosfilt(signal.butter(2,65,'highpass',fs=R,output='sos'),mono).astype('f')
 orig=get('../work/narration.wav')
 cast=np.zeros(N,'f');timing=[]
 roles={202:(6.999,1.269,.84),213:(45.697,.582,1.52),15:(49.963,1.32,1.27),27:(89.392,2.257,.99)}
 for key,l,h,scale in json.load(open('../work/timing.json')):
  L,H=moved(l),moved(h)
  if key in roles:
   L,dur,vol=roles[key];H=L+dur
  else:vol=1
  v=orig[cut(l,h)];rate=len(v)/(R*(H-L))
  if key==27:
   k=np.argmin(np.convolve(v**2,np.ones(386),'same')[10400:11600])+10400
   v=np.r_[speed(v[:k],.889),np.zeros(6800,'f'),speed(v[k:],.886)]
  else:v=speed(v,max(.84,rate))
  v=v[:idx(H-L)];v=v*ramp(len(v),.007)*vol
  cast[idx(L):idx(L)+len(v)]=v
  if key in roles:
   a,b={202:(6.84,8.3),213:(45.59,46.38),15:(49.88,51.36),27:(89.23,91.88)}[key]
   m=mono[cut(a,b)];m*=1-ramp(len(m),.037)
  timing.append(dict(id=key,at=L,end=L+len(v)/R))
 # Preserve the previous episode's silent follow prompt.
 v=mono[cut(96.82,98.06)];v*=1-ramp(len(v),.045)
 put('base',mono);put('actor',cast)
 (W/'timing.json').write_text(json.dumps(timing,indent=2))
 (W/'cues.json').write_text(json.dumps(dict(total=101,starts=new.tolist(),original=old.tolist())))

