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
copy=title(360,83,51,"E6F3FF","पिशाचों का गाँव   •   भाग २")+title(360,1016,109,"E2F3FF","अम्मा की रोटी")+title(360,1135,118,"32CDFF","का रहस्य")
Path("work/Cover.ass").write_text(header+copy,encoding='utf-8-sig')
grad=r"format=yuv444p,drawbox=x=0:y=0:w=720:h=135:color=0x0c071e@0.45:t=fill,"
for i in range(22):grad+=f'drawbox=x=0:y={840+20*i}:w=720:h=20:color=0x100c23@{min(.945,.042*i):.3f}:t=fill,'
still("Cover.jpg",grad+"ass=work/Cover.ass:shaping=complex",4.21)
samples("film",[.26,1.36,2.93,4.42,6.15,7.98,10.1,11.52,14.7,17.1,18.45,20.75,21.72,25.7,28.5,30.34,32.9,34.73,35.92,37.91,39.38,41.56,42.73,45.13,46.98,48.94,51.32,52.19,53.77,54.87,56.24,58.4,60.45,62.29,65.27,67.56,68.55,70.12,72.07,73.45,77.84,78.46,81.49,82.71,83.89,84.33,84.68,86.15,88.45,89.32,90.27,91.84],8,154)
samples("contacts",[.8,4.28,7.29,7.63,7.94,8.53,16.69,17.72,21.31,29.3,30.3,32.68,50.58,52.07,52.34,52.49,53.61,54.82,60.99,61.32,61.74,62.36,62.88,63.44],6)
samples("snap",[78.89,79.37,80.24,81.35,82.64,83.46,83.93,84.08,84.16,84.21,84.25,84.33,84.42,84.5,84.6,84.75,85,85.3,85.87,86.67,90.74,91.14,91.29,91.78],6)

