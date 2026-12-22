# Stoneman • Cue 11

[Watch the review copy](Cue11-review.mp4) • [Clean render](Cue11-clean.mp4) • [Samples](review/plain.jpg) • [Captioned samples](review/captioned.jpg) • [Checks](review/checks.json)

Cue 11 runs from 00:41 to 00:46, frames 984–1103 of the film, 120 frames of 720 × 1280 at 24 fps. The review copy carries the cue's Hindi line from the approved take and the English captions from `narration/work/captions.ass`. The clean render has no audio or captions.

Narration: दशरथ पत्थर काटते रहे, जब तक आर-पार रास्ता नहीं बन गया। — "Dashrath kept cutting until the path ran all the way through."

| Frames | Camera and action |
| --- | --- |
| 984–1031 | The last wall of rock stands across the mouth of the passage, dark against the sunlit sky. The camera is low behind his right shoulder. His blows land at 996, 1012 and 1028. |
| 1034–1057 | The wall breaks free and tips out about its far foot. It lies on the landing by 1051 and settles. |
| 1046–1076 | He lowers the hammer and chisel to his sides and lifts his head. |
| 1028–1088 | The camera moves back down the passage behind him. The view opens onto the landing and the terraced fields on the hills beyond. |
| 1050–1103 | Low sun from the far side runs down the floor and reaches his feet, which were in the wall's shadow until it fell. |

From this cue on, Dashrath is the cast's elder (`cast[1]`), since cue 12 shows him older. The script's two actions, loosening rock and clearing the floor, are staged as one: the final wall breaks free and falls clear of the cut. The sun comes from the far side, straight down the passage, so the falling wall is what lets the light reach his feet. That sun is shared with cues 12 and 13.

The valley floor beyond the ridge lies 14 m below the landing's edge, too low to be seen from the passage at standing height. The fields he looks out on are terraces on the hills behind the valley's far ridge, from `../passage.js`.

## Rebuild

Run from this folder. `node render.mjs` writes 12 sample frames. `node render.mjs --full` renders all 120 frames and both MP4s. `node check.mjs` then verifies them. The voice step runs `../voice.py 11` with the project's `.venv` Python.

`main.js` holds the choreography and the last wall, a rough slab built around its north foot. Blows into an upright face use the shorter swing `WALL_RAISE` from `../strike.js`, which keeps the hammer beside his shoulder. `../stage.js` now scales the limb solver's bone lengths by each figure's size. The elder is built at 0.985 scale, and full-size bones left his hands short by a constant 8 mm. Full-size figures are unaffected, and cues 4–6 render identically.

## Checks and limits

The checker decodes both MP4s and checks their dimensions, frame count, rate and audio. It also checks:
- **His body:** his feet stay planted and both fists reach the chisel and hammer.
- **The wall:** it stands until the last blow, never sinks into the floor and ends lying on the landing.
- **The light:** a ray to the sun from each foot is blocked while the wall stands. It is clear from the fall onward.
- **Framing:** his head stays in frame above the captions in clear view, and his sunlit feet are in frame at the end.

The wall falls as one rigid piece, with no dust and no breakage. Its foot is the pivot, so it never slides. For a few frames its edges pass through the ends of the walls as it tips. He does not step forward.
