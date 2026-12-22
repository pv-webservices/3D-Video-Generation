"""Lay the cues on a 24 fps clock from the length of each voice take. Writes work/cues.json."""
import json, os, sys
from pathlib import Path
from takes import seconds, take_path
os.chdir(Path(__file__).parent)
sys.stdout.reconfigure(encoding='utf8')
PACE = .885           # the series' slightly slowed delivery
LEAD, TAIL = .07, .09 # silence either side of each take
# Seconds held after a line so the picture can finish its action.
HOLD = {1: .3, 2: .3, 3: .8, 4: 1.2, 5: 1.9, 6: .5, 7: 1.0, 8: .6, 9: .6, 10: .5, 11: .5, 12: 1.0, 13: .7, 14: .7, 15: .4, 16: 1.1, 17: 1.6, 18: .7, 19: .6, 20: .6, 21: .8, 22: .4, 23: .5, 24: 1.3, 25: .9, 26: 1.0, 27: 1.6, 28: 1.2, 29: .8, 30: 1.1, 31: .9, 32: 1.2, 33: .6, 34: .9, 35: 1.0, 36: 1.4, 37: .9, 38: 1.0, 39: 1.3, 40: 2.6}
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
    title=frame(begin(6)-1.7),
    first=frame(begin(5)-1.15),                                      # the blow that stops them
    steps=[inside(7, f) for f in (.45, .66, .87)],                   # one step nearer each time the echo dies
    signal=[inside(12, .1), inside(12, .3), frame(begin(13)-1.15)],  # the family knock, on the bell
    count=[inside(15, f) for f in (.06, .36, .66)],                  # one, two, three
    weak=[frame(begin(17)-1.75), frame(begin(17)-1.0)],              # only two
    snap=inside(20, .42),                                            # the rope gives way
    knocks=[inside(24, .08), inside(24, .24), frame(begin(25)-1.0)], # the boy answers from inside
    wakes=inside(25, .4),
    strike=frame(begin(28)-1.5),                                     # Nana's last blow
    human=inside(30, .5),                                            # both of Papa's eyes blink
    hush=inside(36, .55),                                            # Amma closes Nana's eyes
    blink=frame(starts[-1]-1.55),                                    # and the boy may blink
    decoded=sum(take_path(n, 'wav') is not None for n in range(1, len(lines)+1)))
Path('work/cues.json').write_text(json.dumps(data))
print(data['total'], data['decoded'], 'takes decoded')
for n, line in enumerate(lines, 1):
    print(n, round(begin(n), 2), round(starts[n]-begin(n), 2), line)
