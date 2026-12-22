# Stoneman • Cue 10

[Watch the review copy](Cue10-review.mp4) • [Clean render](Cue10-clean.mp4) • [Samples](review/plain.jpg) • [Captioned samples](review/captioned.jpg) • [Checks](review/checks.json)

Cue 10 runs from 00:37 to 00:41, frames 888–983 of the film, 96 frames of 720 × 1280 at 24 fps. The review copy carries the cue's Hindi line from the approved take and the two English captions from `narration/work/captions.ass`. The clean render has no audio or captions.

Narration: पहले जो लोग हँसे थे, उनमें से कुछ अब हाथ बँटाने लगे। — "Some of the people who'd mocked him even pitched in."

| Frames | Camera and action |
| --- | --- |
| 888–900 | A medium close-up of the neighbour, the cast's onlooker who later helps clear stone. The camera is 1.3 m in front of him and a little to his right, and he looks down at a broken slab. |
| 898–918 | He squats to the slab. The camera backs off and drops with him. |
| 917–923 | His hands close on the slab's two ends. |
| 923–943 | He lifts it to his belt and straightens. The camera rises with him. |
| 944–983 | He carries the slab out toward the rubble heap. The camera waits by the west wall and pans as he passes. |
| 888–983 | Behind him, Dashrath strikes the working face every 18 frames. |

It is the early 1970s. The passage is cut to path level for its first 3.5 m, with the notch of cue 9 above. The script asks the camera to match his face to the earlier shot. That shot belongs to cue 8, which is not built yet, so cue 8 should match this opening: front-on, slightly to his right, 1.3 m away, 30° field of view.

## Rebuild

Run from this folder. `node render.mjs` writes 11 sample frames. `node render.mjs --full` renders all 96 frames and both MP4s. `node check.mjs` then verifies them. The voice step runs `../voice.py 10` with the project's `.venv` Python.

`main.js` holds the choreography, with every timing a named frame range at the top. The cut, floor and strike come from `../passage.js` and `../strike.js` (see cue 9). His walk out uses the new **`../walk.js`**, a footstep walk that plants each foot on a footprint by distance along a path. Feet never slide. It starts from standing with a quick half step and stops with the feet together. His squat is a lowered pelvis and a forward lean, with his legs solved to his planted feet.

## Checks and limits

The checker decodes both MP4s and checks their dimensions, frame count, rate and audio. It also checks:
- **Feet and hands:** planted feet stay on the floor. Both his hands hold the slab whenever it is off the floor, and Dashrath's fists reach the chisel and hammer.
- **The slab:** it lies still until he lifts it and ends at his belt.
- **Framing:** the cue opens centred on his face, his face stays in frame above the captions in clear view, the lens never comes closer than 0.8 m, and the slab stays in frame once lifted.

While he squats, his hands travel toward the slab only as far as his arms reach, so they meet it as his body arrives. As he straightens, the slab is drawn in toward his chest wherever his arms could not reach it. The slab is a rigid hull carried at his belt, and its weight shows only in his slower, shorter steps. The camera does not show the slab reaching the heap.
