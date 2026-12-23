# भाभी का घूँघट · भाग १

[Watch with Hindi captions](Bhabhi-Part-1-Director.mp4) · [Without captions](Bhabhi-Part-1-Director-Clean.mp4) · [Project cast](Bhabhi-Part-1-Director-Project-Cast.mp4) · [Cover](Cover.jpg)

[Scene-by-scene comparison](Direction-notes.md) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt) · [Earlier edition](../README.md)

The two main exports share the supplied Hindi story's performances and existing ambience, with new sound design. The subtitle files follow those recordings. The project-cast edition uses the cast from the earlier Part 1, with the same visual sequence, separately timed mouth animation and its own score and effects. The wording varies slightly, so that edition has no burned-in dialogue. Every export keeps the channel handle. No audio or image from the English reference appears in these films.

## Rebuild on this machine

Run in this directory with the repository's Node installation, the local Python environment, Chrome, Nirmala UI and FFmpeg. The Sculta objects come from the parent project's `objects.glb`. The other inputs are the parent's `work/performance.wav` and `work/timing.json`, plus the user's original `Downloads/story-2.mp4`. If a project media file has moved to the mounted archive, restore the needed file using the repository storage helper.

```powershell
$python = "../../../.venv/Scripts/python.exe"
New-Item -ItemType Directory -Force work/proof | Out-Null
& $python direction.py
& $python titles.py
& $python score.py
& $python mix.py
& $python mix.py cast
node render.mjs review
node render.mjs -1
ffmpeg -v error -y -i work/cover-frame.jpg -vf "ass=work/Cover.ass:shaping=complex" -frames:v 1 -q:v 2 Cover.jpg
node render.mjs full 0
& $python finish.py picture
& $python finish.py
& $python verify.py
& $python measure.py master
```

The proof sheets sample three frames a second. Each subsequent review used its own folder via `$env:REVIEW`. The last set lives in `work/check3`. The finished media checks are in [qa.json](work/qa.json) and [verified.json](work/verified.json). Frame activity, duration, stream checks, watermark contrast and audio levels are machine tests. They cannot detect a poor reading, a misplaced gaze or a mistimed syllable.

To repeat the English reference measurements run the project's `decupagem.py` on the supplied English file with output directory `work/analysis`, then run `measure.py`. Its default mode reads the English clip and its frame table. The master mode reads only the new episode.
