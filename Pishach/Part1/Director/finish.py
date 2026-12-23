"""Burn captions, master the sound and mux both editions. 'picture' burns captions only."""
import json, os, re, subprocess as sp, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
os.chdir(Path(__file__).parent)
BASE, TITLE = 'Pishachon-Ka-Gaon-Part-1-Director', 'पिशाचों का गाँव • भाग १'
TOTAL = json.loads(Path('work/cues.json').read_text())['total']
FRAMES = round(TOTAL*24)

def ff(*args):
    sp.run(['ffmpeg','-nostdin','-loglevel','error','-y',*args], check=True)

def metrics(p):
    log = sp.run(['ffmpeg','-nostdin','-hide_banner','-i',p,'-vn','-af','ebur128=peak=true','-f','null','-'], stderr=sp.PIPE, check=True).stderr.decode(errors='replace')
    return dict(lufs=float(re.findall(r'I:\s+([-\d.]+) LUFS', log)[-1]), peak=float(re.findall(r'Peak:\s+([-\d.]+) dBFS', log)[-1]))

def deliver(item):
    tag, source = item
    movie = BASE+tag+'.mp4'
    ff('-i',source,'-i','work/cast.m4a' if tag=='-Project-Cast' else 'work/master.m4a','-map','0:v','-map','1:a','-c','copy','-t',str(TOTAL),'-metadata','title='+TITLE,'-metadata:s:a:0','language=hin','-movflags','+faststart',movie)
    v, a = json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration,channels,sample_rate,r_frame_rate','-of','json',movie]))['streams']
    assert [v['width'],v['height'],v['r_frame_rate'],v['nb_frames']] == [720,1280,'24/1',str(FRAMES)], v
    assert a['channels'] == 2 and abs(float(a['duration'])-TOTAL) < .06 and a['codec_name'] == 'aac', a
    return movie, dict(video=v, audio=a, levels=metrics(movie))

if __name__ == '__main__':
    if 'picture' in sys.argv:
        ff('-i','work/clean0.mp4','-vf','ass=work/Hindi.ass:shaping=complex','-an','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','work/Hindi.mp4')
        sys.exit(0)
    gain = -16-metrics('work/mix.wav')['lufs']
    ff('-i','work/mix.wav','-af',f'aresample=48000,volume={gain:.2f}dB,alimiter=limit=0.827:attack=5:release=70:level=false:latency=true','-c:a','aac','-b:a','192k','work/master.m4a')
    gain = -16-metrics('work/castMix.wav')['lufs']
    ff('-i','work/castMix.wav','-af',f'aresample=48000,volume={gain:.2f}dB,alimiter=limit=0.827:attack=5:release=70:level=false:latency=true','-c:a','aac','-b:a','192k','work/cast.m4a')
    with ThreadPoolExecutor(2) as pool:
        checks = dict(pool.map(deliver, [('', 'work/Hindi.mp4'), ('-Clean', 'work/clean0.mp4'),('-Project-Cast','work/cast0.mp4')]))
    Path('work/verified.json').write_text(json.dumps(checks, indent=2))
    print({k: v['levels'] for k, v in checks.items()})
