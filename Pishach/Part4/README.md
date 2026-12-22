# पिशाचों का गाँव • भाग ४
## पिशाच रोते नहीं

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-4.mp4) · [Watch without text](Pishachon-Ka-Gaon-Part-4-Clean.mp4) · [Cover](Cover.jpg) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

The episode opens on a recap of [Part 3](../Part3/README.md) told as a hook. The chief then sees Amma's tear and realises she is still part human. The boy uses three rules from earlier episodes against him: pishachs do not cry (Part 1), Amma's blood hides the boy's scent (Part 2), and the wax that blocks the bell also blocks footsteps (Part 3). He repeats the chief's own "एक, दो, तीन" with a diya at the chief's ear. The second bell freezes the chief, Amma and the boy as the sun comes up, which leaves Nana with the choice.

The story after the broken rope is original to this series. It keeps Amma as the boy's biological mother and the priest as her father.

### Structure

| Cues | Section |
|---|---|
| 1–4 | Recap hook, then the title slam |
| 5–12 | The chief's threat, the tear, the wax and the diya |
| 13–16 | The bangle goes to Nana, who holds the chief's attention |
| 17–25 | The crawl, the count, the melted wax and the caught wrist |
| 26–30 | Three strikes. The bell stops the boy too |
| 31–35 | Sunrise and Nana's choice |
| 36–37 | Follow and Subscribe for Part 5, then one last look |

The boy blinks once in the final second. Pishachs never blink, so it is a clue for Part 5.

### Files

[stage.js](stage.js) holds the cast, sets, props and light. [recap.js](recap.js) restages the Part 3 moments. [film.js](film.js) has one function per narration cue. [timeline.py](timeline.py) measures the voice takes and writes `work/cues.json`, which drives the picture, score, captions and mix, so a changed line moves everything with it.

The spoken lines use the series' local Chatterbox voice. The count reuses the Part 1 take. The [revised warning](../Signoff/README.md) uses the series voice with a longer pause, an accent on “मत” and a breathy falling pitch. The clean edition has the spoken follow request but not the on-screen buttons.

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

`node render.mjs cues 21 22 23` previews three frames of each listed cue in `work/sheet.jpg`. See [export checks](work/verified.json), [sync checks](work/sync.json) and [subtitle bounds](work/text-bounds.json).
