"""Original score and foley for Part 8 as separate stereo stems, placed from work/cues.json."""
import json
import numpy as np
from scipy import signal
from scipy.io.wavfile import write,read
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
cues=json.loads(Path('work/cues.json').read_text())
B=[None]+cues['starts']  # B[n] is where cue n begins, B[41] is the end
TOTAL=cues['total'];TITLE,FIRST,SNAP,WAKES,STRIKE,HUMAN,HUSH,BLINK=[cues[k] for k in ('title','first','snap','wakes','strike','human','hush','blink')]
STEPS,SIGNAL,COUNT,WEAK,KNOCKS=[cues[k] for k in ('steps','signal','count','weak','knocks')]
rng=np.random.default_rng(80818)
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

# Drones follow the scenes: cold outside, a held breath before dawn, then the first warm key of the series.
ROOTS=[(1,4,41.2),(4,6,36.71),(6,8,43.65),(8,11,49),(11,14,73.42),(14,16,55),(16,17,41.2),(18,20,36.71),(20,22,34.65),(22,23,41.2),(23,25,46.25),(25,28,55),(28,30,73.42),(30,31,73.42),(31,35,58.27),(35,37,65.41),(37,39,73.42),(39,41,73.42)]
WARM=(11,25,28,30,31,35,37,39)
for p,q,f in ROOTS:
 a=B[p];d=B[q]-a+.5
 bow(a,f,d,.081,-.08);bow(a+.11,f*1.5,d-.11,.05,.38,-.003 if p not in WARM else 0);bow(a+.31,f*2.01,d-.31,.036,-.43)
 if p not in WARM:bow(a+d*.45,f*2.122,d*.55,.027,.37,-.045)
# The three-note series theme.
for a,p in [(.05,.5),(TITLE,.5),(at(8,.45),.5),(at(13,.3),1),(at(18,.3),.5),(at(25,.45),1)]:
 for j,f in enumerate([587,622,440]):
  k=a+[0,.75,2.11][j];note(k,f*p,.102,(-1)**j*.36);gong(k+.063,f*2*p,2.12,.023,(-1)**(j+1)*.27)
for a,b in [(at(3,.2),B[4]),(B[4]+.2,FIRST),(at(5,.3),TITLE),(B[7]+.3,STEPS[0]),(at(8,.3),B[9]),(at(18,.4),B[19]),(B[20],SNAP),(at(21,.2),B[22]),(KNOCKS[1]+.3,KNOCKS[2]),(B[27]+.1,STRIKE)]:
 rise(a,b-a,.175)
for a in [0,B[3],FIRST,TITLE,*STEPS,B[16],at(18,.4),B[19],SNAP,B[21],at(22,.52),KNOCKS[2],WAKES,STRIKE]:
 hit(a,.421,1.59);bow(a,37,1.55,.071)
hit(TITLE,.6,2.1,0,44);gong(TITLE,73.4,4.2,.12,0,True)
# A slow clock through the night, a march once they walk, driving on until the last blow.
for a,b,dt in [(B[6],B[8],.55),(B[14],COUNT[0],.62),(B[19],SNAP,.36),(at(21,.3),B[22],.4),(B[23],KNOCKS[1],.34),(B[27],STRIKE-.3,.3)]:
 for j,t in enumerate(np.arange(a,b,dt)):
  hit(t,.218 if j%4==0 else .124,.393,(-1)**j*.31,67 if j%2 else 53)
  note(t,[146.8,146.8,155.56,110,103.83,110,138.59,110][j%8],.051,(-1)**j*.52)
for a in [FIRST+.1,STEPS[2],SNAP,at(21,.35)]:
 for j,f in enumerate([293.6,311,440,579,621]):bow(a,f,1.43,.032,(j-2)*.24,-.115 if j%2 else .024)
def chord(a,d,v,notes=(146.83,220,293.66,369.99,440)):
 for k,f in enumerate(notes):bow(a+.05*k,f,d,v*(1-.12*k),(k-2)*.22)
# Amma's lullaby: tied hands, Nana's answer, then in full over the morning.
LULLABY=[293.66,440,587,659,587,440];HOME=[587.33,739.99,880,739.99,587.33,440,587.33]
for a,v,gap in ((at(10,.2),.12,.5),(at(13,.55),.12,.46),(at(26,.1),.14,.5),(at(30,.6),.17,.44),(at(32,.1),.1,.8),(at(34,.1),.13,.62),(at(35,.15),.12,.6),(HUSH+.2,.13,.55)):
 for i,f in enumerate(LULLABY):note(a+i*gap,f,v,(-1)**i*.46)
for a,v,gap in ((at(37,.1),.17,.42),(at(38,.35),.16,.42),(at(39,.1),.15,.4),(BLINK-.05,.17,.24)):
 for i,f in enumerate(HOME):note(a+i*gap,f,v,(-1)**i*.46)
chord(STRIKE+.25,B[29]-STRIKE,.045);chord(B[28]+.6,B[30]-B[28]-.3,.05,(146.83,220,293.66,369.99,587.33));chord(HUMAN,B[31]-HUMAN+.6,.05)
chord(at(33,.45),B[35]-at(33,.45),.03,(116.54,174.61,293.66,349.23));chord(HUSH,B[37]-HUSH,.032,(130.81,196,293.66,392));chord(B[37],B[39]-B[37],.045);chord(B[39],B[40]-B[39]+.4,.04);chord(B[40]+.3,TOTAL-B[40]-.3,.05)
room(.36,2.66)
duck=[(0,1),(FIRST-.3,1.1),(FIRST-.02,.2),(FIRST+.5,.6),(TITLE-.06,.8),(TITLE,1.3),(B[6],.7),(B[8],.7),(B[9],.45),(B[10],.7),(B[11],.6),(SIGNAL[0]-.1,.2),(SIGNAL[2]+.6,.25),(B[13]+.3,.8),(B[14],.8),(COUNT[0]-.1,.6),(COUNT[0],.4),(B[16],.5),(WEAK[0]-.2,.12),(B[17]-.1,.06),(B[17],0),(B[18]-.05,0),(at(18,.3),.75),(B[19],1.1),(B[21],.9),(B[22],.8),(B[23],1),(KNOCKS[0],.6),(KNOCKS[2]-.05,1),(KNOCKS[2],.15),(B[25],.12),(WAKES,.5),(B[26],.5),(B[27],.8),(STRIKE-.05,1.1),(STRIKE,.25),(STRIKE+.8,.8),(B[28]+1,1.25),(B[30],1.1),(HUMAN-.1,.5),(HUMAN+.2,1.1),(B[31],.8),(B[32],.4),(B[33],.35),(at(33,.5),.8),(B[35],.5),(B[36],.6),(B[37]-.3,.7),(B[37]+.3,1),(B[39],.75),(B[40],.6),(BLINK-.1,.7),(BLINK,1.1),(TOTAL-.7,1),(TOTAL,0)]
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
def bell(a,heavy,k=1):
 """k scales the blow: a tired arm rings the same bell more softly."""
 rustle(a-.28,.32,.076*k,-.36,400,3620)
 gong(a,446,5.41 if heavy else 2.68,(.261 if heavy else .15)*k,-.14,True)
 if heavy:gong(a+.041,222,6.86,.117*k,.39,True);gong(a+.095,444,4.75,.079*k,.28,True)
 hit(a,(.6 if heavy else .319)*k,1.21)
def crackle(a,b,v):
 for t in np.arange(a,b,.09):
  if rng.random()<.6:rustle(t+rng.random()*.07,.03+.03*rng.random(),v*rng.random(),.3,1900,8200)
 rustle(a,b-a,v*.35,.2,240,1300)
for a in np.arange(0,B[28],4):rustle(a,5.3,.013,(-1)**int(a/4)*.62,81,406)
def knock(a,v,p=0):
 t=ts(.5);x=0
 for f,g,k in [(172,1,24),(259,.62,31),(418,.36,44),(733,.2,70)]:x+=g*s(tau*f*t)*np.exp(-k*t)
 x+=noise(t,300,2600)*.55*np.exp(-95*t);put(a,x*unit(t*900),v,p);hit(a,v*.8,.5,p,66)
def steps(a,b,dt,v):
 for j,k in enumerate(np.arange(a,b,dt)):hit(k,v,.36,(-1)**j*.3);rustle(k,.12,v*.3,(-1)**j*.3,293,2129)
def moan(a,d,v,f=38):
 t=ts(d);x=sum(s(tau*f*h*t*(1-.06*t/d)+1.4*s(t*5.3*h))/h for h in range(1,9))+.5*noise(t,60,240);put(a,x*np.sin(PI*unit(t/d))**1.3,v,.1)
def creak(a,d,v,p=-.2):
 t=ts(d);put(a,sum(s(tau*(83*h*t+1.6*s(t*13/d)))/h for h in range(1,7))*np.sin(PI*t/d),v,p)
def bird(a,f,v,p):
 for k in range(3):
  t=ts(.11);put(a+k*.15,s(tau*(f*t+260*np.sin(PI*t/.11)/20))*np.sin(PI*t/.11)**2,v,p)
# The bell. Twice softly, the third time hard; then twice, and nothing.
bell(FIRST,True)
for a,h in zip(SIGNAL,(False,False,True)):bell(a,h)
bell(COUNT[0]+.12,False);hit(COUNT[1],.42,.8,0,50);hit(COUNT[2],.5,1,0,44)
for a,k in zip(WEAK,(.8,.62)):bell(a,False,k)
bell(STRIKE,True,1.12);gong(STRIKE+.02,111,9,.12,0,True)
# Each time the echo dies they are one step nearer.
for k,a in enumerate(STEPS):hit(a,.4+.05*k,.9,(-1)**k*.3,42);rustle(a,.25,.13,(-1)**k*.4,120,900);moan(a+.05,.9,.05+.012*k,40-2*k)
steps(at(19,.05),B[20]-.05,.36,.34);moan(at(19,.1),2.4,.075);growl(at(19,.4),.2);growl(at(3,.3),.24,1);moan(at(3,.2),1.6,.07,41);growl(at(5,.05),.18)
steps(B[23]+.05,at(23,.62),.2,.2)
# Rope: wound round, strained, torn.
for f in (.15,.3,.45,.6):rustle(at(10,f),.32,.13,.1,300,2600)
creak(at(10,.68),.5,.05);creak(B[20]+.05,max(.3,SNAP-B[20]-.05),.1);knock(SNAP,.3);rustle(SNAP,.4,.34,0,900,6200);hit(SNAP,.6,.9,0,48);growl(SNAP+.08,.34);growl(at(21,.4),.26)
for a,b,dt in [(at(8,.1),B[9]-.2,.75),(at(16,.75),B[17],.62),(at(21,.1),B[22]-.2,.6),(KNOCKS[2]-.95,KNOCKS[2]-.1,.42)]:
 for a2 in np.arange(a,b,dt):pulse(a2,.3)
for a2 in np.arange(B[17]+.3,B[18]-.3,.95):pulse(a2,.36)
# The boy's answer on the door.
for a,v in zip(KNOCKS,(.28,.3,.49)):knock(a,v)
for a,v in ((.2,.22),(.3,.22),(.4,.4)):knock(at(22,a),v*.7,-.2)
rustle(at(25,.05),.8,.05,-.3,200,900);rustle(WAKES,.08,.2,0,1500,5200)
gong(at(18,.35),1514,.9,.07,.2);gong(at(18,.38),2199,.6,.04,.2)
# Sunrise, ash, and the first birds this village has heard in ten years.
crackle(at(29,.05),B[30]-.1,.2);rustle(at(29,.1),2.8,.16,.1,200,1500);moan(at(29,.1),2.2,.06,44)
rustle(HUMAN-.1,.12,.16,0,1500,5200);rustle(HUMAN+.92,.1,.08,0,1500,5200)
creak(at(31,.05),1.7,.08);hit(at(31,.5),.22,.6)
for k,a in enumerate(np.arange(B[31]+1.2,TOTAL-.6,2.35)):bird(a+.5*rng.random(),2350+170*(k*5%7),.026 if k%3 else .035,(-1)**k*.6)
for a in np.arange(B[28],TOTAL,4):rustle(a,5.3,.012,(-1)**int(a/4)*.5,300,1500)
gong(at(34,.2),1514,1.4,.05,.2);rustle(HUSH-.7,1.2,.05,0,300,1800)
gong(at(38,.12),1240,.8,.05,-.2);rustle(at(37,.12),.4,.06,.2,700,3600)
for n in range(2,41):
 if n==18:continue
 rustle(B[n]-.133,.373,.05,0,122,1049);rustle(B[n],.203,.02,.52,924,4530)
for a,f in [(at(39,.46),740),(at(39,.72),988)]:gong(a,f,.5,.07);rustle(a,.05,.12,0,1200,5200)
bell(BLINK,False,.62)
room(.29,1.81)
save('work/effects.wav',-28)
