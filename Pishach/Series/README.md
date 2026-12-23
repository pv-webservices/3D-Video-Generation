# पिशाचों का गाँव · Director editions, Parts 2 to 8

These editions continue [Part 1](../Part1/Director/README.md) with its faces, costumes, light, music, captions and channel handle. The story and the spoken Hindi are those of the first editions, which are unchanged in each `PartN` folder. This folder holds everything the parts share. Each `PartN/Director` folder holds only its plan and its finished films.

| Part | Title | What happens |
|---|---|---|
| [2](../Part2/Director/README.md) | अम्मा की रोटी का रहस्य | The priest stops the boy on the temple steps and tells him about a stolen child. The boy is that child, Amma is his real mother, and her blood in the roti has kept him alive and changed him. |
| [3](../Part3/Director/README.md) | माँ या नाना? | The rope breaks and hunger arrives. Amma tells him to run, and he rings the bell the way she used to ring his plate: two soft strikes and one hard one. The village stops. The chief does not. |
| [4](../Part4/Director/README.md) | आखिरी चोट | The chief has wax in his ears. The boy walks up behind him with a lamp, melts it, and calls for the bell. The bell stops the boy too, and the sun is rising. |
| [5](../Part5/Director/README.md) | मोम सिर्फ एक के लिए | Nana has wax for one person and has to choose between his daughter and his grandson. The boy runs with Amma for the temple door. The chief burns and leaves a question behind. |
| [6](../Part6/Director/README.md) | दरवाज़ा किसने खोला था? | Amma opened the village gate ten years ago, because Papa was outside it. Then someone knocks from under the temple floor. |
| [7](../Part7/Director/README.md) | पापा की दो आँखें | One of Papa's eyes blinks and the other does not. He remembers the boy's name. The rope is gone, so Nana goes out alone to ring the bell all night. |
| [8](../Part8/Director/README.md) | आखिरी रात | The finale. The bell must ring until sunrise. The boy answers a knock that went unanswered for ten years, and in the morning they eat a roti with nothing mixed into it. |

## Rebuild a part

```powershell
bash Pishach/Series/build.sh 5
```

This runs the hearing check, clock, voices, lips, score, mix, titles, review sheets, cover, film and checks. `HEARD=1` skips the hearing check, `DRY=1` stops before the film and `FAST=1` skips the review sheets.

Later parts replay moments of earlier ones as recaps. Recaps read the timing in `clocks/partN.json`, so after changing the timing of one part, rebuild the next one too.

| File | Purpose |
|---|---|
| `PartN/Director/plan.py` | Pauses, sound cues, music sections, voice contours |
| `PartN/Director/captions.txt` | Hindi and English captions, split into lines |
| `partN.js` | Staging and camera for every cue |
| `director.js`, `clock.js`, `stage.js`, `cast.js`, `portrait.js` | Shared direction, timing, light, sets and characters |
| `objects.glb`, `paraat.glb` | Sculta props. `objects.sculta` is the source |
| `timeline.py`, `performance.py`, `lips.py`, `score.py`, `mix.py` | Sound |
| `titles.py`, `render.mjs`, `finish.py`, `verify.py` | Picture, captions, exports and checks |
| `look.sh` | Larger stills at chosen seconds |
| `recheck.py` | Transcribes the finished voice track line by line |

The narrator, boy, chief, Nana and Papa are one recorded voice with different pitch and resonance. Amma's lines are recordings in `amma`, one file per part and cue, made in the style approved for Part 1 and used at their recorded pitch and pace. Without a file there, a line falls back to the older female voice in [voice](../../voice). The music and effects are synthesised here. The checks in each `work/qa.json` measure files, levels and frames. They cannot judge a performance.
