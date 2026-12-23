"""Cut the approved Hindi sessions to the locked Director timelines."""
from pathlib import Path
from functools import lru_cache
import json, subprocess, sys
import numpy as np
from scipy import signal, ndimage
from scipy.io import wavfile

R=24000
ROOT=Path(__file__).resolve().parents[1]
P2=ROOT/'Part2/Director'
SESSION=P2/'work/Final/session'
def read(p):
    return json.loads(p.read_text(encoding='utf-8'))
sessions=read(SESSION/'series.json')
local={707}
corrections={502,507,520,531,628,704,705,706,710,713,715,718,724,729,730,731,733,
             813,820,827,828,831,832,834,837,838}
def ix(t):return round(t*R)
def wav(p,mono=False):
    sr,x=wavfile.read(p)
    assert x.dtype==np.int16
    x=x.astype('f')/32768.
    if mono and x.ndim==2:x=x.mean(axis=1)
    if sr!=R:x=signal.resample_poly(x,R,sr,axis=0)
    return x
def write(p,x):
    wavfile.write(p,R,np.rint(np.clip(x,-1,1)*32766).astype('<i2'))
def smooth(x,seconds):
    return np.sqrt(np.maximum(0,ndimage.uniform_filter1d(x.astype(float)**2,ix(seconds))))
def trim(x):
    env=smooth(x,.011)
    use=np.where(env>max(.002,env.max()*.012))[0]
    assert len(use)
    return x[max(0,use[0]-ix(.032)):use[-1]+ix(.062)].copy()
def taper(x,ms=8):
    n=min(len(x)//2,ix(ms/1000))
    r=np.sin(np.linspace(0,np.pi/2,n))**2
    x[:n]*=r
    x[-n:]*=r[::-1]
    return x
@lru_cache(None)
def split(key):
    info=sessions[key]
    data=wav(P2/info['path'],True)
    cues=info['cues']
    boundaries=[ix(.18)]
    for (_,a,b),(_,c,d) in zip(cues,cues[1:]):
        m=ix((b+c)*.5)
        q=m-ix(.166)
        segment=data[q:m+ix(.166)]
        cost=smooth(segment,.054)+.00012*np.linspace(-1,1,len(segment))**2
        boundaries.append(q+int(np.argmin(cost)))
    boundaries.append(min(len(data),ix(cues[-1][-1]+.38)))
    return {line:data[a:b] for (line,_,_),a,b in zip(cues,boundaries,boundaries[1:])}
def repair(number,guide):
    def cut(key,line,start=0,end=180):
        if key=='p2':x=wav(P2/'work/Final/Hindi-Dialogue.wav',True)
        elif key=='p3':x=wav(ROOT/'Part3/Director/work/performance.wav')
        elif key=='here':x=guide
        else:x=trim(split(key)[line])
        return taper(x[ix(start):ix(end)].copy(),4)
    def gap(s):return np.zeros(ix(s))
    if number==419:return cut('here',0,62.813,64.77)
    if number==423:return np.r_[cut('here',0,38.967,39.36),cut('here',0,74.77,75.52)]
    if number==426:return cut('p3',0,59.3,60.39)
    if number==501:return np.r_[taper(cut('ret56',501,0,3.185),19),gap(.039),cut('ret56',501,3.28)]
    if number==518:return np.r_[cut('ret56',518,0,2.33),gap(.29),cut('ret56',518,2.97)]
    if number==602:return np.r_[cut('s6',602,0,.625),cut('p2',0,16.56,17.08),gap(.09),cut('s6',602,1.2)]
    if number==605:return np.r_[cut('p2',0,16.19,17.06),gap(.08),cut('s6',605,.794)]
    if number in (609,822):
        rest=cut('s6',609,1.27) if number==609 else cut('s8b',822,1.42)
        return np.r_[cut('s6',609,0,.755),taper(cut('s8a',803,1.34,1.706),32)*.94,gap(.17),rest]
    if number==701:return np.r_[cut('ret7',701,0,.66),gap(.046),taper(cut('s6',625,.31,.999),27),gap(.36),cut('ret7',701,1.79)]
    if number==702:return np.r_[cut('ret7',702,0,.876),gap(.028),cut('s8b',823,1.559),gap(.24),cut('ret7',702,1.49)]
    if number==712:return np.r_[cut('s7',712,0,.38),cut('ret7',712,.412)]
    if number==720:return np.r_[taper(cut('ret7',701,2.185,2.74),14)*1.17,gap(.079),cut('ret7',720,.751)]
    if number==808:return np.r_[cut('s8a',808,0,.71),cut('ret7',724,1.588,3.24),gap(.06),cut('s8a',808,2.196)]
    if number==816:return np.r_[cut('ret8',816,0,1.06),taper(cut('s8a',803,1.34,1.706),32)*.92,gap(.25),cut('ret8',816,1.79)]
    if number==830:return np.r_[cut('s8b',830,0,.693),gap(.038),cut('s8a',821,.626,1.387),cut('s8b',830,1.444)]
def take(number,row,guide):
    edit=repair(number,guide)
    if edit is not None:return edit,'local edit' if number<500 else 'cast edit'
    if row['text'].startswith('तब तक'):
        return trim(wav(P2/'work/Final/Hindi-Dialogue.wav',True)[ix(104.64):ix(106.84)]),'Part 2 closing line'
    if number==717:
        return trim(wav(P2/sessions['sp']['path'],True)[ix(10.25):ix(11.64)]),'father alternate'
    for k,v in sessions.items():
        if number in local: break
        if k.startswith('ret') != (number in corrections):continue
        if number in {c[0] for c in v['cues']}:
            return trim(split(k)[number]),k
    assert row['voice'] in ('boy','narrator') and (number<500 or number in local),number
    return trim(guide[ix(row['at']):ix(row['end'])]),'local'
def fit(x,length):
    if len(x)<=length:return x,1
    # A short tail keeps the last consonant in the overlap-add window.
    factor=len(x)/length*1.009
    args=['ffmpeg','-nostdin','-loglevel','error','-f','f32le','-ar',str(R),'-ac','1','-i','-',
          '-af',f'apad=pad_dur=0.09,atempo={factor}','-f','f32le','-']
    y=subprocess.check_output(args,input=x.astype('<f').tobytes())
    return np.frombuffer(y,'<f')[:length].copy(),factor
def filt(x,f,band='low'):
    return signal.sosfilt(signal.butter(2,f,btype=band,fs=R,output='sos'),x)
def mix(n):
    w=ROOT/f'Part{n}/Director/work'
    out=w/'SeriesCast'
    out.mkdir(exist_ok=True)
    rows=read(w/'timing.json')
    cues=read(w/'cues.json')
    N=ix(cues['total'])
    guide=wav(w/'performance.wav')
    fx=wav(w/'effects.wav')
    score=wav(w/'score.wav')
    assert len(guide)==len(fx)==len(score)==N
    vo=np.zeros(N,dtype='f')
    room=np.zeros_like(fx)
    log=[]
    for i,row in enumerate(rows):
        num=100*n+row['id']
        who=row['voice']
        a=ix(row['at'])
        b=min(ix(row['end']+.16),ix(rows[i+1]['at']-.058) if i+1<len(rows) else N)
        x,src=take(num,row,guide)
        assert b>a and len(x)>.16*R,num
        x,tempo=fit(x,b-a)
        x=filt(x,88 if who=='ma' else 72,'high')
        if who=='chief':x+=.21*filt(x,400)
        if who=='ma':x+=.09*filt(x,[260,650],'bandpass')-.09*filt(x,[4200,7000],'bandpass')
        env=smooth(x,.045)
        voiced=x[env>env.max()*.105]
        level=-19.2 if src=='local' else -19
        if '!' in row['text']:level=-17.1
        if num in (307,308,619,629,717,809,826,835,839,840):level=-20.4
        x=taper(.94*np.tanh(x*10**(level/20)/np.sqrt(np.mean(voiced**2))/.94))
        vo[a:a+len(x)]=x
        depth={'ma':.82,'chief':1.36,'papa':.78,'nana':.58,'boy':.45}.get(who,.24)
        for j,(delay,amt) in enumerate([(19,.097),(31,.081),(49,.065),(69,.06),(93,.049),(135,.036),(184,.023),(257,.018),(321,.011)]):
            t=a+ix(delay*.001)
            y=filt(x,4800/(1+.23*j))*depth*amt
            room[t:t+len(x)]+=y[:N-t,None]*np.array([1.21,.73])[::(-1)**j]
        if who=='chief':
            y=filt(signal.resample_poly(x,110,100),850)
            t=a+ix(.014)
            room[t:t+len(y)]+=.15*y[:N-t,None]
        log.append(dict(id=num,role=who,source=src,in_time=round(a/R,3),out_time=round((a+len(x))/R,3),speed=round(tempo,3),line=row['text']))
    foley=wav(P2/read(SESSION/'files.json')['F'])
    if foley.ndim==1:foley=foley[:,None]
    samples={'bell':(12.206,17.48,.044,.9),'soft':(12.206,14.4,.044,.37),
             'clink':(4.39,5.4,.04,1.2),'step':(.07,.43,.04,.73),'grab':(2.70,3.25,.08,.86)}
    if n in (3,8):samples['snap']=(22.43,23.41,.4,.76)
    for k,t,g in cues['sounds']:
        if k not in samples:continue
        start,end,offset,amp=samples[k]
        y=foley[ix(start):ix(end)].copy()
        y[:ix(.004)]*=np.linspace(0,1,ix(.004))[:,None]
        y[-ix(.075):]*=np.linspace(1,0,ix(.075))[:,None]
        pos=ix(t-offset)
        if pos<0:y=y[-pos:];pos=0
        fx[pos:pos+len(y)]+=y[:N-pos]*g*amp
    energy=np.sqrt((vo.reshape(-1,250)**2).mean(axis=1))
    duck=np.repeat(np.convolve(np.clip(energy*14,0,1),np.hanning(29)/14,'same'),250)[:,None]
    bed=score*(1.18-.52*duck)+fx*(1.10-.28*duck)
    master=np.tanh((bed+vo[:,None]+room)*.98)
    master[-ix(.2):]*=np.linspace(1,0,ix(.2))[:,None]
    assert np.isfinite(master).all()
    write(out/'Dialogue.wav',vo)
    write(out/'Mix.wav',master)
    (out/'Edit.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf-8')
    print(n,'local',sum(x['source']=='local' for x in log),'of',len(log),'fast',[(x['id'],x['speed']) for x in log if x['speed']>1.12],flush=True)
if __name__=='__main__':
    for i in sys.argv[1:]:mix(int(i))
