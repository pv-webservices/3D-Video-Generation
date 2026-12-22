"""Generate each cue from the same conditioning and model as the approved pilot."""
import gc, importlib.util, json, sys, wave, time, os
from pathlib import Path
from hashlib import sha256
import numpy as np
import subprocess
from tokenizers import Tokenizer
here = Path(__file__).resolve().parent
os.chdir(here)
spec = importlib.util.spec_from_file_location("pilot",here.parents[1]/"Stoneman/greybox/pilot/hindi-line.py")
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)
extra = "--extra" in sys.argv
lines = Path("extras.txt" if extra else "lines.txt").read_text(encoding="utf8").splitlines()
assert all(lines)
cache = Path("work/extra" if extra else "work")
cache.mkdir(exist_ok=True, parents=True)
voice_key = sha256(pilot.voice.read_bytes()).hexdigest()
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

def file_id(n):
    return f'{n:02}-'+sha256((voice_key+lines[n-1]).encode()).hexdigest()[:10]

if __name__=='__main__':
    numbers=[int(v) for v in sys.argv[1:] if v.isdigit()] or list(range(1,len(lines)+1))
    
    conditioning=cache/(voice_key[:12]+'.npz')
    if not conditioning.exists():
        audio=subprocess.check_output(['ffmpeg','-v','error','-i',str(pilot.voice),'-ac','1','-ar','24000','-f','f32le','-'])
        enc=pilot.engine('speech_encoder')
        vals=enc.run(None,{'audio_values':np.frombuffer(audio,np.float32)[None,:]})
        np.savez(conditioning,*vals)
        del enc
        gc.collect()
    with np.load(conditioning) as data:cond,prompt,spk,feat=[data[k] for k in data.files]
    missing=[n for n in numbers if not (cache/(file_id(n)+'.json')).exists()]
    if missing:
        tk=Tokenizer.from_file(str(pilot.root/'tokenizer.json'))
        emb=pilot.engine('embed_tokens')
        lm=pilot.engine('language_model_q4')
        for n in missing:
            for cue in [lines[n-1], lines[n-1].replace('।','').replace(',','')+'।',lines[n-1].replace('।','!'), lines[n-1].replace('।','...')]:
                try:
                    tokens=make_tokens(cue)
                    if len(lines[n-1])*1.25<len(tokens)<230:break
                except ValueError:continue
            else:
                log('Retry later',n);continue
            log('Tokens',n,len(tokens),lines[n-1])
            (cache/(file_id(n)+'.json')).write_text(json.dumps(tokens))
        del lm,emb
        gc.collect()
    if '--tokens' in sys.argv:sys.exit(0)
    op=pilot.ort.SessionOptions()
    op.intra_op_num_threads=2
    op.inter_op_num_threads=2
    op.enable_cpu_mem_arena='--low-memory' not in sys.argv
    op.enable_mem_pattern=False
    op.enable_mem_reuse=False
    op.add_session_config_entry('session.disable_prepacking','1')
    op.execution_mode=pilot.ort.ExecutionMode.ORT_PARALLEL
    log('Loading decoder')
    decoder=pilot.ort.InferenceSession(str(pilot.root/'onnx/conditional_decoder.onnx'),op,providers=['CPUExecutionProvider'])
    log('Decoder ready')
    for n in numbers:
        f=cache/(file_id(n)+'.wav')
        if f.exists() or not (cache/(file_id(n)+'.json')).exists(): continue
        log('Decoding',n)
        tokens=json.loads((cache/(file_id(n)+'.json')).read_text())
        y=decoder.run(None,dict(speaker_embeddings=spk,speaker_features=feat,speech_tokens=np.concatenate([prompt,np.array([tokens],np.int64)],axis=1)))[0].ravel()
        assert np.isfinite(y).all() and np.max(abs(y))>.001
        pcm_file(f,y*(.89/np.max(abs(y))))
        log('Spoken',n,len(y)/24000)







