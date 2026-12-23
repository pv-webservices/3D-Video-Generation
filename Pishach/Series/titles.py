"""Captions snapped to the pauses in the performance, the title card, the watermark and the cover text."""
from common import *
import unicodedata
DIGIT='०१२३४५६७८'[NUMBER]
C=cues();a=C['starts'];T=C['total'];HANDLE='@the.horror.storiesss'
def stamp(t,srt=False):
 m,c=divmod(round(t*100),6000);return f'00:{m:02}:{c//100:02},{c%100*10:03}' if srt else f'0:{m:02}:{c//100:02}.{c%100:02}'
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
def event(st,en,text,tags='',style='Story'):return f'Dialogue: 0,{stamp(st)},{stamp(en)},{style},,0,0,0,,{{{tags}}}{text}\n'
def save(f,s):Path(f).write_text(s,encoding='utf-8-sig')
mark=event(0,T+.5,HANDLE,r'\an8\pos(360,62)','Mark')
stripped=lambda t:re.sub(r'[ !।?.…,|\n\u093c]','',unicodedata.normalize('NFD',t))
weight=lambda t:sum(1 for ch in t if '\u0905'<=ch<='\u0939' or '\u0958'<=ch<='\u095f')+.55*t.count('ा')+.5*sum(t.count(v) for v in 'ीूेैोौ')+(1.6 if t.rstrip()[-1] in ',।!?' else 0)
def splits():
 """Chunk times. A change falls in the quietest 10 ms near its share of the syllables."""
 x=read('performance');hop=240;e=np.sqrt(np.mean(x[:len(x)//hop*hop].reshape(-1,hop)**2,axis=1));e=np.convolve(e,np.hanning(9)/4,'same')
 rows=[r.split(' / ') for r in (PART/'captions.txt').read_text(encoding='utf8').splitlines()];out=[];k=0
 for i,line in enumerate(LINES,1):
  if i in SILENT:
   while k<len(rows) and stripped(line).startswith(stripped(rows[k][0])) or k<len(rows) and stripped(rows[k][0]) in stripped(line):k+=1
   continue
  group=[];text=''
  while stripped(text)!=stripped(line):text+=rows[k][0];group.append(rows[k]);k+=1;assert len(text)<200,(i,text,line)
  s0,s1=C['speech'][i-1];w=np.cumsum([weight(h) for h,_ in group]);times=[a[i-1]]
  for q in w[:-1]/w[-1]:
   mid=s0+q*(s1-s0);lo,hi=[round(v*100) for v in (max(times[-1]+.22,mid-.3),min(s1-.15,mid+.3))]
   j=np.arange(lo,max(hi,lo+1));times.append(float(j[np.argmin(e[j]+.02*abs(j/100-mid))]/100))
  times.append(min(a[i],s1+.75))
  out+=[(i,times[j],times[j+1],h,en) for j,(h,en) in enumerate(group)]
 assert k==len(rows);return out
out=splits()
def captions():
 ass=header;sub=['','']
 low=PLAN.get('LOW',[])
 for k,(i,st,en,hindi,english) in enumerate(out,1):
  for j,x in enumerate([hindi,english]):sub[j]+=f'{k}\n{stamp(st,True)} --> {stamp(en,True)}\n{x.replace("|",chr(10))}\n\n'
  longest=max(map(len,hindi.split('|')));z=70 if longest<=18 else 62 if longest<23 else 54;y=1100 if '|' in hindi else 1068
  ass+=event(st,en,hindi.replace('|',r'\N'),rf'\an2\pos(360,{1172 if i in low else y})\fs{z}\1c&H30CEFF&\fad(37,36)')
 t=C['title'];ass+=event(t,t+1.9,'पिशाचों का गाँव',r'\an2\pos(360,330)\fs90\1c&H27C3FF&\bord7\fad(160,180)')
 ass+=event(t,t+1.9,f'भाग {DIGIT} • {PLAN["TITLE"]}',r'\an2\pos(360,404)\fs50\1c&HFFF6DF&\fad(240,180)')
 ass+=event(a[min(SILENT)-1]+.1 if SILENT else T-3.1,T-.15,PLAN['END'],r'\an8\pos(360,124)\fs44\1c&H1ADDFF&\bord4\fad(140,50)')
 for j,l in enumerate(['Hindi','English']):save(l+'.srt',sub[j])
 save(W/'Hindi.ass',ass);save(W/'Mark.ass',header+mark);print(len(out),'subtitle intervals')
def cover():
 ass=header+mark+event(0,2,f'भाग {DIGIT}',r'\an2\pos(360,917)\fs54\1c&HFFF6DF&')+event(0,2,'पिशाचों का गाँव',r'\an2\pos(360,1057)\fs98\1c&H27C3FF&\bord7')
 save(W/'Cover.ass',ass+event(0,2,PLAN['COVER'],r'\an2\pos(360,1139)\fs47\1c&HD5ECFF&'))
if __name__=='__main__':captions();cover()
