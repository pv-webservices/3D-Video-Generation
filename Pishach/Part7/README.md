# पिशाचों का गाँव • भाग ७
## पापा

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-7.mp4) · [Watch without text](Pishachon-Ka-Gaon-Part-7-Clean.mp4) · [Cover](Cover.jpg) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

The hatch from [Part 6](../Part6/README.md) opens. Papa climbs out with one human eye and one that belongs to a pishach. The hungry eye finds the boy, the boy answers with a roti, and Papa calls him by the name nobody has used for ten years. By night the second eye is turning too, and the old ones who made the chief are coming. Nana, who once locked Papa out, shuts himself outside instead.

This is the penultimate part. The story is original to this series and ends with Part 8.

### Structure

| Cues | Section |
|---|---|
| 1–3 | Recap hook: the knock, the bangle, the bolt |
| 4–5 | Two eyes open in the dark, then the title slam |
| 6–8 | Papa comes out, and Amma's ten years |
| 9–16 | The heartbeat, the yellow eye, and the roti |
| 17–20 | सूरज |
| 21–23 | How he can be saved |
| 24–28 | Night: the second eye, a hundred eyes, the old ones |
| 29–33 | Nana takes the bangle outside |
| 34–35 | Follow and Subscribe for the final part, then who was already standing there |

For Part 8: Nana is outside with the bangle and the bell. Its rope is still broken. Papa's second eye is part of the way gone. The old ones wear horns, and one is within reach of Nana.

### Voices

The narrator, Nana and Papa use the series' local Chatterbox voice. Amma (cue 8) uses the shared female voice through [speakers.json](speakers.json) and [voice/dialogue.py](../../voice/dialogue.py). The last line uses the shared [Signoff](../Signoff/README.md) performance. `voice7.wav` and `air7.wav` there are copies of the Part 6 performance, because both endings share the same timing.

### Files

[stage.js](stage.js) holds the sets, props and light, now with the horned elders, the eyes in the dark and the temple door. [part6.js](part6.js), [part5.js](part5.js), [part4.js](part4.js) and [part3.js](part3.js) replay earlier moments. [film.js](film.js) has one function per narration cue. [timeline.py](timeline.py) measures the voice takes and writes `work/cues.json`, which drives the picture, score, captions and mix.

### Rebuild

Run from this folder.

```powershell
$env:PYTHONUTF8 = '1'
$python = '../../.venv/Scripts/python.exe'
node build.mjs
py -3.14 speak.py
py -3.14 ../../voice/roles.py .
py -3.14 hear.py
& $python timeline.py
& $python mix.py --partial
& $python score.py
& $python mix.py
& $python titles.py
node render.mjs full 0
& $python finish.py picture
& $python finish.py
& $python check_text.py
& $python verify.py
node render.mjs -1
& $python sheets.py
```

`node render.mjs cues 10 17 28` previews three frames of each listed cue in `work/sheet.jpg`. See [export checks](work/verified.json), [sync checks](work/sync.json) and [subtitle bounds](work/text-bounds.json).
