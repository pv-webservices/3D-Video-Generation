# भाभी का घूँघट · Parts 2 to 7

These six episodes continue [Part 1](../Part1/Director/README.md) with the same characters, sets, lighting, captions and channel handle. This folder holds everything the episodes share. Each episode folder holds only its script, plan, staging and finished films.

| Part | Title | What happens |
|---|---|---|
| [2](../Part2/README.md) | एक झूठ, एक मोड़ | Maa lies for him and her neck turns. He says he knows nothing, and his turns too. |
| [3](../Part3/README.md) | अँगूठी का निशान | He counts ten finger marks on Bhabhi's feet. One finger wore a ring, and the ring is his. |
| [4](../Part4/README.md) | वो रात | He remembers holding her feet the night she died. The truth straightens his neck. |
| [5](../Part5/README.md) | कुएँ का पानी | The covered well shows where she has been. His brother returns with a new bride. |
| [6](../Part6/README.md) | फिर वही रात | The same night begins again. This time he grabs his brother's feet. |
| [7](../Part7/README.md) | आखिरी सच | Three lies, a confession and a glass of water. |

The rule behind the story: a lie twists the liar's neck and a truth straightens it. No written continuation existed in the project, so this arc was written for these episodes. The death is suggested by sound and by still feet. It is never shown.

## Rebuild a part

```powershell
bash Bhabhi/Series/build.sh 2
```

The script waits for the voice takes, then runs the clock, voices, lips, score, mix, titles, review sheets, cover, film and checks. `DRY=1` stops before the film. Voice takes come from `speak.py P2 P3 ...`, which skips lines it already has.

| File | Purpose |
|---|---|
| `story.py`, `PartN/captions.txt` | Hindi and English lines |
| `PartN/plan.py` | Pauses, sound cues, music sections, voice contours |
| `PartN/film.js` | Staging and camera for every cue |
| `director.js`, `stage.js`, `sets.js`, `cast.js`, `portrait.js` | Shared direction, light, sets and characters |
| `timeline.py`, `performance.py`, `lips.py`, `score.py`, `mix.py` | Sound |
| `titles.py`, `render.mjs`, `finish.py`, `verify.py` | Picture, captions, exports and checks |
| `draft.sh` | Quick stills of chosen cues before the voices are ready |
| `recheck.py`, `short.py` | Second hearing for doubtful voice takes, and a list of takes too short for their text |

The voices are the project cast in [voice](../../voice). The checks in each `work/qa.json` measure files, levels and frames. They cannot judge a performance.
