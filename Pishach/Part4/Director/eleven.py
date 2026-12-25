"""The ElevenLabs edition of Part 4, in the voices, music and sound style of Parts 2 and 3.

Run from Pishach/Part4/Director: python eleven.py voices | mix | export
It starts from Part 3's settings and Part 2's tools. This file holds only what differs.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'Part3/Director'))
import eleven as part3
from eleven import film, sound, voices

LENGTH = 6002000 / sound.RATE  # 125.04 seconds, 3001 frames
LAUGH, BELL, STOP, BLINK = 55.16, 88.66, 94.91, 124.09
COUNT = (22, 122, 222)  # "One. Two. Three." is cut apart, so each word lands on its tick.

part3.LENGTH = voices.LENGTH = sound.LENGTH = LENGTH
sound.N = round(LENGTH * sound.RATE)
part3.STRETCH = {
    9: (29.35, 31.90, 32.39),  # Spoken slowly, so it starts a little early.
    22: (71.43, 71.95, 72.43), 122: (72.43, 73.0, 73.43), 222: (73.43, 74.05, 74.43),
    28: (89.50, 91.40, 92.18),  # Waits until the bell strike has passed.
}

voices.SCENES = {
    'boy1': [1, 2, 3, 4],
    'boy2': [6, 7, 10, 11],
    'boy3': [12, 13, 14, 15],
    'boy4': [17, 18, 19, 20, 21],
    'boy5': [*COUNT, 23, 24],
    'boy6': [25, 26, 27, 28],
    'boy7': [29, 30, 31, 32],
    'boy8': [33, 34, 35, 37],
    'chief': [5, 8, 9, 16],
}
# This take has audible breaths between lines, so it is cut by hand, in seconds.
voices.SPANS = {'boy6': [(0.55, 2.5), (3.95, 5.35), (6.25, 8.8), (10.45, 12.56)]}
voices.LOUDER = {16: 1.0, 25: 2.0, 27: 1.0, 37: -0.5}

# start, end, piece, seconds into the piece, level under speech in dB
sound.SCORE = [
    (0.00, 9.55, 'dread', 0.0, -33), (9.40, 16.05, 'tension', 0.0, -32), (16.05, 23.95, 'dread', 18.0, -31),
    (23.80, 27.17, 'lullaby', 0.0, -32), (29.45, 32.35, 'dread', 11.0, -31), (32.20, 35.40, 'lullaby', 8.0, -31),
    (35.25, 42.00, 'tension', 4.0, -32), (41.85, 48.30, 'lullaby', 12.0, -31), (48.15, 52.55, 'tension', 14.0, -32),
    (52.40, 55.95, 'dread', 30.0, -31), (55.85, 65.20, 'chase', 0.0, -29.5), (65.05, 71.33, 'dread', 0.0, -31),
    (74.30, 76.30, 'tension', 22.0, -32), (76.30, 83.05, 'chase', 9.5, -28.5), (85.60, 88.45, 'lullaby', 5.0, -33),
    (91.95, STOP, 'lullaby', 20.0, -32), (STOP, 101.70, 'dread', 11.0, -31), (101.55, 105.15, 'lullaby', 0.0, -31),
    (105.00, 112.65, 'tension', 8.0, -31), (112.50, 118.55, 'lullaby', 26.0, -31), (118.40, LENGTH, 'dread', 18.0, -30),
]
sound.HARD_START = {0, 16.05, 76.30, STOP}
sound.CUT_DEAD = {27.17, 71.33, 83.05, 88.45, STOP}
sound.HUSHES = [(75.95, 76.30, 0.4), (88.35, BELL, 0.1), (123.75, BLINK, 0.12)]
sound.SWELLS = [(76.34, 0.9, -16), (78.22, 0.7, -17), (BELL, 1.2, -13), (STOP, 1.0, -16), (BLINK, 1.1, -13)]
sound.EXTRA = [
    ('low-bell', 0.0, 1.6, 0.07, -8), ('low-growl', 0.1, 2.6, 27.25, -15), ('low-growl', 0.1, 2.4, 55.2, -14),
    ('low-bell', 0.0, 1.8, 76.34, -9), ('low-bell', 0.0, 4.0, BELL, -5), ('low-bell', 0.0, 2.5, STOP, -9),
    ('low-bell', 0.0, 0.95, BLINK, -5), ('crack', 0.42, 0.9, BLINK, -4),
]
sound.FAR = {25}
film.BASE = 'Pishachon-Ka-Gaon-Part-4-Director'
film.PEAK = 0.57  # The third bell strike is the loudest of the series, so it needs the lowest ceiling.


def project_foley():
    """Bring up the chief's laugh at the end of his taunt."""
    bus = part3.recorded_foley()
    a, b = round((LAUGH - 0.03) * 24000), round((LAUGH + 1.05) * 24000)
    bus[a:b] *= np.minimum(2.5, np.linspace(8, 1, b - a))[:, None]
    return bus


sound.project_foley = project_foley

if __name__ == '__main__':
    steps = {'voices': voices.build, 'mix': sound.mix, 'export': film.main}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        raise SystemExit(__doc__)
    steps[sys.argv[1]]()
