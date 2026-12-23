"""Pitch direction for every cue, and the shifted voices of the cast. Runs on Python 3.11 with the local Praat build."""
from pathlib import Path
import sys,json,runpy
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'Pishach/Signoff/.tools'))
import numpy as np,parselmouth as pm
from parselmouth.praat import call
W=Path('work');R=24000;PLAN=runpy.run_path('plan.py');GIVEN=PLAN.get('CONTOUR',{});AFTER=PLAN.get('AFTER',{}) # Cue: share of the line the boy says before the other voice begins.
# formant ratio, semitones, pitch range
CAST={'chief':(.85,-4,1.2),'nana':(.93,-1.7,1.12),'papa':(.955,-1,1.1),'boy':(1.045,1.3,1.12)}
def contour(n,text,who):
 """Semitones at equal time anchors. Questions rise, orders push, the chief falls slowly."""
 if n in GIVEN:return GIVEN[n]
 k=.5*np.sin(n*2.3)
 if who=='chief':return [.6,.2+k,-.5,-1.3] if text[-1]!='?' else [.6,0,-.6+k,.3,1.1]
 if who=='ma':return [.3,1+k,.2,.9,-1.2] if text[-1]!='?' else [.2,.8,-.4+k,.5,1.8]
 if text[-1]=='?':return [.2,.7+k,-.5,.4,1.7]
 if text[-1]=='!':return [1.8,1.2+k,2.2,.6]
 return [-.3+k,.8,.3-k,-.5,-1.9]
def main():
 x=pm.Sound(str(W/'narration.wav')).values[0].copy()
 for row in json.loads((W/'timing.json').read_text(encoding='utf8')):
  if row.get('natural'):continue
  a,b=round(row['at']*R),round(row['end']*R);y=x[a:b].copy();snd=pm.Sound(y,sampling_frequency=R)
  who=row['voice'];woman=who=='ma'
  man=call(snd,'To Manipulation',.008,72,400 if woman else 285);tier=call(man,'Extract pitch tier')
  points=[(call(tier,'Get time from index',i),call(tier,'Get value at index',i)) for i in range(1,call(tier,'Get number of points')+1)]
  if points:
   call(tier,'Remove points between',0,30);curve=contour(row['id'],row['text'],who);base=CAST.get(who,(1,0,1))[1]
   for t,p in points:call(tier,'Add point',t,p*2**((base+np.interp(t*R/len(y),np.linspace(0,1,len(curve)),curve))/12))
   call([tier,man],'Replace pitch tier');z=call(man,'Get resynthesis (overlap-add)')
   if who in CAST:
    formant,_,spread=CAST[who];z=call(z,'Change gender',72,300,formant,0,spread,1)
   z=z.values[0][:b-a];z=np.pad(z,(0,b-a-len(z)))
   z=z*(np.sqrt(np.mean(y*y))/max(1e-6,np.sqrt(np.mean(z*z))));z=z if who in CAST else z*.92+.08*y
   if row['id'] in AFTER:
    e=np.convolve(y*y,np.ones(960)/960,'same');m=round(AFTER[row['id']]*len(y));lo=max(0,m-4800);k=lo+int(np.argmin(e[lo:m+4800]));w=np.clip((np.arange(len(y))-k)/240,0,1);z=y*(1-w)+z*w;print('voice changes in cue',row['id'],'at',round(k/R,2),'s')
   x[a:b]=z
 pm.Sound(np.clip(x,-.98,.98),sampling_frequency=R).save(str(W/'performance.wav'),'WAV')
 print('performance',round(len(x)/R,2))
main()
