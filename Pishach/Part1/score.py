"""Render the original score and foley as separate stereo stems. Times in seconds."""
import numpy as np
from scipy import signal
from scipy.io.wavfile import write
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
rng=np.random.default_rng(48377)
sr=24000
N=101*sr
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
# Low bowed D pedal, changing minor seconds and a falling three-note signature.
for a,b,f in [(0,12.5,73.42),(10,20,55),(18,26,58.27),(23.2,33,73.42),(38.7,45,69.3),(44,52,58.27),(50,58.65,73.42),(60,69,49),(66.3,74,73.42),(71,81.4,55),(80,87,51.91),(84.5,93,73.42),(92,99.9,69.3)]:
 d=b-a
 bow(a,f,d,.083,-.09)
 bow(a+.13,f*1.501,d-.13,.048,.46,-.008)
 bow(a+.21,f*2.006,d-.21,.038,-.46)
 bow(a+d*.32,f*2.119,d*.68,.026,.32,-.041)
for a,f,pan in [(0,587,-.25),(2.19,622,.34),(4.65,440,-.18),(8.47,293,.22),(11.65,220,-.42),(14.18,293,.4),(15.6,311,-.26),(18.94,220,.32),(22.7,146,0),(27.48,155,-.42),(31,220,.28),(37.73,880,.17),(39.17,146,-.15),(44.32,293,-.43),(46.51,311,.36),(49.16,220,-.11),(61.26,587,-.28),(62.94,622,.43),(64.46,440,-.18),(67.19,311,-.3),(70.26,293,.29),(75.67,155,0),(79.32,587,.27),(81.79,622,-.32),(83.48,440,.15),(85.81,293,.4),(89.14,311,-.42),(92,220,0),(95,146,-.3),(97.65,155,.33)]:
 note(a,f,.112,pan);gong(a+.049,f*2,2,.021,-pan)
for a,d,v in [(5.21,3.26,.14),(8.83,1.38,.27),(20.41,3.43,.18),(26.01,1.46,.21),(30.14,3.29,.21),(37.11,2.06,.143),(41.28,2.8,.214),(49.24,2.16,.28),(55.91,2.54,.32),(65.57,2.31,.22),(72.32,2,.16),(76.65,2.67,.14),(82.31,3.59,.26),(87.22,1.96,.22),(98.04,2.13,.42)]:
 rise(a,d,v)
for a in [0,10.05,13.59,23.88,27.57,30.11,39.15,44.16,51.37,67.74,70.22,75.87,81.61,85.93,89.23,94.61,100.15]:
 hit(a,.43,1.76);bow(a,37,1.6,.09)
for a in [8.47,23.88,39.2,67.76,89.21,100.154]:
 for j,f in enumerate([293.6,311,440,579,621]):
  bow(a,f,.79 if a>100 else 1.728,.034,(j-2)*.25,-.1 if j%2 else .038)
for a,b,dt in [(23.95,30,.746),(43.44,51,.552),(51.3,58.32,.247),(67.82,70.21,.348),(75,79.22,.744),(85.94,89.11,.54)]:
 for j,t in enumerate(np.arange(a,b,dt)):
  hit(t,.26 if j%4==0 else .126,.47,(-1)**j*.32,67 if j%2 else 53)
  if dt<.6:note(t,[146.8,146.8,155.56,110,146.8,103.83,110,138.59][j%8],.056,(-1)**j*.48)
room(.39,2.92)
mix[:]*=np.interp(ts(101),[0,1,5,10,31,33.43,33.57,36.25,37.74,39,44,50,58.4,58.57,60,62,89,91,97.46,97.65,99.48,100.12,100.18,101],[1.25,1,.78,1,1,1,.19,.18,.24,1,.82,1,1.08,.035,.035,.83,.86,.64,.93,.29,.35,.65,1.46,.45])[:,None]
save('work/score.wav',-26)
mix.fill(0)
def rustle(a,d,v,p=0,lo=410,hi=4610):
 t=ts(d)
 x=noise(t,lo,hi)*(.63+.25*s(t*79)+.12*s(t*167))
 put(a,x*np.sin(PI*t/d)**1.76,v,p)
def pulse(a,v):
 hit(a,v,.4,0,61);hit(a+.202,v*.63,.283,0,73)
PI=np.pi
# Night air and brief chirps give scale between the score cues.
for a in np.arange(0,97,4):
 rustle(a,5.4,.014,(-1)**int(a/4)*.61,81,406)
for a in [4.91,8,16.49,21.4,23,25.51,28.69,30.34,36.55,44.94,49.08,59.55,60.1,61.27,66.8,70.61,75.57,79.94,86.21,87.36,94.61,96.35]:
 t=ts(.47);put(a,s(tau*3456*t+.27*s(t*267))*unit(s(t*175))**2*np.sin(t*PI/.47),.008,rng.uniform(-.89,.89))
for a in [0.39,2.14,3.76,81.72,84.15,89.33]:
 gong(a,792,.69,.041,.24);gong(a+.039,977,.42,.028,-.23)
for a in np.arange(11.55,13.57,.037):
 rustle(a,.019,.015+rng.random()*.04,rng.uniform(-.6,.6),580,6200)
for a in [4.7,7.23,9.98,14.3,15.35,16.93,19.21,19.62,20.11,20.94,23.75,27.48,30.01,32.82,38.96,43.8,45.78,46.64,48.02,49.27,51.34,53.75,56.8,62.1,64.21,67.48,70.1,71.44,74.31,78.99,81.51,84.67,85.78,89.08,91.76,94.48,97.54,100.02]:
 rustle(a-.12,.384,.063,0,125,960);rustle(a,.216,.022,.51,1107,4480)
# A creaking wooden shutter, three heavy steps and the pulse under the counting.
t=ts(2.413)
put(21.06,(s(tau*258*t+11*s(6*t)+.22*s(53*t))+.3*s(tau*517*t+17*s(6*t)))*unit(s(t*2.1))**.63,.043,-.36)
for a in [24.01,24.83,25.57,26.37]:
 hit(a,.37,.68);rustle(a,.163,.07,0,336,2511)
for a in [8.53,9.29,27.59,28.74,29.74,31.3,32.27,33.57,34.51,35.45,36.39,37.36,73.52,74.35,75.21,76.3,77.37,78.35,92.09,93.24,97.96,99.11]:
 pulse(a,.47 if 33<a<38 else .302)
for a in [33.57,34.51,35.45]:
 gong(a,1097,.384,.047,.24);rustle(a,.062,.161)
t=ts(.7);put(38.41,s(tau*t*(603+382*t))*np.exp(-9*t)*unit(t*211),.148,.18)
rustle(43.777,.52,.166,.08,201,2574);rustle(44.003,.33,.071,-.49,1340,5200)
for a in [47.77,47.9,48.09,61.74,62.69,63.02,63.37]:
 gong(a,1591,.59,.056,-.15);gong(a+.037,2102,.38,.042,.13)
for a in np.arange(51.46,56.95,.2618):
 hit(a,.313,.276,0,87);rustle(a,.138,.096,0,194,1566)
 for j in range(3):
  b=a+rng.uniform(.016,.239);p=rng.uniform(-.83,.83)
  rustle(b,.097,.071,p,365,3817);hit(b,.159,.22,p,121)
for a in [10.18,24.69,40,53.8,55.24,67.92,89.47,100.161]:
 t=ts(1.31);x=noise(t,83,306)*(.56+.23*s(124*t)+.156*s(47*t))
 put(a,x*unit(t*6)*np.exp(-1.84*t),.139,-.33)
rustle(57.68,.56,.068,.23,860,5776)
gong(58.458,445,6.6,.203,0,True);hit(58.458,.42)
gong(59.04,447,5,.075,.37,True)
gong(94.78,445,3.12,.056,-.43,True)
gong(100.16,182,1.19,.143,0,True)
room(.355,1.95)
save('work/effects.wav',-27.7)

