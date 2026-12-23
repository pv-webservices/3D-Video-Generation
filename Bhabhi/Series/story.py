"""Join each part's caption chunks into lines.txt. A line ends at a sentence stop, or at a comma marked in JOINS."""
import re,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf8')
HERE=Path(__file__).resolve().parent.parent
def rows(part):
 """[[hindi, english], ...] grouped by spoken line. A blank or sentence-final chunk closes the group."""
 out=[[]]
 for raw in (HERE/f'Part{part}'/'captions.txt').read_text(encoding='utf8').splitlines():
  hindi,english=raw.split(' / ');out[-1].append((hindi,english))
  if hindi[-1] in '।?!':out.append([])
 return [r for r in out if r]
def lines(part):return [' '.join(h for h,_ in r) for r in rows(part)]
if __name__=='__main__':
 for n in map(int,sys.argv[1:] or '234567'):
  text=lines(n);(HERE/f'Part{n}'/'lines.txt').write_text('\n'.join(text)+'\n',encoding='utf8')
  print(n,len(text),'lines',sum(map(len,text)),'characters')
