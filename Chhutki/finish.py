from subs import *
import os,subprocess as sp,sys
os.chdir(Path(__file__).resolve().parent)
def ff(*args):
 sp.run(['ffmpeg','-filter_threads','2','-threads','2','-nostdin','-loglevel','error','-y',*args],check=True)
def text(track,t0,t1,label,y,fs,color='30CEFF'):
 return track+event(t0,t1,label,rf'\an2\pos(360,{y})\fs{fs}\1c&H{color}&\bord4\fad(37,38)')
def tags():
 rows=[i.split('\t') for i in Path('captions.tsv').read_text(encoding='utf8').splitlines()]
 times=[float(i[0]) for i in rows]+[72.87]
 ass=header
 srts=['','']
 for k,(_,role,hi,en) in enumerate(rows):
  a,b=times[k:k+2]
  fs=70 if len(hi)<18 else 61 if len(hi)<24 else 52 if len(hi)<30 else 46
  y=1080 if a<71.43 else 1171
  ass=text(ass,a,b,hi,y,fs)
  for j,l in enumerate((hi,en)):
   srts[j]+=f'{k+1}\n{stamp(a,True)} --> {stamp(b,True)}\n{l}\n\n'
 for j,lang in enumerate(['Hindi','English']):save(lang+'.srt',srts[j])
 save(W/'Hindi.ass',ass)

 cover=text(header,0,3,'भाग १',921,58,'F3F8FF')
 cover=text(cover,0,3,'छुटकी के दो दाँत',1049,91)
 cover=text(cover,0,3,'दाई माँ की मुस्कान',1120,58,'F3F8FF')
 save(W/'Cover.ass',cover.replace(r'\fad(37,38)',''))
def meter(p):
 data=sp.run(['ffmpeg','-hide_banner','-i',p,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,check=True).stderr.decode(errors='replace')
 return [float(re.findall(r'I:\s+([-\d.]+) LUFS',data)[-1]),float(re.findall(r'Peak:\s+([-\d.]+) dBFS',data)[-1])]
def make(tag,source,target,track=None):
 length=json.loads((W/(tag+'.json')).read_text())['total']
 gain=-16-meter(W/(tag+'.wav'))[0]
 v=['-c:v','copy'] if not track else ['-vf','ass=work/'+track+'.ass:shaping=complex','-c:v','libx264','-threads','2','-preset','veryfast','-crf','16','-pix_fmt','yuv420p']
 ff('-i',source,'-i',W/(tag+'.wav'),'-map','0:v','-map','1:a',*v,'-af',f'aresample=48000,volume={gain:.2f}dB,alimiter=limit=0.81:attack=5:release=75:level=false:latency=true','-c:a','aac','-b:a','192k','-metadata:s:a:0','language=hin','-t',str(length),'-movflags','+faststart',target)
 print(target,meter(target),flush=True)
if __name__=='__main__':
 tags()
 if 'reel' in sys.argv:make('reel',W/'reel0.mp4','Cast-Hindi.mp4','Reel')
 if 'film' in sys.argv:
  make('film',W/'film0.mp4','Chhutki-Part-1-Clean.mp4')
  make('film',W/'film0.mp4','Chhutki-Part-1.mp4','Hindi')
  ff('-ss','12.5','-i','Chhutki-Part-1-Clean.mp4','-vf','ass=work/Cover.ass:shaping=complex','-frames:v','1','-q:v','2','Cover.jpg')
