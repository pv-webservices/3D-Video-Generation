"""Part 1 character edit. All footage comes from the existing Director cut."""
from pathlib import Path
import json, subprocess as sp
from scipy import signal
import numpy as np
from scipy.io import wavfile
from amma_mix import get, space, write, R, N, W, idx, cut, ramp, rms
from finish import ff, metrics, BASE
D=W/'SeriesCast'
D.mkdir(parents=True,exist_ok=True)
p2=Path('../../Part2/Director/work/Final')
def mono(p):
 rate,v=wavfile.read(p)
 v=v.astype('f')/32768
 if v.ndim==2:v=v.mean(axis=1)
 return signal.resample_poly(v,R,rate)
def fit(x,maxdur):
 if len(x)<=idx(maxdur):return x
 v=sp.check_output(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={len(x)/idx(maxdur):.5f}','-f','f32le','-'],input=np.pad(x.astype('f'),(0,4800)).tobytes())
 return np.frombuffer(v,'f')[:idx(maxdur)]
def voices():
 session=p2/'session'
 files=json.loads((session/'files.json').read_text())
 G=mono(session/Path(files['G']).name)
 H=mono(session/Path(files['H']).name)
 C=mono(session/'music-30s-db84d54a5c75.wav')
 A=mono('Amma-Hindi-Audition.wav')
 boy=mono(p2/'Hindi-Dialogue.wav')
 # Trim a stray consonant between the attack and vowel of the third count.
 three=np.r_[C[cut(5.61,5.69)]*ramp(idx(.08),.003),C[cut(5.8,6.5)]*ramp(idx(.70),.003)]
 script=[
 (6.94,8.42,A[cut(.275,1.755)],None,.16),
 (27.18,29.81,C[cut(.215,2.982)],-18,1.1),
 (33.03,33.94,C[cut(3.21,4.02)],-19,.8),
 (34.11,35.05,C[cut(4.28,5.13)],-18,.85),
 (35.32,36.27,three,-16.6,1.1),
 (41.01,43.43,C[cut(16.92,19.24)],-17.6,1.2),
 (45.59,46.81,A[cut(2.48,3.69)],None,1.0),
 (49.81,51.52,A[cut(3.86,5.57)],None,.84),
 (65.67,67.31,G[cut(.304,2.145)],-18.4,.65),
 (67.43,70.37,H[cut(2.805,6.343)],-18.8,.62),
 (76.28,78.98,G[cut(6.145,8.89)],-18.6,.72),
 (89.23,91.93,A[cut(6.65,9.35)],None,.98),
 (98.04,98.92,boy[cut(104.69,105.49)],None,.15),
 (99.2,100.91,boy[cut(105.54,106.84)],None,.15)]
 speech=np.zeros(N,'f')
 stereo=np.zeros((N,2),'f')
 for a,b,x,target,dep in script:
  x=fit(x,b-a)
  if target is not None:
   x=x*10**(target/20)/rms(x)
   x=np.tanh(x)
  x=x*ramp(len(x),.012)
  start=idx(a)
  speech[start:start+len(x)]=x
  z=space(x,dep)
  stop=min(start+len(z),N)
  stereo[start:stop]+=z[:stop-start]
 return speech,stereo
def mix(x,stereo):
 env=np.sqrt(np.mean(x.reshape(-1,240)**2,axis=1))
 d=np.repeat(np.convolve(np.clip(env*11,0,1),np.hanning(25)/12,'same'),240)[:,None]
 bed=get(W/'score.wav')*(1.14-.48*d)+get(W/'effects.wav')*(1.12-.35*d)
 return np.tanh(stereo*.96+bed*.89)
def reel():
 speech,stereo=voices()
 write(D/'Characters.wav',speech)
 write(D/'Characters-and-score.wav',mix(speech,stereo))
 intervals=[(6.88,8.45),(27.14,29.9),(32.98,36.4),(40.96,43.57),(45.58,46.88),(49.80,51.54),(65.65,70.46),(76.25,79.03),(89.21,91.98),(97.99,101)]
 streams=[]
 for i,(a,b) in enumerate(intervals):
  a,b=round(a*24),round(b*24)
  streams+=[f'[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}]',f'[1:a]atrim=start_sample={a*1000}:end_sample={b*1000},asetpts=PTS-STARTPTS,afade=t=in:d=.012,afade=t=out:st={(b-a)/24-.04}:d=.039[a{i}]'.replace('d=.','d=0.')]
 streams.append(''.join(f'[v{i}][a{i}]' for i in range(len(intervals)))+f'concat=n={len(intervals)}:v=1:a=1[v][audio];[audio]aresample=48000,alimiter=limit=0.805:level=0:latency=1[a]')
 file='Part-1-Series-Cast-Preview.mp4'
 ff('-i',BASE+'.mp4','-i',D/'Characters-and-score.wav','-filter_complex',';'.join(streams),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-threads','2','-crf','16','-c:a','aac','-b:a','192k','-movflags','+faststart',file)
 print(metrics(file))
if __name__=='__main__':reel()
