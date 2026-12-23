"""Voice in its room, the ghost's double, and the bed ducked under speech."""
from common import *
c=cues();vo,fx,score=map(read,['performance','effects','score']);N=len(vo)
energy=np.sqrt(np.mean(vo.reshape(-1,250)**2,axis=1));d=np.convolve(np.clip(energy*15,0,1),np.hanning(29)/14,'same');duck=np.clip(np.repeat(d,250),0,1)[:,None]
room=np.zeros_like(score)
for j in (0,1):
 for delay,v in [(.03,.057),(.061,.048),(.13,.036),(.257,.028),(.367,.014)]:
  n=round(R*delay*(1+.14*j));room[n:,j]+=v*vo[:-n]
living=PLAN.get('LIVING',[]) # Lines Bhabhi speaks before her death or after her release stay dry.
for i,((a,b),who) in enumerate(zip(c['speech'],c['who']),1):
 if who!='ghost' or i in living:continue
 a0=round(a*R);x=vo[a0:round(b*R)];y=signal.resample_poly(x,116,100);dark=signal.sosfilt(signal.butter(2,1780,fs=R,output='sos'),y);deep=1.5 if i in PLAN.get('WELL',[]) else 1
 for j in (0,1):
  n=a0+int((.067+.047*j)*R);m=min(len(y),N-n);room[n:n+m,j]+=dark[:m]*.15*deep
  for k in range(1,6):
   n=a0+int((.155+.027*j)*R*k);m=min(len(x),N-n)
   if m>0:room[n:n+m,j]+=x[:m]*(.113*deep*.68**(k-1))
spoken=vo[:,None]+room
bed=score*(1.02-.46*duck)+fx*(1.12-.22*duck)
mix=bed+spoken;mix[-5000:]*=np.linspace(1,0,5000)[:,None]
for k,x in [('voice',vo),('music',score),('effects',fx),('bed',bed)]:print(k,round(20*np.log10(rms(x)),2),round(float(np.max(abs(x))),3))
write('mix',np.tanh(mix*.98))
