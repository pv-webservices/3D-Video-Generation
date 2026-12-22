from pathlib import Path
import subprocess as sp,os,sys,json,re
os.chdir(Path(__file__).parent)
def ff(*args):
 sp.run(['ffmpeg','-nostdin','-loglevel','error','-y','-threads','2',*args],check=True)
def metrics(p):
 out=sp.run(['ffmpeg','-nostdin','-hide_banner','-i',p,'-vn','-af','ebur128=peak=true','-f','null','-'],stderr=sp.PIPE,check=True)
 txt=out.stderr.decode(errors='replace')
 return dict(lufs=float(re.findall(r'I:\s+([-\d.]+) LUFS',txt)[-1]),peak=float(re.findall(r'Peak:\s+([-\d.]+) dBFS',txt)[-1]))
base='Pishachon-Ka-Gaon-Part-2'
def picture(lang):
 sp.run([sys.executable,'titles.py'],check=True)
 ff('-i','work/clean0.mp4','-vf','ass=work/'+lang+'.ass:shaping=complex','-an','-threads','3','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','work/'+lang+'.mp4')
if 'picture' in sys.argv:
 picture('Hindi')
 sys.exit(0)
sp.run([sys.executable,'mix.py'],check=True)
m=metrics('work/mix.wav')
print('Input',m,flush=True)
gain=-16-m['lufs']
ff('-i','work/mix.wav','-af',f'aresample=48000,volume={gain:.2f}dB,alimiter=limit=0.827:attack=5:release=70:level=false:latency=true','-c:a','aac','-b:a','192k','work/master.m4a')
checks={}
for tag,source in [('', 'work/Hindi.mp4'),('-Clean','work/clean0.mp4')]:
 movie=base+tag+'.mp4'
 ff('-i',source,'-i','work/master.m4a','-map','0:v','-map','1:a','-c','copy','-metadata','title=पिशाचों का गाँव • भाग २ • अम्मा की रोटी का रहस्य','-metadata:s:a:0','language=hin','-movflags','+faststart',movie)
 data=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration,channels,sample_rate,r_frame_rate','-of','json',movie]))['streams']
 v,a=data
 assert [v['width'],v['height'],v['r_frame_rate'],v['nb_frames']]==[720,1280,'24/1','2208']
 assert a['channels']==2 and abs(float(a['duration'])-92)<.05 and a['codec_name']=='aac'
 checks[movie]=dict(video=v,audio=a,levels=metrics(movie))
 print(movie,checks[movie],flush=True)
Path('work/verified.json').write_text(json.dumps(checks,indent=2))
