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
  a+=r'Dialogue: 1,0:00:00.93,0:00:03.13,Story,,0,0,0,,{\an8\pos(360,62)\fs55\bord4\1c&H1FDDFF&\fad(95,190)}भाग ३  •  माँ या नाना?'+'\n'
 sub=''
 for idx,(cur,nxt) in enumerate(zip(rows,rows[1:])):
  t=cur[0];text=cur[j];end=nxt[0]
  c=text.replace('|',r'\N')
  color='1FDDFF' if lang=='English' or t in (1.17,3.25,9.01,10.72,15.85,18.38,23.99,31.28,33.73,40.29,41.82,47.14,49.05,56.06,57.65,61.04,62.33,65.23,66.45,74.9,78,79.9,83.27,89.95,96.31) else 'DBF3FF'
  pos=r'\pos(360,1116)'
  if t in (0,3.25,5.17,13.1,14.38,20.41,26.01,44.14,49.05,62.33,70.74,74.9,78,93.89):pos=r'\pos(360,1160)'
  if t in (36.77,38.64,53.2,54.58,56.06,57.65,89.95):pos=r'\an8\pos(360,123)'
  if t in (14.38,47.14,57.65,76.81,78):pos=r'\an8\pos(360,58)'
  longest=max(map(len,text.split('|')))
  z=size if longest<=18 else int(size*18/longest)
  a+=f'Dialogue: 0,{ts(t)},{ts(end)},Story,,0,0,0,,{{{pos}\\fs{z}\\1c&H{color}&\\fad(41,41)}}{c}\n'
  sub+=f'{idx+1}\n{ts(t,True)} --> {ts(end,True)}\n'+text.replace('|','\n')+'\n\n'
 Path('work/'+lang+'.ass').write_text(a,encoding='utf-8-sig')
 Path(lang+'.srt').write_text(sub,encoding='utf-8-sig')



