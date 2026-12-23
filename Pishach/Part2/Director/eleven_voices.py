"""Cut the ElevenLabs scene takes into lines and fit them to the Part 2 picture.

Run from Pishach/Part2/Director. Reads work/ElevenLabs/takes, writes work/ElevenLabs.
Lines whose take is missing are reported and left silent.
"""
import json
import subprocess as sp
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.io import wavfile

RATE = 48000
LENGTH = 108.125
OUT = Path('work/ElevenLabs')
TAKES = OUT / 'takes'
# Cue numbers in the order they are spoken. 32 is Nana's half of cue 21.
SCENES = {
    'boy1': [1, 3, 5, 6, 7],
    'boy2': [14, 15, 16],
    'boy3': [17, 18, 19, 20, 21],
    'boy4': [23, 26, 27, 28, 29, 30, 31],
    'nana1': [4, 8, 9, 10, 11, 12, 13],
    'nana2': [32, 22],
    'amma': [2, 24, 25],
}
# A sob before cue 29 looks like a line of its own, so this scene is cut by hand, in seconds.
SPANS = {'boy4': [(0, 2.4), (2.6, 7.56), (8.1, 10.5), (10.6, 12.8), (13.65, 16.05), (16.1, 18.85), (18.9, 21.76)]}
ROLE_LEVEL = {'boy': -18.5, 'nana': -18.0, 'amma': -18.5}
LOUDER = {32: 2.0, 22: 2.0, 20: 1.0, 28: 1.0, 24: 1.0, 2: -1.0, 8: -1.0, 31: -0.5}
FRAME = 480  # 10 ms
QUIET_DB = -42
MIN_GAP = 0.12  # Room left before the next voice.
SHORTEST_PAUSE = 0.16
FASTEST = 1.18


def load(path):
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1',
                           '-ar', str(RATE), '-f', 'f32le', '-'])
    return np.frombuffer(raw, dtype='f4').copy()


def rms_db(x):
    return float(10 * np.log10(np.mean(x * x) + 1e-12))


def quiet_runs(x, shortest):
    """Pauses as (start, end) samples, ignoring the edges of the clip."""
    frames = x[:len(x) // FRAME * FRAME].reshape(-1, FRAME)
    quiet = np.sqrt(np.mean(frames ** 2, axis=1)) < 10 ** (QUIET_DB / 20)
    edges = np.flatnonzero(np.diff(np.r_[0, quiet.astype(int), 0]))
    runs = [(a * FRAME, b * FRAME) for a, b in edges.reshape(-1, 2)]
    return [(a, b) for a, b in runs if b - a >= shortest * RATE and a > 0 and b < len(frames) * FRAME]


def trim(x):
    loud = np.flatnonzero(abs(x) > 0.02 * abs(x).max())
    return x[max(0, loud[0] - 960):loud[-1] + 2880]


def split(x, count):
    """The longest pauses are the ones asked for between lines."""
    longest = sorted(quiet_runs(x, 0.3), key=lambda r: r[0] - r[1])[:count - 1]
    if len(longest) != count - 1:
        raise ValueError(f'found {len(longest) + 1} lines, expected {count}')
    cuts = [0] + sorted((a + b) // 2 for a, b in longest) + [len(x)]
    return [trim(x[a:b]) for a, b in zip(cuts, cuts[1:])]


def lines_of(scene, x, count):
    if scene not in SPANS:
        return split(x, count)
    return [trim(x[round(a * RATE):round(b * RATE)]) for a, b in SPANS[scene]]


def fade(x, seconds=0.008):
    n = min(round(seconds * RATE), len(x) // 2)
    ramp = np.ones(len(x), 'f4')
    ramp[:n] = np.linspace(0, 1, n)
    ramp[-n:] = np.linspace(1, 0, n)
    return x * ramp


def tighten(x, target):
    """Shorten pauses inside a line, evenly, until it fits or they reach SHORTEST_PAUSE."""
    keep = round(SHORTEST_PAUSE * RATE)
    runs = [(a, b) for a, b in quiet_runs(x, SHORTEST_PAUSE)]
    spare = sum(b - a - keep for a, b in runs)
    if len(x) <= target or spare <= 0:
        return x
    share = min(1, (len(x) - target) / spare)
    parts, at = [], 0
    for a, b in runs:
        cut = round((b - a - keep) * share)
        middle = (a + b) // 2
        parts.append(fade(x[at:middle - cut // 2], 0.004))
        at = middle - cut // 2 + cut
    return np.concatenate(parts + [fade(x[at:], 0.004)])


def faster(x, ratio):
    if ratio < 1.01:
        return x
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(RATE), '-ac', '1', '-i', '-',
                           '-af', f'atempo={ratio:.5f}', '-f', 'f32le', '-'], input=x.astype('f4').tobytes())
    return np.frombuffer(raw, dtype='f4').copy()


def windows():
    rows = sorted(json.loads(Path('work/Final/dialogue.json').read_text()), key=lambda r: r['start'])
    following = [r['start'] for r in rows[1:]] + [LENGTH - 0.6]
    return {r['n']: (r['start'], r['end'], after) for r, after in zip(rows, following)}


def fit(x, start, end, after):
    """Aim for the mouth movement, but allow a line to use some of the pause behind it."""
    wanted = round((end - start) * RATE)
    limit = round(min(after - MIN_GAP - start, end - start + 0.45) * RATE)
    x = tighten(x, wanted)
    ratio = max(1.0, len(x) / limit)
    return faster(x, ratio)[:limit], ratio


def build():
    times = windows()
    track = np.zeros(round(LENGTH * RATE), 'f4')
    log, missing = [], []
    for scene, cues in SCENES.items():
        source = TAKES / f'{scene}.mp3'
        if not source.exists():
            missing += cues
            continue
        role = scene.rstrip('0123456789')
        for cue, line in zip(cues, lines_of(scene, load(source), len(cues))):
            start, end, after = times[cue]
            natural = len(line) / RATE
            line, ratio = fit(line, start, end, after)
            line = signal.sosfilt(signal.butter(2, 75, 'highpass', fs=RATE, output='sos'), line)
            line = line * 10 ** ((ROLE_LEVEL[role] + LOUDER.get(cue, 0) - rms_db(line)) / 20)
            line = fade(0.95 * np.tanh(line / 0.95))
            at = round(start * RATE)
            track[at:at + len(line)] += line
            log.append(dict(n=cue, role=role, start=start, end=round(start + len(line) / RATE, 3),
                            picture_end=round(end, 3), natural=round(natural, 2), tempo=round(ratio, 3)))
    log.sort(key=lambda r: r['start'])
    wavfile.write(OUT / 'Hindi-Dialogue.wav', RATE, np.int16(np.clip(track, -1, 1) * 32767))
    (OUT / 'dialogue.json').write_text(json.dumps(log, indent=1))
    for r in log:
        flag = '  << fast' if r['tempo'] > FASTEST else ''
        print(f"{r['n']:2} {r['role']:5} {r['start']:6.2f}-{r['end']:6.2f} mouth {r['picture_end']:6.2f} "
              f"natural {r['natural']:.2f} tempo {r['tempo']:.2f}{flag}")
    print('missing cues:', sorted(missing) or 'none')


if __name__ == '__main__':
    build()
