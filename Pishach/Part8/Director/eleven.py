"""The ElevenLabs edition of Part 8, the finale, in the voices, music and sound style of Parts 2 to 7.

Run from Pishach/Part8/Director: python eleven.py voices | mix | export
It starts from Part 3's settings and Part 2's tools. This file holds only what differs.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'Part3/Director'))
import eleven as part3
from eleven import film, sound, voices

LENGTH = 7442000 / sound.RATE  # 155.04 seconds, 3721 frames
DEMON, FIRST, INCH, TITLE = 8.98, 16.81, 18.06, 22.20
STEPS = (28.95, 29.95, 30.96)
COUNT = (57.08, 57.88, 58.67)
WALK, SNAP, ANSWER = 71.50, 76.54, 92.71
STRIKE, ASH, BLINK = 101.88, 107.28, 153.54

part3.LENGTH = voices.LENGTH = sound.LENGTH = LENGTH
sound.N = round(LENGTH * sound.RATE)
# Cue 15 is the boy counting, so it may run up to the next line. Cue 16 must end before the bell.
part3.STRETCH = {15: (57.02, 59.35, 59.68), 16: (59.68, 62.98, 63.2)}

voices.SCENES = {
    'boy1': [1, 2, 3, 4, 5],
    'boy2': [6, 7, 8, 10],
    'boy3': [11, 12, 13, 14, 15],
    'boy4': [16, 17, 18, 19, 20, 21],
    'boy5': [22, 23, 24, 25],
    'boy6': [27, 28, 29, 30],
    'boy7': [31, 32, 33, 34],
    'boy8': [36, 37, 38, 40],
    'papa': [9],
    'nana': [26],
    'amma': [35],
}
voices.SPANS = {
    'boy1': [(0, 4.1), (4.4, 7.9), (8.1, 11.8), (12.0, 15.7), (15.8, 19.76)],
    'boy2': [(0, 3.4), (3.8, 8.2), (8.4, 12.2), (12.5, 16.48)],
    'boy3': [(0, 2.4), (3.8, 7.1), (7.4, 10.2), (10.4, 13.9), (14.2, 17.36)],
    'boy4': [(0, 4.4), (4.6, 6.9), (7.2, 10.6), (10.8, 13.6), (13.8, 15.7), (15.9, 18.48)],
    'boy5': [(0, 4.6), (4.9, 7.9), (8.1, 12.5), (12.6, 14.48)],
    'boy6': [(0, 3.4), (3.8, 7.5), (7.7, 11.2), (11.4, 14.32)],
    'boy7': [(0, 3.9), (4.0, 8.8), (8.9, 12.8), (12.9, 16.16)],
    'boy8': [(0, 4.2), (4.6, 8.8), (9.1, 12.8), (13.1, 17.12)],
    'amma': [(0.65, 3.04)],
}
voices.ROLE_LEVEL = {**voices.ROLE_LEVEL, 'papa': -17.5}
voices.LOUDER = {3: 1.0, 7: 1.0, 12: 1.0, 15: 1.0, 19: 1.5, 20: 2.0, 29: 1.0}

# start, end, piece, seconds into the piece, level under speech in dB
sound.SCORE = [
    (0.00, 8.95, 'dread', 0.0, -33), (DEMON, 13.25, 'dread', 18.0, -31.5), (13.10, 16.35, 'tension', 0.0, -32),
    (TITLE, 24.00, 'dread', 0.0, -31), (23.85, 31.65, 'dread', 9.0, -32), (31.50, 35.75, 'tension', 12.0, -32.5),
    (35.60, 43.95, 'lullaby', 0.0, -31.5), (43.80, 46.95, 'tension', 0.0, -33), (46.80, 56.95, 'lullaby', 8.0, -31.5),
    (56.80, 63.05, 'tension', 14.0, -32.5), (67.70, WALK, 'lullaby', 20.0, -31.5), (WALK, 75.65, 'chase', 0.0, -28.5),
    (SNAP, 80.80, 'dread', 18.0, -30.5), (80.65, 86.05, 'lullaby', 5.0, -31.5), (85.90, 92.30, 'chase', 6.0, -29.5),
    (93.70, 101.35, 'lullaby', 12.0, -30.5), (103.40, 107.20, 'lullaby', 25.0, -29.5), (107.05, 110.10, 'dread', 6.0, -31.5),
    (109.95, 122.00, 'lullaby', 0.0, -31), (121.85, 126.35, 'tension', 0.0, -33), (126.20, 138.40, 'lullaby', 5.0, -30.5),
    (138.40, 153.05, 'lullaby', 0.0, -30),
]
sound.HARD_START = {0, DEMON, TITLE, WALK, SNAP}
sound.CUT_DEAD = {16.35, 63.05, 75.65, 92.30, 101.35}
# Silence falls before each bell strike, the third sound that never comes, the last knock and the closing of Nana's eyes.
sound.HUSHES = [(16.36, FIRST - 0.03, 0.1), (62.95, 63.15, 0.3), (92.31, ANSWER - 0.03, 0.12), (101.37, STRIKE - 0.03, 0.1),
                (134.26, 138.36, 0.4), (153.04, BLINK - 0.02, 0.25)]
sound.SWELLS = [(FIRST, 0.35, -14), (TITLE, 0.6, -18), (WALK, 0.6, -18), (ANSWER, 0.35, -14), (STRIKE, 0.45, -12)]
sound.EXTRA = [
    ('low-bell', 0.0, 1.6, 0.06, -8), ('low-bell', 0.0, 2.2, DEMON, -10), ('low-growl', 0.1, 2.4, 9.25, -13),
    ('low-bell', 0.0, 3.0, FIRST, -5), ('low-bell', 0.0, 1.8, INCH, -11),
    *[('low-bell', 0.0, 0.95, when, db) for when, db in zip(STEPS, (-15, -13, -11))],
    ('low-bell', 0.0, 2.4, WALK, -9), ('low-growl', 0.1, 2.6, 72.0, -13), ('low-bell', 0.0, 2.0, SNAP, -12),
    ('low-bell', 0.0, 2.4, ANSWER, -5), ('low-bell', 0.0, 4.0, STRIKE, -4), ('low-growl', 0.1, 2.6, ASH, -13),
]
sound.FAR = set()
sound.DEPTH = {**sound.DEPTH, 'papa': 0.8}
sound.DOUBLED = set()
film.BASE = 'Pishachon-Ka-Gaon-Part-8-Director'
film.PEAK = 0.57
sound.project_foley = part3.recorded_foley

cut_lines = voices.lines_of


def lines_of(scene, x, count):
    """Cut a take into lines, and put the boy's count of one, two, three on the beats of the picture."""
    lines = cut_lines(scene, x, count)
    if scene != 'boy3':
        return lines
    words = voices.split(lines[-1], 3)
    starts = [round((beat - part3.STRETCH[15][0]) * voices.RATE) for beat in COUNT]
    counted = np.zeros(starts[-1] + len(words[-1]), 'f4')
    for word, start in zip(words, starts):
        word = voices.fade(word[:len(counted) - start], 0.004)
        counted[start:start + len(word)] += word
    return lines[:-1] + [counted]


voices.lines_of = lines_of

if __name__ == '__main__':
    steps = {'voices': voices.build, 'mix': sound.mix, 'export': film.main}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        raise SystemExit(__doc__)
    steps[sys.argv[1]]()
