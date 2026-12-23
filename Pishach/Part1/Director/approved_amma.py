"""Assemble the approved one-off Hindi audition in the three Part 1 editions."""
import hashlib
import json
from pathlib import Path
import subprocess as sp

import numpy as np
from scipy.io import wavfile
from scipy import signal

from amma_mix import R, N, W, get, space, idx, cut, ramp, write
from amma_export import original, info, sha
from finish import BASE, ff, metrics

folder = W/'Amma'/'Approved'
take = Path('Amma-Hindi-Audition.wav')
# Cue, episode patch, source selection in the approved voice-only WAV, entry and room depth.
cues = [
    (202, 6.83, 8.84, .275, 1.82, 6.94, .16),
    (213, 45.56, 46.93, 2.48, 3.69, 45.59, 1),
    (15, 49.81, 51.92, 3.86, 5.68, 49.81, .84),
    (27, 89.20, 92.28, 6.65, 9.33, 89.23, .98),
]
windows = [(4.917,8.458), (43.583,51.5), (85.79,91.958)]
source_hash = '2d34076907f39310c89d1b3c0c41ec03e4a8f35d85d268135107548c07099360'

def assemble(voice, cast):
    name = 'Project-Cast' if cast else 'Main'
    original_mix = get(W/('castMix.wav' if cast else 'mix.wav'))
    mix = original_mix.copy()
    stem = get(W/('cast.wav' if cast else 'base.wav'))
    timing = {r['id']:r for r in json.loads((W/'timing.json').read_text())}
    music, fx = get(W/'score.wav'), get(W/'effects.wav')
    keep = np.ones(N, dtype=bool)
    for role, a,b, left,right, entry, depth in cues:
        if cast:
            item = timing[role]
            stem[cut(item['at'],item['end'])] = 0
        x = voice[cut(left,right)] * .99
        x *= ramp(len(x),.026)
        offset = idx(entry)-idx(a)
        dry = stem[cut(a,b)]
        assert offset >= 0 and offset+len(x) <= len(dry)
        dialogue = np.repeat(dry[:,None],2,axis=1).astype('float64')
        room = space(x,depth)
        length = min(len(room),len(dry)-offset)
        dialogue[offset:offset+length] += room[:length]
        # Same level automation, timing and room as the signed-off scene preview.
        side = stem[idx(a)-3600:idx(b)+3600].copy()
        side[offset+3600:offset+3600+len(x)] += x
        env = np.sqrt(np.mean(side.reshape(-1,240)**2,axis=1))
        duck = np.repeat(np.convolve(np.clip(env*11,0,1),np.hanning(25)/12,'same'),240)[3600:-3600,None]
        bg = music[cut(a,b)]*(1.14-.48*duck)+fx[cut(a,b)]*(1.12-.35*duck)
        new = np.tanh(dialogue*(1.03 if cast else .86) + bg*(1 if cast else .88))
        w = ramp(len(dry),.032)[:,None]
        mix[cut(a,b)] = original_mix[cut(a,b)]*(1-w) + new*w
        keep[cut(a,b)] = False
    wav = folder/(name+'.wav')
    write(wav,mix)
    pcm = get(wav)
    assert np.array_equal(pcm[keep],original_mix[keep])
    stats = {'unchanged_interleaved_samples':int(2*keep.sum())}
    reference = W/'Amma'/'OneOff'/'scene-mix.wav'
    if not cast and reference.exists():
        seq=[]
        for a,b in windows:
            y=pcm[round(a*24)*1000:round(b*24)*1000].copy()
            y*=ramp(len(y),.021)[:,None]
            seq.append(y)
        err = np.abs(get(reference)-np.concatenate(seq))
        stats['preview_peak_difference_pcm16'] = round(float(err.max())*32768,3)
        assert err.max()*32768<=3, stats
    print(name,stats,flush=True)
    track = folder/(name+'.m4a')
    gain = .5 if cast else .7
    ff('-i',wav,'-af',f'aresample=48000,volume={gain}dB,alimiter=limit=0.827:attack=5:release=70:level=false:latency=true','-c:a','aac','-b:a','192k',track)
    return track, stats

def export(tag, track):
    old = original(tag)
    dest = BASE+'-Final'+tag+'.mp4'
    ff('-i',old,'-i',track,'-map','0:v:0','-map','1:a:0','-c','copy','-map_metadata','0','-metadata:s:a:0','language=hin','-movflags','+faststart',dest)
    streams = info(dest)
    v,a = streams
    assert streams == info(old) and v['nb_frames']=='2424' and a['channels']==2
    assert float(v['duration'])==float(a['duration'])==101
    pic, audio = sha(dest,'v'), sha(dest,'a')
    assert pic==sha(old,'v') and audio==sha(track,'a')
    level=metrics(dest)
    print(dest,level,flush=True)
    assert -16.6<=level['lufs']<=-15.4 and level['peak']<-1
    return dict(streams=streams,video=pic,audio=audio,levels=level)

if __name__=='__main__':
    folder.mkdir(exist_ok=True,parents=True)
    assert hashlib.sha256(take.read_bytes()).hexdigest()==source_hash
    rate, raw=wavfile.read(take)
    assert rate==48000 and raw.dtype==np.int16
    voice=signal.resample_poly((raw.astype('float64')/32767).mean(axis=1),1,2)
    main,primary=assemble(voice,False)
    alt,secondary=assemble(voice,True)
    movies={tag:export(tag,alt if tag=='-Project-Cast' else main) for tag in ('','-Clean','-Project-Cast')}
    assert movies['']['audio']==movies['-Clean']['audio']!=movies['-Project-Cast']['audio']
    (folder/'verified.json').write_text(json.dumps(dict(take=source_hash,main=primary,alternate=secondary,editions=movies),indent=2))
