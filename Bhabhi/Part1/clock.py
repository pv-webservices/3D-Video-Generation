from pathlib import Path
import json
# Each cue starts on a cut, except where a continuous take is indicated in film.js
a=[0,1.83,4.5,8.25,10.6,13,16.25,19.83,23.13,26,29.1,31.53,35.45,38,39.8,43.7,47,50.25,53.1,56.65,62.85,65.32,67.6,70,73,76.7,81.23,83.1,85.6,88.75]
a=[round(x*24)/24 for x in a]
Path('work/cues.json').write_text(json.dumps(dict(starts=a,total=a[-1])))
