"""The ElevenLabs edition of Part 6, in the voices, music and sound style of Parts 2 to 5.

Run from Pishach/Part6/Director: python eleven.py voices | mix | export
It starts from Part 3's settings and Part 2's tools. This file holds only what differs.
"""
import sys
from pathlib import Path

from scipy import signal

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'Part3/Director'))
import eleven as part3
from eleven import film, sound, voices

LENGTH = 114.625  # 2751 frames
TITLE, TRUTH, PAST, SHUT = 15.42, 24.43, 30.38, 36.30
RUN_ENDS, THIRD_KNOCK, OPENED, INSIDE = 42.25, 45.26, 52.73, 53.95
BELOW, HARD_KNOCK, EYE = 82.00, 84.98, 113.58

part3.LENGTH = voices.LENGTH = sound.LENGTH = LENGTH
sound.N = round(LENGTH * sound.RATE)
# Cue 26 starts a little early, so that it is over before the first knock.
part3.STRETCH = {26: (80.35, 81.45, 82.02)}

# Papa speaks once outside the gate and once from under the floor. below.mp3 is a copy of papa.mp3.
voices.SCENES = {
    'boy1': [1, 2, 3, 4],
    'boy2': [5, 6, 9, 10],
    'boy3': [11, 12, 13, 15, 16],
    'boy4': [17, 18, 20, 21, 22],
    'boy5': [23, 24, 25, 26, 27],
    'boy6': [28, 30, 31, 33, 35],
    'amma': [7, 8, 19],
    'nana': [29],
    'papa': [14],
    'below': [32],
}
voices.SPANS = {
    'boy1': [(0, 3.4), (4.0, 8.8), (9.2, 12.5), (12.7, 16.16)],
    'boy2': [(0, 3.8), (4.4, 8.2), (8.5, 12.4), (12.6, 15.2)],
    'boy3': [(0, 2.3), (3.0, 5.3), (5.6, 9.7), (10.1, 12.5), (12.8, 15.2)],
    'boy4': [(0, 3.2), (3.9, 7.1), (7.7, 10.1), (10.9, 14.0), (14.4, 16.24)],
    'boy5': [(0, 3.0), (3.7, 6.3), (7.8, 9.9), (10.2, 12.2), (12.4, 14.4)],
    'boy6': [(0, 2.3), (2.8, 5.8), (6.0, 9.5), (9.7, 13.4), (13.5, 16.48)],
    'amma': [(0.1, 2.6), (3.3, 5.7), (6.5, 9.04)],
    'nana': [(0, 2.72)],
    'papa': [(0, 2.6)],
    'below': [(3.3, 8.4)],
}
voices.ROLE_LEVEL = {**voices.ROLE_LEVEL, 'papa': -17.5, 'below': -17.5}
voices.LOUDER = {}

# start, end, piece, seconds into the piece, level under speech in dB
sound.SCORE = [
    (0.00, 8.45, 'dread', 0.0, -33), (8.30, TITLE, 'tension', 0.0, -32), (TITLE, 16.95, 'dread', 18.0, -31),
    (16.80, 20.65, 'tension', 8.0, -32.5), (20.50, 23.70, 'lullaby', 0.0, -33), (27.10, PAST, 'lullaby', 5.0, -31.5),
    (PAST, SHUT, 'chase', 0.0, -28.5), (37.55, RUN_ENDS, 'chase', 8.0, -28.5), (46.10, 51.55, 'lullaby', 20.0, -30.5),
    (51.40, OPENED, 'tension', 12.0, -31), (INSIDE, 57.95, 'chase', 0.0, -28.5), (57.80, 67.25, 'lullaby', 26.0, -31),
    (67.10, 77.00, 'tension', 0.0, -32.5), (77.60, 81.85, 'dread', 0.0, -40), (HARD_KNOCK, 89.20, 'dread', 0.0, -30.5),
    (89.05, 92.65, 'lullaby', 5.0, -31.5), (92.50, 98.90, 'tension', 14.0, -32), (99.10, 107.50, 'dread', 9.0, -33),
    (107.35, 113.20, 'dread', 18.0, -31.5),
]
sound.HARD_START = {0, TITLE, PAST, INSIDE, HARD_KNOCK}
sound.CUT_DEAD = {TITLE, 23.70, SHUT, RUN_ENDS, OPENED, 77.00, 81.85, 98.90, 113.20}
# Silence falls before each knock and before the eye opens.
sound.HUSHES = [(23.75, TRUTH, 0.2), (44.45, THIRD_KNOCK - 0.02, 0.2), (81.80, BELOW - 0.02, 0.2),
                (83.60, HARD_KNOCK - 0.02, 0.1), (113.15, EYE, 0.08)]
sound.SWELLS = [(PAST, 0.8, -17), (THIRD_KNOCK, 0.5, -19), (INSIDE, 0.7, -17), (HARD_KNOCK, 0.6, -18), (EYE, 0.4, -14)]
sound.EXTRA = [
    ('low-bell', 0.0, 1.6, 0.07, -8), ('low-bell', 0.0, 1.8, TRUTH, -15), ('low-bell', 0.0, 1.6, SHUT, -9),
    ('low-bell', 0.0, 2.0, THIRD_KNOCK, -8), ('low-bell', 0.0, 1.4, OPENED, -9), ('low-growl', 0.1, 2.6, 54.0, -14),
    ('low-bell', 0.0, 4.2, HARD_KNOCK, -4), ('low-growl', 0.1, 2.4, 102.95, -14),
    ('low-bell', 0.0, 1.0, EYE, -6), ('low-growl', 0.1, 1.0, EYE, -12),
]
sound.FAR = {14, 32}
sound.DEPTH = {**sound.DEPTH, 'papa': 1.0, 'below': 1.1}
sound.DOUBLED = {'below'}  # Amma is herself again. The voice under the floor may not be Papa.
film.BASE = 'Pishachon-Ka-Gaon-Part-6-Director'
film.PEAK = 0.57

cut_lines = voices.lines_of


def lines_of(scene, x, count):
    """Muffle the voice that comes through the temple floor."""
    lines = cut_lines(scene, x, count)
    if scene != 'below':
        return lines
    floor = signal.butter(2, 2400, fs=voices.RATE, output='sos')
    return [signal.sosfilt(floor, line).astype('f4') for line in lines]


voices.lines_of = lines_of
sound.project_foley = part3.recorded_foley

if __name__ == '__main__':
    steps = {'voices': voices.build, 'mix': sound.mix, 'export': film.main}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        raise SystemExit(__doc__)
    steps[sys.argv[1]]()
