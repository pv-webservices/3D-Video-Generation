"""Generate each cue from the same conditioning and model as the approved pilot."""
import gc, importlib.util, json, sys, wave, time, os
from pathlib import Path
from hashlib import sha256
import numpy as np
import subprocess
from tokenizers import Tokenizer
here = Path(__file__).resolve().parent
PARTS=[int(a[1:]) for a in sys.argv[1:] if a[0]=="P"]
spec = importlib.util.spec_from_file_location("pilot",here.parents[1]/"Stoneman/greybox/pilot/hindi-line.py")
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)
def log(*args):
    print(time.strftime('%H:%M:%S'), *args, flush=True)

def make_tokens(text):
    ids = np.array([tk.encode('[hi]'+text.replace('।','.')).ids],np.int64)
    assert tk.token_to_id('[UNK]') not in ids
    pos = np.where(ids>=6561,0,np.arange(ids.shape[1])[None]-1).astype(np.int64)
    history={p.name:np.empty((1,16,0,64),np.float32) for p in lm.get_inputs() if p.name.startswith('past_key_values.')}
    length=0
    toks=[]
    for i in range(235):
        x=emb.run(None,dict(input_ids=ids,position_ids=pos,exaggeration=np.array([.52],np.float32)))[0]
        if not i:x=np.concatenate([cond,x],axis=1)
        length+=x.shape[1]
        scores,*kv=lm.run(None,dict(history,inputs_embeds=x,attention_mask=np.ones((1,length),np.int64)))
        history=dict(zip(history,kv))
        logits=scores[0,-1,:]
        used=list(set([6561]+toks))
        logits[used]=np.where(logits[used]>0,logits[used]/1.2,logits[used]*1.2)
        n=int(np.argmax(logits))
        if n==6562:break
        toks.append(n)
        if len(toks)>18 and len(set(toks[-18:]))==1:raise ValueError('Repetition, revise this cue: '+text)
        ids=np.array([[n]],np.int64)
        pos=np.array([[i+1]],np.int64)
    return toks

def pcm_file(name,y):
    with wave.open(str(name),'wb') as w:
        w.setparams((1,2,24000,0,'NONE','NONE'))
        w.writeframes(np.rint(y*32767).astype('<i2').tobytes())


voice_key=sha256(pilot.voice.read_bytes()).hexdigest()
def file_id(n,line):
    return f'{n:02}-'+sha256((voice_key+line).encode()).hexdigest()[:10]
def script(part):
    """Cue number, text and cache path for each line the shared narrator model speaks."""
    folder=here.parent/f'Part{part}'
    women=json.loads((folder/'speakers.json').read_text())
    for n,line in enumerate((folder/'lines.txt').read_text(encoding='utf8').splitlines(),1):
        if str(n) not in women:yield n,line,folder/'work'/file_id(n,line)
    extra=folder/'extras.json' # Lead-in readings for lines the model clips. {"cue": ["reading", ...]}
    if extra.exists():
        for n,options in json.loads(extra.read_text(encoding='utf8')).items():
            for j,line in enumerate(options):yield int(n),line,folder/'work'/('alt-'+file_id(int(n),line))

if __name__=='__main__':
    jobs=[(p,*row) for p in PARTS for row in script(p)]
    with np.load(here.parent/'Part1/work'/(voice_key[:12]+'.npz')) as data:cond,prompt,spk,feat=[data[k] for k in data.files]
    missing=[j for j in jobs if not Path(str(j[3])+'.json').exists()]
    log(len(jobs),'lines',len(missing),'to tokenise')
    if missing:
        tk=Tokenizer.from_file(str(pilot.root/'tokenizer.json'))
        emb=pilot.engine('embed_tokens')
        lm=pilot.engine('language_model_q4')
        for part,n,line,path in missing:
            for cue in [line,line.replace('।','').replace(',','')+'।',line.replace('।','!'),line.replace('।','...')]:
                try:
                    tokens=make_tokens(cue)
                    if len(line)*1.1<len(tokens)<230:break
                except ValueError:continue
            else:
                log('RETRY',part,n,line);continue
            log('Tokens',part,n,len(tokens))
            Path(str(path)+'.json').write_text(json.dumps(tokens))
        del lm,emb
        gc.collect()
    op=pilot.ort.SessionOptions()
    op.intra_op_num_threads=2
    op.inter_op_num_threads=2
    op.enable_cpu_mem_arena=False
    op.enable_mem_pattern=False
    op.enable_mem_reuse=False
    op.add_session_config_entry('session.disable_prepacking','1')
    op.execution_mode=pilot.ort.ExecutionMode.ORT_PARALLEL
    decoder=pilot.ort.InferenceSession(str(pilot.root/'onnx/conditional_decoder.onnx'),op,providers=['CPUExecutionProvider'])
    log('Decoder ready')
    for part,n,line,path in jobs:
        wav,js=Path(str(path)+'.wav'),Path(str(path)+'.json')
        if wav.exists() or not js.exists():continue
        tokens=json.loads(js.read_text())
        y=decoder.run(None,dict(speaker_embeddings=spk,speaker_features=feat,speech_tokens=np.concatenate([prompt,np.array([tokens],np.int64)],axis=1)))[0].ravel()
        assert np.isfinite(y).all() and np.max(abs(y))>.001
        pcm_file(wav,y*(.89/np.max(abs(y))))
        log('Spoken',part,n,round(len(y)/24000,2))
    log('Complete')
