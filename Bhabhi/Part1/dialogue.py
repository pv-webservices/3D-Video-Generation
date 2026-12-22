from pathlib import Path
import json,sys,subprocess as sp
import numpy as np
from scipy.io import wavfile as wav
from scipy import signal
sys.path.insert(0,str(Path('../../voice').resolve()))
from roles import resolve
W=Path('work')
speakers=dict(resolve('.'))
a=json.loads((W/'cues.json').read_text())['starts']
R=24000
N=int(R*a[-1])
def write(f,x):wav.write(str(W/(f+'.wav')),R,np.int16(np.clip(x,-1,1)*32760))
def change(x,rate):
 if abs(rate-1)<.025:return x
 return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ac','1','-ar','24000','-i','-','-af','atempo='+str(rate),'-f','f32le','-'],input=x.astype('f').tobytes()),'f')
def rms(x):return np.sqrt(np.mean(x*x))
def place():
 vo=np.zeros(N,'f')
 log=[]
 for i,(st,en) in enumerate(zip(a,a[1:]),1):
  choices={1:(1,.17,1.31),2:(1,1.406,3.64),4:(2,0,3.3),8:(3,0,3.12),11:(4,.79,2.0),17:(5,0,2.52)}
  if i in choices:
   number,beg,end=choices[i]
   name=next((W/'extra').glob(f'{number:02d}-*.wav'))
  else:name=speakers[i]['file'] if i in speakers else next(W.glob(f'{i:02d}-*.wav'))
  sr,x=wav.read(name);assert sr==R
  if i in choices:x=x[round(R*beg):round(R*end)]
  x=x.astype('f')/32768
  ii=np.where(abs(x)>.015)[0]
  x=x[max(0,ii[0]-1270):ii[-1]+1800]
  x=signal.sosfilt(signal.butter(2,88,'high',fs=R,output='sos'),x)
  gap=en-st
  offset={1:.25,3:.19,4:.04,7:.24,10:.3,12:.45,16:.045,24:.027,25:.31,26:.14,29:.16}.get(i,.108)
  rate=max(.91 if i==4 else .84,len(x)/R/(gap-offset-.18))
  if i==11:rate=.78
  x=change(x,rate).copy()
  if i==11:
   x=np.concatenate([x[:int(.085*R)]*.6,np.zeros(int(.122*R)),x])
  cut={7:.223,10:.27,25:.211,26:.162}.get(i,0)
  x=x[int(cut*R):int((gap-offset-.025)*R)]
  # Break before 'peeche' and allow the eye reveal to land on the word.
  if i==3:
   low=int(len(x)*.51);high=int(len(x)*.77)
   split=low+np.argmin(np.convolve(np.square(x[low:high]),np.ones(580),mode='same')[310:-310])+310
   x[:split][-180:]*=np.linspace(1,0,180);x[split:split+180]*=np.linspace(0,1,180)
   x=np.concatenate([x[:split],np.zeros(int(.68*R)),x[split:]])
  x[:110]*=np.linspace(0,1,110);x[-256:]*=np.linspace(1,0,256)
  x=.81*np.tanh(x*.143/rms(x)/.81)
  l=int((st+offset)*R)
  vo[l:l+len(x)]=x
  log.append(dict(id=i,at=l/R,end=(l+len(x))/R,speed=round(rate,3),voice=speakers[i]['model'] if i in speakers else 'Chatterbox'))
  print(i,round(l/R,2),round((l+len(x))/R,2),round(rate,3),flush=True)
 energy=np.sqrt(np.mean(vo.reshape(-1,1000)**2,axis=1))
 lips=np.clip(np.convolve(energy,[.21,.63,.16],'same')*5.4-.047,0,1)**.7
 (W/'lips.json').write_text(json.dumps(lips.round(3).tolist()))
 (W/'timing.json').write_text(json.dumps(log,indent=2))
 write('narration',vo)
if __name__=='__main__':place()

