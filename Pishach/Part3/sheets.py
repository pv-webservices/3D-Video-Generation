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
copy=title(360,88,58,"E6F3FF","पिशाचों का गाँव   •   भाग ३")+title(360,1064,117,"32CDFF","माँ या नाना?")
Path("work/Cover.ass").write_text(header+copy,encoding='utf-8-sig')
grad=r"format=yuv444p,drawbox=x=0:y=0:w=720:h=148:color=0x0c071e@0.45:t=fill,"
for i in range(22):grad+=f'drawbox=x=0:y={840+20*i}:w=720:h=20:color=0x100c23@{min(.945,.042*i):.3f}:t=fill,'
sp.run(['ffmpeg','-v','error','-y','-i','work/cover-frame.jpg','-vf',grad+'ass=work/Cover.ass:shaping=complex','-frames:v','1','-q:v','2','Cover.jpg'],check=True)
if 'cover' in __import__('sys').argv:raise SystemExit
samples("film",[.32,1.24,3.97,6.94,9.37,11.78,13.87,15.54,17.21,19.91,21.19,23.43,25.29,27.13,29.38,31.76,35.91,38.96,40.87,43.05,46.41,48.28,50.01,52.86,54.36,56.375,59.06,60.35,61.77,64.1,66.31,67.88,68.7,70.21,71.57,72.3,73.82,75.25,76,77.86,79.125,80.94,83.3,84.33,86.79,87.81,89.83,91.18,93.35,94.56,95.74,98.38],8,154)
samples("contacts",[15.13,20.89,21.04,21.22,21.45,21.91,23.31,24.56,25.17,37.22,38.13,39.3,45.9,49.88,51.77,68.7,69.37,70.62,71.03,71.58,72,72.45,72.87,73.4],6)
samples("strikes",[56.25,56.375,56.5,57,57.125,57.25,59,59.25,59.46,75.08,75.25,75.42,75.88,76,76.13,76.4,77.62,78.39,78.89,79.04,79.125,79.21,79.33,79.59],6)
