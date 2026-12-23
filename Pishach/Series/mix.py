"""Voice in its room, Amma and the chief in theirs, and the bed ducked under speech."""
from common import *
c=cues();vo,fx,score=map(read,['performance','effects','score']);N=len(vo)
def low(x,f):return signal.sosfilt(signal.butter(2,f,fs=R,output='sos'),x)
def band(x,a,b):return signal.sosfilt(signal.butter(2,[a,b],'bandpass',fs=R,output='sos'),x)
def warm(x):
 """Amma: body and presence without the brittle top, as in Part 1's dialogue mix."""
 x=signal.sosfilt(signal.butter(2,94,'high',fs=R,output='sos'),x);y=x+.18*band(x,250,680)+.2*band(x,1540,3300)-.12*band(x,3900,6400);return y*rms(x)/max(1e-6,rms(y))
for i,((a,b),who) in enumerate(zip(c['speech'],c['who']),1):
 if who=='ma' and not natural(i):vo[round(a*R):round(b*R)]=warm(vo[round(a*R):round(b*R)])
energy=np.sqrt(np.mean(vo.reshape(-1,250)**2,axis=1));d=np.convolve(np.clip(energy*15,0,1),np.hanning(29)/14,'same');duck=np.clip(np.repeat(d,250),0,1)[:,None]
room=np.zeros_like(score)
for j in (0,1):
 for delay,v in [(.03,.057),(.061,.048),(.13,.036),(.257,.028),(.367,.014)]:
  n=round(R*delay*(1+.14*j));room[n:,j]+=v*vo[:-n]
# Unequal early reflections that lose treble as they go. Amma calls from the yard, the chief fills it.
SPACE={'ma':.8,'chief':1.15,'papa':.5,'nana':.45};DEPTH=PLAN.get('DEPTH',{})
for i,((a,b),who) in enumerate(zip(c['speech'],c['who']),1):
 depth=DEPTH.get(i,SPACE.get(who,0))
 if not depth or b<=a:continue
 a0=round(a*R);x=vo[a0:round(b*R)]
 for k,(lag,v) in enumerate([(17,.092),(27,.081),(39,.064),(53,.052),(69,.047),(83,.034),(102,.031),(123,.023),(157,.017),(194,.012),(234,.009),(302,.005)]):
  y=low(x,4750/(1+.22*k))*depth*v;n=a0+round(R*lag/1000);m=min(len(y),N-n);left,right=(1.19,.67)[::(-1)**k]
  room[n:n+m,0]+=y[:m]*left;room[n:n+m,1]+=y[:m]*right
 if who=='chief':
  y=low(signal.resample_poly(x,112,100),900);n=a0+round(.012*R);m=min(len(y),N-n);room[n:n+m]+=(y[:m]*.16)[:,None]
bed=score*(1.02-.46*duck)+fx*(1.12-.22*duck)
mix=bed+vo[:,None]+room;mix[-5000:]*=np.linspace(1,0,5000)[:,None]
for k,x in [('voice',vo),('music',score),('effects',fx),('bed',bed)]:print(k,round(20*np.log10(rms(x)),2),round(float(np.max(abs(x))),3))
write('mix',np.tanh(mix*.98))
