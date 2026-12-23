"""Original stereo score and foley at 24 kHz, driven by the sections and events in work/cues.json. Strings and foley from the Bhabhi series, bell and themes from Pishach."""
from common import *
C=cues();T=C['total'];N=round(T*R);rng=np.random.default_rng(4100+NUMBER)
pi=np.pi;tau=2*pi;sine=np.sin
music=np.zeros((N,2),'f');fx=np.zeros_like(music)
def secs(d):return np.arange(round(d*R),dtype='f')/R
def curve(t,x,y):return np.interp(t,x,y).astype('f')
def noise(t,lo,hi):
 x=signal.sosfilt(signal.butter(3,[lo,hi],'bandpass',fs=R,output='sos'),rng.normal(0,1,len(t))).astype('f');return x/max(rms(x),1e-8)
def env(t,r=.01,k=1):return np.minimum(1,t/r)*np.minimum(1,(t[-1]-t)/.017)*np.exp(-t*k)
def add(bus,at,x,amp,pan=0):
 l=round(at*R);lo=max(0,l);hi=min(N,l+len(x))
 if hi<=lo:return
 x=x[lo-l:hi-l];bus[lo:hi,0]+=amp*x*(1-pan*.71);bus[lo:hi,1]+=amp*x*(1+pan*.71)
def bow(at,d,f,amp,pan,rise=.41):
 t=secs(d);wave=0
 for v in [-.0052,.0047]:
  phase=tau*(t*f*(1+v)+.039*sine(tau*t*4.5)+.096*sine(tau*t*.55));wave=wave+sum(sine(phase*k+.08*k)/k**1.24 for k in range(1,9))
 add(music,at,(wave+.15*noise(t,f,min(5*f,9000)))*curve(t,[0,rise*d,d*.79,d],[0,1,.84,0]),amp,pan)
def pluck(at,f,amp,pan,decay=.97):
 t=secs(3.1)
 for j in range(1,8):add(music,at+j*.003,sine(tau*(f*j*(1+.00054*j*j)*t+.03*sine(27*t)))*env(t,.005,decay+.25*j),amp/j**.83,pan)
def flute(at,d,f,amp,pan):
 t=secs(d);phase=tau*(f*t+.012*f/5*sine(tau*5*t)*curve(t,[0,.3,d],[0,.3,1])/5)
 add(music,at,(sine(phase)+.24*sine(2*phase)+.09*sine(3*phase)+.05*noise(t,f*2,f*5))*curve(t,[0,.12,d*.7,d],[0,1,.8,0]),amp,pan)
# --- Foley. Each takes a time and a gain ---
def boom(at,g=1):
 t=secs(2.42);add(fx,at,(sine(tau*(47*t-3*t*t+3.3*(1-np.exp(-39*t))))+sine(tau*97*t)*.24)*env(t,.004,2.58),.15*g);add(fx,at,noise(t,92,425)*env(t,.002,8),.066*g)
def crack(at,g=1):
 pan=.34*sine(at*7)
 for i in range(6):
  t=secs(.195);f=rng.uniform(330,947);add(fx,at+.017*i+rng.uniform(0,.009),(.66*noise(t,535,4430)+sine(tau*f*t)+.6*sine(tau*f*2.25*t))*env(t,.0008,54),.115*g*(1-i*.12),pan)
 t=secs(.4);add(fx,at,sine(tau*(140*t-90*t*t))*env(t,.002,14),.11*g)
def sting(at,g=1):
 t=secs(1.7);shift=[.72,1.14,.86,1.42,1.24,.52,1.6][int(at*10)%7]
 for j,f in enumerate([310,622.2,659,883,1341,1537]):
  phase=tau*(t*f*shift+3.1*sine(t*4.6)+.26*sine(39*t)+1.41*(1-np.exp(-53*t)));add(music,at+.007*j,(sine(phase)+.25*sine(phase*2.012)+.13*noise(t,660,3921))*env(t,.012,1.75+shift*.76),.032*g,(-1)**j*.64)
 boom(at,1.15*g);t=secs(.79);add(fx,at-.79,noise(t,173,1765)*np.exp((t-.79)*6.3),.021*g,-.33)
def bells(at,g=1):
 pan=.4*sine(at*5)
 for j in range(5):
  t=secs(.68);f=rng.choice([1318,1756,2215,2352,2683]);add(fx,at+rng.uniform(0,.106),(.83*sine(tau*f*t)+.5*sine(tau*1.443*f*t)+.39*sine(tau*2.461*f*t))*env(t,.001,10+3*j),.0135*g,pan)
def foot(at,g=1):
 t=secs(.42);add(fx,at,(noise(t,80,382)*.52+noise(t,910,3020)*.12+sine(tau*(119*t-52*t*t)))*env(t,.004,19),.075*g,.24*sine(at*9))
def step(at,g=1):foot(at,1.15*g);bells(at,g)
def knock(at,g=1):
 t=secs(.61);x=(sine(tau*t*154)+.64*sine(tau*t*364)+.54*sine(tau*t*605)+.38*noise(t,180,1763))*env(t,.001,19)+(noise(t,90,890)*env(t,.0004,63)+sine(tau*238*t)*env(t,.002,23))*.9
 add(fx,at,x,.17*g,-.15);add(fx,at+.27,x,.032*g,.5)
def thud(at,g=1):
 t=secs(.7);add(fx,at,(sine(tau*(84*t-46*t*t))+.7*noise(t,60,420)+.2*noise(t,700,2600)*np.exp(-t*30))*env(t,.002,9),.17*g,.1)
def gust(at,g=1):
 t=secs(1.5);add(fx,at-.35,noise(t,190,1300)*curve(t,[0,.35,.5,1.5],[0,1,.55,0]),.052*g,-.2);t=secs(1.8);add(fx,at,noise(t,60,210)*env(t,.05,2),.05*g)
def match(at,g=1):t=secs(.5);add(fx,at,noise(t,1500,7000)*curve(t,[0,.04,.2,.5],[0,1,.3,0]),.03*g,.2)
def creak(at,g=1):
 t=secs(1.1);add(fx,at,(sine(tau*(190*t+17*sine(6*t)))+.43*noise(t,370,1574))*(.56+.42*sine(t*66))*env(t,.25,.92),.032*g,.28)
def stone(at,g=1):
 t=secs(1.7);add(fx,at,noise(t,90,900)*(.62+.38*sine(tau*11*t+3*sine(tau*2.3*t)))*curve(t,[0,.14,1.4,1.7],[0,1,.8,0]),.1*g,-.1);thud(at+1.55,1.2*g)
def splash(at,g=1):
 t=secs(.9);add(fx,at,noise(t,420,5200)*env(t,.008,6.5),.055*g,.1)
 for i in range(5):drip(at+.2+.16*i+rng.uniform(0,.08),.5*g)
def drip(at,g=1):
 t=secs(.3);f=rng.uniform(640,1080);x=sine(tau*(f*t+900*t*t))*env(t,.002,21);add(fx,at,x,.052*g,.3*sine(at*3));add(fx,at+.21,x,.02*g,-.4)
def bucket(at,g=1):
 for i,f in enumerate([410,873,1290,2110]):t=secs(.9);add(fx,at+i*.006,sine(tau*f*t)*env(t,.001,6+i*2),.06*g/(i+1),.2)
def rope(at,g=1):
 for i in range(5):creak(at+.42*i,.35*g)
def ting(at,g=1):
 for i,f in enumerate([2093,3136,4186.6,5587]):t=secs(1.9);add(fx,at+i*.002,sine(tau*f*t)*env(t,.001,2.6+i),.034*g/(i+1),.12)
def shatter(at,g=1):
 for i in range(16):t=secs(.4);f=rng.uniform(1900,6400);add(fx,at+abs(rng.normal(0,.13)),sine(tau*f*t)*env(t,.0006,17),.019*g,rng.uniform(-.7,.7))
def grab(at,g=1):
 t=secs(.25);add(fx,at,(noise(t,180,1294)+.45*noise(t,1723,4420))*env(t,.002,37),.13*g,.1)
def cloth(at,g=1):t=secs(.55);add(fx,at,(noise(t,560,3400)+.66*noise(t,85,300))*np.sin(pi*t/.55)**3,.02*g,.3*sine(at))
def tick(at,g=1):
 t=secs(.16);add(fx,at,(sine(tau*620*t)+.5*sine(tau*1480*t))*env(t,.001,38),.05*g);thud(at,.2*g)
def shift(at,g=1):t=secs(1.1);add(music,at-1,sum(sine(tau*f*(t+.4*t*t)) for f in (330,349,494))*curve(t,[0,.9,1,1.1],[0,.5,1,0]),.013*g,0)
def chain(at,g=1):
 for i in range(7):t=secs(.3);add(fx,at+.033*i+rng.uniform(0,.01),sine(tau*rng.uniform(1700,4300)*t)*env(t,.0007,23),.026*g,.2)
 for k in (.27,.36):t=secs(.1);add(fx,at+k,noise(t,900,5200)*env(t,.0006,60),.09*g)
def bolt(at,g=1):
 bucket(at,1.5*g);thud(at,1.3*g);t=secs(2.2);add(fx,at,sum(sine(tau*f*t) for f in (131,197,263))*env(t,.002,2.4),.035*g)
def pour(at,g=1):
 t=secs(1.7);x=noise(t,500,3600)*(.7+.3*sine(tau*17*t))*curve(t,[0,.1,1.5,1.7],[0,1,.8,0]);add(fx,at,x,.022*g);
 for i in range(11):t=secs(.12);f=620+45*i;add(fx,at+.13*i,sine(tau*(f*t+1500*t*t))*env(t,.002,36),.024*g)
def heart(at,g=1):
 for k,v in [(0,.075),(.179,.05)]:t=secs(.34);add(fx,at+k,sine(tau*(72*t-38*t*t))*env(t,.02,15),v*g)
def sob(at,g=1):
 for i in range(4):
  t=secs(.52-.05*i);f=curve(t,[0,.12,t[-1]],[430,560-20*i,370]);phase=tau*np.cumsum(f)/R;x=(sine(phase)+.42*sine(2*phase)+.5*noise(t,700,1900)*.4)*np.clip(np.sin(pi*t/t[-1]),0,1)**1.4;add(fx,at+.58*i,signal.sosfilt(signal.butter(2,1150,fs=R,output='sos'),x),.017*g,.45)
def breath(at,g=1):t=secs(.6);add(fx,at,(noise(t,465,991)+.48*noise(t,1250,3285))*np.sin(pi*t/.6)**2,.009*g,-.18)
def rise(at,g=1):
 d=1.7;t=secs(d)
 for j in range(4):add(music,at-d*.92,sine(tau*[430,490,363,530][int(at)%4]*((1+j*.018)*t+t*t*.51/d+.0005*sine(61*t)))*curve(t,[0,d*.78,d*.92,d],[0,.42,1,0]),.018*g,.68*(-1)**j)
def hush(at,g=1):pass
# --- The village: its bell, its people, its fires ---
def gong(at,f,d,amp,pan=0,cast=False):
 t=secs(d);x=0
 for k,(m,b) in enumerate(zip([.5,1,1.0019,1.193,1.504,2,2.655,3.025,4.1,5.418,6.72] if cast else [1,1.0018,2.008,3.92,5.37,7.1],[.74,1,.58,.36,.23,.55,.17,.15,.11,.09,.063] if cast else [1,.68,.4,.16,.117,.073])):x=x+b*sine(tau*f*m*t)*np.exp(-(3+.31*k)*t/d)
 add(fx,at,(x+.37*noise(t,260,5800)*np.exp(-130*t))*env(t,.0016,0),amp,pan)
def bell(at,g=1):
 """The temple bell, struck hard."""
 cloth(at-.28,1.3*g);gong(at,446,5.41,.092*g,-.14,True);gong(at+.041,222,6.86,.043*g,.39,True);gong(at+.095,444,4.75,.029*g,.28,True);thud(at,.8*g)
def soft(at,g=1):gong(at,446,2.9,.05*g,-.14,True);thud(at,.36*g)
def toll(at,g=1):gong(at,73.4,4.2,.05*g,0,True);boom(at,.8*g)
def clink(at,g=1):
 """Silver on a steel plate."""
 for i,(f,d) in enumerate([(1514,1.1),(2199,.8),(3360,.5)]):gong(at+.002*i,f,d,.026*g/(i+1),.2)
def growl(at,g=1):
 t=secs(1.43);add(fx,at,noise(t,83,306)*(.56+.23*sine(124*t)+.156*sine(47*t))*np.minimum(1,t*6)*np.exp(-1.84*t)*env(t,.02,0),.09*g,-.34)
def moan(at,g=1):
 t=secs(2.1);x=sum(sine(tau*39*h*t*(1-.03*t)+1.4*sine(t*5.3*h))/h for h in range(1,9))+.5*noise(t,60,240);add(fx,at,x*np.sin(pi*t/2.1)**1.3,.03*g,.15)
def crawl(at,g=1):
 """Hands and knees on earth, many of them."""
 for j in range(9):
  k=at+.14*j+rng.uniform(0,.05);t=secs(.13);p=(-1)**j*.5;add(fx,k,noise(t,240,2200)*env(t,.003,30),.034*g,p);t=secs(.2);add(fx,k,sine(tau*(74*t-60*t*t))*env(t,.003,20),.045*g,p)
def march(at,g=1):
 for j in range(6):thud(at+.36*j,.5*g);t=secs(.12);add(fx,at+.36*j,noise(t,293,2129)*env(t,.004,30),.02*g,(-1)**j*.4)
def snap(at,g=1):
 t=secs(.5);add(fx,at,noise(t,900,6200)*env(t,.0008,14),.06*g);crack(at,.9*g);boom(at,.6*g)
def strain(at,g=1):
 for i in range(4):creak(at+.3*i,(.35+.12*i)*g)
def flamelet(at,g=1):
 for j in range(26):
  t=secs(.05);add(fx,at+.09*j+rng.uniform(0,.06),noise(t,1900,8200)*env(t,.001,60),.02*g*rng.random(),.3)
 t=secs(2.4);add(fx,at,noise(t,240,1300)*curve(t,[0,.3,1.9,2.4],[0,1,.8,0]),.011*g,.2)
def ash(at,g=1):
 t=secs(3.2);add(fx,at,noise(t,200,1500)*(.6+.4*sine(5*t+2*sine(3*t)))*curve(t,[0,.4,2.2,3.2],[0,1,.7,0]),.034*g,.1);flamelet(at,1.4*g);moan(at+.1,1.2*g)
def birds(at,g=1):
 f=2350+170*(int(at*7)%7)
 for k in range(3):t=secs(.11);add(fx,at+k*.15,sine(tau*(f*t+260*np.sin(pi*t/.11)/20))*np.sin(pi*t/.11)**2,.011*g,.5*sine(at*3))
def laugh(at,g=1):
 for k in range(5):t=secs(.2);add(fx,at+.21*k,(sum(sine(tau*(88-5*k)*h*t)/h for h in range(1,8))+.4*noise(t,200,900))*np.sin(pi*t/.2)**1.2,.026*g*(1-.1*k),.15)
def theme(at,g=1):
 """Three falling notes: the village."""
 for j,f in enumerate([293.6,311,220]):pluck(at+[0,.62,1.5][j],f,.05*g,(-1)**j*.36);gong(at+.05+[0,.62,1.5][j],2*f,2.1,.009*g,(-1)**(j+1)*.3)
def lullaby(at,g=1):
 """Amma's song."""
 for i,f in enumerate([293.66,440,587.33,659.26,587.33,440]):pluck(at+.5*i,f,.046*g,(-1)**i*.4,1.1)
 flute(at+.1,2.8,587.33,.012*g,.2)
def home(at,g=1):
 for i,f in enumerate([587.33,739.99,880,739.99,587.33,440,587.33]):pluck(at+.42*i,f/2,.05*g,(-1)**i*.4,1.1);flute(at+.42*i,.7,f,.012*g,.15)
def bed():
 """Drones, strings and plucked motifs for each section."""
 marks=C['sections']+[[T,0,'']]
 for j,((at,f,mood),(end,*_)) in enumerate(zip(marks,marks[1:])):
  d=end-at+.5;t=secs(d);low={'warm':.4,'still':.45,'release':.45,'sad':.75}.get(mood,1)
  for m,v,pan in [(1,.019,-.11),(1.5,.011,.32),(2.01,.008,-.45),(4.235 if mood in('dread','tense') else 4,.004,.39)]:bow(at,d,f*m,v*low,pan,.22)
  add(fx,at,(noise(t,180,610)*.0029+noise(t,61,163)*.003)*curve(t,[0,min(.42,d/3),max(d*.6,d-.37),d],[0,1,.96,0]),1,(-1)**j*.22)
  if mood in('warm','release'):
   notes=[4,4.5,5.04,6,6.727,6,5.04,4.5,6,8,6.727,6];gap=.62 if mood=='warm' else .84
   for i in range(int(d/gap)):pluck(at+.15+i*gap,f*notes[(i*5+j)%12 if i%4 else 0],.027,(-1)**i*.45,1.25)
   for i in range(int(d/2.5)):flute(at+.3+i*2.5,2.3,f*[8,6.727,6,9.08][(i+j)%4],.019 if mood=='release' else .013,.2)
   for m in (2,3,5.04):bow(at,d,f*m,.0055,(-1)**int(m)*.5,.3)
  elif mood=='sad':
   for i in range(int(d/1.35)):pluck(at+.2+i*1.35,f*[4,4.757,6,5.34][i%4],.024,(-1)**i*.4,.8)
   for m in (2.0,2.378,3):bow(at,d,f*m,.0062,(-1)**int(m*2)*.6,.35)
  else:
   for i in range(4):
    t2=secs(2.2);fr=f*[4,4.239,3,2][i];add(music,at+.19+i*d*.21,sum(sine(tau*fr*v*t2)*env(t2,.008,k) for v,k in [(1,2.6),(2,4),(3.13,6)])*.55,.016,(-1)**i*.39)
   if mood=='dread':
    for i in range(3):bow(at+d*.2,d*.78,f*4*[1,1.059,2.017][i],.0068,(-1)**i*.75,.77)
   if mood=='chase':
    for i in range(int(d/.36)):
     k=at+.1+i*.36;t2=secs(.4);add(music,k,sine(tau*((67 if i%2 else 53)*t2+2.4*(1-np.exp(-35*t2))))*env(t2,.003,9),.085 if i%4==0 else .048,(-1)**i*.2);pluck(k,f*[2,2,2.119,1.5,1.414,1.5,1.888,1.5][i%8],.016,(-1)**i*.5,2.4)
    for i in range(3):bow(at+.1,d,f*2*[1,1.059,1.5][i],.0072,(-1)**i*.6,.3)
   if mood=='tense':
    for i in range(int(d/1.08)):heart(at+.3+i*1.08,.62)
def hall(bus,delay,rt,wet):
 for j in range(2):
  t=secs(rt);ir=rng.normal(0,1,len(t))*np.exp(-6*t/rt);ir[:round(R*delay)]=0
  ir=signal.sosfilt(signal.butter(2,3400,fs=R,output='sos'),ir);bus[:,j]+=wet*signal.oaconvolve(bus[:,j],(ir/np.linalg.norm(ir)).astype('f'))[:N]
def main():
 bed()
 for kind,at,g in C['sounds']:globals()[kind](at,g)
 gain=np.ones(N,'f');t=secs(T)[:N]
 for a,b,v in C['quiet']:gain*=curve(t,[0,max(0,a-.3),a,b,b+.12,T+1],[1,1,v,v,1,1])
 music[:]*=gain[:,None]
 hall(fx,.032,1.32,.29);hall(music,.045,2.7,.34)
 write('effects',fx);write('score',music);print('score',T,'effects',round(rms(fx),4),'music',round(rms(music),4))
if __name__=='__main__':main()
