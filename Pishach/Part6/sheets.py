"""Make a cover and proof sheets from the clean master, independent of the final mix."""
from pathlib import Path
import subprocess as sp,os
os.chdir(Path(__file__).parent)
def still(path,filters,seek=0):
 sp.run(['ffmpeg','-v','error','-y','-nostdin','-threads','2','-filter_threads','2','-ss',str(seek),'-i','work/clean0.mp4','-vf',filters,'-frames:v','1','-q:v','2',path],check=True)
def samples(name,times,columns,w=202):
 frames=[round(t*24) for t in times]
 expr='+'.join('eq(n\\,%d)'%(n-frames[0]) for n in frames)
 still('work/'+name+'.jpg',f'select={expr},scale={w}:-2,tile={columns}x{(len(times)+columns-1)//columns}:padding=2',frames[0]/24)

header=Path("work/Hindi.ass").read_text(encoding='utf-8-sig').split("Dialogue:")[0]
def title(x,y,size,tint,txt,stroke=4):
 return f"Dialogue: 1,0:00:00.00,0:00:02.00,Story,,0,0,0,,{{\\an5\\pos({x},{y})\\bord{stroke}\\shad3\\fs{size}\\1c&H{tint}&}}{txt}\n"
copy=title(360,88,58,"E6F3FF","पिशाचों का गाँव   •   भाग ६")+title(360,1080,76,"32CDFF","दरवाज़ा किसने खोला?")
Path("work/Cover.ass").write_text(header+copy,encoding='utf-8-sig')
grad="format=yuv444p,"
for i in range(18):grad+=f'drawbox=x=0:y={11*i}:w=720:h=11:color=0x0c071e@{.62*(1-i/18):.3f}:t=fill,'
for i in range(22):grad+=f'drawbox=x=0:y={840+20*i}:w=720:h=20:color=0x100c23@{min(.945,.042*i):.3f}:t=fill,'
sp.run(['ffmpeg','-v','error','-y','-i','work/cover-frame.jpg','-vf',grad+'ass=work/Cover.ass:shaping=complex','-frames:v','1','-q:v','2','Cover.jpg'],check=True)
if 'cover' in __import__('sys').argv:raise SystemExit
import json
starts=json.loads(Path('work/cues.json').read_text())['starts']
picks=[a+(b-a)*f for a,b in zip(starts,starts[1:]) for f in (.25,.8)]
samples('film',picks,10,154)
