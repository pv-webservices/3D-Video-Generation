# 2D Face over 3D Head — Rules

To mount, generate, install and check the face drawn in layers (eyes, pupils, eyelids, eyebrows and mouths) on any character's 3D head. Read before making the face of a new character, before generating or installing a new layer and whenever a close-up or medium plane shows mouth, eye or forehead strangers. The action (where to look, when blinking, in which order the expressions come) is in `atuacao-e-olhar.md`.

Conventions: the cited files are in `kit/blender/` and `kit/ferramentas/`; 1080×1920 to 24 q/s; "px to 540" is measured in the frame reduced to 540 px width (the size of the blind reading sheet); "px texture" is in the square of the face, of 1024 px. Each rule: **What to do** · *Why:*What is read wrong · *Measure:* Tool, function or number · *Correction:*What to change.

> In the kit: `blender/rosto_ajustes.py` brings `_sem_traco_boca`, `_boca_sem_rosa` (with the projection of the face on the bottom faces of the mustache) and `_glabela_lisa` (normal and a single tone) ready.

## 1The projection of the front and what is outside of it

`rosto_mapa.projetar_rosto` projects the head forward (x, z) in the resting pose, in a square of `lado` meters around the center of the head, and only gives the UV "face" to the faces with normal y < -0,15 which are less than 0,9 × `lado` of the center. The others (under the chin, The sides of the nose and mustache are UV (-4, -4): there the layers disappear and the base texture appears. As the projection is made at rest, the layers rotate along the head.

- **Make the face after the texture is pressed, from the face of it.** · *Why:*Lag taken from another skin leaves a ring around the eye and mouth. · *Measure:*`blender -b -P rosto_base.py -- <nome>` records `rosto/<nome>_frente.png` (1024 px, orthographic, without trace) and `<nome>_quadro.json` (`lado` = 1,15 × the head bone), which the `cena_base.Ator` reads when installing. · *Fix:* changed the texture, redo the face from the front and the layers.
- **Take off, do not paint, the faces outside the projection that pass in front of the mouth.** · *Why:*The faces of the underside of the mustache are raw textured and, with their head raised, cover the mouth drawn: read "X", "thin, drawing error"; painted of the color of the beard, They became a dark cut, "collage cut". · *Measure:* render diagnosis with candidates in green (outside projection, normal z < -0,15, inside the 3D box of the front faces of the mouth), at 4x, in the highest head frame. · * Correct:* Transparent material on these faces (alpha 0, without shadow) and marked without trace, or vertices collected into the mustache.
- **Check the character on the back, from the back and profile of 3/4 before use.** · *Why:* the drawing designed in the texture led the shadow from the bottom of the chin to the back of the neck: "black neck", stain on the neck. · *Measure:* a sheet with the three views. · * Correct:* `blender -b -P mascara_uv.py -- <nome> <saida.json> nuca` (or `pescoco`: the entire neck below the jaw) and `python3 chapar_textura.py <nome> --nuca <saida.json>`.
- **Keep on your face the color of the approved drawing.** · *Why:* Calm down equal (20%) the red nose and cheek erased the flushed cheek that was of the drawing: no longer looks like the character. · *Measure:* the close side by side with the approved sheet. · * Correct:* character adjustment (7% where the flush is from the drawing); face that loses the color of the drawing is failed.
- **Ancient texture defect (shining with wedge, triangle on the neck) is corrected in a copy of the texture of the plane.** · *Why:* Blind reading only sees it after the big defects come out, and touching the character changes all the planes already approved. · *Measure:* Enters as low, with the note "old, all planes". · *Correct:* Copy of the texture only in the plane, or along with another change that already remakes all the character's plans.

## 2. Generate layers

`python3 rosto_expressoes.py <nome>` reads the front face and approximate marks of `MARCAS[<nome>]` (texture px:
`olhos`, `sobr`, `boca`, `pele`, `pelo`) and draw in the same square: `branco`, `olhos`, `pupilas`, `meio`, `fechado`, `feliz`, `sobr_<expressão>`, `boca_<forma>`, the `<nome>_conferir.png` sheet (13 cases) and `<nome>_camadas.json` (the order of composition). The neutral is the approved design; the expression eyebrow is the drawing itself, rotated and moved. Expression is always layer: shape keys only serve for thick movement (cheek, cheek).

- **Draw your eye on the character's stroke and let the pupil walk only inside the white.** · *Why:* Eye painted on texture leaves blurry, does not look or blink: "does not look like the drawing". · * Measure:* `<nome>_conferir.png` (the approved drawing next to the neutral and the side-looking). · * Correct:* the `olhos` layer erases the painted eye (filling with the skin around) and draws the almond of the size found, thick eyelid and iris of the measured color.
- **Eye drawn smaller than the painted one: Delete by size found.** · *Why:*There is a halo of the old eye around the new one. · *Measure:*The eye at 4x. · *Correction:*`"olho_tam": (meia largura, meia altura)` on the MARKS (the erased one uses the largest between the find and the drawn one); cast sheet with point eye asks `"sem_brilho": True`.
- **Behind glasses, the eye goes on the mark and the lens is in the skin's tone.** · *Why:* The lighter painted lens that the skin has erased the eye. · *Measure:* In every close-up, the eye appears through the lens? · *Corrige:* `"oculos": True` and `"olho_tam"` on MARCAS (on skin plated behind glass or white is not found); glass on the skin tone, with a light diagonal reflex.
- **Cover the eyebrow of the drawing with the good skin around, halo included.** · *Why:*It was a clear outline where the eyebrow was and the new one came out serrated. · *Measure:*The new eyebrow at 4x with the layer of the eyes above (it is how it comes out in the render). · *Corrigor:* `sobr_modo` ("dark"; "color" for brown or red; "white" for gray with contour), `jan_sobr`, `sobr_corta_olho`; `ROSTO_DEBUG=1` records `<nome>_debug_sobr.png` with the erased, hair and eye protected.

## 3. New layer without re-recording the hand painted

- **Generate the new layer in a temporary folder and copy only the new PNG.** · *Why:*Regeneration does not always reproduce the approved ones (a `olhos` layer came out with different 4.037 px) and would record over the hand-painted layer. · *Measure:* pixel to pixel difference of regenerated layers against installed ones; the new compound on `<nome>_frente.png` with approved mouth. · *Correction:* `rosto_expressoes.PASTA = <pasta temporária>` before `camadas(nome, MARCAS[nome])`, with a copy of the `<nome>_frente.png` there (the generator reads the front face of the `PASTA`); new eyebrow is an entry in `expr_sobr` (gyre in degrees, + = inside tip descends; rise in eyebrow heights, negative upward, with height counted to 36 px).
- **Hand-painted shirt reads from `PASTA_PINTADOS` and never records.** · *Why:*The generator derives from it laughter and covered smile; overwritten, the approved drawing is lost. · *Measure:*The derivative is identical to the installed (0 difference). · * Correct:* `"sorriso_pintado": True` on MARKS: the generator reads `<nome>_boca_sorriso.png` of `PASTA_PINTADOS`, puts it in `nao_gravar` and only drifts.
- **Register the new name at the end of the list and `_camadas.json`.** · *Why:* the position in the list is the value of the control bone property: inserted in the middle, changes the direction of the numbers already recorded in the planes. · *Measure:* `rosto.BOCAS`, `rosto.SOBRANCELHAS`, `rosto.PALPEBRAS` and the `camadas` list of `<nome>_camadas.json` (order of composition: new eyelid soon after `fechado`). · *Correct:* New eyebrow and mouth bind by name alone (`sobr_*`, `boca_*`); new eyelid asks for a branch of its own in `rosto.instalar_camadas`, like the `feliz`.
- **A face correction is valid for all the character's planes, given in each one's surrender.** · *Why:* the first version of the smile folds, good in the close-up, became a pink risk on top of the mustache in the mid-planes. · *Measure:* a picture of each character's plane, 4x and 540. · *Correction:* Remake all rendered plane before correction (check the log of each new layer entered).

## 4. Detail size: screen px, not texture

- **Write the detail target in px to 540 and convert before generating the layer.** · *Why:*The ends of a smile closed with 16 px texture gave 2-3 px to 540 and read "half smile, irony". · *Measure:* texture px per screen px = 1024  `lado` of the square of the face on the screen, in px a 540); design with `projetar.py` two points of the head to `lado` Meters of each other. In an average plane gives ~6,5; in a close-up, much less. · * Correct:* manages with the converted size and looks at the reduced layer at the screen scale before installing.
- **Expression mouth with ≥ 8 px to 540 in the plane frame.** · *Why:* the "o" of a surprise with 2-3 px did not read. · *Measure:* the height of the mouth in the frame with 540 (the standard `boca_o` with ~38 px texture, gives ~6 px in a medium plane). · * Correct:* Larger layer only for that plane (§3) or the nearest camera.
- **Happy eye arch with ≥ 2,5 px to 540 (≥ 5 px to 1080).** · *Why:* With 1,6 time the eyelid trace the arch gave 1,3-2 px in the mid plane and the eye disappeared. · *Measure:* The arc thickness in the frame to 540. · *Correct:* Arc trace = 2,8 × the eyelid trace (the current generator pattern).

## 5. Eyes and eyelids

- **Use `meio` eyelid only from 3/4, with chin up.** · *Why:* Front it closes ~70% of the eye and read sleep or disdain instead of "mandone". · *Measure:* Face angle against lens (`rosto_ang.py`). · *Corrigir:* Frontward, braveness goes on eyebrow (§6).
- **Happy eye is the `feliz` (points arc down and a half upwards), never the `fechado` of blinking.** · *Why:* the closed curve down and read "sleeping". · *Measure:* the "content" case of `<nome>_conferir.png`. · *Corrige:* `palpebra="feliz"` (index 2).
- **In the happy eye, the cover covers the crease of the inside corner and the arch is a full dash.** · *Why:*The dark crease of the drawing along with the arch read "close eye" of 3/4; the flawed arch of 1-2 px trembles. · *Measure:*The happy eye of 3/4, to 4x. · * Correct:* `"vinco_feliz": [(cx, cy, rx, ry), ...]` on MARKS (repainted ellipses only on `feliz`); the generator already extends the 7 px cover to the side of the nose and draws a circle at each point of the arc.

## 6. Eyebrows

- **Brava with ~20° of spin.** · *Why:*The brave pattern (13°) with the round eye read neutral. · *Measure:*The "bravo" case of the check sheet and the frame to 540. · *Correct:*`"expr_sobr": {"brava": (20, 0.5)}` in the MARKS.
- **Every smile says the eyebrow.** · *Why:* Smile with the eyebrow of the drawing (inside low point) read face. · *Measure:* In every smile frame, is the eyebrow of expression? · *Correction:* Smile with `sobrancelha="contente"` or `"contente_alta"`; proud of the eyebrow raised.
- **The happy is symmetrical, half-uplifted, with the inside tip just up.** · *Why:*The eyebrow of the drawing read brava, and the `surpresa` view of 3/4 read "smart, suspicious". · *Measure:*Front and 3/4, the 540. · * Correct:* `contente = (-5, -0.55)` and the one that rises in the `contente_alta = (-7, -1.05)` decision (generator standards; `expr_sobr` setting).
- **The happy eyebrow erases the glabelle from the drawing.** · *Why:* vertical wrinkles between the eyebrows, with eyes in bow and smile, read "nervous laughter" or "pain". · *Measure:* the case "contains" to 4x. · *Correct:* `"glabela": (cx, cy, rx, ry)` in MARCAS (elipse in texture px, wide enough to cover the texture marks around also); the mesh-drawn glabel is another problem (§10).

## 7. Mouths

`rosto.BOCAS`: 0 is the drawing; `a` and `o` (speak), `sorriso`, `triste`, `riso` (open), `neutra` (right lip), `sorriso_fechado` (point lip up), `sorriso_coberto` (smile with the lip of the drawing capped from below).

- **The mouth comes from the speech and closes at the end of it.** · *Why:* a pose of explaining with the mouth open left the character 40 open-mouthed frames standing: "locked". · *Measure:* in the last 3 frames of each speech the mouth closes and stays closed. · *Corrigir:* `ator.falar(q, dur)` (a, o and closed at the rhythm of syllables: 2-3 open frames, 1-2 closed, and a head wave of 2,5° every two syllables open, which makes the speech read up to the moustache); faceless pose already closes the mouth; with recorded voice, the mouths come out of a lip sync.
- **Every surprise says the mouth.** · *Why:* Only the eyebrow `surpresa` read "worried". · *Measure:* the mouth in the first frames of surprise. · *Correction:* `boca="o"` in these frames, with ≥ 8 px to 540 (§4).
- **Take the "beautiful" of the drawing: `neutra` after surprise, `sorriso_fechado` before laughter.** · *Why:*The mouth of the drawing from corners down pulled every frame without smile to the negative ("examination", "conformed"). · *Measure:*The mouth to 4x: left a reddish ghost of the old arch? · *Fix:* `"labio": (x0, y0, x1, y1)` in the MARCAS (the drawing lip box): the generator finds the rose by color, erases with 9 px off and pulls half fill to the color around (with 4 px left the ghost); the top line of the new lip with ~2 px to 540 (fine, missing).
- **Every mouth that changes the drawing cap his lip underneath.** · *Why:* the smile of teeth did not cover the beak and pink wings appeared under the tips, disappearing and returning to each exchange with laughter. · *Measure:* smile and laughter alternated frame by frame, 4x. · *Correct:* `boca="sorriso_coberto"`; `riso`, `neutra` and `sorriso_fechado` already take the lid when there is `labio`.
- **In laughter, only the dark core grows.** · *Why:* the layer of the entire stretched smile 1,75 once read "showing the tongue". · *Measure:* teeth and dash of the smile of the smile size. · *Correction:* `rosto_expressoes.riso_de_sorriso(camada, k=1.75)`: below the last line of teeth the mouth grows `k` times, the core turns the dark of the mouth and the tongue gets smaller and darker.
- **Symmetric smile.** · *Why:*One defect on one end (cut, failure) with the other rising read "sleeping corner". · *Measure:* the two tips at 4x on all the smile frames. · *Correction:*redo the tip or take out what cuts it (§1, §8, §9).

## 8. Smile under mustache and beard

- **With beard or mustache, draw the smile over the fur.** · *Why:* Under the fur the smile disappeared; the thin trace of the mouth behind the mustache left the final close-up "worn". · *Measure:* The smile to 540 in the close and middle. · * Correct:* the lip of the `sorriso_fechado` just below the mustache (the generator already draws it over) or an open hand-painted smile (§3); the mouths drawn by the function `boca()` of the generator (a, the, smile, sad) pass under the hair (`mascara_pelo`, by the color of `"pelo"` in MARCAS), what serves for speech; full beard asks smile drawn in every character.
- **Draw against the 3D mustache, not against the texture.** · *Why:* the mesh mustache is larger than the drawn: the folds "( )" placed in the texture fell on it (black in black, did not read) or turned pink risk in the medium planes. · *Measure:* in the rendering of each plane, never only in texture. · *Correction:* folds only where they fall on skin, above the silhouette of the mustache; otherwise, outside (`"dobra": None` in `"sorriso_fechado"`): smile reads through the mouth below the mustache.
- **Smile closed under dark mustache: bottom lip ≤ 3 px to 540 on lower headboard without hook.** · *Why:* with 5-6 px the pink half-moon read "mouth open, in the middle of a speech" (the head descending stretches the layer); The hook at the ends read "cut glued" with the head raised. · *Measure:* the lip to 540 in the lower head frame. · *Correct:* in a medium plane (~6,5 px texture per px to 540), `"sorriso_fechado": {"curva": 28, "larg": 1.95, "grosso": 12, "traco": 12, "gancho": 0}`: 18 px lip in the middle (~2,8 px to 540) and 6 px on the tips.

## 9. Freestyle stroke on mouth and face

The character's trait has two sets (`plano_policial.tinta_por_colecao`): `personagem_fora` (contour, 6 px to 100%) and `personagem_dentro` (silhouette, 2,6 px), which skips the faces with the `freestyle_face` attribute.

- **Take the trace from inside the mouth and the mustache faces in front of it, only in the plane.** · *Why:*The contour of the 3D mustache scratched the open mouth drawn and broke the smile. · *Measure:*Every mouth open to 4x. · *Correction:*In the plane engine, `freestyle_face` on faces whose UV "face" falls into the mouth box (u = x/1024, v = 1 − y/1024 from MARKS); `marcar_sem_traco.py` records in the character's `.blend` and forces all plans to remake.
- **Risk in the middle of the face is the mesh amendment: mark without trace.** · *Why:* A risk appears that the drawing does not have, in the middle of the face. · *Measure:* The same frame rendered without Freestyle: if it is missing, it is dash. · *Fix:* `freestyle_face` on the faces of the amendment.
- **Filter the flashing dash spots by length.** · *Why:*black dots appearing and disappearing on the skin. · *Measure:*8 frames followed by close to 100%. · *Correction:*`plano_policial.MIN_COMPRIMENTO` ~8 px to 1080.

## 10. Glabela and wrinkles drawn by knitted or crocheted

- **Check the forehead on the render, 4x and 3/4, not only on the layer.** · *Why:*The smooth forehead of the layer was not enough: the trace and shadow of the mesh drew the glabela again. · *Measure:*A frame from 3/4 to 4x. · *Correction:*the rules below.
- **To smooth the wrinkles of the mesh, change the custom normals.** · *Why:* The shade of the toon follows the custom normals of the mesh generated, which keep the wrinkles; only the stroke has not changed anything. · *Measure:* The shadow step in the region, with the light of the plane. · * Correct:* Laplatian Smooth that stores the volume (20 passes × 1,5) and `normals_split_custom_set` with normal smoothed mesh, mixed by weight; apply once (`modifier_apply`):
  as modifier, the 20 passed each evaluation took the preparation of 1,5 to 24 min. Smooth simple sinks the region and opens black holes.
- **The glabella region shots a single tone.** · *Why:* smoothed and untraced, there is still a star-sawed shadow step, which read "machuchado or scar". · *Measure:* the 4x region in the lightest frame and darkest in the plane. · * Correct:* a normal (the center of the forehead) or a mask that fixes the light tone, with the ellipse of the `glabela` covering the texture marks around.
- **In laughter, keep the eyebrow that rose and remove the glabella from the mesh.** · *Why:*Bear low with the 3D wrinkles, in small size, read "nervous, crying or pain". · *Measure:*The tables of laughter on the sheet to 540. · *Corrige:*`contente_alta` until the end of laughter and the two rules above.

## 11. Face against camera line

- **In a plane of emotion, the face is at the most 20° below the camera line.** · *Why:* the layer is a projection from the front; view from above, the eyebrow raised turns "\/" and read brave, and the smile read open mouth. · *Measure:* `python3 rosto_ang.py <pasta> <ator> q0 q1` (read `pontos.json`, `camera.json` and `quadros.json`) warns the frames with the face > 20° below the camera line. · *Correction:* lower camera, target of the highest look, or the expression at another time of the plane.
- **Check the mouth on the highest head frame and the lowest head frame of each plane.** · *Why:* The head that descends stretches the layer (the lip grows and "speaks"); with the head 20-25° back, the mesh of the mustache broke the smile and the faces below it appeared. · *Measure:* the two extreme frames (column "below the camera line" of the `rosto_ang.py`), the 4x and the 540. · *Correction:* the smile enters with a slightly tilted head; §1, §8 and §9 for the rest.

## 12. Control per frame

`rosto.instalar(malha, esqueleto, nome, lado)` binds the layers to the `controle_rosto` bone (son of the head): `olhar_x` and `olhar_y` (px), `piscar` (≥ 0,5 closes), `palpebra` (0 open, 1 medium, 2 happy), `boca` and `sobrancelha` (position at `rosto.BOCAS` and `rosto.SOBRANCELHAS`). Each layer is alloy/off: there is no half-term between two expressions, and the exchange hides (see blinks in the actuation). Heavy eyelid character shots `"palpebra_neutra": "meio"` in the MARKS.

- **Write the expression on the bone and direct in the material.** · *Why:*In the second character of the scene the Blender marked the invalid driver and the face was frozen in the render (no one blinked, the mouth did not open, the angry eyebrow did not appear). · *Measure:* in render, a frame of "a" next to a closed-mouthed frame, and a blinking frame. · *Correction:* `rosto.pose(ctrl, ...)` (name `pose_nova`, which records in both places, and `revalidar`); never just the driver.
- **Modern expressions do not leave a faceless frame.** · *Why:*In two layers the eyebrow returned to the drawing by 1 frame. · *Measure:*The `rosto` of each frame in the `quadros.json` in the amendments. · * Correct:* the face layer valley from `de` to `ate` inclusive (`movimento.Atuacao.aditivo`): the following starts in the `ate` of the previous.
- **Every function that remakes the plane's performance shots the expression together.** · *Why:* a function that remakes the looks rewrote the script without the eyebrow, and it disappeared from the close-up. · *Measure:* `rosto` of the `quadros.json` after each change. · * Correct:* look and expression written in the same place as the code.

## 13. Conference at 4x and in the size of the blind sheet

- **Check out the 4x all open mouth, all smile under the hair and forehead of 3/4.** · *Why:* the pink "X", the dash of the mustache crossing the teeth, the glabela stain and the ghost of the old lip only appear enlarged. · *Measure:* cutout of the mouth and the enlarged forehead 4 times, in the extreme frames of the plane (§11). · *Correct:* §1, §7-§10.
- **Judge the expression in the frame reduced to 540 px wide.** · *Why:* is the size in which blind reading reads; detail that there is only 1080 (lip, arc, mouth of 2-3 px) does not read or read anything else. · *Measure:* the picture to 540 seen 100%, next to the same frame at 4x. · * Correct:* §4; the feeling that decides is blind reading (action, §10).

## Check before delivering

- [ ] Face made on the texture plated; `<nome>_conferir.png` look (neutral = approved drawing, drawing color).
- [ ] Character seen from behind, from 3/4 from behind and profile (Nuke and neck without chin shadow).
- [ ] Faces outside the projection in front of the mouth transparent or collected, checked on the highest headboard.
- [ ] New layer generated in temporary folder; only new copied PNG; hand painted intact; name at the end of the list.
- [ ] Mouths of expression ≥ 8 px to 540; Happy bow ≥ 2,5 px; Closed smile under mustache with lip ≤ 3 px.
- [ ] Every smile with an expression eyebrow; every surprise with a mouth "o"; the bell of the covered drawing.
- [ ] Moustache or beard: smile over the fur, folds only on skin (in surrender), faces of the mouth without trace in the plane.
- [ ] Glabela smooth in layer and in render (normal of smoothed mesh, single tone), 4x and 3/4.
- [ ] Faceless `rosto_ang.py` > 20° below the camera line in the stretch of emotion.
- [ ] "a" frame, with closed mouth and blinking side by side in the render: the face did not freeze.
- [ ] Each face conferred to 4x and 540; face correction redone in all planes of the character.

## Round glass (Rules 462–537)

From the recreation of 06/12 (glass, ice cream, microwave and *The rivet*) and short *The glass that does not shatter*, whose code is in `exemplos/vidro/` (the `opus_*.py` cited). T = shot, q = frame. Index of all: `regras-indice.md`.

- **484. Regued face from a new front loses what came from the old texture.** · *Why:* the front of the reassembled woodcutter did not have the clear strip of the teeth, and the `boca_sorriso` turned into a dark line of 231 px covered by the beard:
  He started reading seriously. · *Correct:* after governing `rosto/<nome>_*`, compare each mouth and eyebrow of the film with a picture before; smiling beard shots `"sorriso_aberto": True, "sorriso_sobre_pelo": True` in `MARCAS`.
- **491. Heavy eyelid character in the drawing shots `palpebra="aberta"` in every positive expression.** · *Why:* in idea, decision and content, the eyelid of the drawing turns and reads boredom or disdain. · *Correction:*`palpebra="aberta"` in each positive expression of this character.
- **497. Effect attached to the head (drop, tear, star) goes on the skin seen by the camera.** · *Why:* the drop to 10 cm from the center of a head of 30 cm stayed inside it the whole plane. · *Correct:* the place comes from a radius of the camera to the skin, 1 cm in front; the proof is the color of the effect counted in the final table ("appears in the table" do not know of occlusion).
- **498. Small mouth on top of a double chin curve reads smile.** · *Why:* 9 px's "o" with the chin curve below read "smear" in panic and amazement. · *Correct:* In close-up emotion, large open mouth ("a") and camera at eye height.
- **499. Expression name that the character has not fallen silent in the mouth of the drawing.** · *Why:*`boca="sorriso_fechado"` exists in `rosto.BOCAS`, but not in the layers of the character, and the "sure of itself" came out serious. · * Correct:* Check each name against `rosto/<nome>_camadas.json` before writing the act.
