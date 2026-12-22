"""Original score and foley for Part 7 as separate stereo stems, placed from work/cues.json."""
import json
import numpy as np
from scipy import signal
from scipy.io.wavfile import write,read
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
cues=json.loads(Path('work/cues.json').read_text())
B=[None]+cues['starts']  # B[n] is where cue n begins, B[36] is the end
TOTAL=cues['total'];TITLE,TURN,CLOSED,DRAWN,STRIKE,EYE=[cues[k] for k in ('title','turn','closed','drawn','strike','eye')]
BEATS,EYES=cues['beats'],cues['eyes']
rng=np.random.default_rng(70717)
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

# Drones follow the scenes: low under the hatch, warm for the name, cold once night falls.
ROOTS=[(1,3,41.2),(3,4,43.65),(4,6,36.71),(6,7,49),(7,9,73.42),(9,11,46.25),(11,13,51.91),(13,16,73.42),(16,21,58.27),(21,24,65.41),(24,25,49),(25,27,41.2),(27,29,36.71),(29,31,55),(31,33,73.42),(33,34,43.65),(34,35,73.42),(35,36,41.2)]
WARM=(7,13,16,21,31,34)
for p,q,f in ROOTS:
 a=B[p];d=B[q]-a+.5
 bow(a,f,d,.081,-.08);bow(a+.11,f*1.5,d-.11,.05,.38,-.003);bow(a+.31,f*2.01,d-.31,.036,-.43)
 if p not in WARM:bow(a+d*.45,f*2.122,d*.55,.027,.37,-.045)
# The three-note series theme.
for a,p in [(.05,.5),(B[4]+.1,.5),(TITLE,.5),(at(8,.45),1),(at(12,.3),.5),(at(16,.4),1),(at(22,.45),1),(at(25,.5),.5),(at(30,.5),.5),(at(32,.35),1),(B[34]+.2,1)]:
 for j,f in enumerate([587,622,440]):
  k=a+[0,.75,2.11][j];note(k,f*p,.102,(-1)**j*.36);gong(k+.063,f*2*p,2.12,.023,(-1)**(j+1)*.27)
for a,b in [(at(3,.5),B[4]),(at(4,.3),B[5]),(B[5]+.3,TITLE),(at(9,.2),TURN),(at(24,.3),B[25]),(EYES[1]+.2,EYES[2]),(at(27,.3),B[28]),(at(33,.2),B[34]),(at(35,.2),DRAWN),(DRAWN+.1,EYE)]:
 rise(a,b-a,.175)
for a in [0,B[2],at(3,.52),B[4]+.35,TITLE,TURN,B[11],B[25],EYES[0],EYES[1],EYES[2],B[27],B[28],at(28,.3),CLOSED,B[33],DRAWN,EYE]:
 hit(a,.421,1.59);bow(a,37,1.55,.071)
hit(TITLE,.6,2.1,0,44);gong(TITLE,73.4,4.2,.12,0,True)
# A slow pulse while he listens to the heartbeat, a march once the dark fills with eyes.
for a,b,dt in [(at(10,.5),B[12],.4),(EYES[1],B[27],.36),(B[27],B[29],.31),(B[33],B[34],.4),(B[34],B[35],.48)]:
 for j,t in enumerate(np.arange(a,b,dt)):
  hit(t,.218 if j%4==0 else .124,.393,(-1)**j*.31,67 if j%2 else 53)
  note(t,[146.8,146.8,155.56,110,103.83,110,138.59,110][j%8],.051,(-1)**j*.52)
for a in [TURN,EYES[2],at(28,.3),EYE]:
 for j,f in enumerate([293.6,311,440,579,621]):bow(a,f,1.43,.032,(j-2)*.24,-.115 if j%2 else .024)
# Amma's lullaby: when she sees him, when he weeps, and in full when his son hears his name.
for a,v in ((at(7,.45),.13),(at(16,.45),.13),(at(17,.55),.17),(at(19,.3),.17),(at(20,.35),.17),(at(31,.45),.1)):
 for i,f in enumerate([293.66,440,587,659,587,440]):note(a+i*.46,f,v,(-1)**i*.46)
for a,d in ((at(17,.5),B[19]-at(17,.5)),(B[19],B[21]-B[19])):
 for f,v in ((146.83,.04),(220,.034),(293.66,.028),(369.99,.02)):bow(a,f,d+.3,v,(f-220)/500)
room(.36,2.66)
duck=[(0,1),(B[4]-.05,1),(B[4],.4),(TITLE-.06,.9),(TITLE,1.3),(B[6],.7),(B[7],.8),(at(7,.4),1),(B[8],.55),(B[9]-.1,.8),(B[9],.22),(TURN-.05,.35),(TURN,1.2),(B[11],.8),(B[12],.8),(B[13],.7),(B[15],.5),(B[16],.75),(B[17]-.25,.8),(B[17]-.1,.1),(at(17,.45),.12),(at(17,.6),.95),(B[18],.7),(B[19]-.1,.75),(B[19],.45),(at(19,.35),1.15),(B[21],.65),(B[23],.7),(B[24],.8),(B[25]-.2,1),(B[25],.15),(EYES[0]-.03,.15),(EYES[0],.7),(EYES[1],.8),(EYES[2],1.2),(B[28],1),(at(28,.3),1.3),(B[29]-.1,1),(B[29],.4),(B[31],.6),(CLOSED-.4,.8),(CLOSED-.02,.8),(CLOSED,.2),(B[33],.5),(at(33,.3),1.1),(B[34],.8),(B[35],.55),(DRAWN-.05,.6),(DRAWN,.7),(STRIKE,.2),(EYE-.02,.2),(EYE+.2,1.1),(TOTAL-.12,1),(TOTAL,0)]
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
# His old knock, heard again in the recap.
for f,v in ((.02,.26),(.17,.26),(.3,.5)):knock(at(2,f),v,.62,-.05)
# The boy's heart, as a pishach hears it: huge, close, and getting nearer.
def heart(a,v):
 hit(a,v,.42,0,57);hit(a+.2,v*.66,.32,0,70);t=ts(.5);put(a,s(tau*43*t)*np.exp(-9*t)*unit(t*90),v*.6)
for k,a in enumerate(BEATS):heart(a,.42+.03*k)
for k,a in enumerate(np.arange(B[10],TURN-.2,.62)):heart(a,.38)
for a in np.arange(TURN+.5,B[12],.48):heart(a,.34)
for a,b,dt in [(B[4]+.9,TITLE-.4,.8),(B[24]+.2,B[25]-.2,.7),(B[32],CLOSED-.3,.7),(B[35],DRAWN,.72)]:
 for a2 in np.arange(a,b,dt):pulse(a2,.34)
for n in range(2,36):
 rustle(B[n]-.133,.373,.055,0,122,1049);rustle(B[n],.203,.022,.52,924,4530)
def steps(a,b,dt,v):
 for j,k in enumerate(np.arange(a,b,dt)):hit(k,v,.36,(-1)**j*.3);rustle(k,.12,v*.3,(-1)**j*.3,293,2129)
steps(at(12,.15),at(12,.62),.42,.26);steps(at(31,.42),at(31,.75),.45,.24);steps(B[33],B[34]-.1,.38,.17)
# The chief's laugh from Part 5, once as he burns and once in the village that night.
def laugh(a,n,v):
 for k in range(n):
  t=ts(.17);f=104-3*k;x=sum(s(tau*f*h*t+.6*s(t*90))/h for h in range(1,9))+noise(t,300,1500)*.5
  put(a+k*.2,x*np.sin(PI*t/.17)**.7,v*(1-.05*k),-.1)
laugh(at(27,.5),6,.065)
growl(at(1,.5),.1);growl(at(4,.24),.2);growl(TURN+.05,.24);growl(at(11,.15),.16);growl(at(24,.6),.16);growl(at(26,.55),.2);growl(at(27,.05),.18);growl(at(33,.4),.18);growl(EYE+.25,.34,1)
# The old ones speak lower than anything in the village.
def moan(a,d,v,f=38):
 t=ts(d);x=sum(s(tau*f*h*t*(1-.06*t/d)+1.4*s(t*5.3*h))/h for h in range(1,9))+.5*noise(t,60,240);put(a,x*np.sin(PI*unit(t/d))**1.3,v,.1)
moan(at(28,.2),2.6,.075);moan(at(33,.45),2.2,.045,33);moan(EYE+.1,1,.09,41)
# Iron bolts: Nana shuts one, Amma draws it, and ten years later she draws the other.
def slide(a,v,p=.1):
 rustle(a-.42,.42,.24*v,p,500,2600)
 for k in range(6):gong(a-.42+k*.065,310+17*k,.22,.05*v,p)
 gong(a,196,1.1,.14*v,p);hit(a,.6*v,.7)
def creak(a,d,v,p=-.2):
 t=ts(d);put(a,sum(s(tau*(83*h*t+1.6*s(t*13/d)))/h for h in range(1,7))*np.sin(PI*t/d),v,p)
slide(at(3,.86),1);creak(at(3,.9),.5,.07)
# The lid falls back, then ten years of dust.
creak(B[7]-.1,1.1,.09);hit(at(7,.2),.6,.7);rustle(at(7,.05),1.6,.2,.1,200,1800);rustle(at(7,.3),1.1,.14,.1,300,2400)
# Each eye opens with a small wet click.
for a in (at(4,.21),B[5]+.47,EYE+.24):rustle(a,.07,.22,0,1500,5200);hit(a,.3,.3,0,90)
rustle(TURN-.02,.16,.34,-.2,900,4200);gong(TURN,1880,.7,.05,-.2)
# Plate and roti.
rustle(at(13,.2),.5,.12,-.2,700,3600);gong(at(13,.4),1240,.6,.05,-.25);gong(at(14,.4),930,1.1,.09,0);gong(at(14,.42),1610,.8,.05,0);hit(at(14,.4),.2,.3)
rustle(at(20,.15),.6,.09,-.1,400,2600)
# Eyes in the dark: two, then ten, then all of them.
for k,a in enumerate([EYES[0]]+[EYES[1]+.055*i for i in range(9)]+[EYES[2]+.034*i for i in range(26)]):gong(a,820+37*(k*7%11),.5,.05 if k else .09,(-1)**k*.5)
# The bell hangs silent; the rope only creaks.
for a in (at(22,.5),at(29,.1),at(29,.55)):creak(a,1.1,.045)
bell(at(23,.12),False,446);rustle(at(29,.2),2,.05,-.2,200,900)
# The bangle, then the temple door from outside.
for a,v in [(at(31,.1),.09),(at(31,.2),.05),(at(33,.25),.05),(at(33,.6),.05)]:gong(a,1514,.7,v,.2);gong(a+.03,2199,.5,v*.6,.2)
creak(at(31,.5),1.6,.07);creak(CLOSED-.55,.55,.09);knock(CLOSED,.42,.8);hit(CLOSED,.5,1.1,0,46);slide(CLOSED+.45,.6)
bell(STRIKE,False,446)
# Two soft taps as the follow and subscribe buttons are pressed.
for a,f in [(at(34,.46),740),(at(34,.72),988)]:gong(a,f,.5,.07);rustle(a,.05,.12,0,1200,5200)
hit(EYE+.12,.7,1,0,44)
room(.29,1.81)
save('work/effects.wav',-28)
