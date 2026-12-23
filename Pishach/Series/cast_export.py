"""Lossless picture remux and checks for the series voice editions."""
from pathlib import Path
import re,json,subprocess as sp,sys
root=Path(__file__).resolve().parents[1]
def run(*cmd):
 return sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror',*cmd])
def measure(file):
 logs=sp.run(['ffmpeg','-nostdin','-hide_banner','-i',file,'-vn','-af','ebur128=peak=true','-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode(errors='replace')
 return {'lufs':float(re.findall(r'I:\s+([-\d.]+) LUFS',logs)[-1]),'peak':float(re.findall(r'Peak:\s+([-\d.]+) dBFS',logs)[-1])}
def digest(file,stream):
 return run('-i',file,'-map','0:'+stream,'-c','copy','-f','hash','-hash','sha256','-').decode().strip()
def info(file):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,channels,sample_rate,duration,width,height,nb_frames,r_frame_rate','-of','json',file]))['streams']
def export(n,refresh=False):
 d=root/f'Part{n}/Director'
 w=d/'work/SeriesCast'
 name=f'Pishachon-Ka-Gaon-Part-{n}-Director'
 raw=w/'Mix.wav'
 enc=w/'Master.m4a'
 gain=-16-measure(raw)['lufs']
 run('-y','-i',raw,'-af',f'aresample=48000,volume={gain:.2f}dB,alimiter=limit=0.799:attack=5:release=70:level=false:latency=true','-c:a','aac','-b:a','192k',enc)
 levels=measure(enc)
 assert -16.6<=levels['lufs']<=-15.4 and levels['peak']<-1,levels
 h=digest(enc,'a')
 result={}
 for tag in ('','-Clean'):
  src=d/(name+tag+'.mp4')
  dst=d/(name+'-Series-Cast'+tag+'.mp4')
  if refresh and dst.exists():
   assert dst.relative_to(root.parent).as_posix() not in json.loads((root.parent/'drive-manifest.json').read_text(encoding='utf8'))
  if not dst.exists() or refresh:
   run('-y' if refresh else '-n','-i',src,'-i',enc,'-map','0:v:0','-map','1:a:0','-map_metadata','0','-metadata:s:a:0','language=hin','-c','copy','-movflags','+faststart',dst)
  v,a=info(dst)
  assert info(src)[0]==v and int(v['nb_frames'])==round(float(v['duration'])*24)
  assert abs(float(a['duration'])-float(v['duration']))<=.002 and a['channels']==2 and a['sample_rate']=='48000'
  pic=digest(src,'v')
  assert digest(dst,'v')==pic and digest(dst,'a')==h
  result[dst.name]=dict(video=v,audio=a,picture_hash=pic,audio_hash=h,levels=levels)
  print(n,tag or 'captions',v['duration'],levels,flush=True)
 (w/'Verified.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':
 for arg in sys.argv[1:]:
  if arg!='--refresh':export(int(arg),'--refresh' in sys.argv)
