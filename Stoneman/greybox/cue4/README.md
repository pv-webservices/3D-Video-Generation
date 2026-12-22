# Stoneman • Cue 4

[Watch the review copy](Cue4-review.mp4) • [Clean render](Cue4-clean.mp4) • [Samples](review/plain.jpg) • [Captioned samples](review/captioned.jpg) • [Checks](review/checks.json)

Cue 4 runs from 00:13 to 00:17, frames 312–407 of the film, 96 frames of 720 × 1280 at 24 fps. It follows the [opening pilot](../pilot/README.md) without a cut. The review copy carries the cue's Hindi line from the approved take and the two English captions from `narration/work/captions.ass`. The clean render has no audio or captions and is the copy for the final edit.

Narration: अस्पताल पहुँचने से पहले ही फाल्गुनी ने दम तोड़ दिया। — "Before they could get her there, Falguni died."

| Frames | Camera and action |
| --- | --- |
| 312–341 | The overhead route from the pilot holds. The line, dots and labels fade between 315 and 337. |
| 342–357 | Cut to dusk on the same ridge. Her empty pot stands on the path, his forearm reaching down to it. "Falguni died." lands at 356. |
| 358–389 | The camera rises along the path, through a medium shot of Dashrath seated beside the pot, and racks focus to his face. |
| 390–407 | Hold on his face in silence. The Hindi line ends at frame 389. He blinks once at 393. |

Dashrath sits on a stone at the outer lip, facing the hill he will cut in the next cue. His right palm rests on the pot's rim and his left hand on his knee. The dusk light, the stone and the pot's position are staging decisions. The script does not say where he sat or when.

## Rebuild

Run from this folder. `node render.mjs` writes 14 sample frames. `node render.mjs --full` renders all 96 frames, both MP4s and a still of the pilot's frame 311 for the continuity check. `node check.mjs` then verifies them. The voice step runs `../voice.py 4` with the project's `.venv` Python. It reads the narration folder and never writes to it.

The dressed ridge, dusk light, pot, seat stone, limb solver and camera checks are shared with cue 5 in `../stage.js`. The render loop, review copy and MP4 checks are in `../cues.mjs`.

## Checks and limits

The checker decodes both MP4s and checks their dimensions, frame count, rate and audio. It compares the first frame with the pilot's last frame (52 dB PSNR at the latest render). It confirms that the route fades once and fully. On the solved pose it measures the soles against the path, the palm against the pot wall and both hands' drift through the breath, and it casts a sightline from the camera to its subject to catch a lens inside rock. His eyes and the pot are tested against the caption band while the camera frames them. The pot may exit through the band during the move.

The breath is a slow torso sway, and the limbs are re-solved each frame so that the feet and hands stay planted. There is no cloth simulation. The front fold of the dhoti is laid over the lap as one rigid piece. The head is the articulated cast head, not Falguni's continuous neck rig, so the nape is not checked. Keep the camera in front of him.

The narration captions are centred at y = 1040. On the overhead route, "Before they could get her there," covers the Gehlaur start dot for the first second. The same caption position also crosses the pilot's route shot in the narrated cut. See the review log entry 30.
