"""Transcribe the finished voice track line by line, after pacing, pitch and voice changes. From Chhutki/PartN: py -3.14 ../Series/listen.py [mix] [cue ...]"""
import sys,json,difflib,importlib.util
from pathlib import Path
import numpy as np,torch
from scipy import signal
from scipy.io import wavfile
sys.stdout.reconfigure(encoding='utf8')
spec=importlib.util.spec_from_file_location('hear',Path(__file__).resolve().parents[2]/'Pishach/Part8/hear.py');hear=importlib.util.module_from_spec(spec);spec.loader.exec_module(hear);torch.set_num_threads(2)
speech=json.loads(Path('work/cues.json').read_text(encoding='utf8'))['speech']
lines=[r.split('\t')[1].replace(' / ',' ') for r in Path('script.tsv').read_text(encoding='utf8').splitlines() if r and r[0] not in '#@']
assert len(lines)==len(speech)
mixed='mix' in sys.argv;only=[int(a) for a in sys.argv[1:] if a.isdigit()]
r,x=wavfile.read('work/mix.wav' if mixed else 'work/performance.wav');x=x.astype('f')/32768;x=x if x.ndim==1 else x.mean(1)
rows=[(n,a,b) for n,(a,b) in enumerate(speech,1) if b>a and (not only or n in only)]
fx,tk,m=hear.WhisperFeatureExtractor(),hear.WhisperTokenizer.from_pretrained(hear.TINY),hear.model()
head=[tk.convert_tokens_to_ids('<|startoftranscript|>')]+tk.convert_tokens_to_ids(['<|hi|>','<|transcribe|>','<|notimestamps|>']);eot=tk.convert_tokens_to_ids('<|endoftext|>')
scores=[]
for i in range(0,len(rows),8):
 clips=[signal.resample_poly(np.pad(x[max(0,round((a-.12)*r)):round((b+.15)*r)],(4800,4800)),16000//1000,r//1000).astype('f') for _,a,b in rows[i:i+8]]
 with torch.inference_mode():
  enc=m.model.encoder(fx(clips,sampling_rate=16000,return_tensors='pt').input_features);ids=torch.tensor([head]*len(clips));step=ids;past=None;done=torch.zeros(len(clips),dtype=torch.bool)
  for _ in range(90):
   out=m(encoder_outputs=enc,decoder_input_ids=step,past_key_values=past,use_cache=True);past=out.past_key_values;nxt=out.logits[:,-1].argmax(-1);nxt[done]=eot;step=nxt[:,None];ids=torch.cat([ids,step],1);done|=nxt==eot
   if done.all():break
 for (n,_,_),row in zip(rows[i:i+8],ids):
  text=tk.decode(row[len(head):],skip_special_tokens=True);s=difflib.SequenceMatcher(None,hear.skeleton(lines[n-1]),hear.skeleton(text),autojunk=False).ratio();scores.append(s)
  print(f'{n:2} {s:.2f}','<<' if s<.6 else '  ',lines[n-1],'|',text.strip(),flush=True)
print('mean',round(float(np.mean(scores)),3))
