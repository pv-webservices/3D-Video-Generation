"""Voice takes for Part 4: file lookup, trimming and character pitch. Shared by the timeline and the mix."""
import json
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile as wav
HERE = Path(__file__).parent
R = 24000
CHIEF, BOY, NANA = (5, 8, 9, 16), (14, 22, 25), ()
PITCH = {**{n: 86 for n in CHIEF}, **{n: 106 for n in BOY}}
COUNT_CUE = 22
# "एक। दो। तीन।" is one approved Part 1 take, cut at its two pauses.
COUNT_PARTS = [(0, .488), (.569, 1.144), (1.443, 2.041)]

def pitch(x, ratio):
    return signal.resample_poly(x, 100, ratio).astype('f')

def take_path(n, suffix):
    files = list((HERE/'work').glob(f'{n:02}-*.{suffix}'))
    if len(files) > 1:
        raise ValueError(f'Cue {n} has several takes: {files}')
    return files[0] if files else None

def raw(n):
    rate, x = wav.read(take_path(n, 'wav'))
    if rate != R:
        raise ValueError(f'Cue {n} is {rate} Hz')
    return x.astype('f')/32768

def take(n):
    """Trimmed and pitched samples for one cue."""
    x = raw(n)
    active = np.where(abs(x) > .009)[0]
    x = x[max(0, active[0]-900):active[-1]+1824]
    return pitch(x, PITCH[n]) if n in PITCH else x

def seconds(n):
    """Real length when the take is decoded, otherwise an estimate from its speech tokens."""
    if take_path(n, 'wav'):
        return len(take(n))/R
    return len(json.loads(take_path(n, 'json').read_text()))/25*.86*100/PITCH.get(n, 100)
