# Parts 2 to 7

One pipeline builds every later part from its `PartN/script.tsv`. The cast, lights and grade are the Part 1 files one folder up.

| Part | Title | Length | Last image |
|---|---|---|---|
| 2 | अट्ठाईसवीं रोटी | 1:18 | The extra roti for Noori |
| 3 | मेरी आवाज़ दरवाज़े पर | 1:13 | The call for Chhutki in Ammi’s voice |
| 4 | किसने हाथ उठाया? | 1:19 | Badi Bi’s raised hand |
| 5 | रस्सी के तीन झटके | 1:14 | The third tug during the reunion |
| 6 | दीवार पर कौन है? | 1:06 | A rocking shadow and an empty wrap |
| 7 | पहली बार रोने दो | 1:47 | Two sisters share a roti with no bucket between them |

Each folder holds `Chhutki-Part-N.mp4`, `Chhutki-Part-N-Clean.mp4` without captions, `Cover.jpg`, `Hindi.srt`, `English.srt`, `Sound-Timing.csv` and `QA.json`.

## For Codex: replacing the voice and sound

The current track is a guide made with the project’s local Hindi voices, the shared score and synthesized effects. `Sound-Timing.csv` lists every line, effect and music change in seconds. To replace the guide:

| Put this in `PartN/` | It replaces | Then run |
|---|---|---|
| `sound/final.wav` | The whole mix, the length of the film | `SOUND=1 bash Chhutki/Series/build.sh N` |
| `sound/score.wav` | The music only | `SOUND=1 bash Chhutki/Series/build.sh N` |
| `sound/effects.wav` | The effects only | `SOUND=1 bash Chhutki/Series/build.sh N` |
| `voice/01.wav`, `voice/02.wav`… | One line each, numbered as in the cue column | `bash Chhutki/Series/build.sh N` |

`SOUND=1` keeps the picture and takes about two minutes. It needs `PartN/work/film0.mp4`, which is stored in Drive. New voice lines change the timing and the mouth movement, so they need the full build. A finished mix that keeps the guide’s speech times stays in sync with the mouths without one. Every build masters to −16 LUFS.

Two things in the story depend on the sound. The thief must repeat a borrowed line exactly: `shadow:noori`, `shadow:ammi` and `false` in the cue sheet. The cries of Part 7 (`wail` to `wail4`) must differ from one another, because each girl knows her own.

## Files

| File | Work |
|---|---|
| `speak.py` | Records the missing guide lines with Python 3.14 |
| `timeline.py` | Places lines on the 24 fps clock, writes mouth movement and the cue sheet |
| `score.py`, `mix.py` | Music and effects, then the mix |
| `titles.py` | Captions, subtitles and cover lettering |
| `sets.js`, `stage.js`, `direct.js` | Places and props, acting helpers, cameras |
| `part2.js` to `part7.js` | The shots of each part, one entry per line |
| `render.mjs` | Frames through Chrome: `node Chhutki/Series/render.mjs 5 cues 7 19` draws a proof sheet, `7 full second` redraws only the second half |
| `listen.py` | Transcribes the voices with the local recogniser |
| `finish.py`, `verify.py` | Masters, then checks on the finished files |
