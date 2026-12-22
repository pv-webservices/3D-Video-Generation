"""Render the original score and foley as separate stereo stems. Times in seconds."""
import numpy as np
from scipy import signal
from scipy.io.wavfile import write
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
rng=np.random.default_rng(85261)
sr=24000
N=92*sr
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

# The bell's open fifth gives way to a minor second each time the family history changes.
for a,b,f in [(0,6.9,73.42),(5.65,13,55),(11.66,21.1,58.27),(20.72,26,73.42),(24,30.8,49),(29,35.16,51.91),(35,42,55),(40.44,48.67,73.42),(46.55,54.08,69.3),(52.85,59.22,55),(57.41,64.51,58.27),(63.2,68.91,49),(68.28,74.51,73.42),(72.44,79.34,55),(77.2,84.18,51.91),(86.42,92.67,36.71)]:
 d=b-a
 bow(a,f,d,.083,-.085)
 bow(a+.1,f*1.5,d-.1,.053,.43,-.006)
 bow(a+.32,f*2.01,d-.32,.047,-.39)
 bow(a+d*.45,f*2.122,d*.55,.022,.37,-.046)
for a,p in [(0,1),(5.57,.5),(10.26,.5),(16.31,1),(21.18,.5),(27.39,1),(36,.5),(41.9,1),(47.76,.5),(54.91,.5),(60.74,1),(71,1),(76.33,.5),(87.44,.5)]:
 for j,f in enumerate([587,622,440]):
  at=a+[0,1.03,2.46][j]
  note(at,f*p,.106,(-1)**j*.36)
  gong(at+.063,f*2*p,2.12,.025,(-1)**(j+1)*.27)
for a,b in [(1.34,3.68),(5.96,7.65),(12,13.58),(18.33,19.1),(22,24.37),(30.19,33.86),(37.36,38.29),(39.96,41.9),(47.44,50.4),(51.08,52.37),(55.93,58.01),(59.21,60.83),(61.41,63.93),(65.44,67.46),(69.08,70.95),(77.69,78.29),(80,84.17),(88.02,91.17)]:
 rise(a,b-a,.177 if b<80 else .295)
for a in [0,1.49,5.64,7.68,12.67,16.31,21.18,24.32,27.39,33.88,35.32,39.99,41.91,49.84,52.36,54.92,59.23,63.99,67.42,69.12,78.22,81.9,91.18]:
 hit(a,.397,1.47);bow(a,37,1.55,.076)
for a,b,dt in [(5.57,7.68,.458),(24.37,30.04,.26),(30.2,33.93,.462),(38.32,41.82,.691),(54.95,58.91,.482),(64,67.32,.376),(78.29,84.1,.31)]:
 for j,t in enumerate(np.arange(a,b,dt)):
  hit(t,.253 if j%4==0 else .121,.436,(-1)**j*.3,67 if j%2 else 53)
  note(t,[146.8,146.8,155.56,110,103.83,110,138.59,110][j%8],.047,(-1)**j*.49)
for a in [3.67,24.31,33.87,54.95,59.21,91.17]:
 for j,f in enumerate([293.6,311,440,579,621]):
  bow(a,f,1.34,.037,(j-2)*.24,-.11 if j%2 else .029)
room(.37,2.72)
mix[:]*=np.interp(ts(92),[0,2,3.66,5.53,5.73,18.93,19.14,23.16,24.37,35.23,36,41,46,50.5,52.29,52.39,54.79,54.95,67.36,67.48,70.9,73.3,77.86,78.23,81.94,84.08,84.18,86.49,87.94,90.57,91.13,91.18,92],[1.12,1,.68,.52,1,1,.53,.48,1,.85,.55,.94,.81,.73,.96,.21,.25,.97,.88,.33,.53,.72,.54,1,1,.85,0,0,.44,.62,.82,1.45,.78])[:,None]
save('work/score.wav',-26.6)
mix.fill(0)
def rustle(a,d,v,p=0,lo=410,hi=4610):
 t=ts(d)
 x=noise(t,lo,hi)*(.63+.25*s(t*79)+.12*s(t*167))
 put(a,x*np.sin(PI*t/d)**1.76,v,p)
def pulse(a,v):
 hit(a,v,.4,0,61);hit(a+.202,v*.63,.283,0,73)
PI=np.pi

for a in np.arange(0,92,4):
 rustle(a,5.3,.012,(-1)**int(a/4)*.62,81,406)
for a in [1.3,3.88,6.16,11.69,12.14,15.62,19.14,23.6,30.45,35.98,37.79,42.53,44.26,47.5,50.86,56.01,58.96,62.81,71.9,74.42,76.58,78.08,87.02,89.48]:
 t=ts(.47);put(a,s(tau*3456*t+.27*s(t*267))*unit(s(t*175))**2*np.sin(t*PI/.47),.009,rng.uniform(-.86,.86))
for a in [0.3,1.2,4.41,5.32,11.83,42.46,51.26,58.21,74.38,77.1]:
 gong(a,792,.69,.038,.24);gong(a+.039,977,.42,.028,-.23)
for a in [1.45,3.67,5.58,6.9,7.58,9.43,11.06,12.61,16.32,18,19.09,21.18,24.3,27.36,30.1,32.43,33.89,35.25,38.26,39.91,41.86,43.91,45.68,48.03,50.4,54.91,57.82,59.15,61.1,63.96,66.57,69.12,70.93,73.1,76.35,78.21,79.33,81.92,83.22,88.79,89.75,90.61,91.14]:
 rustle(a-.135,.393,.063,0,125,960);rustle(a,.216,.022,.51,1107,4480)
for a in [5.76,6.28,6.73,7.64]:
 hit(a,.38,.54);rustle(a,.173,.08,0,336,2511)
for a in [2.21,3.09,7.69,8.49,9.23,17.33,18.56,20.03,22.43,31.42,32.29,33.08,34,35.09,38.41,39.25,40.06,41.07,50.85,51.66,52.39,53.34,54.08,59.19,60.17,61.05,61.94,62.72,63.51,78.51,79.36,80.16,80.9,81.54,82.16,82.69,83.16,83.57,83.93,86.68,87.67,88.74,89.77,90.64]:
 pulse(a,.38 if a>78 else .277)
for a in [7.65,16.53,16.91,17.11,28.12,28.62,29.18,31.44,35.65,35.79,35.88,38.43,38.76,39,39.65]:
 gong(a,1591,.59,.068,-.15);gong(a+.037,2102,.38,.044,.13)
for a in np.arange(24.39,30.12,.262):
 hit(a,.289,.276,0,87);rustle(a,.138,.094,0,194,1566)
 for j in range(3):
  b=a+rng.uniform(.016,.239);p=rng.uniform(-.83,.83)
  rustle(b,.097,.063,p,365,3817);hit(b,.159,.22,p,121)
for a in [11.3,24.52,26.31,33.89,55.4,57.29,91.18]:
 t=ts(1.31);x=noise(t,83,306)*(.56+.23*s(124*t)+.156*s(47*t))
 put(a,x*unit(t*6)*np.exp(-1.84*t),.142,-.33)
t=ts(2.31)
put(48.11,(s(tau*244*t+11*s(6*t)+.22*s(53*t))+.3*s(tau*487*t+17*s(6*t)))*np.sin(PI*t/2.31)**2,.043,-.36)
for a in [52.38,53.32,54.08,72.45]:
 t=ts(.33);put(a,s(tau*t*(497+563*t))*np.exp(-16*t)*unit(t*321),.144,.13)
 rustle(a,.085,.057,0,460,3210)
# Peaks of the bell swing are 0.93 s apart. The last pull never lands.
for j,a in enumerate(np.arange(67.525,83.97,.93)):
 rustle(a-.28,.39,.038,-.36,400,3620)
 gong(a,445 if j%2 else 447,3.62,.142 if j==0 else .081,(-1)**j*.19,True)
 hit(a,.264,.65)
mix[:]*=np.interp(ts(92),[0,74,81.9,83.92,84.18,92],[1,1,.84,.74,.008,.008])[:,None]
for a in [82.04,82.33,82.72,83.02,83.43,83.71,83.96,84.07,84.11,84.18]:
 rustle(a,.097,.121,-.25,426,6970)
 hit(a,.161,.12,.16,254)
for j in range(5):rustle(84.167+j*.013,.093,.295,(-1)**j*.42,764,7432)
hit(84.18,.96,.61,0,74)
rustle(84.26,.401,.115,.12,136,1456)
for a in [86.68,87.67,88.74,89.77,90.64]:pulse(a,.37)
gong(91.18,182,1.61,.173,0,True)
room(.31,1.63)
save('work/effects.wav',-27.7)
