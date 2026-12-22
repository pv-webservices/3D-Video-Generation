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
 sub=''
 for idx,(cur,nxt) in enumerate(zip(rows,rows[1:])):
  t=cur[0];text=cur[j];end=nxt[0]
  c=text.replace('|',r'\N')
  color='1FDDFF' if lang=='English' or t in (2.13,6.51,13.14,27.6,33.55,34.54,35.47,40.88,44.89,49.39,59.39,64.31,70.22,77.44,81.44,89.2,94.62,99.02) else 'DBF3FF'
  pos=r'\an8\pos(360,154)' if (46<=t<49 or t==45.94 or t==56.96 or t==62.05 or t==81.15) else r'\pos(360,1086)'
  longest=max(map(len,text.split('|')))
  z=size if longest<=18 else int(size*18/longest)
  a+=f'Dialogue: 0,{ts(t)},{ts(end)},Story,,0,0,0,,{{{pos}\\fs{z}\\1c&H{color}&\\fad(41,41)}}{c}\n'
  sub+=f'{idx+1}\n{ts(t,True)} --> {ts(end,True)}\n'+text.replace('|','\n')+'\n\n'
 Path('work/'+lang+'.ass').write_text(a,encoding='utf-8-sig')
 Path(lang+'.srt').write_text(sub,encoding='utf-8-sig')


