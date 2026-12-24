"""Music and effects for the added lines, played by the shared score in Pishach/Series/score.py from this part's work/cues.json."""
from common import *
import importlib.util
spec=importlib.util.spec_from_file_location('shared_score',ROOT/'Pishach'/'Series'/'score.py');shared=importlib.util.module_from_spec(spec);spec.loader.exec_module(shared)
sine,tau=np.sin,2*np.pi
def crow(at,g=1):
 """A rooster: three short calls, then the long one that falls away."""
 for d,wait,points,loud in [(.17,0,[430,640,560],.7),(.15,.23,[600,760,690],.8),(.24,.42,[640,880,820],.95),(.98,.7,[700,985,930,860,520],1)]:
  t=shared.secs(d);f=np.interp(t,np.linspace(0,d,len(points)),points);phase=tau*np.cumsum(f)/R+.35*sine(tau*31*t)
  x=sum(sine(phase*k)*np.exp(-((f*k-1750)/1300)**2) for k in range(1,9))+.16*shared.noise(t,900,4200);shape=shared.curve(t,[0,.03,d*.7,d],[0,1,.8,0])
  shared.add(shared.fx,at+wait,x*shape,.047*g*loud,.25);shared.add(shared.fx,at+wait+.19,x*shape,.012*g*loud,-.5)
shared.crow=crow
shared.main()
