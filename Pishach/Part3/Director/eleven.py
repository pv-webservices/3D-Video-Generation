"""The ElevenLabs edition of Part 3, in the voices, music and sound style of Part 2.

Run from Pishach/Part3/Director: python eleven.py voices | mix | export
The tools are Part 2's. This file holds only what differs: lines, scenes, music sections and effect times.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.io import wavfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'Part2/Director'))
import eleven_export as film
import eleven_mix as sound
import eleven_voices as voices

LENGTH = 107.875
RATE = sound.RATE
BELL, LAUGH, CRACK = 83.29, 91.65, 106.47
FOLEY = Path('../../Part2/Director/work/Final/session')

# Cue 13 is spoken slowly, so it starts a little early and may run closer to cue 14.
STRETCH = {13: (33.25, 35.06, 35.64)}

voices.LENGTH = LENGTH
voices.SCENES = {
    'boy1': [1, 2, 3, 4],
    'boy2': [5, 6, 9, 10],
    'boy3': [11, 12, 15, 17, 18],
    'boy4': [20, 21, 22, 23, 24],
    'boy5': [25, 27, 28, 29, 30],
    'boy6': [31, 32, 33, 34, 35, 36, 38],
    'nana': [7, 8],
    'amma': [16, 19, 26],
    'chief': [13, 14, 37],
}
# These takes have audible breaths between lines, so they are cut by hand, in seconds.
voices.SPANS = {
    'boy3': [(0, 2.25), (3.6, 5.95), (7.0, 9.55), (10.5, 12.4), (12.95, 15.2)],
    'boy4': [(0, 1.45), (4.0, 6.0), (7.3, 9.45), (10.8, 13.8), (15.75, 18.08)],
    'boy5': [(0.1, 3.5), (5.4, 7.0), (8.42, 10.25), (11.75, 14.4), (15.1, 17.2)],
    'amma': [(0.55, 2.0), (3.9, 5.1), (7.15, 9.84)],
    'chief': [(0, 2.8), (3.8, 6.15), (7.05, 9.04)],
}
voices.ROLE_LEVEL = {**voices.ROLE_LEVEL, 'chief': -17.5}
voices.LOUDER = {5: 1.5, 16: 2.0, 26: 1.5, 30: 1.0, 38: -0.5}

sound.LENGTH = LENGTH
sound.N = round(LENGTH * RATE)
sound.SNAP = sound.SNAP_REST = None
# start, end, piece, seconds into the piece, level under speech in dB
sound.SCORE = [
    (0.00, 12.20, 'dread', 0.0, -33), (12.05, 14.45, 'tension', 0.0, -32), (14.30, 21.55, 'lullaby', 0.0, -32),
    (21.40, 27.70, 'tension', 4.0, -32), (27.55, 30.60, 'lullaby', 8.0, -31), (30.45, 41.95, 'dread', 11.0, -30.5),
    (41.80, 51.90, 'tension', 8.0, -32), (51.75, 62.95, 'lullaby', 12.0, -31), (62.80, 68.80, 'tension', 0.0, -32),
    (68.70, 83.10, 'chase', 0.0, -28.5), (86.40, 90.30, 'lullaby', 5.0, -38), (90.15, 103.95, 'dread', 0.0, -30.5),
    (103.80, LENGTH, 'dread', 18.0, -30),
]
sound.HARD_START = {0}
sound.CUT_DEAD = {83.10}
sound.HUSHES = [(41.10, 41.40, 0.45), (83.06, BELL, 0.12), (91.20, LAUGH, 0.3), (106.30, CRACK, 0.3)]
sound.SWELLS = [(41.40, 1.0, -15), (68.76, 0.9, -16), (BELL, 1.2, -13), (CRACK, 1.1, -14)]
sound.HERO = {**sound.HERO, 'Temple bell, hard strike': ('bell', 0.31, 5.6, 1),
              'Heartbeat': ('heartbeat', 0.60, 0.62, -13.5), 'Pishach growl': ('growl', 0.12, 3.6, -8),
              'Snap': ('crack', 0.42, 0.9, -1)}
# The laugh is the project's own, with a low growl under it.
sound.EXTRA = [('low-growl', 0.1, 2.4, 91.75, -12), ('low-bell', 0.0, 1.6, 0.07, -8), ('low-growl', 0.1, 2.6, 30.6, -13), ('low-bell', 0.0, 2.5, 103.08, -9),
               ('low-bell', 0.0, 4.0, BELL, -5)]
sound.FAR = {5, 16}
sound.DEPTH = {**sound.DEPTH, 'chief': 1.3}

film.BASE = 'Pishachon-Ka-Gaon-Part-3-Director'
film.PEAK = 0.66  # The bell strike overshoots between samples, so it needs a lower ceiling than Part 2.


def windows():
    rows = json.loads(Path('work/timing.json').read_text(encoding='utf-8'))
    following = [r['at'] for r in rows[1:]] + [LENGTH - 0.6]
    times = {r['id']: (r['at'], r['end'], after) for r, after in zip(rows, following)}
    return {**times, **STRETCH}


def read24(path):
    rate, x = wavfile.read(path)
    x = x.astype('f4') / 32768
    if rate != 24000:
        x = signal.resample_poly(x, 24000, rate, axis=0).astype('f4')
    return x if x.ndim == 2 else np.repeat(x[:, None], 2, axis=1)


def recorded_foley():
    """The episode's synced effects, with recorded steps, bangles and grabs on the same contacts."""
    bus = read24('work/effects.wav').copy()
    kit = read24('../../Part2/Director/' + json.loads((FOLEY / 'files.json').read_text())['F'])
    # start and end in the recording, seconds from the start to the contact, level
    clips = {'clink': (4.39, 5.4, .04, 1.2), 'step': (.07, .43, .04, .73), 'grab': (2.70, 3.25, .08, .86),
             'bell': (12.206, 17.48, .044, .9), 'soft': (12.206, 14.4, .044, .37)}
    for name, start, strength in json.loads(Path('work/cues.json').read_text(encoding='utf-8'))['sounds']:
        if name not in clips:
            continue
        a, b, contact, level = clips[name]
        x = kit[round(a * 24000):round(b * 24000)].copy()
        x[:96] *= np.linspace(0, 1, 96)[:, None]
        x[-1800:] *= np.linspace(1, 0, 1800)[:, None]
        i = round((start - contact) * 24000)
        n = min(len(x), len(bus) - i)
        bus[i:i + n] += x[:n] * strength * level
    return bus


def project_foley():
    bus = recorded_foley()
    # Let the chief's laugh ring out, then come back in the gap after the boy's line.
    a, b = round((LAUGH - 0.03) * 24000), round((LAUGH + 1.05) * 24000)
    laugh = bus[a:b] * np.minimum(1, np.linspace(6, 0, b - a))[:, None]
    bus[a:b] += 0.7 * laugh
    later = round((LAUGH + 0.95) * 24000)
    bus[later:later + len(laugh)] += 1.5 * laugh
    return bus


voices.windows = windows
sound.project_foley = project_foley

if __name__ == '__main__':
    steps = {'voices': voices.build, 'mix': sound.mix, 'export': film.main}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        raise SystemExit(__doc__)
    steps[sys.argv[1]]()
