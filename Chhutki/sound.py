from subs import *
import os, subprocess as sp
from scipy import signal
from scipy.io import wavfile
import numpy as np
os.chdir(Path(__file__).resolve().parent)
R=24000
def read(*args):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error',*args,'-f','f32le','-ar','24000','-ac','1','-']),np.float32).copy()
def mouth(x):
 y=signal.sosfilt(signal.butter(3,[260,3300],fs=R,output='sos',btype='bandpass'),x)
 y=np.sqrt((y.reshape(-1,1000)**2).mean(1))
 env=np.zeros_like(y)
 for i in range(0,len(y),48):
  a=y[i:i+48]
  env[i:i+48]=np.clip((a/max(.017,np.quantile(a,.94))-.125)*1.22,0,1)
 return np.convolve(env,[.13,.74,.13],'same').round(3).tolist()
def wav(name,x):
 wavfile.write(W/(name+'.wav'),R,np.int16(np.clip(x,-1,1)*32766))
def pad(x,n):
 return np.pad(x[:n],(0,max(0,n-len(x))))
def room(x,echo):
 y=np.column_stack([x,x])
 for d,g in [(.034,.075),(.064,.05),(.125,.035),(.227,.018)]:
  for i in [0,1]:
   k=int(R*d*(1+.17*i))
   y[k:,i]+=x[:-k]*g*echo
 return y
save(W/'Mark.ass',header+event(0,90,'@the.horror.storiesss',r'\an8\pos(360,62)','Mark'))
movie=Path.home()/'Downloads/Story-3.mp4'
x=pad(read('-i',movie),73000*24)
(W/'film.json').write_text(json.dumps(dict(total=73,lips=mouth(x))))
# Use the supplied performance and ambience. Let the last consonant finish.
sp.run(['ffmpeg','-loglevel','error','-y','-i',movie,'-vn','-af','apad,atrim=end=73,aresample=48000','-ac','2',W/'film.wav'],check=True)
rows=[r.split('\t') for r in Path('cast.tsv').read_text(encoding='utf8').splitlines()]
rows.insert(1,['baby','Chhutki','छुटकी',''])
fx={'girl':'rubberband=pitch=1.16:tempo=1.04,highpass=f=210','bi':'rubberband=pitch=.89,lowpass=f=6100','dai':'tremolo=f=5:d=.12,equalizer=f=520:t=q:w=1:g=2','aapa':'lowpass=f=3600,tremolo=f=4:d=.19','noori':'rubberband=tempo=1.04','shadow':'lowpass=f=4900'}
def make():
 a=0;out=[];cues=[];ass=header
 for role,en,hi,line in rows:
  if role=='baby':
   z=np.zeros(42000)
  else:
   z=read('-i',W/(('ammi' if role=='shadow' else role)+'.wav'),'-af',fx.get(role,'anull'))
   active=np.where(abs(z)>.009)[0]
   z=z[max(0,active[0]-3800):active[-1]+4200]
   z=z*(.82/max(abs(z)))
   z=pad(z,1000*int(np.ceil(len(z)/1000)+9))
  dr=len(z)/R
  wet=room(z,{'aapa':4,'bi':2,'girl':2,'shadow':6}.get(role,.7))
  if role=='shadow':
   for j in range(2):
    k=3500+900*j
    wet[k:,j]+=.32*z[:-k]
  out.append(wet);cues.append(dict(id=role,start=a,end=a+dr,lips=mouth(z)))
  ass+=event(a,a+dr,hi,r'\an2\pos(360,1000)\fs79\1c&H30CEFF&\fad(80,70)')
  ass+=event(a,a+dr,en,r'\an2\pos(360,1060)\fs43\fnArial\fad(80,70)')
  a+=dr
 x=np.concatenate(out)
 wav('reel',x)
 save(W/'Reel.ass',ass)
 (W/'reel.json').write_text(json.dumps(dict(total=a,cues=cues)))
 print([(c['id'],round((c['start']+c['end'])/2,2)) for c in cues],a)
make()
