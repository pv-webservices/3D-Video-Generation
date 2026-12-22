"""Measure the shaped captions against the frame edges and make one still per caption."""
import json, os, subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import titles
os.chdir(Path(__file__).parent)
TOTAL = titles.cues['total']
rows = titles.rows()
MIDS = [(r['t']+r['end'])/2 for r in rows]+[titles.TITLE+.9, titles.starts[titles.END_CARD]-.3]

def bounds(lang):
    raw = sp.check_output(['ffmpeg','-nostdin','-loglevel','error','-threads','2','-f','lavfi','-i',f'color=black:s=720x1280:r=4:d={TOTAL}','-vf',f'ass=work/{lang}.ass:shaping=complex,scale=360:640,format=gray','-f','rawvideo','-'])
    a, out = np.frombuffer(raw, 'uint8').reshape(-1, 640, 360), []
    for t in MIDS[:None if lang == 'Hindi' else len(rows)]:
        y, x = np.where(a[min(round(t*4), len(a)-1)] > 42)
        assert len(x), (lang, t)
        out.append([round(t, 2), int(x.min()*2), int(y.min()*2), int(x.max()*2), int(y.max()*2)])
    return out

def stills():
    pick = '+'.join(f'eq(n\\,{round(t*24)})' for t in sorted(MIDS))
    sp.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i','work/clean0.mp4','-vf',f'ass=work/Hindi.ass:shaping=complex,select={pick},scale=200:-2,tile=10x{-(-len(MIDS)//10)}:padding=2','-frames:v','1','-q:v','2','work/subtitles.jpg'], check=True)

with ThreadPoolExecutor(3) as pool:
    jobs = {lang: pool.submit(bounds, lang) for lang in ('Hindi', 'English')}
    pool.submit(stills).result()
    report = {k: j.result() for k, j in jobs.items()}
Path('work/text-bounds.json').write_text(json.dumps(report))
for lang, v in report.items():
    tight = min(min(b[1], 720-b[3]) for b in v)
    print(lang, 'tightest side margin', tight)
    assert tight >= 18, lang
