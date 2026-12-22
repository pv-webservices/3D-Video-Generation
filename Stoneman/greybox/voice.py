"""One cue's narration for a review copy, processed exactly as the full Hindi mix processes it.

Usage: python -X utf8 voice.py <cue> <output folder>
Reads the narration folder without writing to it. Writes voice.wav (the cue's slot, 24 kHz mono)
and voice.json (tempo, gain and where the speech starts and ends) into the output folder.
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

cue = int(sys.argv[1])
out_dir = Path(sys.argv[2]).resolve()
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'narration'))
from timing import bounds, rate, read, silence, source  # noqa: E402  (timing changes directory)
from mix import process  # noqa: E402

slot = bounds[cue] - bounds[cue - 1]
take = source(cue)
if not take.exists():
    sys.exit(f'Missing approved take for cue {cue}: {take}')
y, speed, gain = process(cue, read(take), slot)
out = np.zeros(slot * rate, np.float32)
out[:len(y)] = y
out_dir.mkdir(exist_ok=True)
with wave.open(str(out_dir / 'voice.wav'), 'wb') as w:
    w.setparams((1, 2, rate, 0, 'NONE', 'NONE'))
    w.writeframes(np.rint(out * 32767).astype('<i2').tobytes())
gaps = silence(out, -46)
speech = [gaps[0][1] if gaps and gaps[0][0] == 0 else 0, gaps[-1][0] if gaps else slot]
info = dict(cue=cue, take=take.name, seconds=slot, tempo=round(speed, 4), gain=round(gain, 2),
            speech=[round(t, 2) for t in speech], speechFrames=[round(t * 24) for t in speech],
            pauseFrames=[[round(a * 24), round(b * 24)] for a, b in gaps if a > speech[0] and b < speech[1]])
(out_dir / 'voice.json').write_text(json.dumps(info, indent=2), encoding='utf8')
print(json.dumps(info))
