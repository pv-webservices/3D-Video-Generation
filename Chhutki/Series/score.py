"""Music and foley. The instruments are the Pishach series score; this file adds the sounds of the well."""
import importlib.util
import common
from common import *
spec=importlib.util.spec_from_file_location('series_score',ROOT/'Pishach/Series/score.py')
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
secs,env,add,noise,curve=s.secs,s.env,s.add,s.noise,s.curve;tau=2*np.pi
def cry(at,g,base,pan,old=False):
 """A newborn's cry: three falling breaths through two vowel resonances."""
 for k,(lag,d) in enumerate([(0,.42),(.5,.36),(.92,.5)]):
  t=secs(d);f=base*curve(t,[0,.09,d*.6,d],[.82,1.12,1.03,.74])*(1+.018*np.sin(tau*(6.3+k)*t));ph=tau*np.cumsum(f)/R
  x=sum(np.sin(h*ph)/h**.8 for h in range(1,9))
  y=sum(v*signal.sosfilt(signal.butter(2,b,'bandpass',fs=R,output='sos'),x) for b,v in [([700,1300],1),([1700,2900],.7),([3200,4300],.25)])
  if old:y=signal.sosfilt(signal.butter(2,1500,fs=R,output='sos'),y)*(.75+.25*np.sin(tau*3*t))
  y=y+.05*noise(t,1500,5200);y=y*np.clip(np.sin(np.pi*t/d),0,1)**.6
  add(s.fx,at+lag,y/max(abs(y)),.085*g,pan);add(s.fx,at+lag+.13,y/max(abs(y)),.022*g,-pan)
def wail(at,g=1):cry(at,g,455,.1)
def wail2(at,g=1):cry(at,g,520,-.45)
def wail3(at,g=1):cry(at,g,400,.5)
def wail4(at,g=1):cry(at,1.1*g,362,0,True)
def hic(at,g=1):
 t=secs(.13);ph=tau*np.cumsum(curve(t,[0,.05,.13],[430,860,1010]))/R
 add(s.fx,at,(np.sin(ph)+.45*np.sin(2*ph)+.12*noise(t,900,3000))*env(t,.006,14),.17*g,.05);s.tick(at+.1,.25*g)
def giggle(at,g=1):
 for k in range(5):
  t=secs(.11);ph=tau*np.cumsum(curve(t,[0,.04,.11],[520+35*k,760+30*k,600]))/R
  add(s.fx,at+.17*k,(np.sin(ph)+.4*np.sin(2*ph)+.15*np.sin(3*ph))*np.sin(np.pi*t/.11),.06*g,.1)
def tug(at,g=1):
 """The rope snaps taut against the beam."""
 t=secs(.5);add(s.fx,at,np.sin(tau*(118*t-40*t*t))*env(t,.002,10)+.5*noise(t,240,1500)*env(t,.001,34),.17*g,-.05);s.creak(at+.02,.7*g)
def shriek(at,g=1):
 t=secs(1.25);ph=tau*np.cumsum(curve(t,[0,.12,.8,1.25],[620,1480,1130,420])*(1+.05*np.sin(tau*31*t)))/R
 x=sum(np.sin(h*ph)/h for h in range(1,6))+.6*noise(t,900,5200);add(s.fx,at,x*curve(t,[0,.05,.7,1.25],[0,1,.7,0]),.045*g,.1)
for f in (wail,wail2,wail3,wail4,hic,giggle,tug,shriek):setattr(s,f.__name__,f)
s.main()
