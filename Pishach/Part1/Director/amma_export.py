"""Preserve the approved video streams and mux the revised stereo tracks."""
import json,subprocess as sp
from pathlib import Path
from finish import BASE,ff,metrics
D=Path('work/Amma')
def info(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,nb_frames,width,height,r_frame_rate,channels,sample_rate,duration','-of','json',p]))['streams']
def sha(p,kind):
 return sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:'+kind,'-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
def original(suffix):return BASE+suffix+'.mp4'
def amended(suffix):return BASE+'-Amma'+suffix+'.mp4'
def movie(tag):
 src,dest=original(tag),amended(tag)
 soundtrack=D/('cast.m4a' if tag=='-Project-Cast' else 'main.m4a')
 ff('-i',src,'-i',soundtrack,'-map','0:v:0','-map','1:a:0','-c','copy','-map_metadata','0','-metadata:s:a:0','language=hin','-movflags','+faststart',dest)
 streams=info(dest)
 v,a=streams
 assert streams==info(src) and v['nb_frames']=='2424' and a['channels']==2
 h=sha(src,'v')
 assert sha(dest,'v')==h and sha(dest,'a')==sha(soundtrack,'a')
 levels=metrics(dest)
 assert -16.5<=levels['lufs']<=-15.5 and levels['peak'] < -1
 print(dest,levels,flush=True)
 return dict(streams=streams,same_video=h,levels=levels)
def review():
 # Only complete, contiguous phrases. Selection boundaries are on frames.
 windows=[(4.917,8.458),(43.583,51.5),(85.79,91.958)]
 filters=[]
 for i,(a,b) in enumerate(windows):
  a,b=round(a*24),round(b*24)
  filters.append(f'[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}]')
  filters.append(f'[0:a]atrim=start_sample={a*2000}:end_sample={b*2000},asetpts=PTS-STARTPTS,afade=t=in:d=0.016,afade=t=out:st={(b-a)/24-.035}:d=0.032[a{i}]')
 filters.append('[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]')
 dest='Amma-Preview.mp4'
 ff('-i',amended(''),'-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','libx264','-threads','3','-crf','17','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart',dest)
 print(info(dest))
if __name__=='__main__':
 for track,gain,out in [('D-mix',.7,'main'),('D-castMix',.5,'cast')]:
  ff('-i',D/(track+'.wav'),'-af',f'aresample=48000,volume={gain}dB,alimiter=limit=0.827:attack=5:release=70:level=false:latency=true','-c:a','aac','-b:a','192k',D/(out+'.m4a'))
 result={tag:movie(tag) for tag in ['', '-Clean','-Project-Cast']}
 (D/'verified.json').write_text(json.dumps(result,indent=2))
 review()

