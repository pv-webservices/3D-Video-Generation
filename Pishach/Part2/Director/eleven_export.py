"""Put the ElevenLabs soundtrack on the two finished picture files without touching the picture.

Run from Pishach/Part2/Director after eleven_mix.py. Refuses to overwrite a finished film.
"""
import json
import re
import subprocess as sp
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

OUT = Path('work/ElevenLabs')
BASE = 'Pishachon-Ka-Gaon-Part-2-Director'
LOUDNESS = -16
PEAK = 0.80  # Limiter ceiling, leaves room for AAC overshoot


def ffmpeg(*args):
    return sp.run(['ffmpeg', '-hide_banner', '-nostdin', *map(str, args)], capture_output=True, check=True)


def meter(path):
    log = ffmpeg('-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-').stderr.decode(errors='replace')
    return {'LUFS': float(re.findall(r'I:\s+([-\d.]+) LUFS', log)[-1]),
            'dBTP': float(re.findall(r'Peak:\s+([-\d.]+) dBFS', log)[-1])}


def picture_hash(path):
    return ffmpeg('-i', path, '-map', '0:v:0', '-c', 'copy', '-f', 'hash', '-hash', 'sha256', '-').stdout.decode().strip()


def streams(path):
    raw = sp.check_output(['ffprobe', '-v', 'error', '-show_entries',
                           'stream=codec_type,codec_name,width,height,nb_frames,duration,sample_rate,channels', '-of', 'json', path])
    return json.loads(raw)['streams']


def master():
    track = OUT / 'Hindi.m4a'
    level = LOUDNESS - meter(OUT / 'Soundtrack.wav')['LUFS']
    ffmpeg('-y', '-i', OUT / 'Soundtrack.wav', '-af',
           f'volume={level}dB,alimiter=limit={PEAK}:attack=5:release=70:level=false:latency=true',
           '-c:a', 'aac', '-b:a', '256k', track)
    return track


def export(tag, track):
    source, film = f'{BASE}{tag}.mp4', f'{BASE}-ElevenLabs{tag}.mp4'
    ffmpeg('-n', '-i', source, '-i', track, '-map', '0:v:0', '-map', '1:a:0', '-c', 'copy',
           '-metadata:s:a:0', 'language=hin', '-movflags', '+faststart', film)
    result = dict(streams=streams(film), levels=meter(film), picture_unchanged=picture_hash(film) == picture_hash(source))
    if not result['picture_unchanged']:
        raise RuntimeError(f'{film} does not match the source picture')
    return film, result


def main():
    films = [f'{BASE}-ElevenLabs{tag}.mp4' for tag in ('', '-Clean')]
    if any(Path(f).exists() for f in films):
        raise SystemExit('A finished film already exists. Move it away first.')
    audio = master()
    with ThreadPoolExecutor(2) as pool:
        report = dict(pool.map(lambda tag: export(tag, audio), ('', '-Clean')))
    (OUT / 'verified.json').write_text(json.dumps(report, indent=1))
    for film, r in report.items():
        print(film, r['levels'], 'picture unchanged:', r['picture_unchanged'], [(s['codec_type'], s['duration'], s.get('nb_frames')) for s in r['streams']])


if __name__ == '__main__':
    main()
