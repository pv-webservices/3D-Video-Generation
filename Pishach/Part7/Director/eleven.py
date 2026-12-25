"""The ElevenLabs edition of Part 7, in the voices, music and sound style of Parts 2 to 6.

Run from Pishach/Part7/Director: python eleven.py voices | mix | export
It starts from Part 3's settings and Part 2's tools. This file holds only what differs.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'Part3/Director'))
import eleven as part3
from eleven import film, sound, voices

LENGTH = 5930000 / sound.RATE  # 123.54 seconds, 2965 frames
EYE_OPENS, BLINK, TITLE, TURN = 11.96, 16.23, 17.84, 36.49
TWO_EYES, TEN_EYES, MARCH, ELDERS = 86.65, 88.75, 91.72, 94.35
DOOR, STRIKE = 112.28, 122.64

part3.LENGTH = voices.LENGTH = sound.LENGTH = LENGTH
sound.N = round(LENGTH * sound.RATE)
part3.STRETCH = {}

# 'beast' is Papa's warning, with the pishach in his voice. beast.mp3 is a copy of papa.mp3.
voices.SCENES = {
    'boy1': [1, 2, 3, 4],
    'boy2': [5, 6, 7, 9, 10],
    'boy3': [12, 13, 14, 15, 16],
    'boy4': [18, 19, 20, 23],
    'boy5': [24, 25, 26, 27, 28],
    'boy6': [29, 30, 31, 33, 35],
    'amma': [8],
    'nana': [21, 22, 32],
    'beast': [11],
    'papa': [17],
}
voices.SPANS = {
    'boy1': [(0, 4.2), (4.6, 8.6), (9.1, 12.8), (13.2, 17.68)],
    'boy2': [(0, 3.1), (3.7, 8.1), (8.4, 12.2), (12.5, 15.7), (16.0, 18.96)],
    'boy3': [(0, 1.7), (2.7, 5.8), (5.9, 8.2), (8.4, 11.2), (11.4, 14.72)],
    'boy4': [(0, 3.9), (4.5, 7.3), (7.6, 12.5), (12.8, 15.44)],
    'boy5': [(0, 4.4), (4.6, 7.8), (7.9, 10.6), (10.7, 13.4), (13.5, 16.08)],
    'boy6': [(0, 2.6), (2.9, 6.7), (6.9, 11.1), (11.2, 14.1), (14.2, 17.44)],
    'nana': [(0, 3.4), (4.2, 8.4), (8.9, 12.56)],
    'amma': [(0.7, 3.92)],
    'beast': [(0, 2.3)],
    'papa': [(3.2, 5.12)],
}
voices.ROLE_LEVEL = {**voices.ROLE_LEVEL, 'papa': -17.5, 'beast': -17.5}
voices.LOUDER = {23: 1.0, 26: 1.0, 28: 1.5, 33: 1.0}

# start, end, piece, seconds into the piece, level under speech in dB
sound.SCORE = [
    (0.00, 7.60, 'dread', 0.0, -33), (7.45, 10.70, 'tension', 0.0, -32), (EYE_OPENS, 15.80, 'dread', 18.0, -31.5),
    (TITLE, 19.30, 'dread', 0.0, -31), (19.15, 23.50, 'dread', 9.0, -32), (23.35, 31.45, 'lullaby', 0.0, -31.5),
    (34.75, 36.00, 'tension', 0.0, -33), (TURN, 40.65, 'chase', 0.0, -28.5), (40.50, 42.55, 'tension', 8.0, -33),
    (42.40, 53.60, 'lullaby', 5.0, -31.5), (56.30, 69.35, 'lullaby', 20.0, -30.5), (69.20, 76.35, 'tension', 12.0, -32.5),
    (76.20, 79.00, 'lullaby', 33.0, -31.5), (78.85, 84.75, 'dread', 0.0, -31), (TWO_EYES, 91.70, 'dread', 18.0, -31),
    (MARCH, 94.33, 'chase', 0.0, -28.5), (ELDERS, 97.60, 'dread', 0.0, -30.5), (97.45, 104.00, 'tension', 14.0, -32.5),
    (103.85, DOOR, 'lullaby', 5.0, -31), (112.90, 122.20, 'dread', 6.0, -32),
]
sound.HARD_START = {0, EYE_OPENS, TITLE, TURN, TWO_EYES, MARCH, ELDERS}
sound.CUT_DEAD = {10.70, 15.80, 36.00, 84.75, DOOR, 122.20}
# Silence falls before each eye opens or turns, before Papa says the name, and before the last strike.
sound.HUSHES = [(10.72, EYE_OPENS - 0.02, 0.1), (15.80, BLINK - 0.02, 0.25), (35.97, TURN - 0.02, 0.12),
                (53.60, 54.80, 0.35), (84.80, TWO_EYES - 0.03, 0.15), (122.25, STRIKE - 0.02, 0.08)]
sound.SWELLS = [(EYE_OPENS, 0.8, -17), (TURN, 0.5, -20), (TWO_EYES, 0.6, -20), (MARCH, 0.6, -18), (STRIKE, 0.35, -14)]
sound.EXTRA = [
    ('low-bell', 0.0, 1.6, 0.12, -8), ('low-bell', 0.0, 2.5, EYE_OPENS, -9), ('low-growl', 0.1, 2.0, 12.6, -14),
    ('low-bell', 0.0, 1.8, TURN, -9), ('low-growl', 0.1, 2.0, 36.85, -14), ('low-bell', 0.0, 2.0, TWO_EYES, -10),
    ('low-bell', 0.0, 1.4, TEN_EYES, -10), ('low-bell', 0.0, 3.0, ELDERS, -9), ('low-growl', 0.1, 2.4, 95.9, -12),
    ('low-bell', 0.0, 3.0, DOOR, -5), ('low-bell', 0.0, 0.85, STRIKE, -6), ('low-growl', 0.1, 0.8, STRIKE, -12),
]
sound.FAR = {11}
sound.DEPTH = {**sound.DEPTH, 'papa': 0.8, 'beast': 1.1}
sound.DOUBLED = {'beast'}
film.BASE = 'Pishachon-Ka-Gaon-Part-7-Director'
film.PEAK = 0.57
sound.project_foley = part3.recorded_foley

if __name__ == '__main__':
    steps = {'voices': voices.build, 'mix': sound.mix, 'export': film.main}
    if len(sys.argv) != 2 or sys.argv[1] not in steps:
        raise SystemExit(__doc__)
    steps[sys.argv[1]]()
