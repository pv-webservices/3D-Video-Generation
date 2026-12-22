import numpy as np, subprocess as sp, os, json,sys
from scipy.io import wavfile as wav
from scipy import signal
from pathlib import Path
os.chdir(Path(__file__).parent)
R=24000
timeline=[0,4.7,8.55,11.55,15.48,18.9,23.87,27.6,30.08,33.55,36.36,39.15,42.95,45.94,49.39,51.42,56.96,60.63,64.31,66.38,70.22,71.64,75.97,79.32,82.63,85.92,89.2,91.9,94.62,97.55,101]
def read(p):
 r,x=wav.read(p);assert r==R
 return x.astype('f')/32768
def fit(x,pace):
 if abs(pace-1)<.016:return x
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={pace}','-f','f32le','-'],input=x.astype('f').tobytes()),dtype='f').copy()
def pitch(x,ratio):
 return signal.resample_poly(x,100,ratio).astype('f')
vo=np.zeros(R*101,'f')
log=[]
def line(n,start,end,x,p=100,level=-17.6,delay=.088):
 if p!=100:x=pitch(x,p)
 duration=end-start-delay-.063
 speed=max(.852,len(x)/R/duration)
 dest=Path(f'work/audio-{n}-{len(x)}-{speed:.3f}.npy')
 if dest.exists():x=np.load(dest)
 else:x=fit(x,speed);np.save(dest,x)
 assert len(x)/R<end-start-delay+.021,(n,len(x)/R,start,end)
 x=signal.sosfilt(signal.butter(2,85,fs=R,btype='highpass',output='sos'),x).astype('f')
 y=x[:len(x)//480*480].reshape(-1,480);l=np.mean(y*y,axis=1)
 x*=10**(level/20)/np.sqrt(l[l>.00008].mean())
 x[:128]*=np.linspace(0,1,128);x[-502:]*=np.linspace(1,0,502)
 a=round((start+delay)*R)
 vo[a:a+len(x)]+=x
 log.append((n,round(a/R,3),round((a+len(x))/R,3),round(speed,3)))
for n,(a,b) in enumerate(zip(timeline,timeline[1:]),1):
 files=list(Path('work').glob(f'{n:02}-*.wav'))
 if n==27:files=list(Path('work').glob('33-*.wav'))
 if n==8:files=list(Path('work').glob('34-*.wav'))
 if not files:
  if '--partial' in sys.argv:continue
  raise FileNotFoundError(n)
 x=read(files[0])

 if n==8:x=x[int(1.029*R):]
 if n==27:x=x[:int(1.462*R)]
 if n==5:x=x[int(.517*R):]
 active=np.where(abs(x)>.009)[0];x=x[max(0,active[0]-960):active[-1]+2064]
 if n==30:
  y=read(files[0]);line(30,a,98.94,y[:int(.517*R)],96,-18.1,.12);line(230,99.01,b,y[int(.528*R):int(1.826*R)],92,-18.2,.04)
 elif n==10:
  x=read(files[0])
  for k,(s,t,aa,bb) in enumerate([(0,.488,33.55,34.54),(.569,1.144,34.54,35.47),(1.443,2.041,35.47,36.36)]):
   line(101+k,aa,bb,x[round(s*R):round(t*R)],89,-17.4,.043)
 elif n in [2,12,13,17]:
  cut,breakpoint,p1,p2={2:(1.563,6.51,100,107),12:(1.301,40.88,100,89),13:(1.566,44.89,100,106),17:(1.65,59.39,100,100)}[n]
  y=read(files[0])
  line(n,a,breakpoint,y[:int(cut*R)],p1)
  line(n+200,breakpoint,b,y[int(cut*R):min(len(y),active[-1]+1761)],p2,-16.8 if n==13 else -17.6,.041)
 else:line(n,a,b,x,{8:89,15:106,19:95,20:95,23:95,27:106,30:96}.get(n,100))
print(log,flush=True)
# Replace only direct dialogue before room reflections and mouth animation.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'voice'))
from dialogue import dub
audio_out = dub(vo, log, Path(__file__).resolve().parent)
vo=.83*np.tanh(vo/.83)
wav.write(str(audio_out/'narration.wav'),R,(vo*32767).astype('int16'))
mix=read('work/score.wav')*.87+read('work/effects.wav')*np.interp(np.arange(R*101)/R,[0,51.31,51.42,56.96,57.16,101],[.78,.78,.65,.65,.78,.78]).astype('f')[:,None]
for j in (0,1):
 for d,v in [(.039,.053),(.086,.044),(.154,.029),(.275,.014)]:
  k=round(R*d*(1+j*.23));mix[k:,j]+=vo[:-k]*v
for a,b in [(6.55,8.49),(27.62,30.04),(40.91,42.93),(89.22,91.86),(99.04,100.96)]:
 i=int(a*R);end=int(b*R);x=vo[i:end];d=round(.127*R)
 for j in (0,1):
  k=d+j*647;mix[i+k:end,j]+=x[:-k]*.14
  if a in (27.62,40.91,89.22,99.04):
   under=pitch(x,79)[:len(x)]
   mix[i:end,j]+=under*.109
mix+=vo[:,None]
mix[-2200:]*=np.linspace(1,0,2200)[:,None]
wav.write(str(audio_out/'mix.wav'),R,(np.tanh(mix)*32767).astype('int16'))
(audio_out/'timing.json').write_text(json.dumps(log))






