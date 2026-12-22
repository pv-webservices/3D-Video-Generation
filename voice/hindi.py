from pathlib import Path
import os,sys,ctypes as ct,re,json,wave
import numpy as np
import onnxruntime as ort
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'.tools'))
import espeakng_loader as loader
lib=loader.load_library()
lib.espeak_Initialize.argtypes=[ct.c_int,ct.c_int,ct.c_char_p,ct.c_int]
assert lib.espeak_Initialize(2,0,os.fsencode(Path(loader.get_data_path()).parent),0)>0
assert lib.espeak_SetVoiceByName(b'hi')==0
lib.espeak_TextToPhonemes.restype=ct.c_char_p
lib.espeak_TextToPhonemes.argtypes=[ct.POINTER(ct.c_char_p),ct.c_int,ct.c_int]
def phonemes(text):
    result=''
    for word in re.split('([।!?,.])',text):
        if not word.strip():continue
        if word in '।!?,.':
            result+=word.replace('।','.')+' '
            continue
        raw=ct.c_char_p(word.strip().encode())
        while raw.value:
            s=lib.espeak_TextToPhonemes(ct.byref(raw),1,2)
            result+=s.decode().strip()
    return result.strip()
class Voice:
    def __init__(self):
        path=ROOT/'kokoro'
        self.tk=json.loads((path/'tokenizer.json').read_text(encoding='utf8'))['model']['vocab']
        op=ort.SessionOptions()
        op.intra_op_num_threads=2
        op.inter_op_num_threads=1
        self.onnx=ort.InferenceSession(str(path/'model_quantized.onnx'),op,providers=['CPUExecutionProvider'])
    def speak(self,text,role,speed=1):
        ipa=phonemes(text)
        ids=[0]+[self.tk[c] for c in ipa if c in self.tk]+[0]
        if not 3<=len(ids)<=512 or speed<=0:
            raise ValueError('Use one short Hindi line and a positive speed.')
        style=np.fromfile(ROOT/'kokoro'/(role+'.bin'),np.float32).reshape(-1,256)[len(ids)-2]
        out=self.onnx.run(None,dict(input_ids=np.array([ids],np.int64),style=style[None,:],speed=np.array([speed],np.float32)))
        return out[0].ravel()
def save(path,x):
    with wave.open(str(path),'wb') as w:
        w.setparams((1,2,24000,0,'NONE','NONE'))
        w.writeframes(np.rint(x*27600/np.max(abs(x))).astype('<i2').tobytes())
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description='Render one line of Hindi dialogue locally.')
    parser.add_argument('--voice',choices=['hf_alpha','hf_beta'],default='hf_alpha')
    parser.add_argument('--text',required=True)
    parser.add_argument('--speed',type=float,default=.93)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    line=Voice().speak(args.text,args.voice,args.speed)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    save(args.output,line)

