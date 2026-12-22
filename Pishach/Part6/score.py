"""Original score and foley for Part 6 as separate stereo stems, placed from work/cues.json."""
import json
import numpy as np
from scipy import signal
from scipy.io.wavfile import write,read
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
cues=json.loads(Path('work/cues.json').read_text())
B=[None]+cues['starts']  # B[n] is where cue n begins, B[36] is the end
TOTAL=cues['total'];TITLE,SHUT,OPENED,DRAWN,EYE=[cues[k] for k in ('title','shut','opened','drawn','eye')]
KNOCKS,BELOW=cues['knocks'],cues['below']
rng=np.random.default_rng(60617)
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

# Drones follow the scenes: low for the confession, cold for ten years ago, almost nothing by the hatch.
ROOTS=[(1,3,49),(3,5,46.25),(5,7,55),(7,9,73.42),(9,11,51.91),(11,13,55),(13,14,58.27),(14,16,61.74),(16,17,65.41),(17,19,36.71),(19,21,73.42),(21,24,55),(24,25,49),(25,28,41.2),(28,30,73.42),(30,32,46.25),(32,34,43.65),(34,35,73.42),(35,36,46.25)]
for p,q,f in ROOTS:
 a=B[p];d=B[q]-a+.5
 bow(a,f,d,.081,-.08);bow(a+.11,f*1.5,d-.11,.05,.38,-.003);bow(a+.31,f*2.01,d-.31,.036,-.43)
 if p not in (7,19,28,34):bow(a+d*.45,f*2.122,d*.55,.027,.37,-.045)
# The three-note series theme.
for a,p in [(.05,.5),(TITLE,.5),(at(6,.4),.5),(B[8],1),(B[12],.5),(at(17,.05),1),(at(21,.45),.5),(B[24],1),(at(28,.2),1),(B[31],.5),(B[34]+.2,1)]:
 for j,f in enumerate([587,622,440]):
  k=a+[0,.75,2.11][j];note(k,f*p,.102,(-1)**j*.36);gong(k+.063,f*2*p,2.12,.023,(-1)**(j+1)*.27)
for a,b in [(at(4,.2),TITLE),(at(8,.4),B[9]),(at(10,.1),SHUT),(at(12,.2),B[13]),(at(14,.1),B[15]),(at(15,.4),OPENED),(at(17,.1),at(17,.5)),(at(20,.3),at(21,.45)),(at(24,.4),B[25]),(BELOW[1]+.1,BELOW[2]),(at(31,.05),at(31,.4)),(at(33,.1),B[34]),(at(35,.2),DRAWN),(DRAWN+.1,EYE)]:
 rise(a,b-a,.175)
for a in [0,B[2],at(3,.35),TITLE,B[5],B[7],B[9],SHUT,B[14],OPENED,at(17,.5),B[18],at(21,.45),B[25],at(31,.4),B[32],B[34],DRAWN,EYE]:
 hit(a,.421,1.59);bow(a,37,1.55,.071)
hit(TITLE,.6,2.1,0,44);gong(TITLE,73.4,4.2,.12,0,True)
# A running pulse for the pack, and a slower one while the boy works it out.
for a,b,dt in [(B[9],B[10],.36),(B[10],SHUT,.3),(B[11],B[12],.27),(B[12],B[13]-.3,.27),(B[14],B[15],.31),(at(17,.5),B[19],.25),(B[23],B[25]-.5,.6),(B[30],B[31],.55),(B[34],B[35],.48)]:
 for j,t in enumerate(np.arange(a,b,dt)):
  hit(t,.218 if j%4==0 else .124,.393,(-1)**j*.31,67 if j%2 else 53)
  note(t,[146.8,146.8,155.56,110,103.83,110,138.59,110][j%8],.051,(-1)**j*.52)
for a in [at(8,.7),B[14],at(17,.5),at(31,.4),EYE]:
 for j,f in enumerate([293.6,311,440,579,621]):bow(a,f,1.43,.032,(j-2)*.24,-.115 if j%2 else .024)
# Amma's lullaby: when she says who was outside, and when she knows the knock.
for a in (at(8,.15),at(28,.35),at(33,.05)):
 for i,f in enumerate([293.66,440,587,659,587,440]):note(a+i*.46,f,.15,(-1)**i*.46)
room(.36,2.66)
duck=[(0,1),(TITLE-.06,1),(TITLE,1.3),(B[5],.7),(B[6],.45),(B[7],.55),(B[8],.8),(B[9],1),(SHUT-.05,1.05),(SHUT,.35),(B[11],.95),(B[13]-.25,1),(B[13]-.1,.12),(B[14]-.1,.12),(B[14],1.1),(B[15],.75),(OPENED-.05,1),(OPENED,.3),(B[17],.6),(at(17,.5),1.25),(B[19]-.2,1.15),(B[19],.4),(B[20],.6),(B[21],.7),(B[23],.7),(B[25]-.1,1),(B[25],.2),(BELOW[0]-.2,.06),(BELOW[2]-.06,.12),(BELOW[2],.04),(B[28],.25),(at(28,.4),.9),(B[30],.7),(at(31,.4),1.1),(B[32]-.05,.8),(B[32],.3),(B[33],.55),(B[34],.8),(B[35],.55),(DRAWN-.05,.6),(DRAWN,.9),(EYE-.05,1.1),(EYE,.9),(TOTAL-.12,1),(TOTAL,0)]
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
def knock(a,v,low=1,p=0):
 """Knuckles on thick wood. low below 1 is the same knock from under the floor."""
 t=ts(.5);x=0
 for f,g,k in [(172,1,24),(259,.62,31),(418,.36,44),(733,.2,70)]:x+=g*s(tau*f*low*t)*np.exp(-k*t)
 x+=noise(t,300*low,2600*low)*.55*np.exp(-95*t)
 put(a,x*unit(t*900),v,p);hit(a,v*.8,.5+.4*(1-low),p,58*low+8)
for a,v in zip(KNOCKS,(.3,.3,.66)):knock(a,v,1,.15)
for a,v in zip(BELOW,(.3,.3,.74)):knock(a,v,.62,-.05)
# The last knock shakes the plate and throws dust.
for k in range(6):gong(BELOW[2]+.05+k*.085,[1240,1610,1385,1720,1300,1500][k],.5,.06*.75**k,-.35)
rustle(BELOW[2]+.02,.9,.3,0,200,2600)
for a,b,dt in [(at(2,.1),at(2,.5),.74),(B[4],TITLE,.7),(B[7],B[9],.74),(B[15],OPENED,.6),(B[20],B[21],.8),(at(25,.4),BELOW[0]-.2,.66),(B[28],B[29],.62),(B[31],B[32],.62),(B[32],B[34],.66),(B[35],DRAWN,.72)]:
 for a2 in np.arange(a+.05,b,dt):pulse(a2,.42)
for n in range(2,36):
 rustle(B[n]-.133,.373,.055,0,122,1049);rustle(B[n],.203,.022,.52,924,4530)
def steps(a,b,dt,v):
 for j,k in enumerate(np.arange(a,b,dt)):hit(k,v,.36,(-1)**j*.3);rustle(k,.12,v*.3,(-1)**j*.3,293,2129)
steps(B[9]+.1,B[10],.131,.2);steps(B[11]+.05,B[12],.262,.32);steps(B[12]+.05,at(12,.6),.262,.34);steps(at(17,.5),B[19]-.2,.131,.28)
def sizzle(a,b,v):
 t=ts(b-a);put(a,noise(t,2600,9000)*unit(t*3)*unit((b-a-t)*5)*(.7+.3*s(t*41)),v,.1)
sizzle(0,at(2,.4),.09);crackle(B[18],B[19],.2)
# The chief's laugh from Part 5, once as he burns and once in the village that night.
def laugh(a,n,v):
 for k in range(n):
  t=ts(.17);f=104-3*k;x=sum(s(tau*f*h*t+.6*s(t*90))/h for h in range(1,9))+noise(t,300,1500)*.5
  put(a+k*.2,x*np.sin(PI*t/.17)**.7,v*(1-.05*k),-.1)
laugh(at(1,.5),7,.075);laugh(at(18,.5),7,.07)
growl(B[9]+.1,.15);growl(at(11,.3),.14);growl(at(14,.45),.13);growl(at(17,.5),.28);growl(at(18,.05),.2);growl(at(32,.02),.1);growl(EYE+.15,.24,1)
# Iron bolts: Nana shuts one, Amma draws it, and ten years later she draws the other.
def slide(a,v,p=.1):
 rustle(a-.42,.42,.24*v,p,500,2600)
 for k in range(6):gong(a-.42+k*.065,310+17*k,.22,.05*v,p)
 gong(a,196,1.1,.14*v,p);hit(a,.6*v,.7)
def creak(a,d,v,p=-.2):
 t=ts(d);put(a,sum(s(tau*(83*h*t+1.6*s(t*13/d)))/h for h in range(1,7))*np.sin(PI*t/d),v,p)
creak(B[10],.9,.06);hit(at(10,.4),.6,.6);slide(SHUT,1.1);slide(OPENED,1);creak(OPENED+.2,.8,.05);creak(B[17],1.3,.06)
slide(at(2,.8),.7);slide(DRAWN+.72,1.1);creak(DRAWN+.75,.38,.08)
# The bangle rings on stone in the recap, on Amma's wrist, and against the bolt.
for k,d in enumerate((0,.33,.63,.88,1.06)):
 for f in (1514,2199,3307):gong(at(3,.5)+d,f*(1+.004*k),.8,.11*.72**k/(f/1514),.1)
for a,v in [(at(16,.12),.05),(at(33,.2),.07),(at(33,.32),.06),(at(33,.62),.09)]:gong(a,1514,.7,v,.2);gong(a+.03,2199,.5,v*.6,.2)
# Something shifts under the floor, then pushes the lid up.
rustle(at(25,.52),.9,.2,-.1,120,900);creak(at(25,.6),.8,.05);creak(at(32,.02),1.1,.06);rustle(at(32,.1),.8,.12,.1,300,2400)
# Two soft taps as the follow and subscribe buttons are pressed.
for a,f in [(at(34,.46),740),(at(34,.72),988)]:gong(a,f,.5,.07);rustle(a,.05,.12,0,1200,5200)
hit(EYE+.12,.7,1,0,44)
room(.29,1.81)
save('work/effects.wav',-28)
