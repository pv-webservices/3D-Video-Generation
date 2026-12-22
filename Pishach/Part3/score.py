"""Render the original score and foley as separate stereo stems. Times in seconds."""
import numpy as np
from scipy import signal
from scipy.io.wavfile import write,read
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
rng=np.random.default_rng(35261)
sr=24000
N=99*sr
tau=2*np.pi
s=np.sin
def ts(d): return np.arange(round(d*sr),dtype='f')/sr
def noise(t,lo,hi):
 x=rng.standard_normal(len(t),dtype='f')
 a=signal.sosfilt(signal.butter(3,[lo,hi],fs=sr,btype='bandpass',output='sos'),x)
 return a/(a.std()+1e-8)
def unit(x):return np.clip(x,0,1)
def put(start,x,v,pan=0):
 i=round(start*sr);n=min(len(x),N-i)
 if n<1:return
 x=x[:n]*v
 mix[i:i+n,0]+=x*np.sqrt(1-pan)
 mix[i:i+n,1]+=x*np.sqrt(1+pan)
def room(wet,decay):
 for side in [0,1]:
  t=ts(decay)
  ir=noise(t,145,5700)*np.exp(-6*t/decay)*unit((t-.02)*35)
  ir/=np.linalg.norm(ir)
  mix[:,side]+=wet*signal.oaconvolve(mix[:,side],ir.astype('f'),mode='full')[:N]
def save(file,level):
 rms=np.sqrt(np.mean(mix*mix))
 mix[:]*=10**(level/20)/rms
 mix[-5760:]*=np.linspace(1,0,5760)[:,None]
 print(file,level,abs(mix).max(),flush=True)
 write(file,sr,(np.tanh(mix)*32767).astype('int16'))
def gong(a,f,d,v,p=0,bell=False):
 t=ts(d);x=0
 for k,(m,b) in enumerate(zip([.5,1,1.0019,1.193,1.504,2,2.655,3.025,4.1,5.418,6.72] if bell else [1,1.0018,2.008,3.92,5.37,7.1],[.74,1,.58,.36,.23,.55,.17,.15,.11,.09,.063] if bell else [1,.68,.4,.16,.117,.073])):
  x+=b*s(tau*f*m*t)*np.exp(-(3+.31*k)*t/d)
 x+=noise(t,260,5800)*.37*np.exp(-130*t)
 put(a,x*unit(t*600)*unit((d-t)*16),v,p)
def bow(a,f,d,v,p=0,w=0):
 t=ts(d);x=0
 for shift in [-.0049,.0033,0]:
  ph=tau*f*(t*(1+shift)+.000161*s(t*9+.3)+.000071*s(t*29)+w*t*t/(2*d))
  m=sum(s(k*ph+rng.random()*tau)*k**(-1.26) for k in range(1,11))
  x+=m*(.76+.158*s(t*(4+rng.random()*4))+.1*s(t*23+shift*300))
 x+=noise(t,f*.96,f*1.06)*.14
 put(a,x*np.sin(np.pi*unit(t/d))**.74,v,p)
def rise(a,d,level,p=0):
 t=ts(d);m=t/d
 x=noise(t,112,1160)*.38+noise(t,1920,7600)*.115
 for f in [187,192,256,261,414,589]:
  x+=.19*s(tau*f*t*(1+.17*m*m+.0018*s(t*14)))
 put(a,x*m**2*unit((d-t)*23),level,p)
def hit(a,v,d=.91,p=0,f=53):
 t=ts(d)
 x=s(tau*(f*t+2.4*(1-np.exp(-35*t))))+.48*s(tau*(1.63*f*t+.9*(1-np.exp(-50*t))))
 x+=noise(t,60,196)*.75+noise(t,761,5200)*.34*np.exp(-70*t)
 put(a,np.tanh(x)*np.exp(-5.3*t/d)*unit(t*450),v,p)
def note(a,f,v,pan=0):
 t=ts(3)
 x=0
 for i in range(1,10):
  x+=np.exp(-(1.75+i*.39)*t)*s(tau*f*t*i*(1+.0004*i**2)+.136*s(t*27))/i**.7
 put(a,x*unit(t*266),v,pan)
mix=np.zeros((N,2),'f')

# A short/short/long figure grows out of the heartbeat, then the childhood game.
for a,b,f in [(0,4.7,55),(4.1,8.6,51.91),(7.57,12,49),(10.84,16.31,73.42),(14.81,20.45,55),(19.6,24.37,58.27),(23.8,28.7,73.42),(27.65,32.66,51.91),(31.11,36.96,49),(35.91,40.31,46.25),(41.21,45.26,55),(44.1,49.4,73.42),(48.7,54.99,98),(53,59.72,73.42),(59.4,63.53,55),(62.17,68.34,73.42),(67.51,71.39,55),(70.38,75.17,58.27),(74.16,79.13,51.91),(82.1,87.6,49),(87.62,91.61,36.71),(90.58,94.5,49),(93.92,99.4,46.25)]:
 d=b-a
 bow(a,f,d,.081,-.08)
 bow(a+.11,f*1.50,d-.11,.05,.38,-.003)
 bow(a+.31,f*2.01,d-.31,.036,-.43)
 if not 48<a<59:bow(a+d*.45,f*2.122,d*.55,.027,.37,-.045)
for a,p in [(1.75,.5),(7.64,.5),(13.11,1),(18.39,.5),(22.44,1),(26,1),(30.9,.5),(36.8,.5),(41.8,1),(46.95,.5),(51.03,1),(59.76,1),(64.76,1),(68.35,.5),(71.36,1),(76.81,.5),(83.8,.5),(90.46,.5),(96.21,.5)]:
 for j,f in enumerate([587,622,440]):
  at=a+[0,.75,2.11][j]
  note(at,f*p,.102,(-1)**j*.36)
  gong(at+.063,f*2*p,2.12,.023,(-1)**(j+1)*.27)
for a,b in [(1,3.21),(5.1,7.75),(8.63,10.71),(14.4,15.84),(19.61,21.16),(26.11,28.61),(30.7,31.3),(34.1,36.76),(36.9,40.26),(44.19,46.41),(47.6,49.04),(58.1,59.25),(59.82,61.11),(66.38,68.34),(69.89,71.8),(73.5,75.21),(76.93,79.1),(83.86,85.12),(87.65,88.41),(91.52,93.9),(96.9,98.67)]:
 rise(a,b-a,.174 if b<77 else .248)
for a in [0,3.26,5.19,7.76,10.71,15.84,21.16,22.44,28.65,31.28,33.75,36.77,40.29,44.19,49.04,59.79,61.06,65.21,68.33,70.71,73.45,76.81,87.53,88.42,91.41,93.9,98.59]:
 hit(a,.421,1.59);bow(a,37,1.55,.071)
for a,b,dt in [(8.33,10.6,.5),(20.45,26,.42),(28.67,31.24,.51),(36.8,40.27,.36),(44.2,46.84,.56),(60.12,62.39,.53),(66.25,68.31,.36),(68.34,73.48,.26),(73.5,75.24,.385),(77.11,79.11,.27),(90.27,93.88,.48),(94,96.32,.38)]:
 for j,t in enumerate(np.arange(a,b,dt)):
  hit(t,.218 if j%4==0 else .124,.393,(-1)**j*.31,67 if j%2 else 53)
  note(t,[146.8,146.8,155.56,110,103.83,110,138.59,110][j%8],.051,(-1)**j*.52)
for a in [7.77,28.66,40.27,61.05,79.13,88.42,93.93,98.55]:
 for j,f in enumerate([293.6,311,440,579,621]):
  bow(a,f,1.43,.032,(j-2)*.24,-.115 if j%2 else .024)
for i,f in enumerate([293.66,440,587,659,587,440,392,293.66]):
 note(50.92+i*.618,f,.14,(-1)**i*.46)
room(.36,2.66)
mix[:]*=np.interp(ts(99),[0,2.67,3.25,5,8,10.81,16,19,21,26,31.21,35,39.99,40.32,41.4,41.91,46,50.6,54,56,59.29,59.8,67.66,68.38,74.96,75.25,76.51,76.95,79.08,79.13,81.32,83.3,85.71,87.5,88.41,88.5,93.75,94,96.3,98.44,98.61,99],[1,.79,.54,.54,1,.79,.78,.71,1,1,.78,.68,1,.15,.13,.78,.72,.77,.73,.45,.43,1,.72,1,.94,.41,.51,1,1,.04,.04,.47,.69,.22,.42,1,1,.89,.55,.62,1.41,.75])[:,None]
save('work/score.wav',-26.8)
mix.fill(0)
PI=np.pi
def rustle(a,d,v,p=0,lo=410,hi=4610):
 t=ts(d)
 x=noise(t,lo,hi)*(.63+.25*s(t*79)+.12*s(t*167))
 put(a,x*np.sin(PI*t/d)**1.76,v,p)
def pulse(a,v):
 hit(a,v,.4,0,61);hit(a+.18,v*.61,.286,0,74)
for a in np.arange(0,99,4):
 rustle(a,5.3,.013,(-1)**int(a/4)*.62,81,406)
for i in range(6):rustle(.033+i*.014,.098,.223,(-1)**i*.37,715,7490)
hit(.073,.72,.57,0,72)
for a in [.86,1.84,2.78,3.69,4.56,5.38,6.16,6.91,7.61,8.28,8.91,9.51,10.08,10.61]:
 pulse(a,.504 if a<8 else .39)
for a in [13.33,14.73,18.45,19.38,21.13,24.86,27.74,30.29,35.11,36.91,37.85,38.67,39.45,40.1,41.88,46.84,49.25,60.15,61.12,62.25,64.83,70.66,71.76,72.79,74.1,77.19,77.98,78.75,83.12,84.78,86.31,88.45,91.49,92.62,93.65,94.48,95.33,96.09]:
 pulse(a,.296)
for a in [.9,3.27,5.17,7.76,10.73,13.18,15.85,20.6,21.19,22.45,26,27.88,28.62,31.25,33.74,36.78,38.78,40.29,41.8,44.1,45.6,47.11,49.1,51.03,53.22,59.8,60.5,61.07,62.31,65.21,67,68.37,70.73,71.91,72.78,73.43,76.81,78.8,79.54,81.96,86,87.53,88.43,91.48,93.95,94.4,96.28]:
 rustle(a-.133,.373,.061,0,122,1049);rustle(a,.203,.024,.52,924,4530)
for a in [21.14,23.61,24.26,24.92,25.83,37.15,38.16,68.45,68.74,69.02,69.26,69.55,69.82,70.13,70.43,72.89,94.42]:
 hit(a,.43,.41);rustle(a,.133,.108,0,293,2129)
for a in [14.66,20.97,21.17,22.64,24.23,25.11,38.62,45.66,45.86,46,49.1,49.36,50.18,53.44,55.39,58.75,63.3,68.56,69.15,70.06,71.46,73.23,77.72,78.51]:
 gong(a,1514,.58,.066,-.14);gong(a+.036,2199,.396,.037,.24)
for a in [28.63,32.94,36.08,67.53,87.15,93.84,98.52]:
 t=ts(1.43);x=noise(t,83,306)*(.56+.23*s(124*t)+.156*s(47*t))
 put(a,x*unit(t*6)*np.exp(-1.84*t),.112,-.34)
for j,a in enumerate([56.375,57.125,59.25]):
 gong(a,827,1.73,.119 if j<2 else .23,.18)
 gong(a+.012,1472,1.01,.05 if j<2 else .1,-.21)
for j,a in enumerate([75.25,76,79.125]):
 heavy=j==2
 rustle(a-.28,.32,.076,-.36,400,3620)
 gong(a,446 if j!=1 else 443,5.41 if heavy else 2.68,.261 if heavy else .128,-.14,True)
 if heavy:
  gong(a+.041,222,6.86,.117,.39,True)
  gong(a+.095,444,4.75,.079,.28,True)
 hit(a,.711 if heavy else .319,1.21)
# Breathy low chuckle interrupted by the close-up of the wax.
r,v=read('work/narration.wav')
assert r==sr
ha=v[round(21.125*r):round(21.313*r)]/32768
for j,a in enumerate([85.84,86.13,87.51,87.78,88.05]):
 t=ts(.273 if j!=4 else .347)
 f=[105,93,116,101,84][j]
 ph=tau*f*(t-.74*t*t+.00022*s(t*74))
 x=0
 for k in range(1,29):
  freq=k*f
  gain=.51/k+.34*np.exp(-((freq-671)/137)**2)+.16*np.exp(-((freq-1166)/117)**2)+.082*np.exp(-((freq-2400)/245)**2)
  x+=s(k*ph)*gain
 ex=unit(t*35)*np.exp(-9*t)*unit((t[-1]-t)*37)
 q=t*[1,.84,1.05,.93,.83][j]
 breath=noise(t,384,1684)*.93
 syllable=np.interp((1.08*q-.54*q*q)*r,np.arange(len(ha)),ha,right=0)
 put(a,(x*.18+breath*.36)*ex,.087 if j<2 else .236,.37)
 put(a,syllable*unit(t*58)*unit((.203-q)*24)*np.exp(-2*t),.33 if j<2 else .89,.22)
room(.29,1.81)
save('work/effects.wav',-28)
