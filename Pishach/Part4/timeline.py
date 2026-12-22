"""Lay the cues on a 24 fps clock from the length of each voice take. Writes work/cues.json."""
import json, os, sys
from pathlib import Path
from takes import seconds, take_path, COUNT_CUE
os.chdir(Path(__file__).parent)
sys.stdout.reconfigure(encoding='utf8')
PACE = .885           # the series' slightly slowed delivery
LEAD, TAIL = .07, .09 # silence either side of each take
COUNT_BEAT = 1.0      # seconds for each number of the count
# Seconds held after a line so the picture can finish its action.
HOLD = {4: 1.55, 9: .15, 16: .35, 21: .25, 23: .7, 24: .45, 26: 1.3, 27: .62, 28: .8, 30: .45, 31: .9, 33: .3, 35: .9, 36: 1.3, 37: 1.9}
frame = lambda t: round(t*24)/24
lines = Path('lines.txt').read_text(encoding='utf8').splitlines()
starts, t = [0], 0
for n in range(1, len(lines)+1):
    spoken = 3*COUNT_BEAT if n == COUNT_CUE else seconds(n)/PACE+LEAD+TAIL
    t = frame(t+spoken+HOLD.get(n, 0))
    starts.append(t)
begin = lambda n: starts[n-1]
data = dict(
    starts=starts, total=starts[-1], pace=PACE, lead=LEAD, count=COUNT_BEAT,
    # The bell: two soft strikes after "दो बार धीरे", the hard one after "अपनी बेटी के लिए".
    strikes=[frame(begin(27)-1.17), frame(begin(27)-.54), frame(begin(28)-.17)],
    recapStrike=frame(begin(2)+.72), title=frame(begin(5)-1.5), blink=frame(starts[-1]-.95),
    decoded=sum(take_path(n, 'wav') is not None for n in range(1, len(lines)+1)))
Path('work/cues.json').write_text(json.dumps(data))
print(data['total'], data['decoded'], 'takes decoded')
for n, line in enumerate(lines, 1):
    print(n, round(begin(n), 2), round(starts[n]-begin(n), 2), line)
