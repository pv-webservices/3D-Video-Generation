"""Reshape the voice take using Praat PSOLA, keeping consonants intact.
Run with Python 3.11 and the project-local tools in .tools. Only required to regenerate masters.
"""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'.tools'))
import numpy as np
import parselmouth as pm
from parselmouth.praat import call
source=pm.Sound(str(here.parent/'Part1/work/30-92c37378fb.wav'))
R=24000
def perform(n,mode=0):
    # Contours start in the narrator's register. Lose pitch on "tak",
    # suspend "palak", accent "mat", and taper down through the last vowel.
    control=[(0,125),(.10,145),(.16,120),(.30,118),(.34,108),(.397,87),
             (.62,100),(.66,109),(.73,141),(.795,120),
             (.90,119),(.945,164),(.982,161),(1.04,110),
             (1.16,114),(1.205,101),(1.34,117),(1.416,108),(1.47,98),
             (1.506,103),(1.59,82),(1.676,73)]
    if mode==1:
        control=[(a,f*(.93 if a<.5 else .84 if a<.84 else 1.13 if a<1.09 else .96)) for a,f in control]
    if mode==2:
        control=[(0,121),(.10,134),(.145,115),(.183,107),(.30,113),(.36,93),(.405,83),
                 (.62,97),(.69,108),(.752,117),(.80,101),(.90,127),(.958,173),(.982,157),
                 (1.05,113),(1.16,106),(1.215,99),(1.345,125),(1.38,105),(1.448,96),
                 (1.49,97),(1.522,91),(1.61,78),(1.65,74)]
    factors=[(0,1),(.07,1),(.11,1.26),(.155,1.31),(.20,1),(.28,1),
             (.319,1.38),(.378,1.46),(.407,1),(.447,2.26),(.555,2.26),(.60,1),
             (.63,1.13),(.684,1.28),(.76,1.37),(.8,1),(.833,3.1),(.873,3.1),(.9,1),
             (.949,1.53),(.99,1.57),(1.035,1.08),(1.126,1.03),(1.16,1.17),(1.21,1.2),
             (1.242,1),(1.326,1),(1.378,1.34),(1.443,1.37),(1.47,1.08),
             (1.52,1.65),(1.633,1.74),(1.69,1)]
    # Keep the voice clear of the final blink, bolt or eye in each episode.
    scale={3:1.075,4:1.,5:1.06,6:1.12}[n]
    def warp(t):return np.interp(t,*zip(*factors))*scale
    man=call(source,'To Manipulation',.006,70,280)
    pt=call(man,'Extract pitch tier')
    call(pt,'Remove points between',0,2.08)
    for t,f in control:
        call(pt,'Add point',t,f*{3:.98,4:1.,5:.975,6:1.01}[n])
    call([pt,man],'Replace pitch tier')
    dt=call(man,'Extract duration tier')
    for t,f in factors:call(dt,'Add point',t,f*scale)
    call([dt,man],'Replace duration tier')
    take=call(man,'Get resynthesis (overlap-add)').values[0]
    ts=np.arange(0,1.736,1/R)
    out=np.cumsum(warp(ts))/R
    lo,hi=round(out[round(.05*R)]*R),round(out[-1]*R)
    x=take[lo:hi].copy()
    src=np.interp(np.arange(lo,hi)/R,out,ts)
    np.savez(here/f'shape{n}.npz',x=x,t=src)
    print(n,len(x)/R,[(a,round(np.searchsorted(src,a)/R,3)) for a in [.1,.39,.62,.9,1.14,1.65]])
for n in (3,4,5,6):perform(n,int(sys.argv[1]) if len(sys.argv)>1 else 2)
