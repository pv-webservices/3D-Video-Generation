"""Short dialogue tests with the installed project Hindi cast."""
from pathlib import Path
import sys, os, json
import numpy as np
os.chdir(Path(__file__).resolve().parent)
sys.path.insert(0,str(Path('../voice').resolve()))
from hindi import Voice,save,phonemes,ROOT
v=Voice()
# Alpha weight and speed. The mimic deliberately takes the exact Ammi read.
styles={'noori':(1,1.02),'ammi':(.32,.94),'dai':(0,.93),'girl':(.86,1.08),'bi':(.12,.85),'aapa':(.67,.88)}
def take(text,w,speed):
 ids=[0]+[v.tk[c] for c in phonemes(text) if c in v.tk]+[0]
 def base(name):return np.fromfile(ROOT/'kokoro'/('hf_'+name+'.bin'),np.float32).reshape(-1,256)[len(ids)-2]
 style=w*base('alpha')+(1-w)*base('beta')
 return v.onnx.run(None,dict(input_ids=np.array([ids],np.int64),style=style[None,:],speed=np.array([speed],np.float32)))[0].ravel()
if __name__=='__main__':
 Path('work').mkdir(exist_ok=True)
 for row in Path('cast.tsv').read_text(encoding='utf8').splitlines():
  role,en,hi,line=row.split('\t')
  if role in styles:
   x=take(line,*styles[role])
   save('work/'+role+'.wav',x)
   print(role,round(len(x)/24000,2))
