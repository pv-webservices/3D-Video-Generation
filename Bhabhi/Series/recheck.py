"""Second hearing for flagged takes. Short clips confuse the recogniser, so each one is played after a take it knows.
Usage, from a part folder: py -3.14 ../Series/recheck.py CARRIER CUE CUE ...   'a21' hears the alternates of cue 21."""
import re,subprocess,sys,tempfile
from pathlib import Path
import numpy as np
from scipy.io import wavfile
SERIES=Path(__file__).resolve().parent;lines=Path('lines.txt').read_text(encoding='utf8').splitlines()
def takes(k):return sorted(Path('work').glob(f"alt-{int(k[1:]):02}-*.wav" if k[0]=='a' else f'{int(k):02}-*.wav'))
carrier,*cues=sys.argv[1:];base=wavfile.read(takes(carrier)[0])[1];gap=np.zeros(9000,'int16');text=[]
with tempfile.TemporaryDirectory() as folder:
 out=Path(folder);(out/'work').mkdir()
 for k in cues:
  for f in takes(k):
   x=wavfile.read(f)[1];on=np.where(abs(x)>500)[0];text.append(lines[int(carrier)-1]+' '+lines[int(re.sub('a','',k))-1]);print(len(text),k,f.name,len(x)/24000,'s, sound',round(on[0]/24000,2),'to',round(on[-1]/24000,2),flush=True)
   wavfile.write(out/'work'/f'{len(text):02}-x.wav',24000,np.concatenate([base,gap,x]))
 (out/'lines.txt').write_text('\n'.join(text),encoding='utf8')
 subprocess.run([sys.executable,str(SERIES.parents[1]/'Pishach/Part8/hear.py'),str(out)])
