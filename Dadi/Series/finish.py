"""Join and level the sound, burn the captions and write both films and the cover."""
from common import *
from concurrent.futures import ThreadPoolExecutor
COVER={1:59.35,2:-16,3:39.45,4:-19,5:-18} # Seconds, or minus the line whose end makes the cover.
NAME=str(PART/f'Dadi-Part-{NUMBER}');PICTURE=W/'film0.mp4';TOTAL=round((BASE+clock()['total'])*FPS)/FPS
def ff(*args):sp.run(['ffmpeg','-filter_threads','2','-threads','2','-nostdin','-loglevel','error','-y',*map(str,args)],check=True)
def meter(p):
 log=sp.run(['ffmpeg','-hide_banner','-i',str(p),'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,check=True).stderr.decode(errors='replace')
 return [float(re.findall(r'I:\s+([-\d.]+) LUFS',log)[-1]),float(re.findall(r'Peak:\s+([-\d.]+) dBFS',log)[-1])]
def sound():
 own=PART/'sound'/'final.wav';mix=own if own.exists() else W/'mix.wav' # A finished mix replaces what is made here.
 if BASE: # The supplied track and the close are levelled apart, then joined.
  ff('-i',STORY,'-af',f'aresample=48000,volume={-16-meter(STORY)[0]:.2f}dB,afade=t=out:st={BASE-.2:.2f}:d=0.2','-ac','2','-t',BASE,'-c:a','pcm_f32le',W/'a.wav')
  ff('-i',mix,'-af',f'aresample=48000,volume={-16-meter(mix)[0]:.2f}dB,afade=t=in:d=0.05','-ac','2','-c:a','pcm_f32le',W/'b.wav')
  mix=W/'whole.wav';ff('-i',W/'a.wav','-i',W/'b.wav','-filter_complex','[0][1]concat=n=2:v=0:a=1','-c:a','pcm_f32le',mix)
 ff('-i',mix,'-af',f'aresample=48000,volume={-16-meter(mix)[0]:.2f}dB,alimiter=limit=0.81:attack=5:release=75:level=false:latency=true,apad','-t',TOTAL,'-ac','2','-c:a','aac','-b:a','192k',W/'master.m4a')
def film(target,captions):
 v=['-vf','ass=work/Hindi.ass:shaping=complex','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p'] if captions else ['-c:v','copy']
 ff('-i',PICTURE,'-i',W/'master.m4a','-map','0:v','-map','1:a',*v,'-c:a','copy','-metadata:s:a:0','language=hin','-metadata',f'title={SERIES_NAME} • भाग {DIGITS[NUMBER]}','-t',TOTAL,'-movflags','+faststart',target);print(target,meter(target),flush=True)
if __name__=='__main__':
 sound()
 if 'sound' not in sys.argv:
  with ThreadPoolExecutor(2) as pool:list(pool.map(film,[NAME+'-Clean.mp4',NAME+'.mp4'],[False,True]))
  at=COVER[NUMBER];at=clock()['starts'][-at]-.12 if at<0 else at
  ff('-ss',at,'-i',NAME+'-Clean.mp4','-vf','ass=work/Cover.ass:shaping=complex','-frames:v','1','-q:v','2','Cover.jpg')
