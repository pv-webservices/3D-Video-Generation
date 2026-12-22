# पिशाचों का गाँव • भाग २
## अम्मा की रोटी का रहस्य

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-2.mp4) · [Watch without text](Pishachon-Ka-Gaon-Part-2-Clean.mp4) · [Cover](Cover.jpg) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

The boy recognises the bangle. The priest finally tells him what happened to the woman who carried a child through the village ten years ago. The broken rope leaves the boy’s choice unanswered.

The 92-second Hindi film follows the second story in the [project outline](../../Story%20Options/Pishachon-Ka-Gaon.md) and the supplied 82.7-second video named `part-1.mp4`. The reference files were numbered in reverse story order. This version uses the title requested for Episode 2, a first-person opening, new dialogue and a longer pause around the rope breaking. The final frame is the boy’s changing eyes. There is no spoken social prompt.

### Picture

[Clean frame samples](work/film.jpg) · [Hands, bangle and flour](work/contacts.jpg) · [Rope and eyes](work/snap.jpg) · [Hindi caption samples](work/subtitles.jpg)

The [cast](cast.js) continues [Episode 1](../Part1/README.md). The [staging](film.js) adds a swaddled child in the boy’s colours, a closing door, the kneading bowl, the changing light and the breakable three-strand bell rope. The six rigid parts in [objects.sculta](objects.sculta) are exported to one GLB. Hands, cloth, rope fibres and flour are Three.js geometry. The acting is stylised. Mouth movements use dialogue windows and the hand and foot poses are approximate. The fall of the bangle and the kitchen memory are dramatic inserts. The film uses freshly rendered frames.

### Sound

[Hindi narration](work/narration.wav) · [Music](work/score.wav) · [Effects](work/effects.wav) · [Mix](work/mix.wav)

The same local Chatterbox voice plays all roles with pitch and room changes. Amma’s lines (cues 2, 24 and 25) now use the shared female voice from [voice](../../voice/README.md). The edition from before that change is in `work/before-amma-voice`. The question at the steps reuses Episode 1’s approved take. The original soundtrack reprises the three-note theme, brings in bowed strings beneath the flashback, and cuts the bell decay at the break. The source video's sound is excluded.

### Rebuild locally

Run from this folder. Speech is cached. To regenerate missing takes, use the existing Python 3.14 installation with ONNX Runtime and tokenizers, the project’s voice sample and the local Chatterbox snapshot. The mix and checks use the project virtual environment. Rendering uses Chrome, Three.js, Sculta and FFmpeg.

```powershell
$env:PYTHONUTF8 = '1'
node build.mjs
node render.mjs full 0 92
../../.venv/Scripts/python.exe score.py
../../.venv/Scripts/python.exe finish.py picture
../../.venv/Scripts/python.exe finish.py
../../.venv/Scripts/python.exe check_text.py preview
../../.venv/Scripts/python.exe verify.py
py -3.14 sheets.py
```

Use `node render.mjs 7.62 17.22 30.3 52.24 62.27 84.25` to inspect a selection of frames in `work/sheet.jpg`. [Technical checks](work/verified.json) cover decoding, audio levels and timing. [Text bounds](work/text-bounds.json) come from the shaped subtitle tracks.

