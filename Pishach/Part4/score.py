"""Original score and foley for Part 4 as separate stereo stems, placed from work/cues.json."""
import json
import numpy as np
from scipy import signal
from scipy.io.wavfile import write,read
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
cues=json.loads(Path('work/cues.json').read_text())
B=[None]+cues['starts']  # B[n] is where cue n begins, B[38] is the end
TOTAL=cues['total'];S1,S2,S3=cues['strikes'];HIT=cues['recapStrike'];TITLE=cues['title']
rng=np.random.default_rng(40417)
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

# Drones follow the scenes. The root climbs a semitone at a time once the boy starts to crawl.
ROOTS=[(1,3,55),(3,5,49),(5,7,46.25),(7,8,55),(8,10,49),(10,11,73.42),(11,13,55),(13,15,58.27),(15,17,49),(17,18,51.91),(18,19,55),(19,21,58.27),(21,22,61.74),(22,23,65.41),(23,24,69.3),(24,26,51.91),(26,28,55),(28,29,36.71),(29,31,49),(31,32,73.42),(32,34,55),(34,35,58.27),(35,36,73.42),(36,38,49)]
for p,q,f in ROOTS:
 a=B[p];d=B[q]-a+.5
 bow(a,f,d,.081,-.08);bow(a+.11,f*1.5,d-.11,.05,.38,-.003);bow(a+.31,f*2.01,d-.31,.036,-.43)
 if p not in (10,31,35):bow(a+d*.45,f*2.122,d*.55,.027,.37,-.045)
# The three-note series theme.
for a,p in [(.05,.5),(TITLE,.5),(at(7,.5),1),(B[10],1),(B[13],.5),(at(20,.1),.5),(B[29],.5),(B[31]+.2,1),(B[34],.5),(B[35]+.2,1),(B[36]+.3,.5)]:
 for j,f in enumerate([587,622,440]):
  k=a+[0,.75,2.11][j];note(k,f*p,.102,(-1)**j*.36);gong(k+.063,f*2*p,2.12,.023,(-1)**(j+1)*.27)
for a,b in [(HIT-.7,HIT),(at(4,.2),TITLE),(at(9,.4),B[10]),(at(12,.1),B[13]),(at(16,.5),B[17]),(at(18,.2),B[19]),(at(21,0),B[22]),(at(23,.2),B[24]),(at(25,0),B[26]),(S2,S3),(at(29,.1),at(29,.6)),(at(32,.1),at(32,.72)),(B[33],B[34]),(at(35,.1),B[36]),(at(37,.4),TOTAL-1)]:
 rise(a,b-a,.25 if a in (S2,) else .175)
for a in [0,HIT,B[3],B[4],TITLE,B[5],B[8],B[9],at(12,.48),B[16],B[17],B[21],B[24]+.42*(B[25]-B[24]),B[25],S3,at(29,.6),B[31],B[33],B[36],TOTAL-.95]:
 hit(a,.421,1.59);bow(a,37,1.55,.071)
hit(TITLE,.6,2.1,0,44);gong(TITLE,73.4,4.2,.12,0,True)
# A running pulse: sparse for the plan, doubled for the crawl, silent while he counts.
for a,b,dt in [(B[5],B[7],.62),(B[13],B[16],.5),(B[17],B[18],.42),(B[18],B[21],.27),(B[24],B[25],.36),(B[25],S1-.1,.24),(S2+.2,S3-.35,.27),(B[32],B[34],.44),(B[36],B[37],.48)]:
 for j,t in enumerate(np.arange(a,b,dt)):
  hit(t,.218 if j%4==0 else .124,.393,(-1)**j*.31,67 if j%2 else 53)
  note(t,[146.8,146.8,155.56,110,103.83,110,138.59,110][j%8],.051,(-1)**j*.52)
for a in [B[3],B[9],B[24],at(29,.6),B[33]]:
 for j,f in enumerate([293.6,311,440,579,621]):bow(a,f,1.43,.032,(j-2)*.24,-.115 if j%2 else .024)
# Amma's lullaby returns when the boy learns she is still human, and when the light finds her tear.
for a in (B[10]-.1,B[35]):
 for i,f in enumerate([293.66,440,587,659,587,440]):note(a+i*.46,f,.14,(-1)**i*.46)
room(.36,2.66)
c=B
duck=[(0,1),(HIT-.05,1),(HIT,.12),(HIT+1.3,.15),(B[3],.7),(TITLE-.06,1),(TITLE,1.3),(B[5],.75),(B[8]-.1,.8),(B[8],.42),(B[9],.6),(B[10],.95),(B[13],.72),(B[16],.7),(B[17],.72),(B[18],1),(B[21],.8),(B[22]-.08,.75),(B[22],.16),(B[23]-.05,.16),(B[23]+.1,.5),(at(24,.4),.6),(at(24,.42),1.15),(S1-.05,1),(S1,.4),(S2,.42),(S2+.3,.8),(S3-.03,1.15),(S3,.03),(S3+1.6,.05),(B[29],.4),(at(29,.58),.75),(at(29,.6),.2),(B[30]+1,.5),(B[31],1),(B[33],.85),(B[34],.7),(B[35],.85),(B[36],.7),(B[37],.55),(cues['blink']-.1,.5),(cues['blink'],.1),(TOTAL,.2)]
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
# The recap bell and the three new strikes.
bell(HIT,True)
bell(S1,False);bell(S2,False,443);bell(S3,True)
# Heartbeats under close-ups, speeding up through the count.
for a,b,dt in [(at(1,.5),B[2],.74),(B[7],B[8],.82),(B[11],B[12],.7),(B[19],B[21],.66),(B[21],B[22],.6),(B[22],B[23],.5),(at(29,.62),B[31],.9),(B[34],B[35],.84),(B[37],cues['blink']-.4,.9)]:
 for a2 in np.arange(a+.05,b,dt):pulse(a2,.42)
for n in range(2,38):
 rustle(B[n]-.133,.373,.055,0,122,1049);rustle(B[n],.203,.022,.52,924,4530)
# Four limbs on packed earth.
for j,a in enumerate(np.arange(B[17]+.15,B[19]-.05,.131)):
 v=.3 if a>B[18] else .13;hit(a,v,.3,(-1)**j*.35);rustle(a,.1,v*.3,(-1)**j*.35,293,2129)
# Footsteps down from the shoulders, stool, bangle.
for a in [at(6,.72),at(6,.86)]:hit(a,.4,.41);rustle(a,.133,.1,0,293,2129)
for a in [at(13,.5),at(13,.62),at(13,.76),at(15,.1),at(15,.3)]:gong(a,1514,.58,.066,-.14);gong(a+.036,2199,.396,.037,.24)
growl(B[5]-.1,.12);growl(B[9]-.15,.12);growl(at(16,.75),.14);growl(at(24,.2),.17);growl(at(32,.72),.15)
crackle(at(12,.5),B[13],.1);crackle(B[20],B[22],.1);crackle(B[22],B[24],.15)
# Wax drips, then the wick going out.
for i in range(7):gong(B[23]+.5+i*.19,[930,870,990,820,910,780,860][i],.16,.05,.25)
t=ts(.7);put(at(24,.7),noise(t,1700,7800)*np.exp(-5*t),.12,.1)
hit(at(24,.5),.5,.5);rustle(at(24,.5),.22,.2,0,300,3000)
# Ice-still ring when each body stops, and the hiss of sunlight on skin.
for a in (S3+.25,at(29,.6)):
 for f in (1760,2349,3136):gong(a,f,2.6,.03,.2)
t=ts(B[36]-B[33]);put(B[33],noise(t,2600,9000)*(t/t[-1])**1.4*unit((t[-1]-t)*6),.085,-.1)
# Two soft taps as the follow and subscribe buttons are pressed.
for a,f in [(at(36,.46),740),(at(36,.72),988)]:gong(a,f,.5,.07);rustle(a,.05,.12,0,1200,5200)
hit(cues['blink'],.5,.8,0,48)
room(.29,1.81)
save('work/effects.wav',-28)
