# पिशाचों का गाँव • भाग ५
## नाना का फैसला

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-5.mp4) · [Watch without text](Pishachon-Ka-Gaon-Part-5-Clean.mp4) · [Cover](Cover.jpg) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

The episode opens on a recap of [Part 4](../Part4/README.md) told as a hook. Nana strikes the bell one last time. While its hum lasts the chief cannot move, so the hum is the clock for the whole rescue. The chief's second ear still holds wax, but there is only enough to free one person. Amma's eyes choose her son. He turns human again and does not burn, and the temple accepts Amma. The chief burns laughing, and asks who opened the village gate from inside.

The story is original to this series.

### Structure

| Cues | Section |
|---|---|
| 1–4 | Recap hook, then the title slam |
| 5–10 | The last strike, and wax for only one |
| 11–14 | Nana's choice, then silence |
| 15–18 | Amma is pulled free. The boy blinks and is human |
| 19–26 | The run, the echo ends, the chief wakes, the threshold |
| 27–30 | Sunrise takes the chief, who leaves a question behind |
| 31–33 | Nana drops the bangle |
| 34–35 | Follow and Subscribe for Part 6, then the closing clue |

The closing clue for Part 6: the hand that slides the gate bolt open is wearing Amma's bangle.

### Files

[stage.js](stage.js) holds the cast, sets, props and light. [part4.js](part4.js) and [part3.js](part3.js) replay earlier moments for the recap, using the Part 4 clock in [part4-cues.json](part4-cues.json). [film.js](film.js) has one function per narration cue. [timeline.py](timeline.py) measures the voice takes and writes `work/cues.json`, which drives the picture, score, captions and mix, so a changed line moves everything with it.

The spoken lines use the series' local Chatterbox voice. The [revised warning](../Signoff/README.md) uses the series voice with a longer pause, an accent on “मत” and a breathy falling pitch. The clean edition has the spoken follow request but not the on-screen buttons.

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

`node render.mjs cues 13 14 17` previews three frames of each listed cue in `work/sheet.jpg`. See [export checks](work/verified.json), [sync checks](work/sync.json) and [subtitle bounds](work/text-bounds.json).
