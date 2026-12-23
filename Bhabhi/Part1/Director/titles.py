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
def stripped(t):return re.sub(r'[ !।?.…,\n]','',t)
pairs=iter([s.split(' / ') for s in Path('captions.txt').read_text(encoding='utf8').splitlines()])
guides={2:[.43],3:[.54],4:[.53],5:[.49],6:[.42],7:[.455],8:[.47],9:[.39],10:[.4],11:[],12:[.45],13:[.48],15:[.283,.593],16:[.39,.72],17:[.58],18:[.426],19:[.437],20:[.234,.438,.62,.795],21:[.49],22:[.53],23:[.54],24:[.44],25:[.448],26:[.25,.556],28:[.49],29:[.42]}
# Tie word changes to intakes, stops and the final stressed word.
guides.update({4:[.477],6:[.326],7:[.572],8:[.54],10:[.52],12:[.627],16:[.393,.68],17:[.4],18:[.54],19:[.55],20:[.34,.564,.748,.81],21:[.57],23:[.555],24:[.4],25:[.439],26:[.279,.61]})
out=[]
for i,line in enumerate(Path('lines.txt').read_text(encoding='utf8').splitlines(),1):
 buf=''
 parts=[0]+guides.get(i,[])+[1]
 for j in range(len(parts)-1):
  h,e=next(pairs);buf+=h
  times=[a[i-1]+f*(a[i]-a[i-1]) for f in parts[j:j+2]]
  out.append((i,*times,h,e))
 assert stripped(buf)==stripped(line),(i,buf,line)
assert not list(pairs)
def captions():
 ass=header
 sub=['','']
 for k,(i,st,en,hindi,english) in enumerate(out,1):
  for j,x in enumerate([hindi,english]):
   sub[j]+=f'{k}\n{stamp(st,True)} --> {stamp(en,True)}\n{x}\n\n'
  color='33DAFF' if i in (2,3,7,10,11,12,14,17,18,19,20,21,22,23,25,26,29) else 'DDF3FF'
  color='30CEFF'
  z=72 if len(hindi)<18 else 61 if len(hindi)<22 else 52
  y=1065 if i not in [14,2] else 1196
  ass+=event(st,en,hindi,rf'\an2\pos(360,{y})\fs{z}\1c&H{color}&\fad(37,36)')
 ass+=event(85.75,87.5,'भाग २ के लिए FOLLOW करें',r'\an8\pos(360,124)\fs44\1c&H1ADDFF&\bord4\fad(140,50)')
 for j,l in enumerate(['Hindi','English']):save(l+'.srt',sub[j])
 save(W/'Hindi.ass',ass)
 print(len(out),'subtitle intervals')
def cover():
 ass=header+mark
 ass+=event(0,2,'भाग १',r'\an2\pos(360,917)\fs54\1c&HFFF6DF&')
 ass+=event(0,2,'भाभी का घूँघट',r'\an2\pos(360,1057)\fs104\1c&H27C3FF&\bord7')
 ass+=event(0,2,'उस रात मेरे पैर किसने पकड़े थे?',r'\an2\pos(360,1139)\fs47\1c&HD5ECFF&')
 save(W/'Cover.ass',ass)
if __name__=='__main__':captions();cover()

