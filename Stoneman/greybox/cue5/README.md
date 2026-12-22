# Stoneman • Cue 5

[Watch the review copy](Cue5-review.mp4) • [Clean render](Cue5-clean.mp4) • [Samples](review/plain.jpg) • [Captioned samples](review/captioned.jpg) • [Checks](review/checks.json)

Cue 5 runs from 00:17 to 00:21, frames 408–503 of the film, 96 frames of 720 × 1280 at 24 fps. It follows [cue 4](../cue4/README.md) on the same ridge at dusk. The review copy carries the cue's Hindi line from the approved take and the two English captions from `narration/work/captions.ass`. The clean render has no audio or captions.

Narration: दशरथ ने ठान लिया कि वो पहाड़ काटकर रास्ता बनाएँगे। — "Dashrath decided to cut a path straight through the hill."

| Frames | Camera and action |
| --- | --- |
| 408–433 | Over his right shoulder, looking up the wall. He tilts his head up and raises his left hand flat, thumb up, to sight a line up the slope. The hand comes down from 427. |
| 422–433 | His right hand rises, pinching a small stone, and the camera tilts down to the rock in front of his shoulder. |
| 434–451 | Two downward strokes leave a pale vertical groove, 24 cm long. Chips fall to the path. The narration pauses from 442 to 450. |
| 452–503 | Cut to the same overhead view that cue 4 left. The old road shows as a faint dotted line. The mark pulses, then a straight line draws from the mark through the hill to the hospital between 460 and 486. It holds to the end. "…straight through the hill" starts at 451. |

He stands 0.45 m from the wall on the path in front of the seat stone and Falguni's pot, which stay where cue 4 left them. The stone tool, the grip, the groove's height and the vertical direction of the mark are staging decisions. The script says only that he sights a line and scratches a mark. On the map the mark is the ridge site itself. The straight line from Gehlaur to the hospital passes within half a metre of it in world units, so the line from the mark to the hospital is the straight route.

## Rebuild

Run from this folder. `node render.mjs` writes 14 sample frames. `node render.mjs --full` renders all 96 frames and both MP4s. `node check.mjs` then verifies them. The voice step runs `../voice.py 5` with the project's `.venv` Python. It reads the narration folder and never writes to it.

The shared pieces sit one folder up. `stage.js` holds the dressed ridge, the dusk light, the pot, the seat stone, the limb solver and the camera checks. `cues.mjs` holds the render loop, the review copy and the MP4 checks. `marks.js` here holds the wall surface, the groove, the stone and the chips.

## Checks and limits

The checker decodes both MP4s and checks their dimensions, frame count, rate and audio.
- **Feet:** both soles stay on the path.
- **Stone:** on every stroke frame the point sits 1 mm off the rock, measured along the wall's normal. It never enters the rock.
- **Sightline:** a line cast from the lens to the subject is clear on every frame.
- **Caption band:** the mark, the scratching hand and, on the map, the mark, the line's head and the hospital all stay above it.
- **Map:** the first map frame uses the same distance, azimuth and elevation as the end of cue 4's map. The line draws once and holds for at least half a second.
- **Voice:** the pause before "…straight through the hill" ends within four frames of the cut.

The wall is a few faceted rock masses. The groove is a pale strip laid 2 mm off the rock, not a cut into the mesh, so it has no depth at grazing angles. It falls entirely on one facet at x = 0.22. The fingers of the scratching hand are the cast's straight fingers turned at the knuckle, so the pinch is stiff up close. The sighting hand stays within a third of a metre of his eyes because the wall is that close.

Sample stills from `node render.mjs` can differ very slightly from the same frames of a full render, by more than 55 dB PSNR. A full render is deterministic: re-rendering cue 4 after the shared code was extracted gave identical frame hashes.
