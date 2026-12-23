"""Voices in the well, music and effects ducked beneath them."""
from common import *
import subprocess as sp
c=clock();vo=read('performance');N=len(vo)
def layer(name):
 """A finished sound/<name>.wav replaces the guide layer. It is cut or padded to the film."""
 own=PART/'sound'/(name+'.wav')
 if not own.exists():return read(name)
 x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',own,'-f','f32le','-ar',str(R),'-ac','2','-']),np.float32).reshape(-1,2)[:N]
 return np.pad(x,((0,N-len(x)),(0,0)))
fx,score=layer('effects'),layer('score');room=np.zeros((N,2),'f')
# Echo depth from the Part 1 casting reel: the deeper the voice sits in the well, the wetter it is.
DEPTH={'narr':.35,'noori':1.3,'ammi':1,'dai':1,'girl':2,'bi':2,'aapa':4,'false':3,'shadow':6}
for (a,b),who in zip(c['speech'],c['who']):
 i=round(a*R);x=vo[i:round(b*R)]
 for d,g in [(.034,.075),(.064,.05),(.125,.035),(.227,.018)]:
  for j in (0,1):
   n=i+int(R*d*(1+.17*j));m=min(len(x),N-n);room[n:n+m,j]+=x[:m]*g*DEPTH[who]
 if who=='shadow':
  for j in (0,1):n=i+3500+900*j;m=min(len(x),N-n);room[n:n+m,j]+=.32*x[:m]
energy=np.sqrt(np.mean(vo.reshape(-1,250)**2,axis=1));d=np.convolve(np.clip(energy*15,0,1),np.hanning(29)/14,'same')
duck=np.clip(np.repeat(d,250),0,1)[:,None]
mix=score*(1.02-.48*duck)+fx*(1.12-.24*duck)+vo[:,None]+room
mix[-6000:]*=np.linspace(1,0,6000)[:,None]
write('mix',np.tanh(mix*.98))
print({k:round(20*np.log10(rms(x)),1) for k,x in [('voice',vo),('music',score),('effects',fx)]})
