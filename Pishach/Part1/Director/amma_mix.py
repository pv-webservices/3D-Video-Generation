"""Conform already recorded dialogue to the final film. All times are relative to frame zero."""
import sys,json
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.ndimage import gaussian_filter1d
from scipy.io import wavfile
from cut import R,N,W,idx,cut,get,ramp,rms
D=W/'Amma'
# Timings include room for the consonant releases before the narration resumes.
slots=[(202,6.952,6.83,8.84,-22.4,.36),(213,45.662,45.56,46.93,-13.7,1.1),
       (15,49.906,49.81,51.92,-15.9,.88),(27,89.32,89.2,92.28,-19.35,1.05)]
def write(path,y):
 wavfile.write(str(path),R,np.round(np.clip(y,-.9999,.9999)*32768).astype('int16'))
def filtered(x,f,kind):
 return signal.sosfilt(signal.butter(2,f,btype=kind,output='sos',fs=R),x)
def tone(x,n):
 x=filtered(x,94,'highpass')
 def band(a,b):
  return filtered(x,[a,b],'bandpass')
 if n==202:
  # Attenuate sustained harmonics while retaining the air between them.
  f,t,c=signal.stft(x,R,nperseg=960,noverlap=864)
  mag=abs(c)
  bed=gaussian_filter1d(mag,5,axis=0)
  g=np.clip((bed/(.000002+mag))**.87,.055,5)
  h=np.interp(f,[0,310,560,1280,3100,4800,7400,12000],[.28,.31,.53,.78,1.3,1.42,1.35,1])
  x=signal.istft(c*(.76*g+.24)*h[:,None],R,nperseg=960,noverlap=864)[1][:len(x)]
 elif n in [213,15]:
  x=x+.28*band(1540,3300)+.12*band(270,620)
 else:
  x=x+.16*band(210,700)-.12*band(3700,5800)
 if n in (202,15):
  t=np.arange(len(x))/R
  a,b=(.145,.23) if n==202 else (.475,.585)
  amount=np.interp(t,[a-.025,a,b,b+.025],[0,1,1,0])
  i,j=signal.iirpeak(2090,3.4,fs=R)
  x=x-.65*amount*signal.filtfilt(i,j,x)
 return x*ramp(len(x),.004)
def space(x,depth):
 # Unequal early reflections, progressively losing treble. No pitch-shifted doubles.
 z=np.zeros((len(x)+idx(.44),2))
 z[:len(x)]=x[:,None]
 for i,(lag,amount) in enumerate([(17,.092),(27,.081),(39,.064),(53,.052),(69,.047),(83,.034),(102,.031),(123,.023),(157,.017),(194,.012),(234,.009),(302,.005)]):
  y=filtered(x,4750/(1+.22*i),'lowpass')
  j=idx(lag/1000)
  z[j:j+len(x)]+=y[:,None]*depth*amount*np.array([1.19,.67])[::(-1)**i]
 return z
def remix(v,cast=False):
 prev='castMix' if cast else 'mix'
 old=get(W/(prev+'.wav'))
 out=old.copy()
 stem=get(W/('cast.wav' if cast else 'base.wav'))
 voice=np.zeros(N)
 for n,at,a,b,db,depth in slots:
  x=tone(get(D/f'{v}-{n}.wav'),n)
  if v=='D' and n==202:
   # Reduce the sustained vowel core relative to the air in the warning.
   x=x-.54*filtered(x,1400,'lowpass')
  if v=='D' and n in (213,15):
   # Give the raised voice some edge at the abrupt turn in the scene.
   x=x+.22*filtered(np.tanh(4.1*x),1350,'highpass')
  x=x*(10**(db/20)/rms(x))
  assert idx(at)+len(x)<=idx(b)
  voice[idx(at):idx(at)+len(x)]=x
  if cast:
   q={row['id']:row for row in json.loads((W/'timing.json').read_text())}[n]
   stem[cut(q['at'],q['end'])]=0
  dry=stem[cut(a,b)]
  room=space(x,depth)
  dialogue=np.repeat(dry[:,None],2,axis=1).astype('float64')
  start=idx(at)-idx(a)
  count=min(len(dry)-start,len(room))
  dialogue[start:start+count]+=room[:count]
  if v=='D' and n==27 and not cast:
   # The original pause contains an audible intake of breath. Retain only the air.
   air=get(W/'source.wav')[cut(90.15,90.499)].mean(axis=1)
   air=filtered(air,1350,'highpass')*ramp(len(air),.041)
   at0=idx(90.079-a)
   dialogue[at0:at0+len(air)]+=(air*.0105/rms(air))[:,None]
  # Mirror the original music and effects sidechain with the new delivery.
  e=stem[idx(a)-3600:idx(b)+3600].copy()
  e[start+3600:start+3600+len(x)]+=x
  env=np.sqrt(np.mean(e.reshape(-1,240)**2,axis=1))
  duck=np.repeat(np.convolve(np.clip(env*11,0,1),np.hanning(25)/12,'same'),240)[3600:-3600,None]
  bg=mu[cut(a,b)]*(1.14-.48*duck)+fx[cut(a,b)]*(1.12-.35*duck)
  new=np.tanh(dialogue*(1.03 if cast else .86)+bg*(1 if cast else .88))
  w=ramp(len(dry),.032)[:,None]
  out[cut(a,b)]=old[cut(a,b)]*(1-w)+w*new
  print(n,'dB',round(20*np.log10(rms(new[start:start+len(x)])),1))
 write(D/f'{v}-{prev}.wav',out)
 if not cast:write(D/f'{v}-dialogue.wav',stem+voice)
 check=np.ones(N,dtype=bool)
 for n,at,a,b,db,depth in slots:check[cut(a,b)]=False
 assert np.array_equal(old[check],get(D/f'{v}-{prev}.wav')[check])
 print('unchanged stereo samples',check.sum()*2)
if __name__=='__main__':
 mu,fx=[get(W/(k+'.wav')) for k in ('score','effects')]
 for c in [False,True]:remix(sys.argv[1],c)

