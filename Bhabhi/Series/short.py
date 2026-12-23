"""List narrator takes that are too short for their text, from the saved tokens alone. A low ratio usually means words were dropped."""
import json,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf8')
here=Path(__file__).resolve().parent.parent
for part in sys.argv[1:]:
 p=here/f'Part{part}';women=json.loads((p/'speakers.json').read_text())
 for n,line in enumerate((p/'lines.txt').read_text(encoding='utf8').splitlines(),1):
  f=sorted((p/'work').glob(f'{n:02}-*.json'))
  if str(n) in women or not f:continue
  size=len(json.loads(f[0].read_text()));letters=sum('\u0905'<=c<='\u0939' or '\u093e'<=c<='\u094c' for c in line);r=size/letters
  if r<2.6:print(part,n,round(size/25,2),'s',round(r,2),line)
