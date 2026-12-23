from pathlib import Path
import json,re
W=Path('work')
a=json.loads((W/'cues.json').read_text())['starts']
def stamp(t,srt=False):
 m,c=divmod(round(t*100),6000)
 return f'00:{m:02}:{c//100:02},{c%100*10:03}' if srt else f'0:{m:02}:{c//100:02}.{c%100:02}'
header="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Story,Nirmala UI,65,&H00E4F3FF,&H00FFFFFF,&H000D0616,&H52000000,-1,0,0,0,100,100,0,0,1,5,1,2,20,20,200,1
Style: Mark,Arial,32,&H3BFFFFFF,&H00FFFFFF,&H50150C12,&H8C000000,-1,0,0,0,100,100,0,0,1,1.6,1,8,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def event(st,en,text,tags='',style='Story'):
 return f'Dialogue: 0,{stamp(st)},{stamp(en)},{style},,0,0,0,,{{{tags}}}{text}\n'
def save(f,s):Path(f).write_text(s,encoding='utf-8-sig')
mark=event(0,a[-1]+.5,'@the.horror.storiesss',r'\an8\pos(360,62)','Mark')
save(W/'Mark.ass',header+mark)
from cut import moved
out=[]
rows=[]
for line in Path('captions.txt').read_text(encoding='utf8').splitlines():
 t,pair=line.split(' ',1);h,e=pair.split(' / ')
 rows.append((moved(float(t)),h,e))
for i,(st,h,e) in enumerate(rows[:-1]):
 en=rows[i+1][0]
 out.append((i+1,st,en,h,e))
def captions():
 ass=header
 sub=['','']
 for k,(i,st,en,hindi,english) in enumerate(out,1):
  for j,x in enumerate([hindi,english]):
   x=x.replace('|','\n')
   sub[j]+=f'{k}\n{stamp(st,True)} --> {stamp(en,True)}\n{x}\n\n'
  longest=max(map(len,hindi.split('|')))
  z=70 if longest<=18 else 62 if longest<23 else 54
  y=1100 if '|' in hindi else 1068
  if i in (1,2,25,26,45):y=1172
  ass+=event(st,en,hindi.replace('|',r'\N'),rf'\an2\pos(360,{y})\fs{z}\1c&H30CEFF&\fad(37,36)')
 ass+=event(94.68,97.93,'भाग २ के लिए FOLLOW करें',r'\an8\pos(360,124)\fs44\1c&H1ADDFF&\bord4\fad(140,50)')
 for j,l in enumerate(['Hindi','English']):save(l+'.srt',sub[j])
 save(W/'Hindi.ass',ass)
 print(len(out),'subtitle intervals')
def cover():
 ass=header+mark
 ass+=event(0,2,'भाग १',r'\an2\pos(360,917)\fs54\1c&HFFF6DF&')
 ass+=event(0,2,'पिशाचों का गाँव',r'\an2\pos(360,1057)\fs98\1c&H27C3FF&\bord7')
 ass+=event(0,2,'पलक मत झपकाना।',r'\an2\pos(360,1139)\fs47\1c&HD5ECFF&')
 save(W/'Cover.ass',ass)
if __name__=='__main__':captions();cover()

