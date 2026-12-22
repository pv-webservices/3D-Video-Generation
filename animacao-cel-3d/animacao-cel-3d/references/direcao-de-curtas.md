# From the pilot reference

In 3D-Video-Generation, begin with [the saved visual direction and pilot workflow](three-js-animation.md). Use the existing six-video comparison for the established style. Apply the footage analysis below when the target changes or a particular timing question needs it.

Use these decisions for copyright stories with a visual reference, especially when a version has lost its similarity. Metrics are clues to review. The director's verdict is separated.

## Before modeling

1. Write the problem in a concrete sentence. The first gesture needs to raise a question and the last plan needs to show the answer. In a reconstitution, save the sources, identify who was condensed, what was staged and which spaces are illustrative.
2. Link each sentence to a visible proof. In Caramelo, in the second 5, the viewer must see the dike break. A third angle of the horse would leave the cause off the screen. Use 1,2 s as a review point for a change of action when speaking asks. The descent of 88 frames from the opening lasts longer because it counts the distance in a continuous outlet.
3. Record by plan the frame range, speech or action, new information, the camera's initial and final position, the axis, the supports and the minimum proof. Book one line for decision and another for pending. A revision starts with the original source. Project versions serve to locate regressions.
4. Set the cast proportions before mounting the shot. Use gray substitutes to hit space and camera. Finish the library off the scene and check out the same poses on all actors before inserting the definitive copies.

## Local occupation

From the skill folder, with Python 3, NumPy and OpenCV, use vertical files 9:16. For one video only, skip the two final options.

```sh
python3 scripts/decupagem.py original.mp4 revisao-01 --piloto teste.mp4 --pares 72:72,96:96,165:165
```

The script runs through the video without audio. Saves an input CSV and PNG pairs of 270 × 480 on the left side, original on the left. The index starts at zero. Compare the same action, adjusting the pairs if the cadence changes. Nominal seconds use index divided by the rate reported. In variable cadence files refer to the original timestamps before mounting. Check if the decoded count matches the expected.

To reduce the interference of subtitles, the measure uses the 226 top lines of the image reduced to 180 × 320. Tracks to 100 contrast points with Lucas–Kanade and estimates motion by similarity with RANSAC. Displacements are in reduced pixels, scale in percentage per pair and rotation in degrees. Empty fields indicate lack of support, including less than eight coherent points or consensus below 36%. A foreground character can master the measure. A change in luminance can be a flash. Visually check the neighborhood before declaring a camera cut or motion. Median color describes the entire region and does not replace the sample of a material.

## What to Consult by History

The analysis of [Maré](https://www.youtube.com/shorts/mB3BM7ST_oQ) is in [98 ranges](mare.csv) and [2.359 frames](medidas/mare.csv). The following six studies have [70 action snippets](decupagem.csv) and 13.942 measured frames. The CSV of excerpts uses semicolon and links to the sources. Measurements are frame by frame. Visual inspection of the six videos was sampled and without audio. The snippets may contain several cuts. These data do not measure retention.

| Study and measurements | Moment | Decision that can be re-used |
|---|---|---|
| [Texugo](medidas/1.csv)] | 2–5 s | Show the direction of the look and only then reveal the size of the opponent. |
| [Cauboi ](medidas/2.csv)] | 0–6 and 58–66 s | Retake a gesture with new information that changes your interpretation. |
| [Tent pass ](medidas/3.csv)] | 3–10 s | Move from the object to the cause of the accident and then to the isolation scale. |
| [Mina](medidas/4.csv)] | 3–8 and 24–31 s | Teach the way to go and use the turn to connect the signal to the answer. |
| [Machineman ](medidas/5.csv)] | 68–77 s | Show the hand effort, mechanism and result in space. |
| [Garden](medidas/6.csv) | 39–46 and 70–77 s | Repeat a gesture already learned by the public to dispense with explanation. |

## Nine production tests

1. **Scale.** A unique scenario, three views in gray. In Maré, take the length of the board as a unit. Bookmark horizon, extremes of hooves, heads and shovels in F72. Solve the axis in F96 and validate F165 without resizing the scenario.
2. **Trajectory.** Tap the passage through the three angles. If the entire bottom slides together, isolate the camera. If only one hull changes, check position and length. In the Yellow Curtain, the distance between bus, window and sidewalk should survive the cut. An outer plane can clarify the course better.
3. **Body.** Use the same pose in front, profile and three quarters. Check the head, sleeves, wrists, length of limbs, fingers and soles in contact. In [70 milestones of eight poses](articulacoes.csv), the average error projected dropped from 1,41% to 0,88% of the height in the Farol revision. It is a comparison of projections with centers estimated in seven frames of three videos. It is still necessary to check the deformation in motion.
4. **Depth.** Separate background, surface and contact. Make the crests decrease from a distance, give its own drift to each boat and check shadow and reflection. Register the Z pass unit. In Tide we use linear 16 bits PNG, zero to bottom and value divided by 10.000 to meters of the scene. Depth was estimated from the views.
5. **Materials.** Fix color and exposure management before comparing. Examine areas of skin, hair, water and clothing separately. A global oscillation suggests color lighting or transformation. A blinking piece asks for overlay inspection, normal and material.
6. **Activity.** Use [145 points in seven views](rosto/marcos.csv) and [the lower contour of the jaw](rosto/mandibula.csv) as an example of measurement. Separate focal length, width and projection of the nose. Check out F0, F216, F230, F254, F258, F1141 and F1350. Observe the ear in relation to the eye and the profile without painting. [cor](rosto/cores.csv) and [movement](rosto/movimento.csv) cover a six-step 240 frame assembly. Use the source index to return to the video. Animate look, head and body reaction with motivated lag.
7. **Contact.** A rigid object defines a trajectory and the wrists follow it. Check out the entire arc and support changes in lateral and frontal camera. See the paddle test in the [lab](laboratorio.md).
8. **Pilot.** First test the most difficult gesture, then the continuous opening. See once without sound or caption. A person should be able to point out the problem and what has just changed. In Three Beats, the recurring gesture depended on the clarity of the hand and pause. In the Curtain, insisting on tissue delayed the revelation.
9. **Delivery.** Preserve a textless version. Check out short, legible caption on your phone, without hiding eyes, supports and action. Reopen MP4, examine each transition and register limitations. Change only what failed and re-do the dependent tests. A lens change affects screen poses. A larger caption asks for new composition without redoing the skeleton.

## Suez and Sculta limit

The first version was rejected because it looks like a map view with tarjas. The following test part of the profile of a fictional worker, makes the pupil rise and reveals the hull keeping a person in frame. The art was made with extrusions in planes. It works at this angle and loses volume in an orbit. The bottom is sharper and the water is cut more than in the reference. The test remains an experimental alternative. Do not assume style approval. For a free camera, prefer volumetric meshes if requested. When the application requires only Sculta, please explain the restriction before climbing production.
