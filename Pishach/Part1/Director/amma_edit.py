"""Edit the four existing dry Amma recordings once, before the stereo mix. py -3.11"""
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path('../../Signoff/.tools').resolve()))
import parselmouth as pm
from parselmouth.praat import call
import numpy as np
D=Path('work/Amma')
D.mkdir(exist_ok=True)
R=24000
# Trim, time to retain, then source-second anchors for pitch (semitones), duration and level (dB).
# Slow the vowel that takes the stress and let closures and releases run in real time.
edits={
202:(.52,2.1,1.35,[
(0,-3,.87,-1),(.10,-3,.8,0),(.26,-3.8,.72,-2),(.35,-2,.86,-1),(.44,-.4,.9,1),(.56,-1,.85,1),(.67,-.4,.88,0),(.81,1.4,.88,2),(.94,1,.82,2),(1.05,.3,.9,2),(1.16,-.3,.9,1),(1.28,1,.93,2),(1.42,1.7,1,-2),(1.58,0,1,-3)]),
213:(0,.56,.66,[
(0,2,.98,0),(.045,5,1,1),(.084,7,1.35,1.6),(.136,8,1.45,1.2),(.195,7.5,1.5,1),(.235,7,1.35,1.8),(.29,5.3,1,3),(.34,2,.9,6),(.42,1,.95,6),(.56,0,1,0)]),
15:(.48,2.2,1.435,[
(0,1,.85,1),(.08,2,.8,1),(.17,2.2,.79,1),(.27,1.5,.8,0),(.36,1,.77,0),(.52,.2,.71,-2),(.61,.45,.8,1),(.72,1,.78,2),(.82,1.2,.7,0),(.9,2.65,.91,3),(.99,4.25,1.04,4),(1.08,3.8,.93,4),(1.17,3.2,.83,3),(1.26,3.6,.89,4),(1.35,4.1,.86,5),(1.43,5.3,.95,5),(1.53,5.1,.95,4),(1.72,2,1,0)]),
27:(.48,2.2,1.96,[
(0,-1,1,0),(.10,-2,1.16,-1),(.22,-1,1.23,0),(.32,-.8,1,0),(.39,-1.5,1.27,1),(.49,-2.5,1.25,0),(.53,-2.3,1.08,-2),(.61,-1.9,1.05,0),(.74,-1,1.16,1),(.85,-.8,1,0),(.92,.5,1,2),(1.03,.6,1.07,1),(1.13,-.8,1,1),(1.21,-.7,1,1),(1.28,.8,1.02,3),(1.35,3,1.13,4),(1.42,5.5,1.33,5),(1.49,6.2,1.35,4),(1.59,5.8,1.04,0),(1.72,3,1,-1)])
}
version=sys.argv[1]
if version!='A':
 edits[202]=(.52,2.1,1.335,[
 (0,-4,1,-1),(.12,-4,.94,-1),(.21,-5,.64,-4),(.29,-4,.64,-4),(.4,-2,.78,-2),(.53,-1,.91,2),(.65,-1,.99,0),(.8,1,.78,3),(.97,-.6,.76,2),(1.08,0,.88,1),(1.23,.5,.94,3),(1.45,2,1,-2),(1.58,1,1,-5)])
 edits[213]=(0,.56,.72,[
 (0,5,.91,1),(.038,7,.94,1),(.08,11,1.55,1.6),(.13,12.5,1.8,1.9),(.18,12.7,1.75,2.4),(.21,12.45,1.74,4.5),(.24,11.7,1.51,5.4),(.278,9.2,1.1,6.3),(.32,6,.83,6.8),(.41,1,.85,7),(.56,0,.85,2)])
 edits[15]=(.48,2.2,1.446,[
 (0,2.3,.85,2),(.09,3.5,.82,2),(.18,4,.84,1.4),(.29,3.1,.73,0),(.36,2.1,.78,0),(.5,1,.66,-2),(.62,1,.65,1),(.7,1.7,.57,-.7),(.81,1.8,.76,1),(.9,3.5,.88,3),(.98,6.8,1,4.5),(1.08,6.2,.91,5),(1.18,6.1,.86,5.5),(1.28,5.4,.9,4),(1.37,7,.85,6),(1.43,8.4,1.04,7),(1.51,9.3,1,7),(1.62,8,.97,2),(1.72,6,1,0)])
 edits[27]=(.48,2.2,2.062,[
 (0,-1,1,-1),(.12,-1.5,1,-1),(.17,-1.1,1.17,-1),(.24,.4,1.22,0),(.33,-1,1.05,0),(.38,-1.8,1.27,1),(.46,-3.9,1.48,-1),(.54,-4,1.14,-1),(.65,-2,1.06,1),(.74,.3,1.28,2),(.85,0,1,2),(.94,.5,.94,3),(1.08,.9,1.01,4),(1.15,.8,1,3),(1.25,.3,.96,1),(1.33,3.6,1.09,3),(1.41,8.8,1.41,5.5),(1.47,8.8,1.32,5),(1.51,6.7,1.24,3),(1.58,5.5,1.07,1),(1.72,3,1,0)])
for row in json.loads(Path('../work/female-cues.json').read_text(encoding='utf8')):
 n=row['cue']
 a,b,dur,points=edits[n]
 path=Path('../../../voice/takes')/row['take']
 snd=pm.Sound(str(path))
 y=snd.values[0,round(R*a):round(R*b)].copy()
 t,p,d,g=np.array(points).T
 if version=='D':
  if n==15:
   dur=1.365
   p+=np.interp(t,[0,.3,.76,.96,1.25,1.41,1.5,1.72],[0,.4,.5,1.5,.6,1.8,2,0])
   g+=np.interp(t,[0,.21,.66,.88,1.12,1.39,1.48,1.7],[0,1,-.4,.8,0,1.7,2,0])
  if n==202:
   dur=1.285
   g+=np.interp(t,[0,.17,.3,.52,.7,.88,1.07,1.45],[0,-1,-.7,.9,.7,1,0,-1])
  if n==213:
   g+=np.interp(t,[0,.04,.1,.17,.22,.29,.32,.56],[0,0,.2,2,2.3,1.8,0,0])
 if n==213 and version not in ('A','B'):
  p*=.84
 y*=10**(np.interp(np.arange(len(y))/R,t,g)/20)
 s=pm.Sound(y,sampling_frequency=R)
 m=call(s,'To Manipulation',.006,93,365)
 f=call(m,'Extract pitch tier')
 orig=[(call(f,'Get time from index',i),call(f,'Get value at index',i)) for i in range(1,call(f,'Get number of points')+1)]
 call(f,'Remove points between',0,10)
 for tm,hz in orig:
  call(f,'Add point',tm,hz*2**(np.interp(tm,t,p)/12))
 call([f,m],'Replace pitch tier')
 z=call(m,'Extract duration tier')
 for tm,dt in zip(t,d*dur/np.trapezoid(d,t)):
  call(z,'Add point',tm,dt)
 call([z,m],'Replace duration tier')
 out=call(m,'Get resynthesis (overlap-add)').values[0].copy()
 if n==27:
  # A small, unvoiced gap after the address, before the onset of bh.
  k=round(R*np.trapezoid(d[t<=.53],t[t<=.53])*dur/np.trapezoid(d,t))
  k+=np.argmin(np.convolve(out**2,np.ones(192),'same')[k-650:k+900])-650
  if version not in ('A','B'):
   k=round(.785*R)
   # Fade the sustained end of 'ta' before the closure of 'bh'.
   out[round(.575*R):k]*=np.linspace(1,0,k-round(.575*R))**1.25
  out[k-144:k]*=np.linspace(1,0,144)
  out[k:k+120]*=np.linspace(0,1,120)
  out=np.r_[out[:k],np.zeros(round(.274*R)),out[k:]]
 out*=.9/abs(out).max()
 print(n,len(out)/R)
 pm.Sound(out,sampling_frequency=R).save(str(D/f'{version}-{n}.wav'),'WAV')

