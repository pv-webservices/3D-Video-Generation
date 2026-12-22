"""Assemble cue-accurate mono audio, without music or cues from the pilot."""
from timing import bounds, lines, read, source, silence, rate, Path, np, wave
import subprocess as sp
import json, re

dest=Path("Stoneman-HI.wav")
# Cue 1 is decoded directly from the approved four-second preview.
# Slightly slow faster deliveries. Keep natural internal pauses and leave room for effects.
pace={2:.93,4:.98,8:.94,9:.91,11:.94,12:.957,13:.94,14:.94}
delay={2:.12,4:.12,7:.16,8:.14,9:.13,11:.15,13:.16,14:.13}
def ff(x,filters,measure=False):
    cmd=['ffmpeg','-hide_banner','-v','info' if measure else 'error','-f','f32le','-ar',str(rate),'-ac','1','-i','pipe:0','-af',filters]
    c=sp.run(cmd+['-ar',str(rate),'-ac','1','-f','f32le','pipe:1'],input=x.astype('<f4').tobytes(),capture_output=True,check=True)
    if measure:
        data=c.stderr.decode(errors='replace')
        return float(re.findall(r'I:\s+([-0-9.]+) LUFS',data)[-1]),float(re.findall(r'Peak:\s+([-0-9.]+) dBFS',data)[-1])
    return np.frombuffer(c.stdout,dtype='<f4').copy()
def loud(x):return ff(x,'ebur128=peak=true',True)
def process(i,x,dur):
    if i==1:
        assert len(x)==4*rate
        return x,1,0
    gaps=silence(x,-46)
    start=gaps[0][1] if gaps and gaps[0][0]==0 else 0
    stop=gaps[-1][0] if gaps and abs(gaps[-1][1]-len(x)/rate)<.015 else len(x)/rate
    lead=max(0,int((start-delay.get(i,.115))*rate))
    y=x[lead:min(len(x),round((stop+.085)*rate))]
    speed=max(pace.get(i,1),len(y)/(rate*(dur-.115)))
    if speed>1.2:raise ValueError(f'Cue {i} needs more room')
    effects=['highpass=f=55']
    if abs(speed-1)>.001:effects.append(f'atempo={speed:.6f}')
    y=ff(y,','.join(effects))
    assert len(y)<dur*rate
    y[:180]*=np.linspace(0,1,180)
    y[-480:]*=np.linspace(1,0,480)
    lu,tp=loud(y)
    gain=np.clip(-17.9-lu,-4,4)
    y*=10**(gain/20)
    # Round only very brief peaks above -2 dBFS, keeping normal speech uncompressed.
    a=np.abs(y);m=a>.78
    y[m]=np.sign(y[m])*(.78+.097*np.tanh((a[m]-.78)/.097))
    return y,speed,float(gain)

def assemble():
    combined=np.zeros(60*rate,np.float32)
    info=[]
    for i in range(1,len(lines)+1):
        begin,end=bounds[i-1:i+1]
        x=read(source(i))
        y,speed,gain=process(i,x,end-begin)
        combined[begin*rate:begin*rate+len(y)]=y
        lu,tp=loud(y)
        stats=dict(cue=i,slot=[begin,end],duration=round(len(y)/rate,4),tempo=round(speed,4),gain=round(gain,2),lufs=lu,peak=tp)
        print(i,stats['duration'],stats['tempo'],lu,tp,silence(y))
        info.append(stats)
    assert np.array_equal(combined[:4*rate],read(source(1)))
    with wave.open(str(dest),'wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(np.rint(combined*32768).astype('<i2').tobytes())
    assert len(read(dest))==1440000
    summary=dict(cues=info,measurements=loud(combined))
    print(summary['measurements'])
    Path("work/mix-checks.json").write_text(json.dumps(summary,indent=2))
    sp.run(['ffmpeg','-v','error','-y','-i',str(dest),'-metadata','title=Stoneman | Hindi narration','-metadata','language=hin','-codec:a','libmp3lame','-b:a','128k',str(dest.with_suffix('.mp3'))],check=True)

if __name__=='__main__':assemble()
