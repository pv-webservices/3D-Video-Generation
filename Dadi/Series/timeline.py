"""Put the added lines on a 24 fps clock after the supplied track, and write the clock, dry voices, mouth movement and cue sheet."""
from common import *
import csv
from hashlib import sha256
MOUTHS=('dadi','chhotu','dulhan') # Only these are seen speaking.
# Dadi is about seventy. Kesar borrows her voice, a little too low and too smooth.
FX={'dadi':'rubberband=pitch=.94,tremolo=f=5.2:d=.13,equalizer=f=520:t=q:w=1:g=2','kesar':'rubberband=pitch=.89,lowpass=f=4300,tremolo=f=3.1:d=.1','maa':'rubberband=pitch=.98,lowpass=f=5200,tremolo=f=2.7:d=.08','dulhan':'aecho=.8:.5:60|130:.16|.09'}
frame=lambda t:round(t*FPS)/FPS
def take(n,q):
 own=PART/'voice'/f'{n:02}.wav';who=q['role'] if q['role'] in FX else 'narr' # A finished recording replaces the guide voice.
 x=decode(own) if own.exists() else decode(W/'takes'/(who+'-'+sha256(q['text'].encode()).hexdigest()[:10]+'.wav'),FX.get(who,'anull'))
 on=np.where(abs(x)>.014*abs(x).max())[0];x=x[max(0,on[0]-700):on[-1]+1500]
 x=signal.sosfilt(signal.butter(2,75,'high',fs=R,output='sos'),x);x[:110]*=np.linspace(0,1,110);x[-500:]*=np.linspace(1,0,500)
 return .82*np.tanh(x*.15/rms(x[abs(x)>.02])/.82)
def mouth(x,speech,frames):
 x=np.pad(x,(0,max(0,frames*R//FPS-len(x))))[:frames*R//FPS];y=signal.sosfilt(signal.butter(3,[260,3300],fs=R,output='sos',btype='bandpass'),x)
 env=np.sqrt((y.reshape(-1,R//FPS)**2).mean(1));out=np.zeros(frames)
 for a,b in speech:
  p=slice(int(a*FPS),int(np.ceil(b*FPS))+1);v=env[p];v=np.clip((v/max(.012,np.quantile(v,.93))-.125)*1.2,0,1);out[p]=np.convolve(v,[.13,.74,.13],'same')[:len(v)]
 return out.round(3).tolist()
def main():
 starts=[0.];speech=[];takes=[]
 for n,q in enumerate(CUES,1):
  x=take(n,q);a=starts[-1]+q['lead'];b=a+len(x)/R;takes.append(x);speech.append([round(a,4),round(b,4)]);starts.append(frame(b+q['hold']))
 total=starts[-1];sounds=[];voice=np.zeros(round(total*R),'f')
 for n,q in enumerate(CUES):
  a,b=starts[n:n+2]
  for kind,at,gain in q['sounds']:
   t=speech[n][1]+float(at[1:]) if at[0]=='e' else a+float(at[1:])*(b-a) if at[0]=='u' else a+float(at)
   assert 0<=t<total,(n+1,kind,t);sounds.append([kind,round(t,3),float(gain or 1)])
 for (a,_),x in zip(speech,takes):i=round(a*R);voice[i:i+len(x)]+=x[:len(voice)-i]
 write('performance',voice)
 (W/'cues.json').write_text(json.dumps(dict(part=NUMBER,total=total,starts=starts,speech=speech,who=[q['role'] for q in CUES],sounds=sounds,sections=[[starts[n-1],f,m] for n,f,m in SECTIONS],quiet=[],lips=[])),encoding='utf8')
 frames=round((BASE+total)*FPS);lips=mouth(decode(STORY),[(a,b) for a,b,who,*_ in story() if who in MOUTHS],frames) if BASE else mouth(voice,[s for s,q in zip(speech,CUES) if q['role'] in MOUTHS],frames)
 (W/'film.json').write_text(json.dumps(dict(total=frames/FPS,base=BASE,starts=[round(BASE+a,4) for a in starts],speech=[[BASE+a,BASE+b] for a,b in speech],lips=lips)),encoding='utf8')
 rows=[['voice',a,b,who,hi] for a,b,who,hi,_ in story()]+[['voice',BASE+a,BASE+b,q['role'],q['text']] for q,(a,b) in zip(CUES,speech)]+[['sound',BASE+t,'',g,k] for k,t,g in sounds]+[['music',BASE+starts[n-1],'',f,m] for n,f,m in SECTIONS]
 with open(PART/'Sound-Timing.csv','w',newline='',encoding='utf-8-sig') as f:
  out=csv.writer(f);out.writerow(['kind','start','end','who / gain','text']);out.writerows([[k,round(a,3),b if b=='' else round(b,3),*r] for k,a,b,*r in sorted(rows,key=lambda r:r[1])])
 print('Part',NUMBER,'film',round(frames/FPS,3),'close',[round(BASE+a,2) for a in starts])
if __name__=='__main__':main()
