"""Direct the local cast with a small pitch contour that follows each emotional turn."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path('../../Pishach/Signoff/.tools').resolve()))
import parselmouth as pm
from parselmouth.praat import call
import numpy as np
w=Path('work')
x=pm.Sound(str(w/'narration.wav')).values[0].copy()
R=24000
# Semitones at equally spaced time anchors. Keep the recorded accents between them.
shape={1:[-1,1,-1,-2],2:[0,1,-1,1,0,-2],3:[-1,1,0,-2,-3],4:[-.4,0,.5,-.7],5:[-.5,.3,0,-.5],6:[0,.6,1,-1,-1.8],7:[1,.1,-.7,-1,.3,1.4],8:[-.5,0,.4,1,-.6,-1.6],9:[-.1,.7,.5,-.9,-2],10:[.7,1,-.4,-.7,-1.5],11:[2.4,1.3,1.7,.55],12:[1.1,.3,-1,.6,1.2,-1.6],13:[0,.9,0,-1],14:[-.6,-1.3,-1.9],15:[-.7,1,1,.3,1.2,.4,-1],16:[2,1,1.4,.1,1.1,.6],17:[3,1.3,2.4,1,3,1.7],18:[-.2,-1.5,-.7,-1.9],19:[.8,.1,1.8,1.4],20:[0,-1,.1,-.8,-.3,-1.1,-1.4],21:[1,1,.5,1.2,2.1],22:[0,-1,.1,-2],23:[-.6,-.3,-1.4,-2],24:[.2,.8,.1,-1],25:[-.1,.2,-.1,-1,-1.2],26:[-.5,-.1,-1,1.1,.6,-1.6],27:[.6,.2,-.7],28:[-.1,.6,1,-1.1],29:[0,1.8,-1,0,-2.8]}
for item in json.loads((w/'timing.json').read_text()):
 n=item['id'];a,b=[round(item[k]*R) for k in ['at','end']]
 y=x[a:b].copy()
 snd=pm.Sound(y,sampling_frequency=R)
 upper=400 if item['voice'].startswith('hf') else 285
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
pm.Sound(x,sampling_frequency=R).save(str(w/'performance.wav'),'WAV')
