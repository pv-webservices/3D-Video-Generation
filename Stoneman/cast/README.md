# Stoneman character development

[Ten-page cast book](Stoneman-Cast.pdf) · [Lineup](sheets/lineup.png) · [Reference colors](sheets/palette.png) · [Facial poses](sheets/acting.png) · [Movement studies](sheets/movement.png)

These are original interpretations of the roles in the [60-second script](../Script.md). The sculpted faces, builds, colors and garments are design choices. They do not claim a documented likeness. Dashrath has two age studies. The neighbour and bystander are supporting roles. Falguni and the final water carrier have different hair and garments so the closing image reads as a later crossing. The [ridge greybox and opening pilot](../greybox/README.md) use this cast.

## Reference analysis

[Six frame samples](references.jpg) follow the order below, left to right and then top to bottom. Their timestamps are 43, 23, 19, 8, 41 and 36 seconds. For wider coverage see the [original six-film sheet](../../comparison/refs.jpg). The color study sampled 300 frames, approximately one every two seconds, from the six 720 × 1280 MP4s. The upper image area excludes the main yellow caption band. Eight RGB clusters per film are sorted by brightness in [swatches.json](swatches.json). These are representative colors across the footage. Line, lighting and depth observations come from looking at the frames.

| Film | Visual observations | Application to this cast |
|---|---|---|
| He Broke Out To Fight Lions | Coral, straw and blue-black. Sharp hat-brim shadow. Short whisker strokes and a softer green backdrop. | Separate the hair mass from the face. Use fine stubble and a single stronger brow shape. |
| He Planted Flowers For His Blind Wife | Muted lavender in shadow, pink edges, fine eyelid and knuckle lines. The face stays crisp against dark foliage. | Use cool shade planes, small eyelid changes and drawn joints. |
| How He Escaped The Real-Life Dexter Killer | Navy depth layers, warm amber light and sharp ochre silhouettes. | Separate the arm from the chest in profile. Preserve the dark outer edge against bright cloth. |
| How He Won the Impossible Medal Twice | Peach skies against workwear blues. Tapered creases, broad shadow shapes and reduced background contrast. | Keep fold marks local to stress points and use a small set of flat garment colors. |
| She Ate Toothpaste for 39 Days | Cool slate shadows, warm highlights and large, dark foreground shapes around a distant figure. | Check the pose as a silhouette and reserve warm accents for the face and hands. |
| Why Millions Cheer A Real Killer | Blue clothing, warm skin and ochre accents. Fine lines at the mouth and brow, distant buildings softened by atmosphere. | Keep the eye direction and mouth readable in close-ups. Separate the supporting cast with different head shapes and color blocks. |

The study uses an orthographic camera, a plain ground and consistent scale to expose modeling issues. No scenery, atmospheric blur or cinematic camera movement is baked into the model. The Three.js viewer adds fine depth contours and stepped shadow colors. The GLBs store named transform groups and flat, unlit materials. Other viewers will show the base colors without the custom screen-space outlines.

## Pose checks

- [Hands and knees](sheets/movement.png) compares an open hand, a wrapped hammer grip, a chisel grip, a two-handed pot hold, standing and flexion. The cloth was adjusted after the first side views showed intersections.
- [Face sheet](sheets/acting.png) follows the lineup order from top to bottom. The columns show left and right gaze, blink, alarm, effort, grief and relief. Neutral expressions are on the turnarounds.
- [Checks](checks.json) record both sides of all six designs. The grip anchor is tested against the tool axis. The ankle position is compared across the two poses. We also check changes in pupil position, blink and open eyelid scale. The finger surfaces and vessel grip were reviewed visually. These are static pose checks. Continuous motion, cloth dynamics and full contact collision tests remain outside this study.
- Exported models are rest poses with articulated groups. The source rebuilds the alternate hand, facial and fabric shapes for each study. Falguni’s rest GLB includes a continuous skinned head and neck. Rotate the Skull bone to pose the head. Animate the Part morph on the two lips and mouth opening together. Other groups remain articulated, and there are no embedded animation clips.

[Neck and mouth study](sheets/neck-and-lips.png) covers eight views. Run `node Stoneman/cast/inspect-falguni.mjs` from the project root to regenerate the study and Falguni GLB and check 25 poses after reloading the export. The test checks attachment at the skull and neck base. Review the visible contours separately.

## Open or rebuild

From the 3D-Video-Generation project root, use the existing Node, Three.js, Playwright Core, Chrome, FFmpeg and Sculta installations. The viewer starts on [127.0.0.1:4181](http://127.0.0.1:4181). Each pose is a static inspection view. Choose the angle, pose, gaze and framing independently.

```powershell
node Stoneman/cast/serve.mjs
```

For a rebuild use a separate terminal. Rebuild tools only after editing their Sculta source. Recompute the reference colors only if the reference set changes or a new analysis is requested.

```powershell
.venv\Scripts\python.exe -X utf8 Stoneman/cast/measure.py
node Stoneman/cast/build-props.mjs
node Stoneman/cast/render.mjs
node Stoneman/cast/verify.mjs
```

The render command regenerates the rest models and PNG plates. The verification command reads the GLBs back, tests the viewer at 1366 and 390 pixels wide, and assembles the PDF. In a new project, set the source and dependency paths for its folder layout. The six character IDs live in cast.js. The shader and camera live in studio.js. Facial forms and expressions live in faces.js.
