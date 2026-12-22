"""Lay the cues on a 24 fps clock from the length of each voice take. Writes work/cues.json."""
import json, os, sys
from pathlib import Path
from takes import seconds, take_path
os.chdir(Path(__file__).parent)
sys.stdout.reconfigure(encoding='utf8')
PACE = .885           # the series' slightly slowed delivery
LEAD, TAIL = .07, .09 # silence either side of each take
# Seconds held after a line so the picture can finish its action.
HOLD = {4: 1.6, 5: .9, 7: .25, 9: .3, 12: .4, 13: .35, 14: .35, 15: .25, 16: .2, 17: .75, 19: .25, 20: .3, 21: .6, 22: .45, 25: .5, 26: .7, 28: .3, 30: 1.35, 31: .2, 32: .7, 33: .5, 34: 1.3, 35: 2.5}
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
    recapStrike=inside(2, .8), title=frame(begin(5)-1.55),
    strike=frame(begin(6)-.95),      # the last blow, whose echo has to outlast the rescue
    blink=frame(begin(18)-.95),      # the boy closes his eyes yellow and opens them brown
    echoEnd=inside(21, .72), wake=inside(22, .42), drop=inside(32, .4),
    gate=frame(starts[-1]-1.75),     # the closing flash of the hand on the bolt
    decoded=sum(take_path(n, 'wav') is not None for n in range(1, len(lines)+1)))
Path('work/cues.json').write_text(json.dumps(data))
print(data['total'], data['decoded'], 'takes decoded')
for n, line in enumerate(lines, 1):
    print(n, round(begin(n), 2), round(starts[n]-begin(n), 2), line)
