"""Decode both finished films in parallel and check picture, sound, sync, captions and the end card."""
import json, os, subprocess as sp, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import titles
os.chdir(Path(__file__).parent)
cues = json.loads(Path('work/cues.json').read_text())
TOTAL, FRAMES = cues['total'], round(cues['total']*24)
report = json.loads(Path('work/verified.json').read_text())

def picture(file):
    data = sp.check_output(['ffmpeg','-threads','2','-v','error','-xerror','-i',file,'-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'])
    frames = np.frombuffer(data, 'uint8').reshape(-1, 96, 54)
    assert len(frames) == FRAMES
    mean, diff = frames.mean((1,2)), np.abs(np.diff(frames.astype(np.int16), axis=0)).mean((1,2))
    static = np.where(diff < .035)[0]
    longest = max(map(len, np.split(static, np.where(np.diff(static) > 1)[0]+1)))
    assert mean.min() > 5 and mean.max() < 230 and longest <= 12, (file, mean.min(), mean.max(), longest)
    return dict(low=float(mean.min()), bright=float(mean.max()), longestStill=int(longest))

def sound(file):
    y = np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-i',file,'-vn','-ac','2','-ar','24000','-f','s16le','-']), '<i2')
    assert abs(len(y)/48000-TOTAL) < .06
    assert report[file]['levels']['peak'] < -.6 and -17.5 <= report[file]['levels']['lufs'] <= -14.7, report[file]['levels']

with ThreadPoolExecutor(4) as pool:
    pictures = {f: pool.submit(picture, f) for f in report}
    for job in [pool.submit(sound, f) for f in report]: job.result()
    for f, job in pictures.items(): report[f]['pictureCheck'] = job.result()

def stem(name):
    with wave.open(f'work/{name}.wav') as w:
        assert w.getnframes() == round(TOTAL*24000), name
        return np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, w.getnchannels())/32768

voice, fx = stem('narration'), stem('effects'); stem('score')
timing = json.loads(Path('work/timing.json').read_text())
assert sorted({int(t[0]) for t in timing}) == list(range(1, len(cues['starts'])))
for (n, a, b, _), following in zip(timing, timing[1:]+[[0, TOTAL]]):
    assert np.abs(voice[int(a*24000):int(b*24000)]).max() > .025, n
    assert a < b <= following[1]+.02, n
peak = lambda t: float(np.abs(fx[round(t*24000):round(t*24000)+1920]).max())
strikes = [round(peak(t), 4) for t in cues['beats']+[cues['turn'], cues['eyes'][2], cues['closed'], cues['strike'], cues['eye']+.2]]
assert min(strikes) > .04, strikes
rows = titles.rows()
assert all(r['end']-r['t'] >= .6 for r in rows), [(r['n'], r['part'], round(r['end']-r['t'], 2)) for r in rows if r['end']-r['t'] < .6]
ass = Path('work/Hindi.ass').read_text(encoding='utf-8-sig')
for needed in ('पिछले भाग में', 'भाग ७', 'पापा', 'आखिरी भाग के लिए', 'FOLLOW', 'SUBSCRIBE'):
    assert needed in ass, needed
for lang in ('Hindi', 'English'):
    assert len(Path(lang+'.srt').read_text(encoding='utf-8-sig').strip().split('\n\n')) == len(rows)
Path('work/verified.json').write_text(json.dumps(report, indent=2))
Path('work/sync.json').write_text(json.dumps(dict(voices=len(timing), captions=len(rows), strikes=dict(seconds=cues['beats']+[cues[k] for k in ('turn', 'closed', 'strike', 'eye')], peaks=strikes)), indent=2))
print('Verified', TOTAL, 's', FRAMES, 'frames', {f: v['pictureCheck'] for f, v in report.items()}, 'strikes', strikes)
