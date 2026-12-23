"""Record each line with the project's Hindi cast, in the styles chosen for the Part 1 casting reel. py -3.14 speak.py 2 3 ..."""
import sys,re
from hashlib import sha256
from pathlib import Path
sys.stdout.reconfigure(encoding='utf8')
HOME=Path(__file__).resolve().parents[1];sys.path.insert(0,str(HOME))
from voices import take,styles,save
def name(role,text):return role+'-'+sha256((str(styles[role])+text).encode()).hexdigest()[:10]+'.wav'
def lines(part):
 for raw in (HOME/f'Part{part}/script.tsv').read_text(encoding='utf8').splitlines():
  if raw[0] in '#@':continue
  role,hi=raw.split('\t')[:2];cast,_,borrowed=role.partition(':')
  yield borrowed or {'narr':'noori','false':'aapa'}.get(cast,cast),hi.replace(' / ',' ')
for part in sys.argv[1:]:
 folder=HOME/f'Part{part}/work/takes';folder.mkdir(parents=True,exist_ok=True)
 for role,text in lines(part):
  f=folder/name(role,text)
  if f.exists():continue
  x=take(text,*styles[role]);save(f,x);print(part,role,round(len(x)/24000,2),text,flush=True)
