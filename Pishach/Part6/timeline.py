"""Lay the cues on a 24 fps clock from the length of each voice take. Writes work/cues.json."""
import json, os, sys
from pathlib import Path
from takes import seconds, take_path
os.chdir(Path(__file__).parent)
sys.stdout.reconfigure(encoding='utf8')
PACE = .885           # the series' slightly slowed delivery
LEAD, TAIL = .07, .09 # silence either side of each take
# Seconds held after a line so the picture can finish its action.
HOLD = {1: .1, 4: 1.6, 8: .5, 10: .3, 12: .5, 13: .5, 14: .35, 15: .4, 16: .9, 17: .6, 18: .6, 19: .2, 20: .6, 21: .5, 22: .5, 23: .3, 24: .7, 25: .9, 26: 1.0, 27: 1.25, 28: .7, 29: .6, 31: .8, 32: .6, 33: .9, 34: 1.3, 35: 3.3}
frame = lambda t: round(t*24)/24
lines = Path('lines.txt').read_text(encoding='utf8').splitlines()
starts, t = [0], 0
for n in range(1, len(lines)+1):
    spoken = seconds(n)/PACE+LEAD+TAIL
    t = frame(t+spoken+HOLD.get(n, 0))
    starts.append(t)
begin = lambda n: starts[n-1]
inside = lambda n, f: frame(begin(n)+f*(starts[n]-begin(n)))
data = dict(
    starts=starts, total=starts[-1], pace=PACE, lead=LEAD,
    title=frame(begin(5)-1.55),
    shut=inside(10, .62), opened=inside(16, .5),                     # the village gate's bolt
    knocks=[inside(13, .2), inside(13, .36), inside(13, .74)],       # Papa at the gate
    below=[frame(begin(27)-.95), frame(begin(27)-.5), frame(begin(28)-1.1)],  # the same knock under the floor
    drawn=frame(starts[-1]-2.2), eye=frame(starts[-1]-1.15),         # the hatch bolt, then the eye
    decoded=sum(take_path(n, 'wav') is not None for n in range(1, len(lines)+1)))
Path('work/cues.json').write_text(json.dumps(data))
print(data['total'], data['decoded'], 'takes decoded')
for n, line in enumerate(lines, 1):
    print(n, round(begin(n), 2), round(starts[n]-begin(n), 2), line)
