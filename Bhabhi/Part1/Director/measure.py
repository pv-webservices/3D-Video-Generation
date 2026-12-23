import csv,json,subprocess as sp,sys
import numpy as np
from pathlib import Path
from finish import metrics
def first(where):
 return next(where.glob('*Dexter*mp4'),None)
ref=first(Path('../../../Reference Videos')) or first(Path('H:/My Drive/3D Video Genertions/_repo-storage/Reference Videos'))
def samples(source):
 return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-nostdin','-i',str(source),'-vn','-ar','24000','-ac','1','-f','f32le','-']),'f')
def energy(x,a,b):
 y=x[round(a*24000):round(b*24000)]
 return round(10*np.log10(max(1e-9,np.mean(y*y))),2)
def assess(source,windows):
 x=samples(source)
 print(source.name,metrics(source),len(x)/24000)
 for start,end in windows:
  print(start,end, energy(x,start,end))
if __name__=='__main__':
 if 'master' not in sys.argv:
  info=list(csv.DictReader(open('work/analysis/referencia.csv')))
  windows=[(0,4),(4,8),(8,14),(14,17),(17,26),(26,38),(38,42),(42,48),(48,55),(55,59),(59,65),(65,70),(70,76),(76,83),(83,91),(91,97),(97,101),(101,107)]
  x=samples(ref)
  with open('work/analysis/sound-motion.csv','w',newline='') as f:
   out=csv.writer(f);out.writerow(['start','end','mono RMS dBFS','median luma delta','90th percentile delta'])
   for start,end in windows:
    v=[float(row['luma_delta']) for row in info if start<=float(row['nominal_seconds'])<end]
    out.writerow([start,end,energy(x,start,end),round(np.median(v),2),round(np.percentile(v,90),2)])
  print(metrics(ref))
  print(Path('work/analysis/sound-motion.csv').read_text())
  for t in [4.2,7.62,14.52,16.9,26.7,37.55,49.08,51.0,58.53,68.25,73.6,79.04,89.2,95.29,100.52,106.04]:
   print(t,[energy(x,t+q*.25,t+q*.25+.25) for q in range(-2,4)])
 else:
  windows=[(6.11,6.45),(6.64,6.98),(14.28,14.55),(14.65,14.92),(43.27,43.52),(43.56,43.81),(50.74,51.25),(47.28,47.79),(71.95,72.18),(72.205,72.43),(72.48,72.71),(72.825,73.055),(78.87,79.12),(79.24,79.49),(83.85,84.08),(84.12,84.35),(87.55,87.88),(88.03,88.36)]
  assess(Path('Bhabhi-Part-1-Director.mp4'),windows)
