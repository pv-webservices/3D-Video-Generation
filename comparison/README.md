# Caramelo compared with the six reference videos

[Watch both versions in sync](Before-and-after.mp4) · [Open the revised film with English captions](../caramelo/preview/Caramelo-captioned.mp4) · [Watch without captions](../caramelo/preview/Caramelo.mp4)

Both films in the comparison use the same 26 cuts. The left side is the saved [original MP4](Caramelo-before.mp4). The right side is the new Three.js render. Each side is scaled to 540 × 960 for the comparison. The separate films are 720 × 1280.

![Four matched moments with the original on the left of each pair](Before-and-after.jpg)

## What changed

The [reference sheet](refs.jpg) samples six moments per film in the order below. The source videos run at 24 or 23.976 fps. Caramelo keeps its original 24 fps and 43.33-second running time. The comparison uses the supplied footage for visual direction. The images and animation in Caramelo are rendered from the project geometry.

| Reference | What stood out | Where to look in Caramelo |
|---|---|---|
| He Broke Out To Fight Lions | The animal's gaze and change of posture carry the action. Hair and face marks follow the form. | At 10–12 seconds the hoof slips, the knee flexes, the eyes shift, and the head recoils. The forelock follows the movement. |
| He Planted Flowers For His Blind Wife | Close-ups make emotions readable. Soft foliage gives faces a clear silhouette. | The eye closes at 22–23 seconds. In the final pasture shot it catches the light as the horse turns. Clusters of leaves and flowers replace the simpler background shapes. |
| How He Escaped The Real-Life Dexter Killer | Cool shadow shapes and selective focus direct attention in close-ups. | The face, halter and gloved hands stay in focus as the flooded houses soften behind them. |
| How He Won the Impossible Medal Twice | Diagonal shadows and small clothing details distinguish the crew and their surroundings. | Look at the visor, jacket bands, radio, seams and the shadow of the paddle on the boat around 15 seconds. The late clinic shots use a diagonal window shadow. |
| She Ate Toothpaste for 39 Days | The aerial views establish scale, and strong light separates the danger from the subject. | The opening drops from the neighborhood to the roof. At 5–9 seconds the dam fails, debris falls and foam forms near the impact. |
| Why Millions Cheer A Real Killer | Changes of angle, distinct silhouettes and warm highlights separate adjacent actions. | The camera rises to reveal the waiting raft, moves into the closing eye and then turns toward the vet. A warmer palette marks the recovery. |

## Review and limits

The [26-shot sheet](../caramelo/preview/storyboard.jpg) covers every cut. The [optional English captions](../caramelo/preview/Caramelo.ass) condense the supplied narration and clarify the flashback, sedation, recovery interval and adoption. Both exports are silent. The clean version preserves the original edit's jump from support on the roof to the horse aboard the raft. The actual transfer and truck journey remain off screen.

Water and foam use an animated mesh and shaders. The approach approximates the references' drawn textures and action. The human faces, fingers and background elements still show more regular 3D shapes than the reference art.

Run `.venv\Scripts\python.exe comparison\verify.py` from the project root to decode the three full-size films and check duration, frame count and differences at matching frame numbers. The script checks a pixel grid in every frame. Its measurements flag encoding issues and do not score artistic quality. The [verification log](verification.txt) records the latest run.
