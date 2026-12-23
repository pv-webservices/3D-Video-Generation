"""Lay the takes on a 24 fps clock. Writes work/cues.json, the raw narration, its timing and the event times."""
from common import *
import subprocess as sp
sys.path.insert(0,str(ROOT/'voice'))
from roles import resolve
frame=lambda t:round(t*24)/24
women={n:item['file'] for n,item in resolve('.')}
LEAD=.1
def tempo(x,rate):
 if abs(rate-1)<.02:return x
 return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ac','1','-ar','24000','-i','-','-af',f'atempo={rate}','-f','f32le','-'],input=x.astype('f').tobytes()),'f').copy()
def take(n):
 """cut keeps chosen seconds of a take, for a line that was recorded with other words around it."""
 if natural(n):return wav.read(natural(n))[1].astype('f')/32768
 sr,x=wav.read(women.get(n) or take_file(n));assert sr==R
 x=x.astype('f')/32768;cut=PLAN.get('CUT',{}).get(n)
 if cut:x=np.concatenate([np.pad(x[round(a*R):round(b*R)],(0,round(gap*R))) for a,b,gap in cut])
 on=np.where(abs(x)>.015)[0];x=x[max(0,on[0]-1100):on[-1]+1700]
 x=signal.sosfilt(signal.butter(2,88,'high',fs=R,output='sos'),x)
 return tempo(x,PLAN.get('PACE',{}).get(n,.9 if n in women else .87))
def level(x,n):
 x=x.copy();x[:110]*=np.linspace(0,1,110);x[-256:]*=np.linspace(1,0,256)
 if natural(n):
  loud=x[abs(x)>.02*abs(x).max()/.65];x=x*.15*PLAN.get('LOUD',{}).get(n,1)/rms(loud);return np.where(abs(x)<.7,x,np.sign(x)*(.7+.25*np.tanh((abs(x)-.7)/.25)))
 loud=x[abs(x)>.02];return .81*np.tanh(x*.15/rms(loud)/.81)
def main():
 starts,speech,takes=[0.],[],[]
 hold=PLAN['HOLD'];before=PLAN.get('BEFORE',{})
 for n in range(1,len(LINES)+1):
  if n in SILENT:
   at=starts[-1];speech.append([at,at]);takes.append(np.zeros(0,'f'));starts.append(frame(at+SILENT[n]));continue
  x=level(take(n),n);at=starts[-1]+before.get(n,LEAD)
  takes.append(x);speech.append([at,at+len(x)/R])
  starts.append(frame(speech[-1][1]+hold.get(n,.16)))
 total=starts[-1]
 def when(n,spec):
  """5, .4 seconds into cue 5. 5, 'e.2' after its last word. 5, 'u.5' halfway through the shot. 5, 'z1' before the shot ends."""
  a,b=starts[n-1],starts[n]
  if isinstance(spec,str):
   v=float(spec[1:])
   if spec[0]=='o':return float(np.interp(v,PLAN['ORIGINAL'],starts)) # A second of the first edition.
   return {'e':speech[n-1][1]+v,'u':a+v*(b-a),'z':b-v}[spec[0]]
  return a+spec
 events={};sounds=[]
 for name,kind,n,spec,*gain in PLAN['EVENTS']:
  t=round(when(n,spec),4);assert 0<=t<total,(name,t)
  events.setdefault(name,[]).append(t);sounds.append([kind,t,gain[0] if gain else 1])
 # Moments the shots ask for by name. One (cue, when) pair is a number, a list of pairs is a list. A plain number is a length in seconds.
 marks={k:v if isinstance(v,(int,float)) else [frame(when(*q)) for q in v] if isinstance(v,list) else frame(when(*v)) for k,v in PLAN.get('MARKS',{}).items()}
 voice=np.zeros(round(total*R),'f')
 for (at,_),x in zip(speech,takes):i=round(at*R);voice[i:i+len(x)]=x[:len(voice)-i]
 write('narration',voice)
 who=[speaker(n) for n in range(1,len(LINES)+1)]
 sections=[[starts[n-1],root,mood] for n,root,mood in PLAN['SECTIONS']]
 quiet=[[when(*a),when(*b),v] for a,b,v in PLAN.get('QUIET',[])]
 title=round(when(*PLAN['TITLE_AT']),3)
 (W/'cues.json').write_text(json.dumps({**marks,**dict(part=NUMBER,starts=starts,total=total,speech=speech,who=who,events=events,sounds=sounds,sections=sections,quiet=quiet,title=title)}))
 (W/'timing.json').write_text(json.dumps([dict(id=i,at=a,end=b,voice=who[i-1],text=LINES[i-1],natural=bool(natural(i))) for i,(a,b) in enumerate(speech,1) if b>a],ensure_ascii=False,indent=1),encoding='utf8')
 (SERIES/f'clocks/part{NUMBER}.json').write_text((W/'cues.json').read_text())
 print('Part',NUMBER,'total',round(total,2),'s, title at',title)
 if '-v' in sys.argv:
  for i,(a,b) in enumerate(speech,1):print(i,round(starts[i-1],2),round(starts[i]-starts[i-1],2),round(b-a,2),who[i-1],LINES[i-1])
if __name__=='__main__':main()
