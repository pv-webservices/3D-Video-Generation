# Sculta and Three.js animation in 3D-Video-Generation

Use this workflow for new films and revisions in this workspace. Paths below start at the project root, where `package.json`, `caramelo/`, `comparison/` and `tools/` live. Use the local installation. No Blender installation or external rendering service is required.

## Required watermark for every video

Burn `@the.horror.storiesss` into the picture once, from the first frame through the last, including titles, fades and end cards. Apply this rule to all video deliveries, including previews, alternate edits, re-exports and clean editions. Keep the watermark independent of subtitles so turning captions off preserves it. When reusing footage, check for an existing watermark to avoid doubling it.

Keep the handle readable at phone size with subtle contrast against light and dark scenes. Position it inside the safe area, clear of faces, key action, captions and platform controls.

## Cover titles on the first frame

An ASS fade starts with invisible letters. For a single still, strip the fade from the cover track and keep any handle already in the source frame. See Chhutki/finish.py. Inspect the saved JPEG for the title, part number and one handle.

## Start from the verified look

- Read `comparison/README.md` for the six reference films. Use `comparison/refs.jpg` for their original visual targets, `comparison/Before-and-after.jpg` for matched examples and `caramelo/preview/storyboard.jpg` for the revised 26 shots. For motion, use `comparison/Before-and-after.mp4` or the specific source scene. Preserve `comparison/Caramelo-before.mp4` as the original.
- Reuse the comparison when the reference set and style are unchanged. Inspect new material or the particular missed beat when needed. If the user requests a fresh comparison, do it. Story facts, timing and consent to proceed stay specific to each project.
- For a new story, give the first second a visible problem. Assign one change in information to each shot. Plan the final visible outcome, then connect causes, reactions and scale changes. Use new characters, scenery, gestures and timing for the subject.
- Start a new film in its own folder. Reuse the rendering and acting techniques from `caramelo/`. Adapt scene origins, light masks, frame events, props, camera targets, shot boundaries, serving paths, tests and captions to the new timeline. The current editor, renderer and tools assume Caramelo's 26 shots and 1,040 frames. Keep the working example intact.

## What to build into the first pass

| Symptom | Technique to reuse | Check |
|---|---|---|
| Subject merges with the set | Use warm directional highlights, cool shadow bands, tapered dark lines and a few coat or fabric marks. Make the foreground silhouette clearer than distant detail. | At phone size the eye, hand or prop should read first. Inspect close-ups and wides. |
| Flat or noisy scenery | Cluster asymmetric foliage at several scales. Vary the ground cover, use atmospheric falloff and place broad diagonal shadows across surfaces. Reserve bright highlights for the action. | Watch backgrounds during camera travel for flicker, repeated shapes and edges crossing faces. |
| Stiff character acting | Separate gaze from eyelids. Lead with a glance, follow with a head turn and allow hair, ears or clothing to settle. Vary breathing with effort. Anchor shoulders while knees flex and keep supporting feet planted. | Scrub anticipation, contact, recoil and recovery. Check both eyes and the supporting limb from the actual camera. |
| Hands drift or props float | Define grip points on the moving prop. Transform them to world space, solve the elbow with a consistent bend direction, then convert targets into the actor's space. Add knuckle, sleeve and silhouette details where visible. | Inspect the full reach, grip and release. Check wrist angles, boots, seats, straps, shadows and prop clearance. |
| Water resembles stripes, metal or fire | Use a moving mesh for major changes in level. Layer broad, directional color fields with sparse foam at crests and impacts. Keep the water behind subjects quieter. | Match the surface to the bank, show the cause of the breach and keep debris legible. Watch the sequence at speed. |
| Splashes precede contact | Move the submerged blade aft, feather the return and trigger spray at entry. Anchor ripples to the hit point in water space and fade them before the next stroke. | Inspect the frame before entry, at contact, through the pull and at exit. Retiming a stroke also requires retiming its surface shader. |
| Cuts lose the viewer | Use a wide shot to establish where people and objects are, an insert to prove the action and a reaction to show its effect. Reveal a destination before an omitted transfer. Vary angles while preserving screen direction. | Watch uncaptioned. If an important transition remains ambiguous, show the missing beat where allowed or explain the omission in the captions and handoff. |

## Reuse the implementation

- **Geometry.** Use the project `sculta` skill and `tools/assets.mjs` for strict multi-part GLB export. In `caramelo/stage.js`, apply each loaded mesh's world matrix and rotate the glTF geometry by +π/2 about X once for this Z-up scene. Keep material tints. Call `bake` on each static group after construction. Keep moving joints separate and supply vertex colors on dynamic meshes.
- **Materials.** `caramelo/palette.js` owns cel light bands, soft atmospheric depth, sky, water, restrained hatching and warm rim light. Anchor marks in world or object coordinates to avoid swimming. The current shaders composite in display RGB. Preserve a single color conversion when changing the render target.
- **Camera and light.** Reuse `caramelo/lens.js` in both editor and export. Its 2048² light depth map snaps to texels. The camera color and depth pass drives thin contour lines, contact shading, selective focus, restrained glow, vignette and grain. Focus on the shot's look-at target. Ease the aperture with camera distance and reduce blur for geography shots. Check for halos, focus jumps, dark outlines on flat slopes and shadow shimmer.
- **Motion.** `film.js` evaluates the performance and camera from frame numbers. `rescue.js` updates the crew, grips and boats. `locations.js` handles the sets, moving levee and flood. Keep seeded placement and frame-based timing deterministic so scrubbing matches the export. Use eased arcs, tracking and brief damped impact motion only when motivated.
- **Captions.** Preserve a clean master. For a reference-style captioned cut, adapt the verified story into short timed English phrases in `tools/captions.mjs`. Caramelo uses Arial Black at 53 on a 720 × 1280 canvas, yellow lettering, a dark outline and a 242 px bottom margin. Check the longest lines on the actual action. Both current exports are silent. Respect the requested language, audio and delivery format for other films.

## Test a new cast before building scenery

Use `Stoneman/cast/` as a worked example. Read its README and inspect `sheets/lineup.png`, `sheets/movement.png` and `sheets/acting.png`. Use a new folder and adapt the roles, details, dimensions and props for each story.

1. Compare reference frames with `sheets/palette.png`. Use sampled colors as guides. Inspect the actual images for contour width, cast shadow shapes and depth. Keep a plain inspection background so defocus cannot hide modeling issues.
2. Render full-body front, true profile and three-quarter views with the same orthographic scale and foot line. Check garment openings, hair, nose, jaw, lips, sleeve connections and silhouettes from all three angles. Fit clothing again in flexion. Remove hidden surfaces under a full garment if they break through, while keeping the joint controls.
3. Compare open hands with actual task grips. Test tool axes against grip anchors, then inspect fingers and thumbs visually. Check knee bends against stationary ankle positions. Render both gaze directions, blink, neutral and the story's emotional contrasts. A transform check does not establish collision-free motion.
4. Use `render.mjs` and `verify.mjs` in that folder to generate and reopen rest GLBs, check bounds, joint names and pose changes, and build the cast book. Keep shader-dependent ink and lighting in the Three.js source. Identify which features are available in a plain GLB viewer. Distinguish static pose checks from continuous-motion review.

## Preview only the changed action

From the project root in PowerShell, use a start frame and an exclusive end frame. Each run creates a new folder under `comparison/previews/` and prints the paths to a half-size MP4 and a contact sheet. This helper uses the default Caramelo shots and leaves the delivery files untouched.

```powershell
node .agents/skills/animacao-cel-3d/scripts/preview-three.mjs 382 592
```

Choose the shortest interval that includes the anticipation and outcome. These checks belong to Caramelo.

| Frames, inclusive | Inspect |
|---|---|
| 0–209 | Opening descent, spill, breach at 120, street and houses |
| 210–331 | Slipping hoof, knee flex, eye reaction, overhead pullback |
| 332–407 | Grips at 369, blade entry near 390, wake and release |
| 408–591 | Halter, raft coming alongside, closing eye and head support |
| 592–759 | Breathing, vet's check, towline and shore |
| 760–1039 | Ground contact, clock, waking, hospital, date and pasture |

The source skips the transfer into the raft and the truck trip. The revised camera shows the waiting boat first. A silent viewer may still mistake sedation for injury. The captioned edition explains it. See `comparison/dock/full-review.jpg` and `regras/catalogo.md`.

## Head and neck close-ups

- If a ring appears behind the ear in a downward gaze, inspect the actual joint at the steepest nod and yaw. Build one connected mesh from the torso through the nape and jaw. Weight the intermediate loops between the neck base and skull. Use the same pivot for eyes, hair, ears and lips. Include skinning in custom shaders and use a skeleton-aware clone for scene export.
- Shape the mouth along the cheek surface. Use shared curved borders for the opening and the upper and lower lips. Taper the corners, keep the opening recessed and coordinate the three surfaces through a single expression value. Check neutral and startled poses from the front, three quarters and profile.
- See `Stoneman/cast/falguni.js`. Run `node Stoneman/cast/inspect-falguni.mjs` to rebuild the model and inspect the exported skin through 25 poses. Inspect `sheets/neck-and-lips.png` and the actual pilot frames as separate checks. Test for visible seams, floating outlines and collar intersections.

## Greybox comparison before detailing

Render the same pose and frame through three orthographic cameras with one fixed world span, pixel resolution and scale bar. Change angle and target only. Keep projected hazard coordinates with each render, annotate copies, and keep the clean originals. Pair each with an actual local reference frame, source name, timestamp, compositional observation and concrete change. Label the locator map and perspective reaction separately. Track the eye through the push and inspect the stone, contact and cut at full frame rate. See `Stoneman/greybox/README.md` for the Sculta, Three.js and review export commands.

## Pilot contacts, water and subtitle checks

- If a moving object reads as the only thing that slipped, break foot contact deliberately, offset the knee and torso, and show the person settling. Check sole height on both sides of the release. Verify the clothed pose as well as the skeleton. See `Stoneman/greybox/shot.js` and `pilot/look.js`.
- For a tipped vessel, keep the free surface level in world space. Join the liquid inside the neck to the rim. Derive the stream from prior rim positions under gravity and drive spray, rings and runoff from its ground intersection. Use a local reflection capture with water excluded. Inspect a close frame at the neck, a frame at impact and another after the jet stops. See `Stoneman/greybox/pilot/water.js`.
- On each frame compare the moving prop with both palm anchors in prop space. Check projected eyes, hands and the action against the actual outlined subtitle bounds. Change bands at a cut if needed. Watch clean and captioned samples since point checks cannot rule out all intersections. See `Stoneman/greybox/pilot/check.mjs` and its README. Deliver only the requested pilot until the author reviews it.

## Female dialogue

Identify each female speaker from the script before making the timeline. Give her a consistent female voice and direct her delivery for the scene. Keep the narrator on descriptive passages, including lead-ins to direct quotes. Split a shared line into separately timed parts. Leave a narrator's sign-off with the narrator even when it repeats words spoken by another character.

For Hindi, follow `voice/README.md` at the project root. Use `amma` (Kokoro `hf_beta`) throughout Pishach and `female` (`hf_alpha`) for another female speaker. For a new episode, create `speakers.json` beside `lines.txt` with the actual cue IDs, then run `py -3.14 voice/roles.py <episode-directory>`. Use the female takes at natural pitch. For existing timed tracks use the `voice/dialogue.py` hook in `Pishach/Part6/mix.py` before effects and lip analysis.

Check `female-cues.json` against the script. Audition the scene with music and effects, including the first consonant, the end of each phrase and each handoff. Regenerate mouth timing for revised speech before rendering. Check the voice and picture together on the final export.

## Bilingual voice previews

Keep the spoken language and caption language independent. Work from the approved local voice sample. When changing engines, listen for shifts in tone, names and dates. Generate clean frames before switching captions. Time translated phrases to the recorded line and check the first and last sounds on the encoded video. Measure pauses before using pitch-preserving tempo changes. Preserve the approval boundary on the narration export. In `Stoneman/greybox/pilot`, `hindi-line.py` loads the CPU models in sequence and disables memory reuse and prepacking for the parallel decoder to avoid a stalled session on this Windows installation. `mix-hindi.mjs` validates the preview frame count and audio duration. Its trim points belong to that take only.

## Narrated shorts with a score

When music obscures a fast line or the voice leaves no space for an impact, keep the voice, score and foley on the same clock as separate WAV files. Split counts and other precisely timed beats at audible pauses and place them individually. Listen through the encoded cut before judging the level. A good overall loudness measurement can hide a buried word or a misread line. Check a cut, the densest passage, the last spoken phrase and the end of any reverb. See `Pishach/Part1/score.py`, `mix.py`, `finish.py` and `verify.py`. Run the final verification after encoding both versions. For Devanagari captions use complex shaping and inspect the visible positions against the hands and props.

## Review and deliver

Check each encoded video's first, middle and last frames, plus bright and dark shots, at phone size. Confirm the exact spelling `@the.horror.storiesss`, full visibility, contrast and clearance from the action. Correct missing, cropped or duplicate watermarks before delivery.

1. Use `npm.cmd start` for the editor. Saved camera settings in local storage can override revised defaults. Preserve user edits. Check the default export separately.
2. Rebuild changed geometry with `npm.cmd run assets`. Skip this for camera, pose or shader changes. Run `npm.cmd test` to render checkpoints and test the editor. Tests update default stills and screenshots.
3. Watch the pilot at speed and inspect contact frames. For production review use the animation, blind-reading and style reviews described in the main skill. Give reviewers the same revision. Use clean frames for the blind read and saved reference samples for style. Record new findings once. Rerun the affected checks after corrections.
4. For a requested full Caramelo export, preserve the current deliverables before replacing them. In a clean shell run `npm.cmd run render` and, if captions are wanted, `npm.cmd run captions`. The second command reads the default clean MP4. It does not follow custom `OUTPUT` or `SHOTS` values. Refresh comparison sheets separately when the film changes.
5. When both current cuts and the original are present, run `.venv\Scripts\python.exe comparison\verify.py`. It decodes each MP4, checks 720 × 1280, 24 fps and 1,040 frames, and samples changes on a pixel grid. Inspect reported jumps, readability, crop and motion visually. The measured differences do not establish style similarity or hand contact.
6. After a verified improvement, update the relevant guidance here and its test or example in the same task. Keep reusable techniques separate from story-specific notes. Replace obsolete advice and preserve the user's current direction.

## Breakable props and caption placement

For a cord that snaps while an actor is pulling it, parent a separate lower segment and closed grip to the intact rope. Apply recoil to the upper section and separate the lower section at the break. Solve the wrist from the grip in actor space after applying both transforms. Keep the hand and finger grouping fixed on the falling section. See `bell()` in `Pishach/Part2/film.js`. Inspect frames on both sides of the separation, the first visible gap and the settled shoulder. A dark background behind the fibres keeps the gap readable.

For subtitle collisions, render the same ASS tracks over black at low frame rate and measure the visible glyph bounds after complex shaping. Also sample the film with the captions at each cue, since safe margins alone cannot detect text across an eye or prop. See `Pishach/Part2/check_text.py preview` and its `work/subtitles.jpg`. Inspect the start and end of camera moves separately. A title can start on the next cut if the subject crosses its intended position.


## Dialogue and impacts

An animated mouth can keep talking during pauses if it follows a fixed oscillator. In `Pishach/Part3/mix.py`, measure the trimmed, pitched and retimed voice before adding effects or reverb. Smooth the RMS over adjacent frames and use the values in `film.js` only for the speaking character. Regenerate the envelope before rendering an affected shot. Listen for the words in every short generated take. A duration check can pass when the model spoke an unrelated phrase. The envelope controls jaw opening and does not identify phonemes.

For a repeated rhythm, specify the impact frames in both the motion and the effect track. Compare the contact with its adjacent frames, using the moving surface in world space when the previous impact still affects the prop. See `Pishach/Part3/sheets.py` and `verify.py`. Check that the intended accent is the strongest of the three transients. Sample the encoded movie with the score and narration present.

## Walking under a long garment

When the entire leg follows the ankle, the upper calf can pass through the hem during a long step. In `Bhabhi/Part1/cast.js`, the grounded foot travels opposite the actor root at the same speed. During the swing it returns along an eased arc. Blend the upper calf back toward its standing position using the inverse ankle transform. Keep the changing geometry out of static batching in `stage.js`. Inspect the grounded heel, lifted foot, toe direction and hem through both steps from the actual camera. A low three-quarter view makes backward travel clearer than a view directly behind the heels.

## Short Hindi takes

Some short generated lines lose the opening sound, or the model substitutes an unrelated sentence. Rehearse the phrase with a lead-in and cut at a quiet boundary. Keep the alternate recording separate from the subtitle text. See `Bhabhi/Part1/retake.py`, `extras.txt` and `dialogue.py`. Recheck the first consonant and last vowel by ear after stretching and again in the final mix. Rebuild the lip envelope if the active part of the take moves.

## Drawn facial features on a continuous head

Separate eye spheres can look pasted on in three-quarter shots. In `Bhabhi/Part1/Director/portrait.js`, shape a single head in sections, recess the sockets, raise the cheek and nose planes and map the drawn features in angular coordinates. Clip each pupil to its changing lid contour. Weight lower-jaw displacement below the mouth. Keep the mapped material out of colour batching in `stage.js`. Check a blink, the widest speech vowel and the far eye during a turn at delivery size.

If a hand belongs to a second actor, a close reverse shot can accidentally reset the elbow or leave bracelets on a different axis. In `stage.js`, `attach` derives the shoulder and wrist in world space and puts the bangles along the last arm segment. Keep that same arm in the cut-in. Compare the last wide frame and first close frame without captions. Check frames near 51 and 84.5 seconds in the Director cut.

## Hands on the ground

If the fingers disappear during a crawl, check the full torso rotation. Undoing the pitch alone still leaves the hand affected by roll and yaw. In `Pishach/Part1/Director/cast.js`, the crawl sets a ground-relative wrist position, transforms it by the inverse body quaternion and separately cancels the body rotation for the palm. Check the planted fingers and the opposite hand's lift from the low camera at 54–56 seconds. Check the stopped pose again after the bell.
