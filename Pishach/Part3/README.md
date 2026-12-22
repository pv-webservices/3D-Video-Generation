# पिशाचों का गाँव • भाग ३
## माँ या नाना?

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-3.mp4) · [Watch without text](Pishachon-Ka-Gaon-Part-3-Clean.mp4) · [Cover](Cover.jpg) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

The rope breaks. The boy hears his grandfather’s heartbeat and realises he is hungry. He walks away to protect Nana. Amma brings him to a stop with a question about the silver bangle in his fist.

This 99-second episode continues [Part 2](../Part2/README.md). The supplied clips ended with the broken rope. This original continuation preserves Amma as the boy’s biological mother and the priest as her father. The heartbeat, the plate rhythm and the chief’s defence against the bell were written for this episode. The [story notes](../../Story%20Options/Pishachon-Ka-Gaon.md) explain where the other retelling diverged.

### Picture and sound

[Scene samples](work/film.jpg) · [Hand and foot poses](work/contacts.jpg) · [All six strikes](work/strikes.jpg) · [Subtitle review](work/subtitles.jpg)

The Three.js film uses the recurring cast, temple and bell with six rigid Sculta meshes. The camera moves between the boy’s face, his raised foot, a childhood memory and the bell. The plate strikes are at frames 1353, 1371 and 1422. The temple bell answers at frames 1806, 1824 and 1899. Frame numbering starts at zero. The crowd and the tear stop moving while the camera continues its move. The lift, foot contacts and facial animation are stylised. Dialogue uses a speech amplitude envelope with approximate mouth opening.

[Hindi script](lines.txt) · [Voice](work/narration.wav) · [Music](work/score.wav) · [Effects](work/effects.wav) · [Mix](work/mix.wav)

One local Chatterbox voice performs the parts with pitch and room changes. Amma’s lines (cues 16, 19 and 26) now use the shared female voice from [voice](../../voice/README.md). The edition from before that change, with its Suspense cut, is in `work/before-amma-voice`. The original stereo score uses the series theme, heartbeat, bowed drones and a childhood melody. The laugh combines a short sound from the boy’s narration with a synthesised voice. The reference recordings are excluded.

### Rebuild

Run from this directory with the project’s installed Python environments, Node, Chrome and FFmpeg. The voice takes are cached. Regenerating them uses the local Chatterbox snapshot and voice sample. The score reads a short syllable from narration, so create the narration first.

```powershell
$env:PYTHONUTF8 = '1'
$python = '../../.venv/Scripts/python.exe'
node build.mjs
py -3.14 speak.py
& $python mix.py --partial
& $python score.py
node render.mjs full 0 99
node render.mjs -1
& $python finish.py picture
& $python finish.py
& $python check_text.py preview
& $python verify.py
& $python sheets.py
```

The delivery render used the same frame clock in three ranges split at 34 and 96.25 seconds. A single pass produces the same timeline. Use `node render.mjs 56.375 57.125 59.25 75.25 76 79.125` for the six contact frames. See [export checks](work/verified.json), [timing checks](work/sync.json) and [subtitle bounds](work/text-bounds.json).
