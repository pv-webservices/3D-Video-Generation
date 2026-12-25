"""Mix the ElevenLabs voices, music and effects to the finished Part 2 picture.

Run from Pishach/Part2/Director after eleven_voices.py. Writes stems and Soundtrack.wav to work/ElevenLabs.
Small Foley (steps, bangles, drips, door, crawling) comes from the project's own synced effects.
"""
import csv
import json
import subprocess as sp
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.io import wavfile

RATE = 48000
LENGTH = 108.125
N = round(LENGTH * RATE)
OUT = Path('work/ElevenLabs')
SNAP, SNAP_REST = 95.63, 96.05
EYES = 104.06

# start, end, piece, seconds into the piece, level under speech in dB
SCORE = [
    (0.00, 8.60, 'dread', 0.0, -31), (8.45, 23.50, 'tension', 0.0, -33), (23.35, 28.00, 'lullaby', 0.0, -32),
    (27.88, 35.00, 'chase', 0.0, -28.5), (34.85, 37.85, 'lullaby', 5.0, -32), (37.70, 44.65, 'dread', 9.0, -30),
    (44.50, 53.15, 'lullaby', 8.0, -31), (53.00, 58.30, 'tension', 0.0, -33), (58.15, 72.85, 'dread', 11.0, -30.5),
    (72.75, 80.50, 'chase', 7.5, -28.5), (80.35, 88.75, 'lullaby', 20.0, -31), (88.60, SNAP, 'tension', 8.0, -32),
    (SNAP_REST, 98.85, 'dread', 6.0, -31), (98.75, EYES, 'lullaby', 0.0, -32), (EYES, LENGTH, 'dread', 0.0, -29),
]
HARD_START = {0, EYES}
CUT_DEAD = {SNAP, EYES}  # These sections stop at once, for the silence before a shock.
HUSHES = [(39.05, 39.32, 0.45), (95.02, SNAP, 0.15), (103.55, EYES, 0.4)]  # start, shock, what is left
SWELL = 6.0  # dB the music rises when nobody speaks

# Sound-Timing.csv name -> sample, seconds into it, length, level in dB at strength 1
HERO = {
    'Horror sting': ('sting', 0.0, 3.0, -3.5), 'Pishach growl': ('growl', 0.12, 3.6, -6),
    'Heartbeat': ('heartbeat', 0.60, 0.62, -11), 'Temple bell, hard strike': ('bell', 0.31, 5.6, 0),
    'Temple bell, soft strike': ('bell', 0.31, 4.5, -9), 'Title toll': ('low-bell', 0.0, 5.5, -11),
    'Crack': ('crack', 0.42, 0.9, -2), 'Rope strains': ('rope', 1.0, 2.0, -9),
}
SWELLS = [(27.96, 1.1, -17), (39.32, 1.0, -14), (72.80, 0.9, -17), (EYES, 1.3, -12)]
EXTRA = [('crack', 0.42, 0.9, SNAP, -1), ('low-bell', 0.0, 1.6, SNAP, -8), ('sting', 0.0, 3.0, 0.05, -10), ('low-bell', 0.0, 1.4, 106.74, -9), ('low-growl', 0.1, 2.6, 104.5, -13)]
DEPTH = {'nana': 0.8, 'amma': 1.0, 'boy': 0.25}
FAR = {22, 32}  # Cues shouted across the temple.
DOUBLED = {'amma'}  # Voices with a low double under them.
ECHOES = [(23, .09), (41, .065), (67, .05), (97, .035), (143, .024), (211, .013), (303, .006)]


def gain(db):
    return 10 ** (db / 20)


def at(seconds):
    return round(seconds * RATE)


def level(x):
    return float(10 * np.log10(np.mean(np.square(x)) + 1e-12))


def load(path, *filters):
    chain = ['-af', ','.join(filters)] if filters else []
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', str(path), *chain, '-ac', '2', '-ar', str(RATE), '-f', 'f32le', '-'])
    return np.frombuffer(raw, 'f4').reshape(-1, 2).copy()


def lower(ratio):
    """Drop pitch and slow down together, like a tape."""
    return 'aresample=48000', f'asetrate={round(48000 * ratio)}', 'aresample=48000'


def ramp(x, rise, fall):
    x = x.copy()
    a, b = min(at(rise), len(x)), min(at(fall), len(x))
    if a:
        x[:a] *= np.sin(np.linspace(0, np.pi / 2, a))[:, None]
    if b:
        x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b))[:, None]
    return x


def put(bus, x, seconds):
    i = at(seconds)
    n = min(len(x), len(bus) - i)
    bus[i:i + n] += x[:n]


def music_bus():
    pieces = {name: load(OUT / f'music/{name}.mp3') for name in {row[2] for row in SCORE} - {'chase'}}
    pieces['chase'] = load(OUT / 'music/chase.mp3', *lower(2 ** (-1 / 12)))
    bus = np.zeros((N, 2), 'f4')
    for start, end, name, offset, target in SCORE:
        x = pieces[name][at(offset):at(offset) + at(end - start)]
        if len(x) < at(end - start) - 10:
            raise ValueError(f'{name} is too short for the section at {start}')
        x = x * gain(target - level(x))
        put(bus, ramp(x, 0.02 if start in HARD_START else 0.15, 0.03 if end in CUT_DEAD else 0.15), start)
    return bus


def hush():
    """Pull music and effects back just before a shock, then let them return at once."""
    curve = np.ones(N, 'f4')
    for start, shock, left in HUSHES:
        a, b = at(start), at(shock)
        curve[a:b] = np.interp(np.arange(b - a), [0, (b - a) * 0.5, b - a], [1, left, left])
    return curve[:, None]


def samples():
    kit = {p.stem: load(p) for p in (OUT / 'effects').glob('*.mp3')}
    kit['low-bell'] = load(OUT / 'effects/bell.mp3', *lower(0.55))[at(0.56):]
    kit['low-growl'] = load(OUT / 'effects/growl.mp3', *lower(0.72))
    return {name: x / abs(x).max() for name, x in kit.items()}


def project_foley():
    import sound_edit  # Reads Part 2 files as it loads, so other parts can use this module without it.
    return sound_edit.beds()[1]


def effects_bus():
    kit = samples()
    foley = signal.resample_poly(project_foley(), 2, 1, axis=0)[:N].astype('f4')
    foley = np.pad(foley, ((0, N - len(foley)), (0, 0)))
    keep = np.full(N, 0.8, 'f4')
    hero = np.zeros((N, 2), 'f4')
    with open('Sound-Timing.csv', encoding='utf-8-sig') as f:
        rows = [r for r in csv.DictReader(f) if r['type'] == 'sound' and r['who or what'] in HERO]
    for r in rows:
        name, offset, length, db = HERO[r['who or what']]
        start, strength = float(r['start']), float(r['text or detail'].split()[-1])
        x = kit[name][at(offset):at(offset + length)] * gain(db) * strength
        put(hero, ramp(x, 0.004, min(0.5, length / 3)), start)
        if name != 'bell':  # The original bell stays, for weight.
            keep[at(start - 0.05):at(start + min(length, 1.5))] = 0.35  # Step back under the new sound.
    for name, offset, length, start, db in EXTRA:
        put(hero, ramp(kit[name][at(offset):at(offset + length)] * gain(db), 0.004, 0.5), start)
    for peak, length, db in SWELLS:
        x = kit['sting'][:at(length)][::-1] * gain(db)
        put(hero, ramp(x, length * 0.7, 0.01), peak - length)
    keep = signal.fftconvolve(keep, np.hanning(4801) / np.hanning(4801).sum(), 'same')
    foley *= keep[:, None]
    if SNAP_REST:
        foley[at(SNAP_REST - 0.3):at(SNAP_REST)] *= 0.6
    return foley + hero


def shadow(x):
    """A low double of a voice, the same length, such as the pishachini under the mother."""
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(RATE), '-ac', '1', '-i', '-', '-af',
                           f'asetrate={round(RATE * .76)},aresample={RATE},atempo={1 / .76:.5f}', '-f', 'f32le', '-'],
                          input=x.astype('f4').tobytes())
    y = np.frombuffer(raw, 'f4')[:len(x)]
    return np.pad(y, (0, len(x) - len(y)))


def voice_bus():
    x = wavfile.read(OUT / 'Hindi-Dialogue.wav')[1].astype('f4') / 32768
    x = np.pad(x, (0, max(0, N - len(x))))[:N]
    rows = json.loads((OUT / 'dialogue.json').read_text())
    bus = np.repeat(x[:, None], 2, axis=1)
    for r in rows:
        a, b = at(r['start']), at(r['end'])
        line = x[a:b]
        depth = 1.1 if r['n'] in FAR else DEPTH[r['role']]
        if r['role'] in DOUBLED:
            put(bus, np.repeat(shadow(line)[:, None], 2, axis=1) * 0.16, r['start'])
        for i, (ms, g) in enumerate(ECHOES):
            sos = signal.butter(2, 4600 / (1 + .25 * i), fs=RATE, output='sos')
            wet = signal.sosfilt(sos, line)[:, None] * depth * g * np.array([1.15, .7])[::(-1) ** i]
            put(bus, wet.astype('f4'), r['start'] + ms / 1000)
    return x, bus, rows


def speaking(x):
    """0 when silent, 1 during speech, moving slowly enough not to pump."""
    blocks = np.sqrt(np.mean(x.reshape(-1, 500)[:, :] ** 2, axis=1)) if len(x) % 500 == 0 else None
    if blocks is None:
        raise ValueError('film length must be a whole number of blocks')
    on = np.clip(blocks * 14, 0, 1)
    held = np.array([on[max(0, i - 25):i + 8].max() for i in range(len(on))])
    smooth = signal.fftconvolve(held, np.hanning(31) / np.hanning(31).sum(), 'same')
    return np.clip(np.interp(np.arange(len(x)), np.arange(len(smooth)) * 500 + 250, smooth), 0, 1).astype('f4')


def save(name, x):
    if not np.isfinite(x).all():
        raise ValueError(f'{name} has invalid samples')
    wavfile.write(OUT / f'{name}.wav', RATE, np.int16(np.clip(x, -1, 1) * 32767))


def mix():
    dry, voices, rows = voice_bus()
    busy = speaking(dry)[:, None]
    quiet = hush()
    music = music_bus() * gain(SWELL * (1 - busy)) * quiet
    effects = effects_bus() * gain(-3.5 * busy) * quiet
    out = np.tanh((voices + music + effects) * 0.95)
    out[-at(0.35):] *= np.linspace(1, 0, at(0.35))[:, None]
    for name, x in (('Music', music), ('Effects', effects), ('Soundtrack', out)):
        save(name, x)
    print('peak', round(float(abs(out).max()), 3))
    for r in rows:
        a, b = at(r['start']), at(r['end'])
        margin = level(dry[a:b]) - level(((music + effects)[a:b]).mean(axis=1))
        print(f"{r['n']:2} {r['role']:5} voice above bed {margin:5.1f} dB", '<< buried' if margin < 7 else '')


if __name__ == '__main__':
    mix()
