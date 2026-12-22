"""Append a separately titled warning cut and preserve the original 99-second Episode 3."""
from pathlib import Path
import os,json,subprocess as sp
import numpy as np
from scipy.io import wavfile as wav
from scipy import signal
os.chdir(Path(__file__).resolve().parent)
p=Path('../Part3')
out=p/'Suspense'
out.mkdir(exist_ok=True)
R=24000
def ff(*args):
 sp.run(['ffmpeg','-y','-nostdin','-threads','2','-v','error',*args],check=True)
def read(f):
 r,x=wav.read(f)
 assert r==R
 return x.astype('f')/32768
v=read('voice3.wav')
air=read('air3.wav')
t=np.arange(78000)/R
tail=air[:len(t)].copy()
tail[:len(v)]+=v[:,None]
score=read(p/'work/score.wav')[int(7.77*R):int(7.77*R)+len(t)]
tail+=score*np.interp(t,[0,.25,.67,1.56,2.35,2.75,3.22],[0,.51,.34,.42,.64,.85,0])[:,None]
for sec,amp in [(2.66,.20),(2.86,.105)]:
 u=np.maximum(t-sec,0)
 tail+=amp*(np.exp(-10.8*u)*np.minimum(1,u*230)*(np.sin(2*np.pi*(55*u+1.74*(1-np.exp(-36*u))))+.44*np.sin(2*np.pi*111*u)))[:,None]
tail[-3900:]*=np.linspace(1,0,3900)[:,None]
original=read(p/'work/mix.wav')
assert len(original)==99*R
wav.write('mix3.wav',R,(np.concatenate([original,np.tanh(tail)])*32768).clip(-32768,32767).astype('int16'))
ff('-i','mix3.wav','-af','aresample=48000,volume=0.6dB,alimiter=limit=0.827:attack=5:release=70:level=false:latency=true','-c:a','aac','-b:a','192k','sound3.m4a')
head=(p/'work/Hindi.ass').read_text(encoding='utf-8-sig').split('Dialogue:')[0]
head+=r"""Dialogue: 0,0:00:00.03,0:00:00.78,Story,,0,0,0,,{\pos(360,1110)\fs65\1c&HDBF3FF&\fad(53,95)}तब तक...
Dialogue: 0,0:00:00.88,0:00:02.75,Story,,0,0,0,,{\pos(360,1110)\fs67\1c&H1FDDFF&\fad(47,127)}पलक मत झपकाना।
"""
Path('tag3.ass').write_text(head,encoding='utf-8-sig')
for lang,a,b in [('Hindi','तब तक...','पलक मत झपकाना।'),('English','Until then...',"Don’t blink.")]:
 src=(p/(lang+'.srt')).read_text(encoding='utf-8-sig').rstrip()
 (out/(lang+'.srt')).write_text(src+f'\n\n51\n00:01:39,030 --> 00:01:39,780\n{a}\n\n52\n00:01:39,880 --> 00:01:41,750\n{b}\n',encoding='utf-8-sig')
for tag,file in [('', 'Hindi.mp4'),('-Clean','clean0.mp4')]:
 # Reprise the previously rendered close-up. Fade the last frames into the heartbeat.
 vf='trim=end_frame=70,setpts=PTS-STARTPTS,tpad=stop=8:stop_mode=clone,fade=t=in:s=0:n=7,fade=t=out:s=60:n=17'
 if not tag:vf+=',ass=tag3.ass:shaping=complex'
 end='ending3'+tag+'.mp4'
 ff('-ss',str(187/24),'-i',p/'work/clean0.mp4','-vf',vf,'-frames:v','78','-an','-c:v','libx264','-pix_fmt','yuv420p','-threads','2','-preset','veryfast','-crf','15','-video_track_timescale','12288',end)
 Path('parts3.txt').write_text(f"file '../Part3/work/{file}'\nfile '{end}'\n")
 name=out/('Pishachon-Ka-Gaon-Part-3-Suspense'+tag+'.mp4')
 ff('-f','concat','-safe','0','-i','parts3.txt','-i','sound3.m4a','-map','0:v','-map','1:a','-c','copy','-metadata','title=पिशाचों का गाँव • भाग ३ • माँ या नाना?','-metadata:s:a:0','language=hin','-movflags','+faststart',name)
 probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=duration,nb_frames,codec_name,width,height,r_frame_rate','-of','json',name]))
 video,audio=probe['streams']
 assert int(video['nb_frames'])==2454 and video['r_frame_rate']=='24/1' and abs(float(audio['duration'])-102.25)<.04,probe
 print(name,video,flush=True)
 ff('-xerror','-ss','96','-i',name,'-f','null','-')
