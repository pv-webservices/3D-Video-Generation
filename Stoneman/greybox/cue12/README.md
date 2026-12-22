# Stoneman • Cue 12

[Watch the review copy](Cue12-review.mp4) • [Clean render](Cue12-clean.mp4) • [Samples](review/plain.jpg) • [Captioned samples](review/captioned.jpg) • [Checks](review/checks.json)

Cue 12 runs from 00:46 to 00:51, frames 1104–1223 of the film, 120 frames of 720 × 1280 at 24 fps. The review copy carries the cue's Hindi line from the approved take and the three English captions from `narration/work/captions.ass`. The clean render has no audio or captions.

Narration: उन्नीस सौ बयासी में, बाईस साल बाद, वो पैदल दूसरी तरफ़ निकले। — "In 1982, after twenty-two years, he walked out the other side."

| Frames | Camera and action |
| --- | --- |
| 1104–1130 | The elder Dashrath stands where cue 11 leaves him, his hammer still up at his shoulder. He lowers it to his side. The camera stands on the threshold of the mouth, facing him. A "1982" label sits at the top, as the year did in cue 9. |
| 1128–1218 | He walks 3.5 m out of the passage onto the landing, slowly, the tools hanging from his hands. |
| 1104–1223 | The camera tracks backward ahead of him across the exit, from 13.6 m to 18.2 m along the cut. Both rock walls frame him, with open sky above. |
| 1188–1216 | He lifts his head as he comes into the open. |

The fallen wall of cue 11 has been broken up and cleared to the landing's edges, as the script's "clears the floor" implies. The late sun comes from behind the camera, so he walks into the light.

## Rebuild

Run from this folder. `node render.mjs` writes 12 sample frames. `node render.mjs --full` renders all 120 frames and both MP4s. `node check.mjs` then verifies them. The voice step runs `../voice.py 12` with the project's `.venv` Python.

`main.js` holds the choreography. His walk is `../walk.js` with free hands. Each hand is solved to a hanging point that swings against the opposite foot.

## Checks and limits

The checker decodes both MP4s and checks their dimensions, frame count, rate and audio. It also checks:
- **Feet and hands:** planted feet stay on the floor and both hands reach their targets.
- **Framing:** his face stays in frame above the captions in clear view. Rays through the top of the frame meet only sky, and once he walks, rays through both sides of the frame meet the rock walls. The camera starts within 0.5 m of the mouth and ends more than 4 m out, and it never comes closer than 1.2 m.

The walk has no heel-to-toe roll. His soles stay flat and lift straight. The camera holds his face near the frame's centre, so the walls slide outward as it backs away.
