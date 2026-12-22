"""Place the takes on the clock, write the lip envelope, then mix voice, score and effects."""
import json, os, subprocess as sp, sys
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile as wav
from takes import R, MA, NANA, PAPA, take, take_path, pitch
os.chdir(Path(__file__).parent)
cues = json.loads(Path('work/cues.json').read_text())
starts, TOTAL, PACE, LEAD = cues['starts'], cues['total'], cues['pace'], cues['lead']
N = round(TOTAL*R)
vo, log = np.zeros(N, 'f'), []

def read(p):
    rate, x = wav.read(p)
    assert rate == R, p
    return x.astype('f')/32768

def stretch(x):
    out = sp.check_output(['ffmpeg','-v','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af',f'atempo={PACE}','-f','f32le','-'], input=x.astype('f').tobytes())
    return np.frombuffer(out, dtype='f').copy()

def place(n, start, limit, x, level=-17.7):
    x = signal.sosfilt(signal.butter(2, 85, fs=R, btype='highpass', output='sos'), x).astype('f')
    blocks = np.mean(x[:len(x)//480*480].reshape(-1, 480)**2, axis=1)
    x *= 10**(level/20)/np.sqrt(blocks[blocks > .00008].mean())
    x[:128] *= np.linspace(0, 1, 128)
    x[-502:] *= np.linspace(1, 0, 502)
    a = round(start*R)
    assert a+len(x) <= round(limit*R)+400, (n, start, len(x)/R, limit)
    vo[a:a+len(x)] += x
    log.append((n, round(a/R, 3), round((a+len(x))/R, 3), PACE))

def voice(n):
    """Papa's voice is rough and close after ten years of silence: a little darker than the rest."""
    x = take(n)
    if n in PAPA:
        low = signal.sosfilt(signal.butter(2, 2600, fs=R, output='sos'), x)
        x = .55*low+.45*x
    return x.astype('f')

# The tag is already performed at final speed. Keep the cue clock and reveal fixed.
tag_dir = Path(__file__).resolve().parent.parent / 'Signoff'
episode = int(Path(__file__).resolve().parent.name[4:])
tagged = Path('lines.txt').read_text(encoding='utf8').splitlines()[-1].strip() == 'तब तक, पलक मत झपकाना।'
for n, (a, b) in enumerate(zip(starts, starts[1:]), 1):
    if tagged and n == len(starts)-1:
        place(n, a+LEAD, b, read(tag_dir/f'voice{episode}.wav'), -17.95)
        log[-1] = (*log[-1][:3], 1.0)
        continue
    if not take_path(n, 'wav'):
        if '--partial' in sys.argv: continue
        raise FileNotFoundError(f'No voice take for cue {n}')
    place(n, a+LEAD, b, stretch(voice(n)), -16.8 if n in MA+NANA+PAPA else -17.7)
# Replace only direct dialogue before room reflections and mouth animation.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'voice'))
from dialogue import dub
audio_out = dub(vo, log, Path(__file__).resolve().parent)
vo = .83*np.tanh(vo/.83)
wav.write(str(audio_out/'narration.wav'), R, (vo*32767).astype('int16'))
(audio_out/'timing.json').write_text(json.dumps(log))
energy = np.sqrt(np.mean(vo[:N//1000*1000].reshape(-1, 1000)**2, axis=1))
lips = np.clip(np.convolve(energy, [.24,.59,.17], mode='same')*5.6-.039, 0, 1)**.67
(audio_out/'lips.json').write_text(json.dumps([round(float(x), 3) for x in lips]))
if '--partial' in sys.argv: sys.exit(0)

mix = read('work/score.wav')*.895+read('work/effects.wav')*.813
for j in (0, 1):
    for d, v in [(.039,.053),(.086,.044),(.154,.029),(.275,.014)]:
        k = round(R*d*(1+j*.23))
        mix[k:, j] += vo[:-k]*v
for n in MA+NANA+PAPA:
    i, end = round(starts[n-1]*R), round(starts[n]*R)
    x, d = vo[i:end], round(.127*R)
    for j in (0, 1):
        k = d+j*647
        mix[i+k:end, j] += x[:-k]*(.16 if n in PAPA else .1)
        if n == PAPA[0]:                       # the pishach half speaks under him
            deep = pitch(x, 76)[:len(x)]; mix[i:i+len(deep), j] += deep*.13
if tagged:
    # Pull the score back for the warning, then restore it before the last visual clue.
    i = round((starts[-2]+LEAD)*R)
    air = read(tag_dir/f'air{episode}.wav')
    seconds = len(read(tag_dir/f'voice{episode}.wav'))/R
    assert i+len(air) <= len(mix)
    t = np.arange(len(air))/R
    bed = np.interp(t, [0,.11,.54,.73,seconds-.19,seconds+.13,seconds+.38], [1,.65,.51,.37,.38,.67,1])
    mix[i:i+len(air)] = mix[i:i+len(air)]*bed[:,None]+air
mix += vo[:, None]
mix[-2200:] *= np.linspace(1, 0, 2200)[:, None]
wav.write(str(audio_out/'mix.wav'), R, (np.tanh(mix)*32767).astype('int16'))
print('Mixed', len(log), 'voice placements over', TOTAL, 's')
