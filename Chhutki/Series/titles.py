"""Captions in Part 1's style, changed at the pauses between phrases, both subtitle files and the cover lettering."""
from common import *
DIGIT='०१२३४५६७'[NUMBER];C=clock();T=C['total']
weight=lambda t:sum(1 for ch in t if '\u0905'<=ch<='\u0939' or '\u0958'<=ch<='\u095f')+.5*sum(ch in 'ाीूेैोौ' for ch in t)+(1.6 if t.rstrip()[-1] in ',।!?…' else 0)
def split():
 """[start, end, Hindi, English] for each phrase. A change falls in the quietest moment near its share of the syllables."""
 x=read('performance');hop=240;e=np.sqrt(np.mean(x[:len(x)//hop*hop].reshape(-1,hop)**2,axis=1));e=np.convolve(e,np.hanning(9)/4,'same');rows=[]
 for n,q in enumerate(CUES):
  s0,s1=C['speech'][n];w=np.cumsum([weight(h) for h in q['hindi']]);times=[max(C['starts'][n],s0-.12)]
  for k in w[:-1]/w[-1]:
   mid=s0+k*(s1-s0);j=np.arange(round(100*max(times[-1]+.25,mid-.32)),max(round(100*min(s1-.2,mid+.32)),round(100*max(times[-1]+.25,mid-.32))+1))
   times.append(float(j[np.argmin(e[j]+.02*abs(j/100-mid))]/100))
  times.append(min(C['starts'][n+1],s1+.7));rows+=[(times[j],times[j+1],h,en) for j,(h,en) in enumerate(zip(q['hindi'],q['english']))]
 return rows
def text(t0,t1,label,y,fs,color='30CEFF',fade=True):return event(t0,t1,label,rf'\an2\pos(360,{y})\fs{fs}\1c&H{color}&\bord4'+(r'\fad(37,38)' if fade else ''))
size=lambda h:70 if len(h)<18 else 61 if len(h)<24 else 52 if len(h)<30 else 46
def main():
 rows=split();ass=header;srt=['','']
 for k,(a,b,hi,en) in enumerate(rows,1):
  ass+=text(a,b,hi,1080,size(hi))
  for j,l in enumerate((hi,en)):srt[j]+=f'{k}\n{stamp(a,True)} --> {stamp(b,True)}\n{l}\n\n'
 for j,lang in enumerate(['Hindi','English']):save(lang+'.srt',srt[j])
 save(W/'Hindi.ass',ass)
 save(W/'Cover.ass',header+text(0,3,'भाग '+DIGIT,921,58,'F3F8FF',False)+text(0,3,'छुटकी के दो दाँत',1049,91,fade=False)+text(0,3,TITLE[0],1120,58,'F3F8FF',False))
 (W/'phrases.json').write_text(json.dumps(rows,ensure_ascii=False),encoding='utf8');print(len(rows),'captions')
if __name__=='__main__':main()
