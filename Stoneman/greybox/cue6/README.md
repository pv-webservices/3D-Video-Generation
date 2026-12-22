# Stoneman • Cue 6

[Watch the review copy](Cue6-review.mp4) • [Clean render](Cue6-clean.mp4) • [Samples](review/plain.jpg) • [Captioned samples](review/captioned.jpg) • [Checks](review/checks.json)

Cue 6 runs from 00:21 to 00:25, frames 504–599 of the film, 96 frames of 720 × 1280 at 24 fps. The review copy carries the cue's Hindi line from the approved take and the two English captions from `narration/work/captions.ass`. The clean render has no audio or captions.

Narration: हथौड़ा और छेनी खरीदने के लिए उन्होंने अपनी बकरियाँ बेच दीं। — "To buy a hammer and chisel, he sold his goats."

| Frames | Camera and action |
| --- | --- |
| 504–515 | Day in Gehlaur. The camera looks down at Dashrath's right palm from his right side. The goat's tether lies across his palm, and the goat stands soft behind it. |
| 506–537 | The buyer's right hand takes the rope at 512–515. The rope slides along his palm and leaves his hand at 521, and the buyer draws it back toward the goat. |
| 532–558 | The buyer's left fist comes over the palm and drops four coins, one every 2.5 frames from 540. |
| 554–574 | The toolseller's left hand sweeps the coins up at 564 and leaves. His right hand brings the hammer in. |
| 574–588 | The handle lies across the palm, and his fingers close around it. The toolseller lets go at 582–586. |
| 590–599 | He lifts the hammer and turns his hand thumb up, which brings the head into view. The camera rises with it. |

The script's order of action stays: rope, then coins, then the hammer. The narration names the hammer first, as the script's line does. The place, the two traders, the goat and the camera's side are staging decisions. The script says only that he hands over a tether, takes payment and trades the money for tools. The traders are extras with their own colours, sleeved like the cast's onlookers, so they are not read as the two who mock him later. The hammer is the cast's own, in the same grip it has in his later shots. The chisel is not shown, by decision: the trade shows the hammer only, as the camera note names only the hammer handle. The chisel first appears in cue 7, where the hammer strikes it.

## Rebuild

Run from this folder. `node render.mjs` writes 14 sample frames. `node render.mjs --full` renders all 96 frames and both MP4s. `node check.mjs` then verifies them. The voice step runs `../voice.py 6` with the project's `.venv` Python. It reads the narration folder and never writes to it.

`main.js` holds the choreography. Every timing is a named frame range at the top. `trade.js` holds the traders, the village spot and the grip frames. `props.js` holds the goat, rope, coins and hammer. Two shared pieces are new for this cue:
- **`../hands.js`** bends the cast's fingers joint by joint, so a hand can close gradually. At zero curl it leaves the cast's geometry untouched.
- **`stage.js` noon light** gives the pilot's day at ground level, with the sun's shadow box centred on the action.

## Checks and limits

The checker decodes both MP4s and checks their dimensions, frame count, rate and audio. It also checks:
- **Feet:** all three people keep their feet planted.
- **Hands:** each hand reaches its target to within 1 mm, whether rope, fist position, coins or hammer, so no grip floats.
- **Order:** the tether leaves his palm before the coins arrive, and the coins lie still on his palm until they are taken. They leave before the hammer arrives.
- **Handle:** the handle stays seated in his fist from frame 588.
- **Framing:** the palm stays in frame above the captions with a clear line of sight.

The curled fingers are the cast's straight fingers bent at three joints. They read as a fist at this distance but are stiffer than a real hand. The buyer's fist hides the coins until they drop. The rope is a tube rebuilt each frame along its path, not a simulated cable. Its end slides off the palm along the line it lay on. The goat stands still. Hands pass through nothing in the checked frames, but nothing tests finger-to-finger contact between two people's hands.
