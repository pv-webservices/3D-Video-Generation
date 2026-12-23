"""The last glass. Music, location sounds and scare accents, 24 kHz stereo."""
from direction import R,N,write,rms,wav,W,signal,np
from scipy.ndimage import gaussian_filter1d
rng=np.random.default_rng(2721)
pi=np.pi
tau=2*pi
sine=np.sin
def secs(d):return np.arange(round(d*R),dtype='f')/R
def curve(t,x,y):return np.interp(t,x,y).astype('f')
def filtered(t,lo,hi):
 x=signal.sosfilt(signal.butter(3,[lo,hi],'bandpass',fs=R,output='sos'),rng.normal(0,1,len(t))).astype('f')
 return x/max(rms(x),1e-8)
def env(t,r=.01,k=1):
 return np.minimum(1,t/r)*np.minimum(1,(t[-1]-t)/.017)*np.exp(-t*k)
def add(buff,at,x,amp,pan=0):
 l=round(at*R);lo=max(0,l);hi=min(N,l+len(x))
 if hi<=lo:return
 x=x[lo-l:hi-l]
 buff[lo:hi,0]+=amp*x*(1-pan*.71)
 buff[lo:hi,1]+=amp*x*(1+pan*.71)
music=np.zeros((N,2),'f');fx=np.zeros_like(music)
def bow(at,d,f,amp,pan,rise=.41):
 t=secs(d)
 wave=0
 for v in [-.0052,.0047]:
  phase=tau*(t*f*(1+v)+.039*sine(tau*t*4.5)+.096*sine(tau*t*.55))
  wave=wave+sum(sine(phase*k+.08*k)/k**1.24 for k in range(1,9))
 wave+=.15*filtered(t,f,5*f)
 add(music,at,wave*curve(t,[0,rise*d,d*.79,d],[0,1,.84,0]),amp,pan)
for j,(start,end,f) in enumerate([(0,7.8,73.42),(7.3,16.2,69.3),(15.7,25.9,73.42),(25.8,35.6,65.4),(35,43.7,73.42),(43.3,50.3,77.78),(49.5,56.9,65.4),(56.1,62.7,73.42),(62.4,69.9,69.3),(70.4,76.8,73.42),(76,81.3,77.78),(81.3,88.75,73.42)]):
 d=end-start
 for m,v,pan in [(1,.019,-.11),(1.5,.011,.32),(2.01,.008,-.45),(4.235,.004,.39)]:
  bow(start,d,f*m,v,pan,.22)
 for i in range(4):
  t=secs(2.2);fr=f*[4,4.239,3,2][i]
  x=sum(sine(tau*fr*v*t)*env(t,.008,k) for v,k in [(1,2.6),(2,4),(3.13,6)])*.55
  add(music,start+.19+i*d*.21,x,.017 if j%2 else .011,(-1)**i*.39)
 # wind through the courtyard and the hollow wood of the room
 t=secs(d)
 add(fx,start,(filtered(t,180,610)*.0029+filtered(t,61,163)*.003)*curve(t,[0,.42,d-.37,d],[0,1,.96,0]),1,(-1)**j*.22)
def boom(at,level=.15):
 t=secs(2.42)
 x=sine(tau*(47*t-3*t*t+3.3*(1-np.exp(-39*t))))+sine(tau*97*t)*.24
 add(fx,at,x*env(t,.004,2.58),level)
 add(fx,at,filtered(t,92,425)*env(t,.002,8),level*.44)
def crack(at,amp=.085,pan=.1):
 for i in range(4):
  t=secs(.195);f=rng.uniform(330,947)
  add(fx,at+.012*i+rng.uniform(0,.008),(.66*filtered(t,535,4430)+sine(tau*f*t)+.6*sine(tau*f*2.25*t))*env(t,.0008,54),amp*(1-i*.152),pan)
def stinger(at,level=1,d=1.7):
 t=secs(d)
 shift={6.64:1.14,14.65:1.54,24.82:1.24,42.53:.72,60.91:1.88,72.825:.47,79.24:1.42,84.12:.52,88.03:.68}.get(at,.856)
 for j,f in enumerate([310,622.2,659,883,1341,1537]):
  f*=shift
  phase=tau*(t*f+3.1*sine(t*4.6)+.26*sine(39*t)+1.41*(1-np.exp(-53*t)))
  x=sine(phase)+.25*sine(phase*2.012)+.13*filtered(t,660,3921)
  add(music,at+.007*j,x*env(t,.012,1.75+shift*.76),.032*level if level>.7 else .012*level,(-1)**j*.64)
 boom(at,.172*level)
 t=secs(.79)
 add(fx,at-.79,filtered(t,173,1765)*np.exp((t-.79)*6.3),.021*level,-.33)
for at,v in [(.062,.27),(6.64,1.15),(14.65,.78),(16.5,.15),(24.82,.83),(26.1,.53),(35.39,.71),(42.53,1),(60.91,1.07),(65.2,.57),(72.825,.86),(79.24,1.07),(84.12,1.21),(88.03,.84)]:stinger(at,v)
for at,d,f in [(3.9,2.79,277),(12.11,3.27,367),(19.72,5.25,233),(28.8,2.9,197),(37,5.74,311),(53.63,6.61,139),(65.5,4.49,220),(74.6,4.68,370),(81.39,2.48,294),(86.21,1.91,196)]:
 for i in range(3):bow(at,d,f*[1,1.059,2.017][i],.008,(-1)**i*.75,.772)
def bells(at,amp,pan):
 for j in range(5):
  t=secs(.68);f=rng.choice([1318,1756,2215,2352,2683])
  add(fx,at+rng.uniform(0,.106),(.83*sine(tau*f*t)+.5*sine(tau*1.443*f*t)+.39*sine(tau*2.461*f*t))*env(t,.001,10+3*j),amp,pan)
def step(at,v,pan):
 t=secs(.42)
 add(fx,at,(filtered(t,80,382)*.52+filtered(t,910,3020)*.12+sine(tau*(119*t-52*t*t)))*env(t,.004,19),v,pan)
for i,at in enumerate([2.16,2.86,3.54,4.18,36.1,36.75,37.4,38.04,38.69,39.34,40.,40.65,41.3,41.95,42.6,43.25]):
 p=.34*(-1)**i
 step(at,.089,p);bells(at,.011 if i%3 else .015,p)
 if at>=36:crack(at+.007,.058 if at<39 else .091,-p)
for i,at in enumerate([7.89,8.45,9.01,9.57,10.13,43.73,44.01,44.29,44.53,44.79,45.04,45.33,45.65]):step(at,.066,.24*(-1)**i)
for at in [32.16,32.4,32.71,69.1,84.06]:bells(at,.013,.19)
for at in [6.55,14.65,42.59,60.93]:crack(at,.09)
for j in range(13):bells(60.96+rng.uniform(.001,.43),.0081,rng.uniform(-.71,.71))
for i,at in enumerate([72.205,72.48,72.825]):
 t=secs(.61)
 add(fx,at,(sine(tau*t*154)+.64*sine(tau*t*364)+.54*sine(tau*t*605)+.38*filtered(t,180,1763))*env(t,.001,19),[.139,.157,.207][i],-.136)
t=secs(1.41)
add(fx,73,(sine(tau*(190*t+17*sine(6*t)))+.43*filtered(t,370,1574))*(.56+.42*sine(t*66))*env(t,.25,.92),.027,.28)
for at in [1.2,2.25,3.31,4.47,5.41,13.95,14.76,19.45,25.48,28.64,29.36,30.08,30.78,31.51,34.61,35.18,46.63,49.57,54.93,55.65,56.42,64.91,81.22,82.14,82.94,84.02,84.83,85.59]:
 for k,v in [(.0,.055),(.179,.037)]:
  t=secs(.34);add(fx,at+k,sine(tau*(72*t-38*t*t))*env(t,.02,15),v)
for at in [.016,1.41,4.13,12.51,28.72,30.68,43.37,44.37,45.31,46.57,49.45,52.76,55.19,80.87,83.38,85.22]:
 t=secs(.53)
 add(fx,at,(filtered(t,465,991)+.48*filtered(t,1250,3285))*np.sin(pi*t/.53)**2,.0039,-.18)
# Razor-like rising strings, a hinge catch, china and dry wood. Leave air after the question.
for at,d,pitch in [(5.38,1.4,490),(13.56,1.10,536),(23.4,1.86,363),(35.49,1.03,669),(40.19,2.61,430),(59.24,1.67,530),(77.66,1.98,321),(82.64,1.19,696)]:
 t=secs(d)
 for j in range(4):
  x=sine(tau*pitch*((1+j*.018)*t+t*t*.51/d+.0005*sine(61*t)))
  add(music,at,x*curve(t,[0,d*.78,d*.92,d],[0,.42,1,0]),.017,.68*(-1)**j)
for j,at in enumerate([72.205,72.48,72.825]):
 t=secs(.51)
 x=filtered(t,90,890)*env(t,.0004,63)+sine(tau*238*t)*env(t,.002,23)
 add(fx,at,x,.161+.021*j,-.16);add(fx,at+.27,x,.034,.54)
for at in [33.57,33.97,34.35]:
 t=secs(.21);add(fx,at,sine(tau*(572*t+1256*t*t))*env(t,.004,32),.067,.13)
t=secs(.25);add(fx,84.12,(filtered(t,180,1294)+.45*filtered(t,1723,4420))*env(t,.002,37),.145,.24)
# Make the final question close and dry before the hand hits.
ts=secs(N/R)
bed=curve(ts,[0,.34,5.9,6.62,7.2,8.4,14.2,15.4,17.3,24.8,29,31.1,35.4,42.63,43.7,48.8,50.2,53.2,59.8,60.3,63.1,68.9,70,72.12,72.79,76.8,79.4,81,82.5,83.8,84.9,85.5,87.6,88.31,88.74],[.7,1,.54,1.45,1.15,.67,.75,1.24,.61,1.05,.61,.89,1.06,1.34,.68,.92,.36,.61,.83,1.26,.73,.8,.18,.28,1.38,.54,.96,.1,.19,1.33,.64,.33,.23,1.09,0])
music*=bed[:,None]
# Early reflections and a diffuse tail, with slightly different delays at each ear.
def hall(bus,delay,rt,wet):
 for j in range(2):
  t=secs(rt);ir=rng.normal(0,1,len(t))*np.exp(-6*t/rt)
  ir[:round(R*delay)]=0
  ir=signal.sosfilt(signal.butter(2,3400,fs=R,output='sos'),ir)
  ir=ir/np.linalg.norm(ir)
  bus[:,j]+=wet*signal.oaconvolve(bus[:,j],ir.astype('f'))[:N]
# The stove, cloth and isolated plucked sympathetic strings near the door.
for i,t0 in enumerate([10.35,17.16,19.29,28.37,31.15,37.48,45.39,49.79,52.64,56.02,62.34,68.61,73.2,84.0]):
 t=secs(.31)
 add(fx,t0,(filtered(t,560,3400)+.66*filtered(t,85,300))*np.sin(pi*t/.31)**3,.012 if i%4 else .022,(-1)**i*.46)
for at,f in [(9.4,196),(11.3,207.65),(13.38,146.83),(27.15,196),(51.2,196),(54.85,207.65),(58.47,146.83),(68.96,98),(74.35,196),(77.57,207.65),(84.55,146.83)]:
 t=secs(3.3)
 for j in range(1,8):
  note=sine(tau*(f*j*(1+.00054*j*j)*t+.03*sine(27*t)))
  add(music,at+j*.003,note*env(t,.005,.97+.25*j),.029/j**.83,(-1)**j*.55)
# Vessel hits the tile after 0.43 seconds of free fall.
t=secs(.95)
for i,f in enumerate([352,733,1171,1782]):
 add(fx,43.56+i*.004,sine(tau*f*t)*env(t,.001,5+i*2),.071/(i+1),-.31)
add(fx,43.58,filtered(t,473,4701)*env(t,.053,6.3),.047,-.27)
hall(fx,.032,1.32,.29);hall(music,.045,2.7,.34)
write('effects',fx);write('score',music)
