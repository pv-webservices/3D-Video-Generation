"""Assemble new Hindi performances in the existing Part 2 dialogue windows."""
from pathlib import Path
import json,subprocess as sp
import numpy as np
from scipy.io import wavfile
from scipy import signal
R=24000
W=Path('work')
D=W/'Final'
S=D/'session'
P=Path('../../Part1/Director')
cues=json.loads((W/'timing.json').read_text(encoding='utf8'))
def ix(t):return round(t*R)
T=108.125
L=ix(T)
def read(p):
 rate,x=wavfile.read(p)
 x=x.astype('f')/32768
 return x if rate==R else signal.resample_poly(x,R,rate,axis=0)
def save(p,x):
 assert np.isfinite(x).all() and abs(x).max()<1.00001
 wavfile.write(p,R,np.int16(np.round(32766*x)))
def fade(x,d=.012):
 a=np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])
 return x*np.minimum(a/max(1,ix(d)),1).reshape((-1,)+(1,)*(x.ndim-1))
def db(x):return 10*np.log10(np.mean(x*x)+1e-12)
def speed(x,k):
 if abs(k-1)<.012:return x
 pad=np.pad(x,(0,ix(.21))).astype('f')
 v=sp.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={k:.6f}','-f','f32le','-'],input=pad.tobytes())
 return np.frombuffer(v,dtype='f')[:round(len(x)/k)]
def join(*clips):
 y=clips[0]
 for x in clips[1:]:
  n=min(144,len(x)//3,len(y)//3);w=np.linspace(0,1,n)
  y=np.r_[y[:-n],y[-n:]*(1-w)+x[:n]*w,x[n:]]
 return y
def assemble():
 files=json.loads((S/'files.json').read_text())
 sources={k:read(v).mean(axis=1) for k,v in files.items() if k!='F'}
 sources['Y']=read(P/'Amma-Hindi-Audition.wav').mean(axis=1)
 sources['Z']=read(P/'work/Amma/OneOff/compare.wav').mean(axis=1)
 def take(k,a,b,g=1):return sources[k][ix(a):ix(b)]*g
 def pause(d):return np.zeros(ix(d))
 # Two sessions for the narrator, two for Nana, two continuations of the same approved Amma take.
 A,B,G,H,M,N,Y,Z=[lambda a,b,g=1,k=k:take(k,a,b,g) for k in 'ABGHMNYZ']
 clips={
 1:A(.34,3.93),
 2:Y(6.62,9.30),
 3:A(4.34,8.04),
 4:G(9.77,12.97),
 5:join(B(8.83,10.837),G(20.952,21.178,1.18),B(11.025,12.78)),
 6:B(13.06,15.92),
 7:B(16.34,18.16),
 8:H(14.86,16.97),
 9:join(H(17.43,18.84),pause(.14),G(17.68,18.877,1.18),H(20.427,20.785),G(19.229,19.382,1.18),G(18.527,18.635,1.25),G(19.499,20.20,1.48)),
 10:H(22.35,25.04),
 11:H(25.47,27.94),
 12:G(26.302,28.54),
 13:join(H(31.25,32.43),pause(.39),H(33.20,34.64)),
 14:B(18.89,22.39),
 15:B(22.84,26.74),
 16:join(B(27.14,28.59),pause(.06),A(27.5,29.13),B(30.82,32.376),B(63.59,63.66,1.6),B(32.435,32.97)),
 17:join(A(31.18,33.061),B(35.461,37.96,1.08)),
 18:A(35.92,38.48),
 19:join(A(38.94,40.26),B(42.884,44.375)),
 20:A(41.98,45.02),
 21:B(48.365,49.55),
 22:G(36.13,39.09),
 23:A(46.98,48.81),
 24:join(Z(16.49,17.22,.29),pause(.09),M(1.08,3.19,3.35)),
 25:N(4.04,5.58),
 26:join(B(52.31,54.58),A(51.745,51.952,1.25),B(54.897,56.38)),
 27:B(56.665,59.23),
 28:A(56.61,58.5),
 29:B(62.415,64.03),
 30:B(64.54,67.29),
 31:B(68.07,70.36),
 32:G(33.065,35.94)}
 out=np.zeros(L)
 log=[]
 for n,x in clips.items():
  if n==32:a,b,who=74.03,76.53,'nana'
  else:
   c=cues[n-1];a,b,who=c['at'],c['end'],c['voice']
   if n==21:b,who=73.92,'narrator'
  x=fade(x,.009)
  active=np.flatnonzero(abs(x)>.005*abs(x).max())
  x=x[max(0,active[0]-600):active[-1]+1100]
  duration=b-a
  target=duration+(.29 if n==27 else .12 if n in (8,10,11,12,13,22,24,25,28,31) else .04)
  k=max(1,len(x)/ix(target))
  x=speed(x,k)
  x=signal.sosfilt(signal.butter(2,74 if who=='nana' else 83,btype='highpass',fs=R,output='sos'),x)
  if who=='nana':
   x+=.18*signal.sosfilt(signal.butter(2,[145,660],btype='bandpass',fs=R,output='sos'),x)
  level={1:-19.2,2:-21,4:-16.3,7:-19.6,8:-20.4,13:-19.9,14:-18.5,15:-19.4,17:-17.45,19:-17.5,20:-16.7,21:-17,22:-15.8,23:-19.7,24:-17.35,25:-18.2,26:-17.9,27:-20.4,28:-16.7,29:-19.4,30:-19.5,31:-20,32:-15.4}.get(n,-18.5)
  x=x*10**((level-db(x))/20)
  x=fade(.96*np.tanh(x/.96),.008)
  off=ix(a)
  assert not out[off:off+len(x)].any(),n
  out[off:off+len(x)]=x
  log.append(dict(n=n,start=a,end=a+len(x)/R,role=who,tempo=round(k,3),db=round(float(db(x)),2)))
 save(D/'Hindi-Dialogue.wav',out)
 (D/'dialogue.json').write_text(json.dumps(sorted(log,key=lambda x:x['start']),indent=2))
 print([(q['n'],q['tempo']) for q in log if q['tempo']>1.10])
if __name__=='__main__':assemble()
