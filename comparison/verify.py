"""Check the saved encodes against their storyboard and the original film."""
from pathlib import Path
import cv2
import numpy as np
import json

root = Path(__file__).resolve().parents[1]
shots = json.loads((root / 'caramelo/shots.json').read_text())
cuts = {s['start'] for s in shots}
files = [root / 'comparison/Caramelo-before.mp4',
         root / 'caramelo/preview/Caramelo.mp4',
         root / 'caramelo/preview/Caramelo-captioned.mp4']
films = [cv2.VideoCapture(str(path)) for path in files]
for film in films:
    assert film.isOpened()
    assert film.get(cv2.CAP_PROP_FPS) == 24
    assert film.get(cv2.CAP_PROP_FRAME_WIDTH) == 720
    assert film.get(cv2.CAP_PROP_FRAME_HEIGHT) == 1280
prev = None
motion, delta, contrast, overlay = [], [], [], []
for i in range(1040):
    frames = [film.read()[1] for film in films]
    assert all(x is not None for x in frames), i
    old, clean, captioned = [a[::5, ::5] for a in frames]
    assert np.std(clean) > 5, i
    delta.append(cv2.absdiff(old,clean).mean())
    overlay.append(cv2.absdiff(clean[170:224],captioned[170:224]).mean())
    contrast.append([cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).std() for x in (old,clean)])
    if i not in cuts:
        motion.append((cv2.absdiff(prev,clean).mean(),i))
    prev = clean
for film in films:
    assert not film.read()[0]
    film.release()
assert min(delta) > 1
assert min(motion)[0] > 0
print('PASS Three 720x1280 videos at 24 fps, each with 1040 decoded frames')
print('All revised frames differ from their originals. No blank or exact duplicate frames.')
print('Mean luma standard deviation, before and after', np.mean(contrast, axis=0).round(2))
print('Mean absolute channel difference inside the caption band', round(np.mean(overlay),2))
print('Largest within-shot frame differences, mean absolute channel change and frame')
for v, i in sorted(motion, reverse=True)[:8]:
    print(round(v, 2), i)
