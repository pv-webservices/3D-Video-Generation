# Cycle review: from the prepared frame to the delivered video

For 3D-Video-Generation, use [the local preview and review checks](three-js-animation.md). Keep the review questions below and use the Three.js outputs in place of the original kit's Blender files.

What is the point: the cycle that every scene goes through before going to the author (automated check, contact measures, animation reviewer, blind reading, style reviewer) and how each find becomes a rule. Read before the first preparation of a scene, Each round of review and at the time of deciding whether to deliver. Files cited: `kit/blender/` and `kit/ferramentas/` from animacao-cel-3d skill. Camera and light: `camera-e-luz.md`; assembly and sound: `montagem-e-som.md`.

## 1. The cycle

1. Prepare with `SEM_REVISAO=1` (fast test): read the `[camera]` and `[poses]` warnings and `[medir]` lines; adjust. Pass softness rule (`python3 medir_suavidade.py .../quadros.json`; with two files before × after):
   out of contact, zero jump and zero shivering (rule 541).
2. Prepare with the check (`revisar_animacao.revisar`): `revisao/revisao.json`, leaves and worst frames.
3. Render 100% in a new folder and mount.
4. Animated and blind reading reviewer, parallel, on the ready render.
5. Style judge, after the reviewer.
6. Each finding becomes a numbered rule in the hour; correct.
7. Back to step 1 with correction: it is also reviewed.
8. Stop when the 12 section closes; deliver with the list of what remained.

## 2. Automatic conference in preparation

- **R1. Turn the check into the preparation of every plan that goes for review.** · *Why:*Slipping foot, joint jump, camera lock and hand inside the mobile pass unnoticed on a 1 sheet to each 3 frames. · *Measure:* `RA.revisar(cena_mv, quadros, cams, plano, pasta, roteiro="...", por_quadro=pq)` record in `<pasta>/revisao/` o `revisao.json` (thresholds, summary, serious tables, problems with frame, category, gravity, where, measure and suggestion), `folha_<k>_<tipo>_<tamanho>.png` (1 for each 3 frame, render fast without trace, red border near what was marked), `quadro_<q>.png` (up to 12 worst, 540×960) and `roteiro.md`. · *Fix:* pass the `por_quadro` (the function that puts the objects in each frame); Without it the objects appear standing on the sheet.

| category | shoots when | severity |
|---|---|---|
| `pe_escorrega` | support foot walks > 2 cm between two frames in which it was already support; standing, without step, > 0,5 cm | high |
| `pulo_junta` | acceleration > 9°/q2 with the joint at > 60% of its maximum speed | medium |
| `caminhada_tranco` | the root falls below 30% of the median of the walking stretch (tachs > 12 frames) | medium |
| `pulo_raiz` | root walks > 9 cm in a frame (high) or rotates > 8° (average); ellipse marked in the cut does not count | high/average |
| `limite` | join outside `PQ.LIMITES` | medium |
| `atravessa`, `proprio` | bone ≥ 1,5 cm inside the other or the body itself, only what the camera sees (high above 4 cm) | mean/high |
| `atravessa_cenario` | elbow, forearm, wrist, fingertip or head > 1 cm inside furniture or wall | high |
| `pele` | > 60 cm2 of stretched skin more than 2× than already in the 0 frame | medium |
| `perto_demais` | roots closer than 17% of the height of each, added, + 30 cm | medium |
| `camera_dentro`, `camera_pulo`, `camera_tranco` | < 25 cm of a body; > 15 cm/q (mir > 6°/q: average); > 1,5 cm/q2 or 0,6°/q2 | high |
| `cabeca_fora`, `regra_camera` | `Plano` warnings: head off and cross axle (high); jump cutting, shot < 1,5 s, gesture hand off, part of the other on edge (average) | high/average |
| `saida_rapida`, `some_no_quadro`, `aparece_no_quadro` | object that walks crosses the border in < 5 frames; it disappears or appears with ≥ 25% inside the frame | mean/high |
| `pele_objeto` | hand > 6 mm within object close (high above 12 mm; thin sheet, 1 mm) | mean/high |
| `assunto_tampado` | object passed on `assuntos=` over 1/3 covered by a body | high |
| `rosto_escondido` | head + neck > 25° and face to 75-125° of camera (52° with trunk added > 50°), ≥ 4 frames | medium |
| `cabeca_baixa` | head + neck > 35° by ≥ 4 frames | low |

- **R2. Use the measure as a clue; the verdict comes out of the image.** · *Why:* the check measures but does not know what it reads wrong (forearm "inside" hidden under the shawl is not faulty; hand disappearing in the belly is). · *Measure:* Open the big picture of each red border. · * Correct:* Write down in the opinion what has been marked and does not appear (`falsos_positivos`).
- **R3. Know the false positives and blind spots.** · *Why:* Each one has already cost a round. · *Measure and correct:*
  - `proprio` with the hand ~20 cm of the body is normal inverted on the clothing; back skin also marks for nothing.
  - `[poses] (mira)` is informative (what is worth is the final error of the point that holds); `[poses] (gesto)` is hand in the air, without contact, and does not count for the 3 cm WARNING; NOTE that the final measure is not demented.
  - `atravessa_cenario` measures a single point of the hand (the estimated tip of the wrist 9): the hand that rolls sinks the minimum in the top without accusing; read the `[medir]` of the four tips.
  - The bones are ~1 cm inside the skin: finger-to-leaf clearance is measured in the mesh (1 mm limit).
  - `conferir_camera.py` does not know of occlusion: what is behind the wall counts as inside the frame.
  - Object outside collision (`_sem_colisao`) is not measured by the check: it needs its own measurement. Zero problems can be lack of measurement; skinless preparation against object does not go for review.
  - The quick sheet (without trace) leaves gray the outside of the door and hides who is there: entry by door is given in the final rendering. Object stopped on the sheet and walking in the rendering reproves the leaf, not the scene.
  - An entire arm capping the revealed object only appears with a declared `assuntos=`.
- **R4. Rule that says "the X-brand conference" has the call checked.** · *Why:*A rule said that the head was disapproved and the function was never called. · *Measure:* the category appears in the `revisao.json` of a known case. · * Correct:* implement and call the measure within `revisar_animacao.revisar` before giving the rule as made.

## 3. Measure take, landing and contact

- **R5. Every handle, landing and contact is measured in the preparation log.** · *Why:*The conference does not measure its hand against the object it holds; without measure, the hand was 11 cm above the cup, the thumb went through the glass and nothing accused. · *Measure:* the `[medir]` lines of the engine (`testes_filme.medir`, `_pele_dentro`): palm or clamp × gripping point, skin inside the loose object, where the object lands, particles inside the body (must give 0). · * Correct:* the target shots the measured error of the range (target = desired point − error); it measures in the scene, never in the isolated test of the pose (the same pose gave the hand 5 cm higher in the scene).
- **R6. These numbers block rendering.** · *Why:*each one has appeared on the screen as a hand in the air, jumping object or arm inside the body. · *Measure:* in the log and `revisao.json`: Contact WARNING (catch, pull, land, support, tap) above 3 cm; Tweezers to more than 1,5 cm from the gripping point (`registrar_pinca` leads to forceps to ≤ 5 mm from the target); reach warning above 8 cm; hand piece changing > 15% shape or size in a frame; high continuous `proprio` in a gesture plane; high `atravessa` between visible characters. · * Correct:* Range above 8 cm: change the mark on the ground, do not pose it; the rest, pose or the path of the hand.
- **R7. Supported hand and planted hand are checked by the skin.** · *Why:*"0,9 weight" in the code does not guarantee the palm plated. · *Measure:* normal palm with z ≤ -0,9; the four tips ≤ 1,5 cm from the surface; thumb and palm base ≥ -0,5 cm; the palm planted no longer walks 1 cm of contact at the end (by frame and accumulated); landing without jump > 1 cm on a frame; hit against the sound board (≤ 3 mm). · *correct:*redo the `[medir]` in the pose that goes to the screen (fingers redone over the search change the measure).

## 4. Preparation and frames of the same time

- **R8. `pontos.json`, `quadros.json`, `camera.json` and the frames come out of the same preparation.** · *Why:*The tools measured the old animation (hands up to 43 cm apart) because the `pontos.json` was from the previous attempt. · *Measure:* `ls -lt quadros.json camera.json pontos.json q*.png | head` in the group folder: no measurement file and no frame older than `quadros.json`. · * Correct:* the preparation that changes the animation records the `pontos.json` in the same round (`PONTOS=...`) or erases the old; prepared again, render again (masks also).
- **R9. `PONTOS_TRECHO` is `[a, b)`, like `range`.** · *Why:* with `b = N-1` the last frame is left unmeasured. · *Correction:*`PONTOS_TRECHO="0,N"` (with optional `,passo`).

`pontos.json` format that `conferir_camera.py` and `rosto_ang.py` read by frame: `"<objeto>"` → corners of the object boxes and visible children; `"<ator>:mao.E"` → tips of the 5 fingers, index finger nodes and the minimum, wrist and whole thumb; `"<ator>:cotovelo.E"` → the ± 7 cm joint on the three axes; `"<ator>:cabeca"` → 6 points (origin, top, two sides, front and back). All in meters, with the skeleton scale discounted (steel imported in centimeters gave a box of 2,2 mm instead of 22 cm). Kit template (`testes_filme.py`) records with `PONTOS="obj,maos,cabecas,cotovelos" PONTOS_TRECHO="a,b"`.

## 5. The folder a reviewer reads

- **R10. Never render in the folder a reviewer is reading.** · *Why:* the new version overwrites the frames in the middle of the revision of the previous one, and the opinion is no longer valid for both. · *Measure:* the revision only starts with the render ready. · * Correct:* wait for the report or render it to new folder (`SAIDA_RENDER=<pasta>`); save each version until the next verdict.
- **R11. Render made before correcting a common module is redone.** · *Why:* a group left before the new hand and was revised as if it were the current one. · *Measure:* in the log of each group, the lines that say the common modules version (hand, face, dash) before the revision. · * Correct:* Remake all groups using the module; face correction is valid for all planes of the character and is checked in the surrender of each.

## 6. Animation Reviewer

- **R12. Deliver the entire package to the reviewer.** · *Why:* Without the script he does not know if the action reads; without the approved drawing he does not know if the character is the same. · *Correction:*`roteiro.md` (what each plug shows),`revisao.json`,sheets and Worst Frames, the final frames or mp4, the preparation log (`[camera]`, `[poses]`, `[medir]`), the approved drawing of each character and the rule catalog.
- **R13. Look taken by take: first the action, then what the measure does not take.** · *Why:* the check does not see performance, reading or similarity to the drawing. · *Measure:* a line per sheet of what happens, against the script (does the action read? who speaks is visible? the gesture happens?); after deformation (balloon outfit with arm above ~130°, broken joint, stretched skin), contact (hand that does not touch, floating foot), time (robot, click in < 5 frames, slow gesture, more than 1 s, without reason, frozen for more than 2 s, open mouth after speech), acting (look wrong, gesture capping the face, the two without looking), camera (`camera-e-luz.md`, sections 4-7) and the character equal to the front, back, profile and top drawing. · *Correct:* each finding with frame, measure and correction (R16).
- **R14. Measure the ready video, not just the sheets.** · *Why:*the 1 sheet for each 3 frame hides jump from a frame, shaking and freezing. · *Measure:*average difference between frames in a row (gray tones, 135×240):jump = more than max(6, 3×the median of the shot) in a frame, back in the following; shivering = the difference rises and descends alternating by 6+ frames; frozen = 48+ frames with difference < 0,4; shot beginnings do not count. · *correct:* open the found frame and correct the cause.
- **R15. Insert, hand and face are checked in the size they read.** · *Why:*insert without character was out of review; face detail measured in the texture some on the screen (16 px in texture gave 2-3 px to 540). · *Measure:*insert (with or without people) enters as take, with sheet and measure; front-end hand to 100%; mouth and eyes to 4×; face goals to px to 540 (expression mouth ≥ 8 px, closed eye trace ≥ 2,5 px). · *Correct:* convert the screen meta to texture px before drawing the layer.
- **R16. Report each problem with frame, measurement and correction.** · *Why:* "arm is strange" does not correct; "q86-q92, thumb 13 mm inside the sheet: sheet 3 mm to the side of the camera" corrects itself in a round. · *Correct:*severe `revisao/parecer.json`; high gravity = appears and breaks the scene, mean = appears, low = detail; in doubt, "correct".

```json
{"veredito": "aprovado | corrigir",
 "tomadas": [{"tomada": "T3 ...", "veredito": "ok | corrigir", "o_que_mostra": "...",
   "problemas": [{"quadros": "q30-q42", "categoria": "...", "gravidade": "alta | media | baixa", "o_que_se_ve": "...",
                  "medida": "...", "causa_provavel": "...", "correcao": "função + valor"}]}],
 "falsos_positivos": ["..."], "resumo": "3 a 6 linhas"}
```

## 7. Blind reading

- **R17. Blind reading: an agent without context, only with untitled leaves.** · *Why:*Who knows the script sees what is not there; the blind found what the reviewer and the judge did not find (object that disappears and arises, tool without reading, ambiguous gesture, color of clothing that changes between planes, expression that reads the opposite, who does what). · *Measure:* the agent does not receive script, briefing, title, caption, sound or catalog. · *Correction:* each "didn't understand X" becomes correction and rule.
- **R18. Sheets: 1 frame for each 1/4 s, ≥540 px wide, only the stretch used in the order of assembly.** · *Why:*200-220 px the face is too small to read expression; out of order the story does not mount. · *Measure:*1 for each 6 frames to 24 q/s, numbered in sequence. · * Correct:* `ferramentas/folha_cega.py <pasta_dos_quadros> <q0> <q1> 6` (the entire film, in the order of assembly: `folha_cega_filme.py`, with `fs[::6]` and `w = 540`). From a mp4 without caption:
  `ffmpeg -i sem_legenda.mp4 -vf "fps=4,scale=540:-1,tile=4x3" cega_%02d.png`.
- **R19. Ask open, without giving the answer.** · *Why:* "is he happy?" already says what you want to hear. · *Correct:* "What happens in order? Who does what, with what, and how do you take it? What does each one feel in every passage, and in what frames do you see it? Where did you get confused?"; in the turn, "what does this picture say, alone?".
- **R20. Blindness decides the feeling; the reviewer measures and describes.** · *Why:* Twice the reviewer read "content" and the blind read "debauchery" and "conformed". · *Correct:* the opinion describes eyebrow, mouth, look and body; when the feeling of blindness is not that of the briefing, The plan goes back for correction.
- **R21. Three frames followed with the same signal give the tone of the whole stretch.** · *Why:* look aside, crooked smile and finger pointing with mouth "speaking", in three frames in a row, pulled a laugh of relief for "unbelief or debauchery". · *Measure:* in the excerpt that decides emotion, each frame of the leaf conferred alone. · *Correction:* no picture of this passage can say irony, doubt or speech: change the look, mouth or hand in these frames.
- **R22. What you have to read needs to fall into the sheet frames.** · *Why:* a 6 balance frame always falls in the same phase on a 1 sheet each 6 and disappear; a beat between two frames turns "hand down, do what". · *Measure:* in the q0 + 6k frames, peak and rest alternate with ≥ 8 px difference to 540. · *Fix:* another period (16 worked), drawing that changes between the phases (mouth, silhouette), an object that reacts to the blow.
- **R23. Turn blind with the reviewer, with a new agent every round.** · *Why:* Running later, the revisioner fixes have changed the film; an agent who saw the previous version reads with memory. · *Correction:* in parallel with the reviewer; two blind when what is at stake is the feeling (the two read "full of themselves" in a hand on the waist on one side).

## 8. Judge of style

- **R24. Judge of style after the reviewer, always against the reference.** · *Why:* it is not wise to refine the color of a shot that will change by broken motion; compared to a previous film of yours, the judge approves of his defects (real case: It was the judge who found the half outline in full render). · *Measure:* `medir_estilo.py <pasta_ou_mp4>` and `lado_a_lado.py` (one frame per plane, the most similar type). · *Correction:* it returns 0 note to 10 of similarity by plane and video; 3-7 changes of greater impact (plan, which differs by citing the frame of reference, file and value); what is already equal (do not move); and each new difference as the rule item. Style difference is what the viewer perceives; the rest is taste.

## 9. Every find becomes a numbered rule on time

- **R25. Write the rule at the time of the finding, without waiting for the author to ask.** · *Why:*corrected only in the plane, the error returned in the following (the object leaving in the direction of the lens reappeared because the output still went up too high). · *Correction:*next number, in the subject catalog and in the subject rules file: **title in imperative**, the case (plan, frame, measure), the correction that worked with the tool; rule that corrects another says "corrects the N"; reviewer, blind, judge and author feed the same list.
- **R26. The rule brings number, not adjective.** · *Why:* "hand near the body" is not given; "hands at the counter at ±15 cm of the body, elbows down (the ±24 cm read open arm puppet)" is checked. · *Corrigit:* Write the limit, the tool that measures and the case that showed the error.

- **R27. In two-way plane, measure the distance between the neighboring hands (≥ 7°).** · *Why:*4,7° the hands touched and the plane read "hand in hand" (glass, T1). · *Corrigit:*Remove the second character or put the camera forward; check also the angle of the loose arm of each rig (the base pose lowers from the rest, which changes per character).
- **R28. Object raised next to the face is ≥ 10 cm to the side of the face and below the eyes, and rises into the plane.** · *Why:* the toothpick passed between the nose and the eye, and the arm rising at the end of the previous plane made the object jump into the cut. · * Correct:* Tweezers on the side and below, head without climbing the chin, rise of ≥ 14 frames in the new plane, without spring.
- **R29. Caption that enters with scale cannot change layout.** · *Why:* the phrase fit in a line to 92% and broke the 100%: it jumped from one to two lines. · *Fix:* pieces that fit in a line in full size.

## 10. The promise of briefing

- **R27. Before delivering, check out each of the briefing's promises against blind reading.** · *Why:* the plan may be clean and not count what the phrase promises (the place "with machines" without machines in sight). · *Measure:* by plan, what the script promises (who, what, with what, the feeling) next to what the blind woman told. · *Correct:* unfulfilled promise returns to the plan; each prayer has a plan that shows it.
- **R28. Check by geometry before promising an act.** · *Why:* "smileing at the object on the table" did not fit in the camera: the object was 76-80° below the eyes and the pupil was not enough. · *Measure:* angle of the object against the front of the face and the line of the camera (`rosto_ang.py`, `projetar.py`). · *Correction:* change the camera, the place of the object or the performance before animating.
- **R29. Correction that promises a state shows the proof: the frame and the measure.** · *Why:* "comes to stand before the cut" with the walk still on the log after the cut; "palma high" with WARNING 3-6 cm. · *Correct:* Every "corrected" in the opinion shots the frame and line of the log that proves it.

## 11. Correction that causes new defect

- **R30. Correction of one rule confers on the other in the same frame.** · *Why:* the hammer away from the face came out the edge; the object raised above the caption went to the mouth and read mug; the low point of the close cut the top of the head. · *Measure:* face, edge, caption and reading of the gesture, again, in the moved frames. · *Correction:* a search with all the conditions together (`buscar_camera.py`), not one at a time. Change → remake:

| changed | remake |
|---|---|
| camera (lens, sighting, position) | caption strip, edges, plates and cutting jump with the two neighbors |
| number of frames of a shot | Her entire camera (the trail spreads through the new frames) |
| duration of an exit | the time "alone" than it gets (slowest exit begins earlier) |
| or cut | the first new table in all accounts |
| contact pose, target or fingers | `[medir]` in the final pose |
| object moved to escape the caption | the lens-to-face line in all frames of the plane |
| `olhar` with shorter `cruza` | head speed (≤ 5°/q) |
| common module (hand, face, dash, untraced faces) | all character plans (R11) |

- **R31. Attempting to worsen is undone and annotated.** · *Why:* Without the note, the same attempt turns (12 cm of ascent with 70 mm lens worsened the elbow; lowering the shoulders with planted hands slipped the hands 2,2 cm). · * Correct:* Return to the previous version and write what was tried and why it fell.
- **R32. When it does not converge, change the strategy, not the number.** · *Why:* Joint value beyond the limit is cut without warning; the part of the body that does not fit above the caption does not read, however adjustment it is made. · *Correct:* Another camera, another action, or the emotion on the face instead of the gesture; technique that does not get there is changed, not patched.

## 12. When to stop and what to tell the author

- **R33. Stop when the three close.** · *Measure:* the reviewer without high or medium problem; the judge without difference of style that the viewer notices (or with her on the list of what she stayed); the blind woman telling the story of the briefing, with the right feeling and without "I didn't understand". · * Correct:* Missed a new round since the 1 step of the cycle.
- **R34. Ancient defect that only appears after the big ones come out as bass, "old, all planes".** · *Why:*correct it in the character forces you to redo all his plans. · *correct:* along with another change that already redoes these plans, or a copy of the texture of that group alone.
- **R35. Along with the video, tell the author what remained.** · *Why:*The author must decide what he saw and what was not resolved. · *Correct:* (1) the verdict of the reviewer and the judge's note; (2) blind reading in a sentence: what she understood and feeling; (3) each bass that was, with frame, what one sees and why it was not corrected; (4) which came out weaker than planned, with frankness; (5) the style numbers against the ruler; (6) the new rules of the round.
- **R36. Pilot first and the "can" at each step.** · *Why:* miss tone or style in the entire film costs all rounds again. · *Fix:* complete planning, render only of the first 10-15s and approval before the rest, except when the author orders to do without approval: then the automatic gates and the reviewers are enough.

## Check before delivering

- [ ] Conference round in the current preparation; all high explained in the image; false positives noted in the opinion.
- [ ] Read `[medir]` lines: no contact alert > 3 cm, no skin × object > 6 mm, no jump landing > 1 cm.
- [ ] `pontos.json`, `quadros.json`, `camera.json`, frames and masks of the same preparation (times checked).
- [ ] No render in folder during revision; new version in new folder.
- [ ] Reviewer without high or medium; each problem with frame, measurement and correction; ready-to-measure video (jump, shaking, frozen).
- [ ] Blind reading by new agent, untitled sheets, 1 frame each 6, ≥ 540 px, in the order of assembly.
- [ ] The story and feeling that the blind count match the briefing; no trio of pictures reading the wrong sign.
- [ ] Judge styled after the reviewer, with `medir_estilo.py` and `lado_a_lado.py`.
- Each new find became a numbered rule (case, measure, correction), in the catalog and subject file.
- [ ] All correction has reconfered the other accounts in the moved tables (table of section 11).
- [ ] Message to the author ready: video, veredits, blind reading, which became weak and new rules.

## Round glass (Rules 462–537)

From the recreation of 06/12 (glass, ice cream, microwave and *The rivet*) and short *The glass that does not shatter*, whose code is in `exemplos/vidro/` (the `opus_*.py` cited). T = shot, q = frame. Index of all: `regras-indice.md`.

- **509. New camera in a glass insert: check again, by image, the contact of everything near the plate.** · *Why:* what is below the face of the glass appears faded and untraceable through it; change the side of the camera of the T11 showed the hammer handle inside the corner and the top, which the old camera hid. · *Correction:* to each new camera, remake the contact conference (enlarges 488 and 500).
- **512. Insert without character is also taken at the check.** · *Why:* sample each 3 frames from the q176 jumped the whole blow. · *Correct:* the contact measure is frame by frame in the entire contact window, The first frame where the hand or tool comes close until it comes out.
- **529. Rendered correction in a shot is only attached to that shot in the code.** · *Why:* the untraited crack entered the T6 after the group's surrender and only the T6 was remade: v2 and the blind one saw T3-T5 with thick stroke, and connected in the whole group she tuned cracks that nobody else reviewed. · *Correction:* `_sem_traco(..., ligar=252 <= q < 298)` in `acidente_por_quadro`, or remake and review the group on time; to find the case, frame hours and editing in the same spindle.
- **530. Re-render to exchange a material: compare each new frame with the previous one.** · *Why:* Only the pixels of the changed piece can change; in v3 glass the hand changed 0,1-1,2% of the frame (8,9% in the close-up of the scare) and T3, T6 and T10 were zero. · *Correct:* difference per frame (sum RGB > 30), percentage and box of what changed, by shot; change outside the box is wrong state (unrendered correction, old pose, environment variable) and is explained before mounting.
- **532. Changed the animation of a shot: redo color, mask and light from the shots that look at it.** · *Why:*Henri's look follows the measured hammer (`martelo_q`); the v2 changed the hammer and the T12 showed the Henri looking at the old place, and in v3 the old focus mask opened the close with the head blurred by 3 frames. · *Correct:* redeployed color frame with new pose remakes `mascara` and `luz` of the same frame; the difference v2 × v3 (530) says which changed pose.
