# Standard 2 Prompt — pose A of each character (for 3D and rig)

**Model:**`seedream_5_5` in batch (`generate_image_batch`),`aspect_ratio` "3:4",`resolution` "2k",2 requests per character (choose the arms closer to 45° down and fingers more apart).

**References (in this order):** 1) the character clipping on the cast sheet (up: `media_upload`); 2) `06064b4b-b727-479f-bfc3-cf5795600c39` (pose A of the boy, pose layout); 3) `95aca35e-7bd7-492d-ab26-cf3fbd4c4157` (`../../referencias/recortes/policial_apose_tinta.png`, pose A in ink).

```text
Redraw the character from image 1 as a front-view character turnaround in a neutral A-pose, matching the pose
layout of images 2 and 3, in exactly the same flat 2D ink illustration style as image 1 (same thick clean outline,
flat colors, blush dots, stubble strokes). Same character: [a mesma descrição da folha de elenco]. Standing straight
facing the viewer, feet about shoulder width apart, both arms straight and angled down about 45 degrees away from
the body, symmetrical, hands well away from the body [saia: "from the skirt and the apron"; jaleco/casaco: "from the
coat and the hips"; "The coat sleeves follow the arms."], hands open and relaxed with the five fingers slightly
spread apart so every finger is separated, palms facing down. Holding nothing. Full body from the top of the head
to the soles of the shoes, centered, with margin. Plain light gray background, no text.
```
**Why each piece:**arms away from the body = the automatic rig does not glue the hand to the thigh (failed with the policeman in 28/11);separate fingers = automatic marking of the joints (`marcar_maos.py`) finds the five tips; "holding nothing" = the Tripo does not fuse object in the hand; smooth background = Tripo does not paste deep into the model.
