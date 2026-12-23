"""Remux Claude's two 24 fps picture streams with the freshly recorded cast."""
from dialogue_edit import *
import re
base='Pishachon-Ka-Gaon-Part-2-Director'
def inspect(path):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,channels,sample_rate,duration,nb_frames,width,height,r_frame_rate','-of','json',path]))['streams']
def ff(*args):
 return sp.check_output(['ffmpeg','-v','error','-nostdin','-xerror',*args])
def digest(p,stream):
 return ff('-i',p,'-map','0:'+stream,'-c','copy','-f','hash','-hash','sha256','-').decode().strip()
def meters(path):
 log=sp.run(['ffmpeg','-nostdin','-hide_banner','-i',path,'-vn','-af','ebur128=peak=true','-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
 return {'LUFS':float(re.findall(r'I:\s+([-\d.]+) LUFS',log)[-1]),'dBTP':float(re.findall(r'Peak:\s+([-\d.]+) dBFS',log)[-1])}
wav=D/'Soundtrack.wav'
track=D/'Hindi.m4a'
gain=-16-meters(wav)['LUFS']
ff('-y','-i',wav,'-af',f'aresample=48000,volume={gain}dB,alimiter=limit=0.808:attack=5:release=70:level=false:latency=true','-c:a','aac','-b:a','192k',track)
print('programme',meters(track),flush=True)
report={}
for tag in ('','-Clean'):
 src=base+tag+'.mp4'
 dst=base+'-Final'+tag+'.mp4'
 ff('-n','-i',src,'-i',track,'-map','0:v:0','-map','1:a:0','-c','copy','-map_metadata','0','-metadata:s:a:0','language=hin','-movflags','+faststart',dst)
 v,a=inspect(dst)
 assert v==inspect(src)[0] and v['nb_frames']=='2595' and float(v['duration'])==T
 assert float(a['duration'])==T and a['channels']==2 and a['sample_rate']=='48000'
 h,ah=digest(dst,'v'),digest(dst,'a')
 assert h==digest(src,'v') and ah==digest(track,'a')
 levels=meters(dst)
 assert -16.5<=levels['LUFS']<=-15.5 and levels['dBTP']<-1
 report[dst]=dict(video=v,audio=a,unchanged_picture=h,audio_hash=ah,levels=levels)
 print(dst,'verified',levels,flush=True)
log=json.loads((D/'dialogue.json').read_text())
assert sorted(z['n'] for z in log)==list(range(1,33))
for i,row in enumerate(log):
 assert row['end']<= (log[i+1]['start'] if i+1<len(log) else T)
 assert row['db']>-30
(D/'verified.json').write_text(json.dumps(report,indent=2))
