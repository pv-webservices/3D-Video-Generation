# पिशाचों का गाँव • भाग ६
## दरवाज़ा किसने खोला?

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-6.mp4) · [Watch without text](Pishachon-Ka-Gaon-Part-6-Clean.mp4) · [Cover](Cover.jpg) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

The episode opens on a recap of [Part 5](../Part5/README.md) told as a hook. Amma admits that she opened the village gate ten years ago, because the boy's father was outside and Nana had bolted it. Then the boy finds a plate of roti beside a hatch in the temple floor, and the father's knock comes from below.

The knock is two soft, one hard. It is the bangle rhythm from Part 3, and this episode shows where it came from. The story is original to this series, which is planned to end with Part 8.

### Structure

| Cues | Section |
|---|---|
| 1–4 | Recap hook, then the title slam |
| 5–8 | Amma's confession |
| 9–18 | Ten years ago: the gate, the knock, and what followed Papa in |
| 19–24 | Nana's silence, the plate and the roti |
| 25–29 | The knock under the floor |
| 30–33 | Pishach or Papa? Amma's hand on the bolt |
| 34–35 | Follow and Subscribe for Part 7, then an eye opens in the dark |

For Part 7: Papa has one human eye and one changed eye. In the last shot the changed eye opens, and the film cuts before it blinks.

### Files

[cast.js](cast.js) now includes Papa. [stage.js](stage.js) holds the sets, props and light, including the cellar hatch. [part5.js](part5.js), [part4.js](part4.js) and [part3.js](part3.js) replay earlier moments for the recap. [film.js](film.js) has one function per narration cue. [timeline.py](timeline.py) measures the voice takes and writes `work/cues.json`, which drives the picture, score, captions and mix, so a changed line moves everything with it.

The spoken lines use the series' local Chatterbox voice. Amma (cues 7, 8 and 19) uses the shared female voice from [voice](../../voice/README.md), and the edition from before that change is kept in `work/before-amma-voice`. "पलक मत झपकाना" reuses the approved Part 1 take. The clean edition has the spoken follow request but not the on-screen buttons.

### Rebuild

Run from this folder.

```powershell
$env:PYTHONUTF8 = '1'
$python = '../../.venv/Scripts/python.exe'
node build.mjs
py -3.14 speak.py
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

`node render.mjs cues 26 27 32` previews three frames of each listed cue in `work/sheet.jpg`. See [export checks](work/verified.json), [sync checks](work/sync.json) and [subtitle bounds](work/text-bounds.json).
