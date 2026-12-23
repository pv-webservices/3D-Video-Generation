"""Lay the takes on a 24 fps clock. Writes work/cues.json, the raw narration, its timing and the event times."""
from common import *
import subprocess as sp
sys.path.insert(0,str(SERIES.parents[1]/'voice'))
from roles import resolve
frame=lambda t:round(t*24)/24
women=dict(resolve('.'))
LEAD=.1
DRAFT='--draft' in sys.argv # Token lengths stand in for takes that are not decoded yet.
def tempo(x,rate):
 if abs(rate-1)<.02:return x
 return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ac','1','-ar','24000','-i','-','-af',f'atempo={rate}','-f','f32le','-'],input=x.astype('f').tobytes()),'f').copy()
def take(n):
 alt=PLAN.get('TAKE',{}).get(n)
 if n in women:name=women[n]['file']
 elif alt:name=sorted(W.glob(f'alt-{n:02}-*.wav'))[alt[0]]
 else:
  from hashlib import sha256
  key=sha256((sha256((SERIES.parents[1]/'voice/hm_psi.mp3').read_bytes()).hexdigest()+LINES[n-1]).encode()).hexdigest()[:10]
  name=W/f'{n:02}-{key}.wav'
 if DRAFT and not Path(name).exists():
  tokens=json.loads(Path(str(name)[:-4]+'.json').read_text());x=.1*np.sin(np.arange(round(len(tokens)/25*.93/.87*R))*.05);return x.astype('f')
 sr,x=wav.read(name);assert sr==R
 x=x.astype('f')/32768
 if alt:x=x[round(alt[1]*R):round(alt[2]*R)]
 on=np.where(abs(x)>.015)[0];x=x[max(0,on[0]-1100):on[-1]+1700]
 x=signal.sosfilt(signal.butter(2,88,'high',fs=R,output='sos'),x)
 return tempo(x,PLAN.get('PACE',{}).get(n,.9 if n in women else .87))
def level(x):
 x=x.copy();x[:110]*=np.linspace(0,1,110);x[-256:]*=np.linspace(1,0,256)
 loud=x[abs(x)>.02];return .81*np.tanh(x*.15/rms(loud)/.81)
def main():
 starts,speech,takes=[0.],[],[]
 hold=PLAN['HOLD'];before=PLAN.get('BEFORE',{})
 for n in range(1,len(LINES)+1):
  x=level(take(n));at=starts[-1]+before.get(n,LEAD)
  takes.append(x);speech.append([at,at+len(x)/R])
  starts.append(frame(speech[-1][1]+hold.get(n,.16)))
 total=starts[-1]
 def when(n,spec):
  """5, .4 seconds into cue 5. 5, 'e.2' after its last word. 5, 'u.5' halfway through the shot."""
  a,b=starts[n-1],starts[n]
  if isinstance(spec,str):return speech[n-1][1]+float(spec[1:]) if spec[0]=='e' else a+float(spec[1:])*(b-a)
  return a+spec
 events={};sounds=[]
 for name,kind,n,spec,*gain in PLAN['EVENTS']:
  t=round(when(n,spec),4);assert 0<=t<total,(name,t)
  events.setdefault(name,[]).append(t);sounds.append([kind,t,gain[0] if gain else 1])
 voice=np.zeros(round(total*R),'f')
 for (at,_),x in zip(speech,takes):i=round(at*R);voice[i:i+len(x)]=x[:len(voice)-i]
 write('narration',voice)
 who=[speaker(n) for n in range(1,len(LINES)+1)]
 sections=[[starts[n-1],root,mood] for n,root,mood in PLAN['SECTIONS']]
 quiet=[[when(*a),when(*b),v] for a,b,v in PLAN.get('QUIET',[])]
 title=round(when(*PLAN['TITLE_AT']),3)
 (W/'cues.json').write_text(json.dumps(dict(part=NUMBER,starts=starts,total=total,speech=speech,who=who,events=events,sounds=sounds,sections=sections,quiet=quiet,title=title)))
 (W/'timing.json').write_text(json.dumps([dict(id=i,at=a,end=b,voice=who[i-1],text=LINES[i-1]) for i,(a,b) in enumerate(speech,1)],ensure_ascii=False,indent=1),encoding='utf8')
 print('Part',NUMBER,'total',round(total,2),'s, title at',title)
 if '-v' in sys.argv:
  for i,(a,b) in enumerate(speech,1):print(i,round(starts[i-1],2),round(b-a,2),who[i-1],LINES[i-1])
if __name__=='__main__':main()
