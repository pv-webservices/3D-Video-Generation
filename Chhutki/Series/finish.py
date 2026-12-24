"""Master the sound to Part 1's level, burn the captions and write both films and the cover."""
from common import *
import subprocess as sp
COVER={2:35.9,3:-18,4:-18,5:-27,6:-4,7:-34} # A second of the film, or minus the cue whose end makes the cover.
NAME=f'Chhutki-Part-{NUMBER}'
def ff(*args):sp.run(['ffmpeg','-filter_threads','2','-threads','2','-nostdin','-loglevel','error','-y',*map(str,args)],check=True)
def meter(p):
 log=sp.run(['ffmpeg','-hide_banner','-i',str(p),'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,check=True).stderr.decode(errors='replace')
 return [float(re.findall(r'I:\s+([-\d.]+) LUFS',log)[-1]),float(re.findall(r'Peak:\s+([-\d.]+) dBFS',log)[-1])]
def sound():
 own=PART/'sound'/'final.wav';mix=own if own.exists() else W/'mix.wav' # A finished mix replaces everything.
 gain=-16-meter(mix)[0]
 ff('-i',mix,'-af',f'aresample=48000,volume={gain:.2f}dB,alimiter=limit=0.81:attack=5:release=75:level=false:latency=true,apad','-t',clock()['total'],'-ac','2','-c:a','aac','-b:a','192k',W/'master.m4a')
def film(target,captions):
 v=['-vf','ass=work/Hindi.ass:shaping=complex','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p'] if captions else ['-c:v','copy']
 ff('-i',W/'film0.mp4','-i',W/'master.m4a','-map','0:v','-map','1:a',*v,'-c:a','copy','-metadata:s:a:0','language=hin','-metadata',f'title=छुटकी के दो दाँत • भाग {"०१२३४५६७"[NUMBER]}','-t',clock()['total'],'-movflags','+faststart',target)
 print(target,meter(target),flush=True)
if __name__=='__main__':
 sound()
 if 'sound' not in sys.argv:
  film(NAME+'-Clean.mp4',False);film(NAME+'.mp4',True)
  at=COVER[NUMBER];at=at if at>0 else clock()['starts'][-at]-.12
  ff('-ss',at,'-i',NAME+'-Clean.mp4','-vf','ass=work/Cover.ass:shaping=complex','-frames:v','1','-q:v','2','Cover.jpg')
