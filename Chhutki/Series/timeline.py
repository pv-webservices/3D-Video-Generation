"""Place the takes on a 24 fps clock and write the clock, dry voices, mouth movement and the cue sheet."""
from common import *
import csv,subprocess as sp
from hashlib import sha256
# Same voice treatment as the Part 1 casting reel.
FX={'girl':'rubberband=pitch=1.16:tempo=1.04,highpass=f=210','bi':'rubberband=pitch=.89,lowpass=f=6100','dai':'tremolo=f=5:d=.12,equalizer=f=520:t=q:w=1:g=2','aapa':'lowpass=f=3600,tremolo=f=4:d=.19','noori':'rubberband=pitch=1.05:tempo=1.04','ammi':'anull'}
STYLES={'noori':(1,1.02),'ammi':(.32,.94),'dai':(0,.93),'girl':(.86,1.08),'bi':(.12,.85),'aapa':(.67,.88)}
frame=lambda t:round(t*FPS)/FPS
def source(q):
 own=PART/'voice'/f'{CUES.index(q)+1:02}.wav' # A finished recording replaces the guide voice.
 if own.exists():return own,'anull'
 f=W/'takes'/(q['voice']+'-'+sha256((str(STYLES[q['voice']])+q['text']).encode()).hexdigest()[:10]+'.wav')
 return f,'rubberband=tempo=1.05' if q['role']=='narr' else FX[q['voice']]
def take(q):
 f,fx=source(q)
 x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-af',fx,'-f','f32le','-ar',str(R),'-ac','1','-']),np.float32).copy()
 on=np.where(abs(x)>.011*abs(x).max()/.8)[0];x=x[max(0,on[0]-700):on[-1]+1500]
 x=signal.sosfilt(signal.butter(2,85,'high',fs=R,output='sos'),x)
 x[:110]*=np.linspace(0,1,110);x[-500:]*=np.linspace(1,0,500)
 loud=x[abs(x)>.02];return .82*np.tanh(x*.15/rms(loud)/.82)
def mouth(x,speech):
 y=signal.sosfilt(signal.butter(3,[260,3300],fs=R,output='sos',btype='bandpass'),x)
 env=np.sqrt((y.reshape(-1,R//FPS)**2).mean(1));out=np.zeros_like(env)
 for a,b in speech:
  p=slice(int(a*FPS),int(np.ceil(b*FPS))+1);v=env[p]
  v=np.clip((v/max(.012,np.quantile(v,.93))-.125)*1.2,0,1);out[p]=np.convolve(v,[.13,.74,.13],'same')[:len(v)]
 return out.round(3).tolist()
def main():
 starts=[0.];speech=[];takes=[]
 for q in CUES:
  x=take(q);a=starts[-1]+q['lead'];b=a+len(x)/R
  takes.append(x);speech.append([round(a,4),round(b,4)]);starts.append(frame(b+q['hold']))
 total=starts[-1];sounds=[]
 for n,q in enumerate(CUES):
  a,b=starts[n:n+2]
  for kind,at,gain in q['sounds']:
   t=speech[n][1]+float(at[1:]) if at[0]=='e' else a+float(at[1:])*(b-a) if at[0]=='u' else a+float(at)
   assert 0<=t<total,(n+1,kind,t);sounds.append([kind,round(t,3),float(gain or 1)])
 voice=np.zeros(round(total*R),'f')
 for (a,_),x in zip(speech,takes):i=round(a*R);voice[i:i+len(x)]+=x[:len(voice)-i]
 write('performance',voice)
 quiet=[[t,t+1.2,.25] for k,t,_ in sounds if k=='hush']
 (W/'cues.json').write_text(json.dumps(dict(part=NUMBER,total=total,starts=starts,speech=speech,who=[q['role'] for q in CUES],sounds=sounds,sections=[[starts[n-1],f,m] for n,f,m in SECTIONS],quiet=quiet,lips=mouth(voice,speech))),encoding='utf8')
 with open(PART/'Sound-Timing.csv','w',newline='',encoding='utf-8-sig') as f:
  out=csv.writer(f);out.writerow(['kind','cue','start','end','who / gain','text'])
  rows=[['voice',n,a,b,q['role'] if q['voice']==q['role'] else q['role']+' as '+q['voice'],q['text']] for n,(q,(a,b)) in enumerate(zip(CUES,speech),1)]
  rows+=[['sound',next(i for i,a in enumerate(starts) if a>t),t,'',g,k] for k,t,g in sounds]
  rows+=[['music',n,starts[n-1],'',f,m] for n,f,m in SECTIONS]
  out.writerows(sorted(rows,key=lambda r:r[2]))
 print('Part',NUMBER,'total',round(total,2))
 for n,q in enumerate(CUES,1):print(n,round(starts[n-1],2),round(starts[n]-starts[n-1],2),q['role'],q['text'])
if __name__=='__main__':main()
