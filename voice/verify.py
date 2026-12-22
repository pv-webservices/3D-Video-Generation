"""Compare the audition mixes to the existing episode soundtracks and build listening clips."""
import json
from math import log10
import numpy as np
from scipy.io import wavfile
from roles import CONFIG, ROOT, resolve

R = 24000

def load(path):
    return json.loads(path.read_text(encoding='utf8'))

def read(path):
    rate, audio = wavfile.read(path)
    assert rate == R and audio.dtype == np.int16, path
    return audio

def excerpt(x, a, b):
    clip = x[round(a*R):round(b*R)].copy()
    ramp = np.linspace(0, 1, 2400)[:, None]
    clip[:2400] = clip[:2400]*ramp
    clip[-2400:] = clip[-2400:]*ramp[::-1]
    return np.vstack([clip, np.zeros((4800,2),np.int16)])

def check(part):
    folder = ROOT.parent/'Pishach'/part
    old, new = folder/'work', ROOT/'mixes'/part
    cues = load(new/'female-cues.json')
    script = dict(resolve(folder))
    assert [c['cue'] for c in cues] == list(script)
    times = load(new/'timing.json')
    assert [v[:3] for v in times] == [v[:3] for v in load(old/'timing.json')], part
    before, after = [read(d/'narration.wav') for d in (old,new)]
    assert before.shape == after.shape and after.ndim == 1
    mix = read(new/'mix.wav')
    assert mix.shape == (len(after),2)
    allowed = np.zeros(len(after),bool)
    tails = allowed.copy()
    clips = []
    for c in cues:
        slot = c['cue']
        assert script[slot]['file'].name == c['take']
        a,b = c['start'],c['end']
        assert [slot,a,b,c['tempo']] in times
        i,j = round(a*R),round(b*R)
        assert not allowed[i:j].any() and abs(after[i:j].astype(float)).max()>1800
        assert np.any(before[i:j]!=after[i:j]), (part,slot)
        allowed[i:j] = True
        tails[i:j+round(.34*R)] = True
        clips.append(excerpt(mix,a-.115,b+.12))
    outside = np.count_nonzero((before!=after) & ~allowed)
    # The horror double is pitch-shifted over a whole phrase, including its pauses.
    effects = {'Part1':[(89.22,91.86)],'Part2':[(3.7,5.6),(73.12,78.27)]}
    for a,b in effects.get(part,[]):
        tails[round(a*R):round(b*R)] = True
    other = np.count_nonzero(np.any(read(old/'mix.wav')!=mix,axis=1) & ~tails)
    peak = np.max(np.abs(mix.astype(np.int32)))
    print(part,'changed outside slots',outside,'outside reverb',other,'peak',peak,flush=True)
    assert outside == other == 0 and 0<peak<32767
    return dict(cues=len(cues),timings_checked=len(times),unchanged_other_dialogue=True,
                duration_s=len(after)/R,peak_dbfs=round(20*log10(peak/32768),2)), clips

if __name__=='__main__':
    checks, review = {}, []
    for part in sorted(CONFIG['episodes']):
        checks[part], clips = check(part)
        review.extend(clips)
    (ROOT/'verified.json').write_text(json.dumps(checks,indent=2),encoding='utf8')
    wavfile.write(ROOT/'mixes'/'all-cues.wav',R,np.vstack(review))
    preview = []
    for part,first,last in [('Part6',6,8),('Part3',25,26),('Part6',19,19)]:
        new = ROOT/'mixes'/part
        slots = {n:(a,b) for n,a,b,_ in load(new/'timing.json')}
        preview.append(excerpt(read(new/'mix.wav'),slots[first][0]-.14,slots[last][1]+.31))
    wavfile.write(ROOT/'Amma-Hindi-preview.wav',R,np.vstack(preview))
