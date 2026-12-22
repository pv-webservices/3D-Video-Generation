"""Align genuinely separate voices to existing dialogue slots before the episode mix and lip pass."""
import sys,subprocess,json
from pathlib import Path
import numpy as np
from scipy.io import wavfile as wav
from scipy import signal
from roles import resolve,ROOT
R=24000

def source(item):
    path=item['file']
    if not path.exists():
        raise FileNotFoundError(f"Missing {item['role']} take. Run py -3.14 voice/roles.py from the project root with the episode directory as argument.")
    rate,x=wav.read(path)
    assert rate==R and x.ndim==1 and x.dtype==np.int16
    x=x.astype('f')/32768
    active=np.where(abs(x)>.005)[0]
    if not len(active):raise ValueError(f'Silent take: {path}')
    return x[max(0,active[0]-480):active[-1]+850].copy()

def fit(x,length):
    # Pad before stretching to keep the end of a word even on the shortest line.
    speed=len(x)/length
    if not .65<=speed<=1.55:raise ValueError(f'Review timing before mixing (tempo {speed:.2f})')
    for attempt in range(3):
        pad=np.pad(x,(0,5040))
        y=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={speed:.6f}','-f','f32le','-'],input=pad.tobytes()),dtype='<f4')
        active=np.where(abs(y)>.004)[0]
        if not len(active):raise ValueError('Empty stretched voice')
        end=active[-1]
        if end<length-120:break
        speed*=float(end+480)/length
    if end>=length:raise ValueError('Tail of dialogue would be cut off')
    return np.pad(y[:length],(0,max(0,length-len(y)))),speed

def dub(vo,log,directory):
    folder=Path(directory).resolve()
    target=ROOT/'mixes'/folder.name if '--cast-preview' in sys.argv else folder/'work'
    target.mkdir(exist_ok=True,parents=True)
    times={row[0]:(i,row) for i,row in enumerate(log)}
    report=[]
    for cue,item in resolve(folder):
        if cue not in times:
            if '--partial' in sys.argv:continue
            raise ValueError(f'No slot for {folder.name} / {cue}')
        i,(_,a,b,_) = times[cue]
        first,last=round(a*R),round(b*R)
        x=source(item)
        y,speed=fit(x,last-first)
        y=signal.sosfilt(signal.butter(2,85,fs=R,btype='highpass',output='sos'),y)
        # Keep the original dynamic level and emphasize expressive delivery with a soft phrase tail.
        ref=vo[first:last]
        def level(x):
            p=np.mean(x[:len(x)//480*480].reshape(-1,480)**2,axis=1)
            return np.sqrt(p[p>.00008].mean())
        y*=np.interp(np.linspace(0,1,len(y)),[0,.08,.39,.78,1],[.91,1.06,1,1.03,.79])
        y*=level(ref)/level(y)
        y[:100]*=np.linspace(0,1,100)
        y[-120:]*=np.linspace(1,0,120)
        assert np.isfinite(y).all() and np.max(abs(y))>.06
        vo[first:last]=y
        log[i]=(cue,a,b,round(speed,4))
        report.append(dict(cue=cue,text=item['text'],role=item['role'],voice=item['model'],take=item['file'].name,start=a,end=b,tempo=round(speed,4)))
    (target/'female-cues.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf8')
    print('Female dialogue',folder.name,len(report),flush=True)
    return target
