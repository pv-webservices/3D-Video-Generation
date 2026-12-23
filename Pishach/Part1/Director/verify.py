"""Decode complete movies and check the watermark, subtitle bounds, speech, dynamic range and frame activity."""
from pathlib import Path
from subprocess import check_output as run
import numpy as np,json
from scipy.io import wavfile as wav
from titles import out,mark,a,W
from finish import BASE,TOTAL,FRAMES
def ff(*args):return run(['ffmpeg','-loglevel','error','-threads','2','-xerror',*args])
def raw(file,filters,shape):
 return np.frombuffer(ff('-i',file,'-vf',filters+',format=gray','-f','rawvideo','-'),'uint8').reshape(-1,*shape)
def sound(f):
 x=np.frombuffer(ff('-i',f,'-vn','-ar','24000','-ac','2','-f','f32le','-'),'f')
 assert abs(len(x)/48000-TOTAL)<.07
 return x
def rms(x):return float(np.mean(x*x)**.5)
def db(x):return round(float(20*np.log10(max(rms(x),1e-8))),2)
def area(x,t,d):return x[round(24000*t):round(24000*(t+d))]
report=json.loads((W/'verified.json').read_text())
master=None
assert '@the.horror.storiesss' in mark
# A mask from the same handle on black, taken independently of the story art.
def track(name,fps,d,filters,shape):
 data=ff('-f','lavfi','-i',f'color=c=black:s=720x1280:r={fps}:d={d}','-vf',f'ass=work/{name}.ass:shaping=complex,{filters},format=gray','-f','rawvideo','-')
 return np.frombuffer(data,'uint8').reshape(-1,*shape)
markimg=track('Mark',1,1,'crop=320:38:200:60',(38,320))[0]
bright=markimg>145
near=markimg<15
assert bright.sum()>750
for name,stats in report.items():
 x=raw(name,'scale=54:96:flags=area',(96,54));assert len(x)==FRAMES
 light=x.mean(axis=(1,2));change=np.abs(np.diff(x.astype(np.int16),axis=0)).mean(axis=(1,2))
 static=np.flatnonzero(change<.04)
 longest=max(map(len,np.split(static,np.where(np.diff(static)>1)[0]+1)))
 stats.update(brightness=[round(float(light.min()),2),round(float(light.max()),2)],still=longest)
 print(name,'picture',stats['brightness'],longest,flush=True)
 assert light.min()>3 and light.max()<235 and longest<=16
 m=raw(name,'crop=320:38:200:60',(38,320))
 contrast=m[:,bright].mean(axis=1)-m[:,near].mean(axis=1)
 stats['markFrames']=len(m);stats['markContrastMin']=round(float(min(contrast)),2)
 print('mark',len(m),stats['markContrastMin'],flush=True)
 assert len(m)==FRAMES and contrast.min()>20
 audio=sound(name)
 if master is None:master=audio
 elif 'Project-Cast' in name:assert not np.array_equal(master,audio)
 else:assert np.array_equal(master,audio)
 assert -17.5<=stats['levels']['lufs']<=-14.5 and stats['levels']['peak']<0
captions=track('Hindi',4,TOTAL,'scale=360:640',(640,360))
bounds=[]
for n,st,en,_,_ in out:
 y,x=np.where(captions[round(2*(st+en))]>50)
 bounds.append([n,round(st,2),int(2*x.min()),int(2*x.max()),int(2*y.min()),int(2*y.max())])
margin=min(min(x[2],720-x[3]) for x in bounds)
print('caption bounds',margin,len(bounds),flush=True)
(W/'text-bounds.json').write_text(json.dumps(bounds))
assert margin>=20 and max(x[5] for x in bounds)<1220
vo,mu,fx=[wav.read(W/(k+'.wav'))[1].astype('f')/32768 for k in ['performance','score','effects']]
assert all(len(x)==FRAMES*1000 for x in [vo,mu,fx])
timing=json.loads((W/'timing.json').read_text())
assert len(timing)==37 and len(json.loads((W/'lips.json').read_text()))==FRAMES
for row in timing:
 n=row['id'];assert 0<=row['at']<row['end']<=TOTAL
 assert db(area(vo,row['at'],row['end']-row['at']))>-33,n
bed=mu+fx
scares=[]
for t in [9.8,23.41,27.22,33,34.12,35.34,39.2,45.64,48.69,58.96,68.7,74.77,89.27,100.09]:
 scares.append([t,db(area(bed,t-.41,.32)),db(area(bed,t,.25))])
print('bed dB before and during scares',scares)
report['stems']={k:db(v) for k,v in zip(['source centre','music','foley'],[vo,mu,fx])}
report['accents']=scares
(W/'qa.json').write_text(json.dumps(report,indent=2))
pick='+'.join(f'eq(n\\,{round(12*(en+st))})' for n,st,en,_,_ in out)
ff('-y','-i',BASE+'.mp4','-vf',f'select={pick},scale=162:288,tile=10x6:padding=2','-frames:v','1','-q:v','2','work/subtitles.jpg')
print('Complete')
