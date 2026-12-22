# Stoneman • Cue 13

[Watch the review copy](Cue13-review.mp4) • [Clean render](Cue13-clean.mp4) • [Samples](review/plain.jpg) • [Captioned samples](review/captioned.jpg) • [Checks](review/checks.json)

Cue 13 runs from 00:51 to 00:55, frames 1224–1319 of the film, 96 frames of 720 × 1280 at 24 fps. The review copy carries the cue's Hindi line from the approved take and the two English captions from `narration/work/captions.ass`. The clean render has no audio or captions.

Narration: ये रास्ता करीब एक सौ दस मीटर लंबा था। — "The passage stretched about a hundred and ten metres."

| Frames | Camera and action |
| --- | --- |
| 1224–1250 | Low over the drop in front of the hill. The neighbour comes along the ledge trail and turns into the south entrance. The bystander follows four frames later. |
| 1224–1319 | A cyclist rides the length of the passage at an even pace and out of its north end onto the landing. |
| 1224–1319 | The camera rises from 2.5 m to 25.5 m and swings to look straight down the cut. It ends with both entrances, the villagers inside the south end and the cyclist on the landing all in frame. |

The villagers are the cast's two earlier onlookers. The water carrier is kept for the closing shot, as the production notes ask for a different woman there. The cyclist is a new villager with his own colours.

The greybox passage is 14 m from entrance to mouth, with a 6 m landing beyond, not 110 m. The narration states the real length, and the high camera shows the whole cut end to end. No length label is drawn, because the script asks for none and the model's scale would contradict it.

## Rebuild

Run from this folder. `node render.mjs` writes 10 sample frames. `node render.mjs --full` renders all 96 frames and both MP4s. `node check.mjs` then verifies them. The voice step runs `../voice.py 13` with the project's `.venv` Python.

`main.js` holds the routes, the ride and the camera. `cycle.js` builds the bicycle along its local x axis and seats a cast figure on it. The rider's feet are solved to the turning pedals and his hands to the bar ends. The villagers' routes are smooth curves whose height comes from a probe of the set, so their steps follow the trail slabs and the footing (`curve` in `../walk.js`). Stepping down a kerb, the walk carries the body over the lower foot, so the leg still reaches.

## Checks and limits

The checker decodes both MP4s and checks their dimensions, frame count, rate and audio. It also checks:
- **Feet and hands:** planted feet stay on the ledge and floor. The rider's feet stay on the pedals and his hands on the bars.
- **The action:** both villagers start outside the south entrance and end more than 1.5 m inside it. The cyclist starts more than 4 m inside the north end and ends more than 2 m past it.
- **The last frame:** both entrances, both villagers and the cyclist are in frame above the captions, with nothing between them and the lens.

From the top of the rise the people are small. The bicycle has no chain, and its cranks turn at a fixed gear from distance travelled. The hospital proxy from the cue 5 map is visible beyond the landing, far below.
