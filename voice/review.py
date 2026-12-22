from pathlib import Path
import sys,json
import numpy as np
from scipy.io import wavfile as wav
from dialogue import source
from roles import resolve,ROOT
parts=[]
for n in (1,2,3,6):
 p=ROOT.parent/'Pishach'/f'Part{n}'
 timing={cue:b-a for cue,a,b,speed in json.loads((p/'work/timing.json').read_text())}
 for cue,item in resolve(p):
    x=source(item)
    print(n,cue,round(len(x)/24000,2),round(timing[cue],2),round(len(x)/24000/timing[cue],3),item['text'])
    parts.extend([x,np.zeros(8000)])
wav.write(ROOT/'review-raw.wav',24000,(np.concatenate(parts)*32767).astype('int16'))
