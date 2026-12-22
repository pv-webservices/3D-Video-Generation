"""Lay the cues on a 24 fps clock from the length of each voice take. Writes work/cues.json."""
import json, os, sys
from pathlib import Path
from takes import seconds, take_path
os.chdir(Path(__file__).parent)
sys.stdout.reconfigure(encoding='utf8')
PACE = .885           # the series' slightly slowed delivery
LEAD, TAIL = .07, .09 # silence either side of each take
# Seconds held after a line so the picture can finish its action.
HOLD = {1: .3, 2: .3, 3: .5, 4: .6, 5: 1.7, 6: .4, 7: .7, 8: .6, 9: .5, 10: .8, 11: .5, 12: .4, 13: .4, 14: .5, 15: .7, 16: .8, 17: 1.0, 18: .3, 19: .9, 20: .9, 21: .2, 22: .5, 23: .4, 24: .8, 25: .8, 26: 1.0, 27: .3, 28: 1.1, 29: .4, 30: .5, 31: .5, 32: 1.3, 33: .9, 34: 1.3, 35: 3.3}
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
    title=frame(begin(6)-1.55),
    beats=[frame(inside(9, 0)+.3+.62*k) for k in range(8) if .3+.62*k < starts[9]-begin(9)],  # the boy's heart
    turn=inside(10, .45),                                            # the yellow eye swings round
    eyes=[inside(25, .5), frame(begin(26)+.25), inside(26, .45)],    # two, ten, a hundred
    closed=frame(begin(33)-.6),                                      # the temple door meets
    drawn=frame(starts[-1]-2.2), strike=frame(starts[-1]-1.65), eye=frame(starts[-1]-1.15),
    decoded=sum(take_path(n, 'wav') is not None for n in range(1, len(lines)+1)))
Path('work/cues.json').write_text(json.dumps(data))
print(data['total'], data['decoded'], 'takes decoded')
for n, line in enumerate(lines, 1):
    print(n, round(begin(n), 2), round(starts[n]-begin(n), 2), line)
