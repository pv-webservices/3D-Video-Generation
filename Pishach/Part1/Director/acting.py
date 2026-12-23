"""Direct the local cast with a small pitch contour that follows each emotional turn."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path('../../Signoff/.tools').resolve()))
import parselmouth as pm
from parselmouth.praat import call
import numpy as np
w=Path('work')
x=pm.Sound(str(w/'actor.wav')).values[0].copy()
R=24000
# Semitones at equally spaced time anchors. Keep the recorded accents between them.
shape={202:[-1,-.8,-2,-1,-2.8],213:[1.6,4.3,3.4,-.7],15:[2,2.7,1.2,3.6,1.8,1],27:[.6,1.5,-.3,-.8,-1,1.1,-2.8],8:[-2.3,-1.5,-2.8],212:[-1.3,-2.5,-3],19:[1,1.4,1.1,-1],20:[.3,.7,-.2,-1],23:[.7,-.4,1.4,1,1.2,-.3]}
for item in json.loads((w/'timing.json').read_text()):
 n=item['id'];a,b=[round(item[k]*R) for k in ['at','end']]
 if n not in shape:continue
 y=x[a:b].copy()
 snd=pm.Sound(y,sampling_frequency=R)
 upper=400 if n in [202,213,15,27] else 285
 man=call(snd,'To Manipulation',.008,72,upper)
 pitch=call(man,'Extract pitch tier')
 points=call(pitch,'Get number of points')
 orig=[(call(pitch,'Get time from index',i),call(pitch,'Get value at index',i)) for i in range(1,points+1)]
 if not orig:continue
 call(pitch,'Remove points between',0,10)
 for t,p in orig:
  curve=shape[n]
  amt=np.interp(t*R/len(y),np.linspace(0,1,len(curve)),curve)
  call(pitch,'Add point',t,p*2**(amt/12))
 call([pitch,man],'Replace pitch tier')
 z=call(man,'Get resynthesis (overlap-add)').values[0]
 x[a:b]=z[:b-a]*.91+.09*y
pm.Sound(x,sampling_frequency=R).save(str(w/'cast.wav'),'WAV')
