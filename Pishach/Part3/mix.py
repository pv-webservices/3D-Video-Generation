import numpy as np, subprocess as sp, os, json,sys
from scipy.io import wavfile as wav
from scipy import signal
from pathlib import Path
os.chdir(Path(__file__).parent)
R=24000
timeline=[0,3.25,5.17,7.77,10.72,13.10,15.85,18.38,20.41,22.45,26.01,28.64,31.28,33.73,36.77,40.29,41.82,44.14,47.14,49.05,51.02,53.2,56.06,59.8,62.33,65.23,68.34,70.74,73.46,76.81,79.90,81.98,84.90,88.42,91.40,93.89,96.31,99]
def read(p):
 r,x=wav.read(p);assert r==R
 return x.astype('f')/32768
def fit(x,pace):
 if abs(pace-1)<.016:return x
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={pace}','-f','f32le','-'],input=x.astype('f').tobytes()),dtype='f').copy()
def pitch(x,ratio):
 return signal.resample_poly(x,100,ratio).astype('f')
vo=np.zeros(R*99,'f')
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
 files=list(Path('work').glob(f'{n:02}-*.wav'))
 if not files:
  if '--partial' in sys.argv: continue
  raise FileNotFoundError(n)
 assert len(files)==1,files
 x=read(files[0])

 active=np.where(abs(x)>.009)[0]
 x=x[max(0,active[0]-900):active[-1]+1824]
 p=108 if n in (16,19,26) else 93 if n in (7,8) else 86 if n in (13,14,37) else 103 if n in (5,17,25) else 100
 line(n,a,{23:59.31,30:79.14,33:87.57,37:98.63}.get(n,b),x,p,-17 if n in (5,16,26,37) else -17.7,.12 if n in (2,7,13,16,37) else .065)
print(log,flush=True)
# Replace only direct dialogue before room reflections and mouth animation.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'voice'))
from dialogue import dub
audio_out = dub(vo, log, Path(__file__).resolve().parent)
vo=.83*np.tanh(vo/.83)
wav.write(str(audio_out/'narration.wav'),R,(vo*32767).astype('int16'))
(audio_out/'timing.json').write_text(json.dumps(log))
# A smoothed 24 fps syllable envelope. Keep the narration out of dialogue animation.
energy=np.sqrt(np.mean(vo.reshape(-1,1000)**2,axis=1))
lips=np.clip(np.convolve(energy,[.24,.59,.17],mode='same')*5.6-.039,0,1)**.67
(audio_out/'lips.json').write_text(json.dumps([round(float(x),3) for x in lips]))
if '--partial' in sys.argv:sys.exit(0)
bed=read('work/score.wav')*.895+read('work/effects.wav')*.813
mix=bed.copy()
for j in (0,1):
 for d,v in [(.039,.053),(.086,.044),(.154,.029),(.275,.014)]:
  k=round(R*d*(1+j*.23));mix[k:,j]+=vo[:-k]*v
for a,b in [(10.72,13.10),(15.85,20.41),(31.28,36.77),(40.29,44.14),(47.14,49.05),(62.33,68.34),(96.31,99)]:
 i=int(a*R);end=int(b*R);x=vo[i:end];d=round(.127*R)
 for j in (0,1):
  k=d+j*647;mix[i+k:end,j]+=x[:-k]*.116
  if a in (31.28,96.31):mix[i:end,j]+=pitch(x,76)[:len(x)]*.139
mix+=vo[:,None]
mix[-2200:]*=np.linspace(1,0,2200)[:,None]
wav.write(str(audio_out/'mix.wav'),R,(np.tanh(mix)*32767).astype('int16'))

