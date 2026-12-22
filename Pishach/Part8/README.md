# पिशाचों का गाँव • भाग ८
## आखिरी रात

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-8.mp4) · [Watch without text](Pishachon-Ka-Gaon-Part-8-Clean.mp4) · [Cover](Cover.jpg) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

The last part. Nana stands outside the temple from [Part 7](../Part7/README.md) and strikes the bell with the bangle so that it never falls silent before sunrise. Inside, Papa asks to be tied with the bell's own broken rope. All night Nana signals that he is alive with the family's knock: two soft, one hard. Just before dawn only two come. This time the boy knocks from his side of the door, and Nana answers with one last blow.

The story is original to this series and ends here.

### Structure

| Cues | Section |
|---|---|
| 1–3 | Recap hook: the bell, the rule, the old one behind Nana |
| 4–5 | The first blow, one finger from his throat, then the title |
| 6–8 | The hum freezes them, the silence lets them step, Papa's second eye |
| 9–10 | The rope |
| 11–15 | Two soft, one hard: Nana is alive |
| 16–19 | The third sound does not come |
| 20–22 | Papa breaks loose, and what happened ten years ago |
| 23–27 | The boy knocks, Nana hears |
| 28–30 | Sunrise |
| 31–36 | Nana under the bell |
| 37–38 | Three people and a roti with nothing mixed in |
| 39–40 | Follow and Subscribe for a new story, then a blink |

What the ending settles: Papa is human again, the pishachs and the old ones are ash, and Nana dies human, which the sunlight proves by leaving him unburnt.

### Voices

The narrator, Nana (cue 26) and Papa (cue 9) use the series' local Chatterbox voice. Amma (cue 35) uses the shared female voice through [speakers.json](speakers.json) and [voice/dialogue.py](../../voice/dialogue.py). The last line replaces the series' "तब तक, पलक मत झपकाना।", so the shared Signoff performance is not used here.

### Files

[stage.js](stage.js) holds the sets, props and light, now with the rope and the family's smiles. [part7.js](part7.js) and the earlier part files replay earlier moments. [film.js](film.js) has one function per narration cue. [timeline.py](timeline.py) measures the voice takes and writes `work/cues.json`, which drives the picture, score, captions and mix.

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

`node render.mjs cues 5 20 29` previews three frames of each listed cue in `work/sheet.jpg`. See [export checks](work/verified.json), [sync checks](work/sync.json) and [subtitle bounds](work/text-bounds.json).
