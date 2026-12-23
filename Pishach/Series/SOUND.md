# पिशाचों का गाँव · Hindi series edition

Open [Watch.html](Watch.html) in a browser to play the eight local films in order, change versions or download the selected MP4. Keep this file in the Series folder alongside the Part1 through Part8 directories. The player uses no external services.

Parts 1, 3 and 4 use the local narrator for the missing narration and the new cast for the available roles. Part 7 uses one local sentence at 00:23.5 when Papa comes out. Parts 2, 5, 6 and 8 use the fresh cast throughout. The films keep the original picture streams and the existing mouth animation. There are minor wording differences from the burned-in captions, including the omission of “इसलिए” in Part 5. The mixes contain no reference-video audio.

The new versions are named `*-Director-Series-Cast.mp4` and `*-Director-Series-Cast-Clean.mp4`. Part 2 uses `*-Director-Final.mp4` and `*-Director-Final-Clean.mp4`. The clean cut removes captions. Both versions share a stereo audio track. Timing and stream checks are in each Director directory under `work/SeriesCast/Verified.json` or `work/Final/verified.json` for Part 2.

For Parts 3–8, `series_mix.py` uses the local cast sessions, cue sheets and isolated project tracks. `cast_export.py` takes the mix from each episode and checks the picture streams, audio, loudness and duration. The session recordings are private working files. The edited dialogue and stereo mixes are stored alongside the exports in the project archive.

## Original guide tracks for Parts 2 to 8

The original Director files below have guide audio. They remain available separately from the completed series editions.

## What to use

| File in `PartN/Director` | Purpose |
|---|---|
| `Sound-Timing.csv` | Start of every line, when the mouth stops, the room before the next voice, each effect and each change of musical mood, in seconds from the first frame |
| `*-Director.mp4`, `*-Director-Clean.mp4` | The finished pictures, with and without captions |
| `work/performance.wav` | Guide voices only. 24 kHz mono, same length as the film |
| `work/score.wav`, `work/effects.wav` | Music and effects on their own. 24 kHz stereo, same length as the film |

## Keep in step with the picture

- Start each line at its `start` time. Mouth movement follows the guide voice, so a line that ends near `mouth stops` looks best.
- Bells, knocks, thuds and stings are tied to something visible. Keep those times.
- Keep the total length unchanged, then replace only the sound track:

```powershell
ffmpeg -i Film.mp4 -i NewSound.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart Film-Final.mp4
```

Part 1 measures about -16 LUFS with a true peak near -2 dB.

If one of Amma's new lines needs different mouth movement, save it as `Series/amma/<part>-<cue>.wav` (24 kHz, mono, 16 bit) and run `build.sh` for that part. The picture is then drawn again to match. This also changes the part's timing if the line is longer or shorter.
