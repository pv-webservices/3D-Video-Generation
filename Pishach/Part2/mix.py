import numpy as np, subprocess as sp, os, json,sys
from scipy.io import wavfile as wav
from scipy import signal
from pathlib import Path
os.chdir(Path(__file__).parent)
R=24000
timeline=[0,3.7,5.6,9.45,12.65,16.35,19.12,21.2,23.35,27.37,30.12,32.47,35.27,38.28,41.93,45.66,50.42,54.93,57.86,60.72,63.96,67.75,70.98,73.12,76.38,78.27,81.95,84.52,86.86,88.8,92]
def read(p):
 r,x=wav.read(p);assert r==R
 return x.astype('f')/32768
def fit(x,pace):
 if abs(pace-1)<.016:return x
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={pace}','-f','f32le','-'],input=x.astype('f').tobytes()),dtype='f').copy()
def pitch(x,ratio):
 return signal.resample_poly(x,100,ratio).astype('f')
vo=np.zeros(R*92,'f')
log=[]
def line(n,start,end,x,p=100,level=-17.6,delay=.088):
 if p!=100:x=pitch(x,p)
 duration=end-start-delay-.063
 speed=max(.859,len(x)/R/duration)
 x=fit(x,speed)
 assert len(x)/R<end-start-delay+.021,(n,len(x)/R,start,end)
 x=signal.sosfilt(signal.butter(2,85,fs=R,btype='highpass',output='sos'),x).astype('f')
 y=x[:len(x)//480*480].reshape(-1,480);l=np.mean(y*y,axis=1)
 x*=10**(level/20)/np.sqrt(l[l>.00008].mean())
 x[:128]*=np.linspace(0,1,128);x[-502:]*=np.linspace(1,0,502)
 a=round((start+delay)*R)
 vo[a:a+len(x)]+=x
 log.append((n,round(a/R,3),round((a+len(x))/R,3),round(speed,3)))
for n,(a,b) in enumerate(zip(timeline,timeline[1:]),1):
 files=list(Path('work').glob(f'{n:02}-*.wav')) if n!=2 else [Path('work/amma.wav')]
 if not files:
  if '--partial' in sys.argv: continue
  raise FileNotFoundError(n)
 assert len(files)==1,files
 x=read(files[0])
 if n==2:x=x[:int(R*1.462)]
 active=np.where(abs(x)>.009)[0]
 x=x[max(0,active[0]-900):active[-1]+1824]
 p=106 if n in (2,24,25) else 94 if n in (4,8,9,10,11,12,13,21,22) else 100
 line(n,a,b if n!=30 else 91.38,x,p,-17 if n in (21,22,28) else -17.7,.185 if n in (2,8,28,29) else .085)
print(log,flush=True)
# Replace only direct dialogue before room reflections and mouth animation.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'voice'))
from dialogue import dub
audio_out = dub(vo, log, Path(__file__).resolve().parent)
vo=.83*np.tanh(vo/.83)
wav.write(str(audio_out/'narration.wav'),R,(vo*32767).astype('int16'))
(audio_out/'timing.json').write_text(json.dumps(log))
if '--partial' in sys.argv:sys.exit(0)
bed=read('work/score.wav')*.895+read('work/effects.wav')*.813
mix=bed.copy()
for j in (0,1):
 for d,v in [(.039,.053),(.086,.044),(.154,.029),(.275,.014)]:
  k=round(R*d*(1+j*.23));mix[k:,j]+=vo[:-k]*v
for a,b in [(3.7,5.6),(9.45,12.65),(21.2,38.28),(64.95,70.98),(73.12,78.27),(88.8,91.75)]:
 i=int(a*R);end=int(b*R);x=vo[i:end];d=round(.127*R)
 for j in (0,1):
  k=d+j*647;mix[i+k:end,j]+=x[:-k]*.116
  if a in (3.7,73.12):mix[i:end,j]+=pitch(x,79)[:len(x)]*.087
mix+=vo[:,None]
mix[-2200:]*=np.linspace(1,0,2200)[:,None]
wav.write(str(audio_out/'mix.wav'),R,(np.tanh(mix)*32767).astype('int16'))

