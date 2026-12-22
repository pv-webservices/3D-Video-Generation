from pathlib import Path
import numpy as np,wave
for p in sorted(Path("work").glob("??-*.wav")):
 with wave.open(str(p),'rb') as f: x=np.frombuffer(f.readframes(f.getnframes()),'<i2')/32768.
 q=np.mean(x.reshape(-1,240)**2,1)<.00006
 edges=np.diff(np.r_[0,q,0]); print(p.name[:2],[(float(i/100),float(j/100)) for i,j in zip(np.where(edges==1)[0],np.where(edges==-1)[0]) if j-i>=6])
