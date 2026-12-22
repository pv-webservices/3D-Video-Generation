from pathlib import Path
import os
os.chdir(Path(__file__).parent)
rows=[]
for s in Path('captions.txt').read_text(encoding='utf8').splitlines():
 t,r=s.split(' ',1)
 rows.append([float(t),*r.split(' / ')])
def ts(t,sub=False):
 m,d=divmod(int(round(100*t)),6000)
 return ('00:%02d:%02d,%03d'%(m,d//100,d%100*10)) if sub else ('0:%02d:%02d.%02d'%(m,d//100,d%100))
for j,lang,font,size in [(1,'Hindi','Nirmala UI',65),(2,'English','Arial Black',49)]:
 a=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Story,{font},{size},&H001FDDFF,&H00FFFFFF,&H000E0912,&H7A000009,-1,0,0,0,100,100,0,0,1,5,3,2,20,20,212,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
 if lang=='Hindi':
  a+=r'Dialogue: 1,0:00:01.49,0:00:03.65,Story,,0,0,0,,{\an8\pos(360,62)\fs47\bord4\1c&H1FDDFF&\fad(95,190)}भाग २  •  अम्मा की रोटी का रहस्य'+'\n'
 sub=''
 for idx,(cur,nxt) in enumerate(zip(rows,rows[1:])):
  t=cur[0];text=cur[j];end=nxt[0]
  c=text.replace('|',r'\N')
  color='1FDDFF' if lang=='English' or t in (1.43,3.7,9.45,16.35,21.2,32.47,39.97,41.93,43.89,51.83,59.22,62.18,66.58,69.11,74.83,76.38,85.61,88.8,89.79) else 'DBF3FF'
  pos=r'\an8\pos(360,144)' if t in (32.47,35.27,57.86,79.95,81.95,85.61) else r'\pos(360,1096)'
  if t in (0,3.7,6.96,16.35,27.37,38.28,66.58,30.12,50.42,51.83,53.81,76.38,78.27,84.52,88.8):pos=r'\pos(360,1150)'
  if t==21.2: pos=r'\an8\pos(360,65)'
  if t==67.75: pos=r'\pos(360,1160)'
  longest=max(map(len,text.split('|')))
  z=size if longest<=18 else int(size*18/longest)
  a+=f'Dialogue: 0,{ts(t)},{ts(end)},Story,,0,0,0,,{{{pos}\\fs{z}\\1c&H{color}&\\fad(41,41)}}{c}\n'
  sub+=f'{idx+1}\n{ts(t,True)} --> {ts(end,True)}\n'+text.replace('|','\n')+'\n\n'
 Path('work/'+lang+'.ass').write_text(a,encoding='utf-8-sig')
 Path(lang+'.srt').write_text(sub,encoding='utf-8-sig')



