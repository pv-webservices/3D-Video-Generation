"""Decode both movies in full. Checks the watermark, caption bounds, speech level, accents, brightness and frame activity."""
from common import *
from subprocess import check_output as run
from concurrent.futures import ThreadPoolExecutor
from titles import out,mark,a,HANDLE
from finish import BASE,TOTAL,FRAMES
def ff(*args):return run(['ffmpeg','-nostdin','-loglevel','error','-threads','2','-xerror',*args])
def raw(file,filters,shape):return np.frombuffer(ff('-i',file,'-vf',filters+',format=gray','-f','rawvideo','-'),'uint8').reshape(-1,*shape)
def sound(f):
 x=np.frombuffer(ff('-i',f,'-vn','-ar','24000','-ac','2','-f','f32le','-'),'f');assert abs(len(x)/48000-TOTAL)<.07;return x
def db(x):return round(float(20*np.log10(max(rms(x),1e-8))),2)
def area(x,t,d):return x[max(0,round(24000*t)):round(24000*(t+d))]
def track(name,fps,d,filters,shape):return np.frombuffer(ff('-f','lavfi','-i',f'color=c=black:s=720x1280:r={fps}:d={d}','-vf',f'ass=work/{name}.ass:shaping=complex,{filters},format=gray','-f','rawvideo','-'),'uint8').reshape(-1,*shape)
report=json.loads((W/'verified.json').read_text());assert HANDLE in mark
markimg=track('Mark',1,1,'crop=320:38:200:60',(38,320))[0];bright=markimg>145;near=markimg<15;assert bright.sum()>750
def picture(name):
 x=raw(name,'scale=54:96:flags=area',(96,54));assert len(x)==FRAMES
 light=x.mean(axis=(1,2));change=np.abs(np.diff(x.astype(np.int16),axis=0)).mean(axis=(1,2));static=np.flatnonzero(change<.04)
 longest=max(map(len,np.split(static,np.where(np.diff(static)>1)[0]+1)));m=raw(name,'crop=320:38:200:60',(38,320))
 contrast=m[:,bright].mean(axis=1)-m[:,near].mean(axis=1)
 return dict(brightness=[round(float(light.min()),2),round(float(light.max()),2)],still=longest,markFrames=len(m),markContrastMin=round(float(contrast.min()),2),darkest=round(float(light.argmin()/24),2))
with ThreadPoolExecutor(2) as pool:pictures=list(pool.map(picture,report))
master=None
for (name,stats),p in zip(report.items(),pictures):
 stats.update(p);print(name,p,flush=True)
 assert p['brightness'][0]>2.2 and p['brightness'][1]<235 and p['still']<=16 and p['markFrames']==FRAMES and p['markContrastMin']>20
 x=sound(name)
 if master is None:master=x
 else:assert np.array_equal(master,x)
 assert -17.5<=stats['levels']['lufs']<=-14.5 and stats['levels']['peak']<0
captions=track('Hindi',4,TOTAL,'scale=360:640',(640,360));bounds=[]
for n,st,en,_,_ in out:
 y,x=np.where(captions[min(round(2*(st+en)),len(captions)-1)]>50);assert len(x),(n,st);bounds.append([n,round(st,2),int(2*x.min()),int(2*x.max()),int(2*y.min()),int(2*y.max())])
margin=min(min(b[2],720-b[3]) for b in bounds);print('caption bounds',margin,len(bounds));(W/'text-bounds.json').write_text(json.dumps(bounds));assert margin>=20 and max(b[5] for b in bounds)<1225
assert min(en-st for _,st,en,_,_ in out)>.2
vo,mu,fx=[read(k) for k in ['performance','score','effects']];assert all(len(x)==FRAMES*1000 for x in [vo,mu,fx]);assert len(json.loads((W/'lips.json').read_text()))==FRAMES
C=cues()
for n,(s,e) in enumerate(C['speech'],1):
 if n in SILENT:continue
 assert a[n-1]<=s<e<=a[n],n;assert db(area(vo,s,e-s))>-26,(n,db(area(vo,s,e-s)))
bed=mu+fx;report['accents']=[[k,round(t,2),db(area(bed,t-.41,.32)),db(area(bed,t,.25))] for k,t,g in C['sounds'] if k in('sting','crack','knock','thud','bell','snap')]
print('accents before/during',report['accents']);weak=[x for x in report['accents'] if x[3]-x[2]<1.5];print('weak accents',weak)
report['stems']={k:db(v) for k,v in zip(['voice','music','foley'],[vo,mu,fx])};(W/'qa.json').write_text(json.dumps(report,indent=2))
pick='+'.join(f'eq(n\\,{round(12*(en+st))})' for n,st,en,_,_ in out)
ff('-y','-i',BASE+'.mp4','-vf',f'select={pick},scale=162:288,tile=10x{-(-len(out)//10)}:padding=2','-frames:v','1','-q:v','2','work/subtitles.jpg');print('Complete',report['stems'])
