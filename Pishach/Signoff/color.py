"""Prepare performance stems at the series mix rate. Rendered files are kept for normal builds."""
import os, sys
from pathlib import Path
from scipy.io import wavfile as wav
from scipy import signal
import numpy as np
os.chdir(Path(__file__).parent)
R=24000
def filt(x,lo,hi):
 return signal.sosfilt(signal.butter(3,[lo,hi],fs=R,btype='bandpass',output='sos'),x)
def normalize(x):
 a=x[:len(x)//480*480].reshape(-1,480)
 rms=(a**2).mean(1)
 return x*.129/np.sqrt(rms[rms>rms.max()*.004].mean())
def save(name,x):
 wav.write(name+'.wav',R,(np.clip(x,-.998,.998)*32767).astype('int16'))
def perform(n):
 data=np.load(f'shape{n}.npz')
 x,src=data['x'],data['t']
 ts=np.arange(len(x))/R
 rng=np.random.default_rng(540+n)
 def curve(points):return np.interp(src,*zip(*points))
 # A second, unvoiced performance follows the original vowels' changing formants.
 carrier=rng.normal(size=len(x))
 air=np.zeros_like(x)
 for l,h in zip([165,285,440,650,870,1140,1500,1950,2400,3000,3950,5200,6800],[285,440,650,870,1140,1500,1950,2400,3000,3950,5200,6800,9500]):
  env=np.sqrt(np.maximum(0,signal.fftconvolve(filt(x,l,h)**2,np.hanning(720)/360,'same')))
  w=filt(carrier,l,h)
  air+=w/np.std(w)*env*np.interp(l,[160,530,1550,4300,6800],[.08,.45,1.16,1.34,.93])
 air=normalize(air)
 gain=curve([(0,.71),(.11,.81),(.18,.75),(.31,.66),(.396,.39),(.6,1),(.662,1.02),(.76,.76),(.79,.64),(.9,1.23),(.966,1.36),(1.03,1.33),(1.129,1.46),(1.17,1.19),(1.37,1.07),(1.43,.92),(1.499,.81),(1.593,.51),(1.685,.22)])
 breath=curve([(0,.17),(.32,.26),(.392,.52),(.62,.62),(.79,.39),(.9,.125),(1,.17),(1.08,.32),(1.4,.39),(1.532,.73),(1.66,.93)])
 breath*=float(sys.argv[1]) if len(sys.argv)>1 else 1.16
 main=normalize(filt(x,75,9900))
 main=normalize(gain*((1-.60*breath)*main+breath*air))
 main*=np.clip(ts/.008,0,1)*np.clip((ts[-1]-ts)/.033,0,1)
 save(f'voice{n}',main)
 # Soft reverse swell in the gap, then a short dark stereo room and a late airy double.
 tail=int(.78*R)
 z=np.pad(main,(0,tail))
 fx=np.zeros((len(z),2))
 for j in range(2):
  t=np.arange(tail)/R
  ir=filt(rng.normal(size=tail),220,4500)*np.exp(-t/.166)*np.minimum(1,t/.062)
  ir*=.105/np.linalg.norm(ir)
  fx[:,j]=signal.oaconvolve(filt(z,130,4500),ir)[:len(z)]
  for delay,v in [(.051+j*.017,.083),(.165+j*.038,.10),(.348+j*.049,.049)]:
   k=round(delay*R)
   fx[k:,j]+=v*filt(z,170,2400)[:-k]
  k=round((.015+.019*j)*R)
  fx[k:k+len(x),j]+=air*gain*.086
  breathNoise=filt(rng.normal(size=len(x)),510,3260)
  fx[:len(x),j]+=breathNoise*curve([(0,0),(.43,0),(.531,.013),(.614,0),(1.41,0),(1.57,.006),(1.72,0)])
  t=np.arange(len(z))/R
  focus=np.searchsorted(src,.94)/R
  r=t-focus
  fx[:,j]+=.081*np.sin(2*np.pi*(63*r+1.26*(1-np.exp(-27*np.maximum(r,0)))))*np.clip(r*300,0,1)*np.exp(-9*np.maximum(r,0))
 fx[-1200:]*=np.linspace(1,0,1200)[:,None]
 save(f'air{n}',fx)
 save(f'listen{n}',np.tanh(fx+z[:,None]))
for n in range(3,7):perform(n)
