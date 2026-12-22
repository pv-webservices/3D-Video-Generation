from pathlib import Path
import numpy as np
import os, wave
from hashlib import sha256
os.chdir(Path(__file__).resolve().parent)
rate=24000
bounds=[0,4,8,13,17,21,25,29,32,37,41,46,51,55,60]
lines=Path('lines.txt').read_text(encoding='utf-8').splitlines()
key=sha256(Path('../../voice/hm_psi.mp3').read_bytes()).hexdigest()
def source(i):
    if i==1:return Path('work/01.wav')
    suffix=sha256((key+lines[i-1]).encode()).hexdigest()[:10]
    return Path('work')/f'{i:02}-{suffix}.wav'
def read(p):
    with wave.open(str(p),'rb') as w:
        assert w.getframerate()==rate and w.getnchannels()==1 and w.getsampwidth()==2
        return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f')/32768
def silence(x,thresh=-42):
    block=rate//100
    frames=x[:len(x)//block*block].reshape(-1,block)
    energy=np.mean(frames**2,axis=-1)
    quiet=energy<10**(thresh/10)
    edges=np.diff(np.concatenate([[0],quiet,[0]]))
    return [(float(s/100),float(e/100)) for s,e in zip(np.flatnonzero(edges==1),np.flatnonzero(edges==-1)) if e-s>=7 or e==len(frames) or s==0]
def check(i):
    p=source(i)
    if not p.exists():return
    x=read(p)
    print(i,'slot',bounds[i]-bounds[i-1],len(x)/rate,'silences',silence(x))
if __name__=='__main__':
    for i in range(1,15):check(i)
