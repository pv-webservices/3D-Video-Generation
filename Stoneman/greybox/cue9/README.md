# Stoneman • Cue 9

[Watch the review copy](Cue9-review.mp4) • [Clean render](Cue9-clean.mp4) • [Samples](review/plain.jpg) • [Captioned samples](review/captioned.jpg) • [Checks](review/checks.json)

Cue 9 runs from 00:32 to 00:37, frames 768–887 of the film, 120 frames of 720 × 1280 at 24 fps. The review copy carries the cue's Hindi line from the approved take and the two English captions from `narration/work/captions.ass`. The clean render has no audio or captions.

Narration: दस साल बाद, पहाड़ी में एक गहरी कटान दिखने लगी। — "Ten years later, they could see a notch in the ridge."

| Frames | Camera and action |
| --- | --- |
| 768–887 | One locked shot from in front of the hill, on the line of the cut, 12 m out and 3.4 m up, looking up at the skyline. The skyline never moves. |
| 776–854 | The year label counts from 1960 to 1970, easing in and out. Each year the notch floor drops 0.28 m, from 5.2 m to 2.4 m above the path. |
| 768–887 | Dashrath stands on the notch floor, crouched over a block, and strikes the chisel every 17 frames. His rubble heap on the footing below grows by three stones a year. |
| 854–887 | 1970 holds. The notch is a deep U in the ridge with sky through it. |

The script asks for a fixed skyline, a deepening notch and the year advanced to 1970. Starting the count at 1960, the year he began, is a staging decision, as are the counter, the heap and his place on the notch floor. The notch is cut from the top down along the whole line of the passage, so it reads in silhouette. He holds the chisel first seen in cue 7.

## Rebuild

Run from this folder. `node render.mjs` writes 10 sample frames. `node render.mjs --full` renders all 120 frames and both MP4s. `node check.mjs` then verifies them. The voice step runs `../voice.py 9` with the project's `.venv` Python. It reads the narration folder and never writes to it.

`main.js` holds the shot. The year span, the notch depths, the blow length and the camera are named at the top. The cut itself is shared with cues 10–13:
- **`../cut.js`** carves the passage out of the greybox rock exactly. Every rock mass is a convex hull, so clipping it by the planes of each cut segment leaves convex pieces, which are rebuilt as hulls. Slivers left on shared planes are dropped. `uncarve` restores the ridge.
- **`../passage.js`** shapes the ridge for a moment of the story. It adds a dirt floor with stones along the wall feet, the open landing past the high rock, and terraced fields beyond. It also adds a rock shoulder east of the cut line: the greybox hill is only 2–3 m high there, which left one tall wall and no notch in the skyline. The shoulder is used in cues 9–13 only.
- **`../strike.js`** places the chisel fist and swings the hammer onto the chisel's head, from offsets measured in the cast's grip frames.

## Checks and limits

The checker decodes both MP4s and checks their dimensions, frame count, rate and audio. It also checks:
- **The count:** every year from 1960 to 1970 shows for at least four frames, and 1970 arrives at least a second before the cut.
- **Time runs forward:** the notch only deepens, the heap only grows and the year only rises.
- **The notch:** it sinks more than 2.5 m.
- **His body:** his feet stay on the notch floor and both fists reach the chisel and hammer.
- **Framing:** the notch and Dashrath stay in frame above the captions, with nothing between them and the lens.

The notch drops in yearly steps, not continuously. He is small in the frame and seen from behind, and the blows read as the hammer rising over his shoulder. The heap's stones appear a few at a time and are not carried down.
