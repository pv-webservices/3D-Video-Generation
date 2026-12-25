"""The ElevenLabs edition of Part 5, in the voices, music and sound style of Parts 2 to 4.

Run from Pishach/Part5/Director: python eleven.py voices | mix | export
It starts from Part 3's settings and Part 2's tools. This file holds only what differs.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'Part3/Director'))
import eleven as part3
from eleven import film, sound, voices

LENGTH = 5788000 / sound.RATE  # 120.58 seconds, 2894 frames
TITLE, STRIKE, DEAF, MOVES, BLINK = 18.85, 24.18, 51.54, 53.60, 64.38
ECHO_END, WAKE, LAUGH, GONE, GATE = 77.58, 79.25, 94.81, 103.91, 118.83

part3.LENGTH = voices.LENGTH = sound.LENGTH = LENGTH
sound.N = round(LENGTH * sound.RATE)
part3.STRETCH = {}

voices.SCENES = {
    'boy1': [1, 2, 3, 4],
    'boy2': [5, 6, 7, 8],
    'boy3': [9, 10, 11, 12],
    'boy4': [13, 14, 15, 16],
    'boy5': [17, 18, 19, 20, 21],
    'boy6': [22, 24, 25, 26],
    'boy7': [27, 28, 31, 32, 33, 35],
    'chief': [23, 29, 30],
}
# These takes have audible breaths between lines, so they are cut by hand, in seconds.
voices.SPANS = {
    'boy2': [(0.15, 3.8), (4.85, 7.8), (8.85, 10.7), (11.55, 14.5)],
    'boy3': [(0, 1.9), (2.45, 4.6), (5.25, 8.7), (9.55, 13.3)],
    'boy4': [(1.65, 4.9), (6.65, 9.7), (11.05, 13.6), (14.45, 17.5)],
    'boy5': [(0, 2.0), (3.85, 7.8), (8.85, 10.8), (12.15, 14.0), (14.45, 16.6)],
    'boy6': [(0, 1.8), (3.05, 5.2), (6.75, 9.3), (10.15, 12.0)],
    'boy7': [(0, 2.4), (3.15, 6.2), (7.75, 9.5), (10.25, 12.9), (13.55, 15.6), (16.15, 18.8)],
}
voices.LOUDER = {22: 2.5, 23: 1.0, 24: 2.0, 27: 1.0, 35: 1.0}

# start, end, piece, seconds into the piece, level under speech in dB
sound.SCORE = [
    (0.00, 10.00, 'dread', 0.0, -33), (9.85, TITLE, 'tension', 0.0, -32), (TITLE, 24.05, 'dread', 18.0, -31),
    (28.38, 30.95, 'chase', 0.0, -29.5), (30.80, 36.50, 'tension', 8.0, -32), (39.10, DEAF, 'lullaby', 0.0, -31.5),
    (MOVES, 55.15, 'lullaby', 20.0, -30), (55.00, 58.35, 'chase', 9.5, -29.5), (58.20, 64.10, 'lullaby', 24.0, -31),
    (BLINK, 70.45, 'lullaby', 32.0, -31), (70.45, 72.95, 'tension', 12.0, -31), (72.80, ECHO_END, 'chase', 0.0, -28.5),
    (WAKE, 85.90, 'chase', 8.0, -28.5), (85.75, 92.10, 'lullaby', 5.0, -31), (91.95, 98.10, 'dread', 0.0, -30.5),
    (97.95, 103.85, 'tension', 14.0, -32), (107.30, 111.00, 'lullaby', 30.0, -33), (110.85, LENGTH, 'dread', 18.0, -32),
]
sound.HARD_START = {0, TITLE, MOVES, BLINK, 70.45, WAKE}
sound.CUT_DEAD = {24.05, 36.50, DEAF, 64.10, ECHO_END, 103.85}
# The world goes silent when the wax goes in, and comes back when his hand moves.
sound.HUSHES = [(23.90, STRIKE, 0.1), (DEAF, MOVES, 0.05), (64.00, BLINK, 0.2), (77.70, WAKE, 0.15), (118.30, GATE, 0.12)]
sound.SWELLS = [(STRIKE, 1.2, -13), (70.45, 0.8, -17), (WAKE, 0.9, -17), (GATE, 0.5, -14)]
sound.EXTRA = [
    ('low-bell', 0.0, 1.6, 0.07, -8), ('low-bell', 0.0, 4.2, STRIKE, -5), ('low-bell', 0.0, 2.0, WAKE, -11),
    ('low-growl', 0.1, 2.6, 98.15, -14), ('low-bell', 0.0, 1.4, GONE, -8),
    ('low-bell', 0.0, 1.7, GATE, -7), ('low-growl', 0.1, 1.6, 118.95, -13),
]
sound.FAR = {24}
film.BASE = 'Pishachon-Ka-Gaon-Part-5-Director'
film.PEAK = 0.57


def project_foley():
    """Let the burning chief's laugh come back in the gap after the boy's line."""
    bus = part3.recorded_foley()
    a = round((LAUGH - 0.03) * 24000)
    laugh = bus[a:a + 26000] * np.minimum(2.5, np.linspace(8, 0, 26000))[:, None]
    later = round(97.35 * 24000)
    bus[later:later + len(laugh)] += laugh
    return bus


sound.project_foley = project_foley

if __name__ == '__main__':
    steps = {'voices': voices.build, 'mix': sound.mix, 'export': film.main}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        raise SystemExit(__doc__)
    steps[sys.argv[1]]()
