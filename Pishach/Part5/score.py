"""Original score and foley for Part 5 as separate stereo stems, placed from work/cues.json."""
import json
import numpy as np
from scipy import signal
from scipy.io.wavfile import write,read
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
cues=json.loads(Path('work/cues.json').read_text())
B=[None]+cues['starts']  # B[n] is where cue n begins, B[36] is the end
TOTAL=cues['total'];HIT,TITLE,STRIKE=cues['recapStrike'],cues['title'],cues['strike']
BLINK,ECHO,WAKE,DROP,GATE=[cues[k] for k in ('blink','echoEnd','wake','drop','gate')]
rng=np.random.default_rng(50517)
sr=24000
N=round(TOTAL*sr)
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
at=lambda n,f=0:B[n]+f*(B[n+1]-B[n])

# Drones follow the scenes. The root climbs while the echo runs out, then drops when it ends.
ROOTS=[(1,3,55),(3,5,49),(5,7,46.25),(7,9,51.91),(9,11,55),(11,13,58.27),(13,15,49),(15,16,55),(16,19,73.42),(19,20,58.27),(20,21,61.74),(21,22,65.41),(22,24,36.71),(24,25,55),(25,27,73.42),(27,29,49),(29,31,46.25),(31,34,43.65),(34,35,73.42),(35,36,46.25)]
for p,q,f in ROOTS:
 a=B[p];d=B[q]-a+.5
 bow(a,f,d,.081,-.08);bow(a+.11,f*1.5,d-.11,.05,.38,-.003);bow(a+.31,f*2.01,d-.31,.036,-.43)
 if p not in (16,25,34):bow(a+d*.45,f*2.122,d*.55,.027,.37,-.045)
# The three-note series theme.
for a,p in [(.05,.5),(TITLE,.5),(at(8,.1),1),(B[10],1),(at(12,.4),.5),(B[17],1),(B[24],.5),(B[26]+.2,1),(at(29,.5),.5),(B[33],.5),(B[34]+.2,1),(B[35]+.3,.5)]:
 for j,f in enumerate([587,622,440]):
  k=a+[0,.75,2.11][j];note(k,f*p,.102,(-1)**j*.36);gong(k+.063,f*2*p,2.12,.023,(-1)**(j+1)*.27)
for a,b in [(HIT-.7,HIT),(at(4,.2),TITLE),(at(5,.1),STRIKE),(at(9,.1),at(9,.55)),(at(11,.1),B[12]),(at(13,.1),at(13,.72)),(at(15,.1),at(15,.5)),(at(16,.1),at(16,.5)),(B[21],ECHO),(at(23,.1),B[24]),(B[25],at(25,.7)),(at(28,.1),B[29]),(at(30,.4),B[31]),(B[32],DROP),(at(33,.1),B[34]),(at(35,.3),GATE)]:
 rise(a,b-a,.175)
for a in [0,HIT,B[3],B[4],TITLE,B[5],STRIKE,B[8],at(9,.55),B[10],at(12,.6),at(13,.72),at(16,.42),BLINK,B[19],WAKE,B[23],B[25],B[27],B[29],B[31],DROP,B[33],B[34],GATE]:
 hit(a,.421,1.59);bow(a,37,1.55,.071)
hit(TITLE,.6,2.1,0,44);gong(TITLE,73.4,4.2,.12,0,True)
# A running pulse against the fading echo, fastest once the chief is awake.
for a,b,dt in [(B[7],B[8],.31),(B[8],B[10],.54),(B[11],B[12],.62),(B[15],B[16],.42),(B[19],B[20],.42),(B[20],B[21],.29),(B[21],ECHO,.36),(B[23],B[24],.24),(B[25],at(25,.75),.24),(B[27],B[29],.44),(B[34],B[35],.48)]:
 for j,t in enumerate(np.arange(a,b,dt)):
  hit(t,.218 if j%4==0 else .124,.393,(-1)**j*.31,67 if j%2 else 53)
  note(t,[146.8,146.8,155.56,110,103.83,110,138.59,110][j%8],.051,(-1)**j*.52)
for a in [B[3],at(12,.6),WAKE,at(29,.5),B[33],GATE]:
 for j,f in enumerate([293.6,311,440,579,621]):bow(a,f,1.43,.032,(j-2)*.24,-.115 if j%2 else .024)
# Amma's lullaby: when she chooses him, when he blinks, and when the temple lets her in.
for a in (at(12,.42),BLINK+.1,at(26,.35)):
 for i,f in enumerate([293.66,440,587,659,587,440]):note(a+i*.46,f,.15,(-1)**i*.46)
room(.36,2.66)
def muffle():
 """The world as the boy hears it while the wax is in his ears."""
 low=signal.sosfilt(signal.butter(4,330,fs=sr,output='sos'),mix,axis=0)
 wet=np.interp(ts(TOTAL)[:N],[PLUG-.05,PLUG+.12,UNPLUG-.1,UNPLUG+.12],[0,1,1,0])[:,None]
 mix[:]=mix*(1-wet)+low*wet
PLUG,UNPLUG=at(13,.74),at(18,.74)
muffle()
duck=[(0,1),(HIT-.05,1),(HIT,.12),(HIT+1.1,.3),(B[3]+.4,.7),(TITLE-.06,1),(TITLE,1.3),(B[5],.75),(STRIKE-.05,1.1),(STRIKE,.05),(STRIKE+1,.2),(B[7],.75),(B[10],.6),(B[11],.8),(B[13],.7),(PLUG,1),(PLUG+.1,.3),(B[15],.5),(B[16],.8),(BLINK-.08,.7),(BLINK,.15),(BLINK+.3,.9),(B[19],.8),(ECHO-.05,1.05),(ECHO,.02),(WAKE-.05,.02),(WAKE,1.25),(B[23],.85),(B[24]-.05,1),(B[24],.35),(B[25],.8),(B[26],.55),(at(26,.52),.95),(B[27],1),(B[29],.6),(at(30,.5),.6),(B[31]-.1,1),(B[31],.35),(DROP-.03,.6),(DROP,.03),(DROP+1,.12),(B[33],.7),(B[34],.75),(B[35],.55),(GATE-.05,.6),(GATE,1.3),(TOTAL,.5)]
assert all(a[0]<=b[0] for a,b in zip(duck,duck[1:])),duck
mix[:]*=np.interp(ts(TOTAL)[:N],*zip(*duck))[:,None]
save('work/score.wav',-26.8)

mix.fill(0)
PI=np.pi
def rustle(a,d,v,p=0,lo=410,hi=4610):
 t=ts(d);x=noise(t,lo,hi)*(.63+.25*s(t*79)+.12*s(t*167));put(a,x*np.sin(PI*t/d)**1.76,v,p)
def pulse(a,v):
 hit(a,v,.4,0,61);hit(a+.18,v*.61,.286,0,74)
def growl(a,v,d=1.43):
 t=ts(d);x=noise(t,83,306)*(.56+.23*s(124*t)+.156*s(47*t));put(a,x*unit(t*6)*np.exp(-1.84*t),v,-.34)
def bell(a,heavy,f=446):
 rustle(a-.28,.32,.076,-.36,400,3620)
 gong(a,f,5.41 if heavy else 2.68,.261 if heavy else .128,-.14,True)
 if heavy:gong(a+.041,222,6.86,.117,.39,True);gong(a+.095,444,4.75,.079,.28,True)
 hit(a,.711 if heavy else .319,1.21)
def crackle(a,b,v):
 for t in np.arange(a,b,.09):
  if rng.random()<.6:rustle(t+rng.random()*.07,.03+.03*rng.random(),v*rng.random(),.3,1900,8200)
 rustle(a,b-a,v*.35,.2,240,1300)
for a in np.arange(0,TOTAL,4):rustle(a,5.3,.013,(-1)**int(a/4)*.62,81,406)
bell(HIT,True);bell(STRIKE,True)
# The hum of the last strike. It has to last until the chief wakes, so the whole rescue is timed by it.
t=ts(ECHO-STRIKE+.02);left=1-t/t[-1];x=0
for m,k in [(222,1),(223.1,.8),(446,.7),(448.3,.5),(669,.22),(1190,.1)]:x+=k*s(tau*m*t+rng.random()*tau)
put(STRIKE,x*(.12+.88*left**1.2)*unit(left*60)*unit(t*4),.052)
for a,b,dt in [(at(1,.4),B[2],.74),(at(4,.35),TITLE,.7),(B[10],B[11],.74),(B[12],B[13],.7),(PLUG,B[15],.62),(at(21,.3),ECHO,.44),(ECHO,WAKE-.1,.55),(B[33],B[34],.84),(B[35],GATE-.3,.9)]:
 for a2 in np.arange(a+.05,b,dt):pulse(a2,.42)
for n in range(2,36):
 rustle(B[n]-.133,.373,.055,0,122,1049);rustle(B[n],.203,.022,.52,924,4530)
def steps(a,b,dt,v):
 for j,k in enumerate(np.arange(a,b,dt)):hit(k,v,.36,(-1)**j*.3);rustle(k,.12,v*.3,(-1)**j*.3,293,2129)
steps(B[7]+.1,B[8],.27,.34);steps(B[20]+.05,B[21],.25,.3);steps(B[23]+.05,B[24],.131,.26);steps(at(25,.12),at(25,.72),.3,.3)
# Wax leaving one ear, entering another, and falling out again.
for a in (at(9,.55),at(13,.72),at(18,.72)):rustle(a-.06,.16,.2,.2,260,1900);hit(a,.3,.3,.2,88)
hit(at(18,.93),.22,.3,.3,120)
rustle(at(15,.34),.42,.22,-.2,300,3000);rustle(at(25,.2),.7,.14,.1,300,2600)
def sizzle(a,b,v):
 t=ts(b-a);put(a,noise(t,2600,9000)*unit(t*3)*unit((b-a-t)*5)*(.7+.3*s(t*41)),v,.1)
sizzle(B[19],B[20],.11);sizzle(B[20],B[21],.045);sizzle(B[27],B[30],.1);sizzle(B[30],B[31],.07)
t=ts(1.5);put(at(16,.12),sum(s(tau*f*t) for f in (880,1318,1760))*np.exp(-2.2*t)*unit(t*5),.03)
gong(BLINK+.2,1760,2,.05);hit(BLINK,.5,.8,0,48)
growl(WAKE,.3);growl(at(23,.05),.16);growl(at(29,.0),.1);growl(at(30,.1),.1)
# The chief laughs as he burns: short falling bursts of his own growl.
for k in range(9):
 t=ts(.17);f=104-3*k;x=sum(s(tau*f*h*t+.6*s(t*90))/h for h in range(1,9))+noise(t,300,1500)*.5
 put(at(28,.42)+k*.2,x*np.sin(PI*t/.17)**.7,.085*(1-.05*k),-.1)
rustle(B[31]-.95,1.0,.3,0,300,5200)
# Wood and iron at the gate, twice.
def gatebolt(a,v):
 rustle(a,.5,.24*v,.2,500,2600)
 for k in range(6):gong(a+k*.075,310+17*k,.22,.05*v,.2)
 gong(a+.5,196,1.1,.14*v,.1);hit(a+.5,.6*v,.7)
 t=ts(.9);put(a+.62,sum(s(tau*(83*h*t+1.6*s(t*13)))/h for h in range(1,7))*np.sin(PI*t/.9),.05*v,-.2)
gatebolt(at(29,.76),.8);gatebolt(GATE+.15,1)
# The bangle hits stone and rings itself out.
for k,d in enumerate((0,.33,.63,.88,1.06,1.18,1.27)):
 for f in (1514,2199,3307):gong(DROP+d,f*(1+.004*k),.8,.13*.72**k/(f/1514),.1)
 hit(DROP+d,.22*.6**k,.2,0,150)
# Two soft taps as the follow and subscribe buttons are pressed.
for a,f in [(at(34,.46),740),(at(34,.72),988)]:gong(a,f,.5,.07);rustle(a,.05,.12,0,1200,5200)
muffle()
room(.29,1.81)
save('work/effects.wav',-28)
