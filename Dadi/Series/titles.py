"""Burned captions, both subtitle files, the follow and subscribe card and the cover lettering."""
from common import *
C=clock();T=C['total'];END=round((BASE+T)*FPS)/FPS
weight=lambda t:sum(1 for ch in t if '\u0905'<=ch<='\u0939' or '\u0958'<=ch<='\u095f')+.5*sum(ch in 'ाीूेैोौ' for ch in t)+(1.6 if t.rstrip()[-1] in ',।!?…' else 0)
def added():
 """[start, end, Hindi, English, role] for each phrase made here. A change falls in the quietest moment near its share of the syllables."""
 x=read('performance');hop=240;e=np.sqrt(np.mean(x[:len(x)//hop*hop].reshape(-1,hop)**2,axis=1));e=np.convolve(e,np.hanning(9)/4,'same');rows=[]
 for n,q in enumerate(CUES):
  s0,s1=C['speech'][n];w=np.cumsum([weight(h) for h in q['hindi']]);times=[max(C['starts'][n],s0-.12)]
  for k in w[:-1]/w[-1]:
   mid=s0+k*(s1-s0);lo=round(100*max(times[-1]+.25,mid-.32));j=np.arange(lo,max(round(100*min(s1-.2,mid+.32)),lo+1));times.append(float(j[np.argmin(e[j]+.02*abs(j/100-mid))]/100))
  times.append(min(C['starts'][n+1],s1+.7));rows+=[(BASE+times[j],BASE+times[j+1],h,en,q['role']) for j,(h,en) in enumerate(zip(q['hindi'],q['english']))]
 return rows
def supplied():
 own=story();nexts=[r[0] for r in own[1:]]+[BASE]
 return [(a,min(b+.7,k),hi,en,who) for (a,b,who,hi,en),k in zip(own,nexts)]
def text(t0,t1,label,y,fs,color='30CEFF',fade=True):return event(t0,t1,label,rf'\an2\pos(360,{y})\fs{fs}\1c&H{color}&\bord4'+(r'\fad(37,38)' if fade else ''))
size=lambda h:70 if len(h)<18 else 61 if len(h)<24 else 52 if len(h)<30 else 46
def pill(t0,t1,x,y,w,h,label,fs,fill,ink,press):
 """A rounded button that pops in, and dips once when pressed."""
 r=h//2;c=round(.448*r);shape=f'm {r} 0 l {w-r} 0 b {w-c} 0 {w} {r-c} {w} {r} b {w} {r+c} {w-c} {h} {w-r} {h} l {r} {h} b {c} {h} 0 {r+c} 0 {r} b 0 {r-c} {c} 0 {r} 0'
 p=round(1000*(press-t0));pop=r'\fscx40\fscy40\t(0,130,\fscx108\fscy108)\t(130,230,\fscx100\fscy100)'+rf'\t({p},{p+90},\fscx90\fscy90)\t({p+90},{p+240},\fscx100\fscy100)'
 return event(t0,t1,shape,rf'\an5\pos({x},{y})\p1\1c&H{fill}&\3c&HF3F8FF&\bord5\shad0\fad(60,0)'+pop)+event(t0,t1,label,rf'\an5\pos({x},{y})\fs{fs}\1c&H{ink}&\bord0\shad0\fad(60,0)'+pop)
def card(rows):
 """Part of the picture in both editions."""
 last=[r for r in rows if r[4]=='outro'];t0,t1=last[0][0],last[1][0];back=[r for r in rows if r[4]=='recap']
 label=event(back[0][0]-.1,back[-1][1],'अब तक की कहानी',r'\an5\pos(360,150)\fs46\1c&HF3F8FF&\bord4\fad(200,150)') if back else ''
 return header+label+event(t0,END,f'भाग {DIGITS[NUMBER+1]} के लिए' if NUMBER<5 else 'ऐसी और कहानियाँ',r'\an5\pos(360,1010)\fs74\1c&H30CEFF&\bord5\fad(80,0)')+pill(t1,END,178,1130,270,104,'फ़ॉलो करें',54,'30CEFF','160D0D',t1+1.5)+pill(t1+.5,END,508,1130,340,104,'सब्सक्राइब करें',50,'2A22D8','FFFFFF',t1+1.95)
def main():
 rows=supplied()+added() if BASE else added();ass=header;srt=['',''];save(W/'Card.ass',card(rows))
 for k,(a,b,hi,en,role) in enumerate(rows,1):
  if role!='outro':ass+=text(a,b,hi,1080,size(hi))
  for j,l in enumerate((hi,en)):srt[j]+=f'{k}\n{stamp(a,True)} --> {stamp(b,True)}\n{l}\n\n'
 for j,lang in enumerate(['Hindi','English']):save(PART/(lang+'.srt'),srt[j])
 save(W/'Hindi.ass',ass);save(W/'Cover.ass',header+text(0,3,'भाग '+DIGITS[NUMBER],905,58,'F3F8FF',False)+text(0,3,SERIES_NAME,1030,84,fade=False)+text(0,3,TITLE[0],1112,62,'F3F8FF',False))
 (W/'phrases.json').write_text(json.dumps([r[:4] for r in rows if r[4]!='outro'],ensure_ascii=False),encoding='utf8');print(len(rows),'captions')
if __name__=='__main__':main()
