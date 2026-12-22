# Assembly and sound: rules measured

What it's for: join the rendered groups in a vertical video 1080×1920 to 24 q/s, with frame finishing, caption, cards, transitions, sound and loudness, and mount the preview. Read before writing the timeline (shots, subtitles and sounds of each group), before each assembly and when the previous look amateur in the passage, caption or sound. Moldes in `kit/blender/`: `testes_montar.py` (reference style: fillet, blur, whip, shine, grain, yellow caption) and `levi_montar.py` (long film: place card, End black, fixed gain). Camera and light: `camera-e-luz.md`.

## 1. Time and rhythm line

- **M1. Write the timeline per group in group frames.** · *Why:* Each scene is prepared and rendered alone; count global frames by hand misalign caption and sound when a group changes size. · *Measure:* the assembly calculates the global start of each group (`levi_montar.linha_do_tempo`) and gives the speed of the subtitles (`conferir_legendas`). · *Correction:* by group, `n`, `uso` (the part that enters the film; before it is the wrap: who is already walking, the port that has already opened), `tomadas` (name, a, b, k), `legendas` ((a, b, text)), `sons` (type, a[, b])), `borrao` {q: px}, `desfoque` ((a, b, mode, radius)) and `cartelas` (model `testes_linha.py`).
- **M2. Cut at the pace of reference.** · *Why:* Long and still plane wears out; short plane without reason seems error. · *Measure:* 38 planes in 85 s: median 1,5 s, mean 2,3 s; 10% below 0,35 s (reaction, flash) and 10% above 5 s (moving camera that reveals); a new action every ~1 s; movement in ≥ 95% of the frames. · *Correct:* divide the long plane into shots; short plane only for reaction or revelation.
- **M3. Each prayer has a plan that shows it.** · *Why:* narration without image stays in the air. · *Measure:* ~3,5 words per second with breath (10 s 20-22 words; 60 s 200); each prayer with subject, expression, action and camera movement. · * Correct:* rewrite the phrase that you cannot play; phrase without an image of your own wins at least one sound.
- **M4. Open already with moving image.** · *Why:* half a second black at the beginning "seems not to carry" on the feed; look that starts on the 0 frame gives a head tick. · *Measure:* the first picture has image and someone already moves. · *Fix:*Budge before `uso`; the first look begins before the 0 frame.
- **M5. What needs to be read gains clean time before cutting.** · *Why:*Seal, sign or revealed object that disappears in the cut does not read. · *Measure:* result to read ~10 clean frames before cutting; revealed ~20 frames alone, counted from the last end of the hand outside the frame. · *Fix:* start the action sooner or cut later; the action of a shot shots place inside it and the gesture begins after the cut that shows it.

## 2. Order of effects by frame

Always in this order (`testes_montar.legendar`), on the raw table of each group:

1. **Filet** on the edge of the light spot: `filete(arr, luz)`, by the `luz/lNNN.png`; color mask (224, 96, 62), 5 px to 1080, force 0,85; does not paint over stroke.
2. **Deep focus**: `desfoque(arr, mascara, modo, raio)`; "bottom" dilates the 7 px mask and blurs out of it without leaking the color of the one in front; "front" dilates 13 px and spreads over the background.
3. **Chip's horn**: `borrao_vertical(arr, px)`, a continuous filter (`cv2.blur(arr, (1, n))`).
4. **Brightness** of the lights: `brilho(arr, limiar=0.78, raio=40, forca=0.35)`, by luminance, added in screen mode.
5. **Tone of the hour**, if there is (stun: blue drops to 26%, red rises 5%, 10% of orange above; `levi_montar._entardecer`, in smooth ramp).
6. **Gran**: `grao(arr, q, sigma=3.0)`, seed by the overall number of the table.
7. **Legenda and cartelas**, last.

- **M6. Do not change the order.** · *Why:* the fillet needs the mask aligned to the raw frame; brightness before blurting blurs twice; grain over the subtitle dirty the letter. · *Measure:* a frame of each blur mode and one of the whip, the 100%. · * Correct:* Remount the entire assembly in the order above.
- **M7. Mask of the same preparation and the same size as the frame.** · *Why:*Old or other size mask displaces the fillet and focus. · *Measure:*Size equal to the frame (the light size resizes with `INTER_NEAREST`); the `mascara` render only covers the frames of the `desfoque` tracks. · *Fix:*prepared again, re render the masks (`mascara 0:N 100` and `luz 0:N 100` on the same engine).

## 3

- **M8. Legend in the style of reference.** · *Why:*is the one that most denounces another style (dark box and common letter were the biggest difference pointed out by the judge). · *Measure:* side by side with a subtitled frame of reference. · *Correction:*`testes_montar.legenda`: Future Bold (`Futura.ttc`, 2 index: geometric, "a" of a floor), high box of ~45 px to 1080 (body 0,037 × frame height), yellow (214, 190, 20), dark contour (26, 20, 10) of ~4 px, hard shadow without blur (18, 14, 8) of ~4-5 px down and to the right, letters to -3% of the body, space between words of 0,22 of the body, centered on 80% of the height (the yellow reference goes from 79% to 82%), width to 86%, entering from 92% to 100% of the size in the 2 first frames.
- **M9. 2 to 4 words at a time, at the pace of speech, up to 17 characters per second.** · *Why:*whole phrase on the screen turns read and shots the eye off the scene. · *Measure:* ~1 s per piece (just caption: ~1,1 s); `len(texto) / segundos` ≤ 17 (the assembly warns "quick leg". · * Correct:* Divide the phrase; too long a phrase becomes two subtitles divided by the number of letters (16-17 c/s in each).
- **M10. Balanced break and switch in the cut.** · *Why:* Word alone in the 2nd line and caption that exchanges 3 frames after cutting seem careless. · *Measure:* Change in the frame of the cut (±2) or ≥ 8 frames of it. · *Fix:* `\n` force to break; When the 17 c/s fight with the cut, change the division of the sentence, do not cut it.
- **M11. Never on face, gesture or what one reads.** · *Why:* the caption has covered the mouth and object of the action. · *Measure:* the track (74-84% of the height in the reference style) designed on every camera (`camera-e-luz.md`, C19) and drawn above the check preview. · * Correct:* changes the camera, not the caption; caption on top only when below there is what to read (selve, card).
- **M12. If the platform interface covers the bottom, use the 66% box, always in the same place.** · *Why:* Name, description and buttons cover the bottom third on the mobile phone. · *Measure:* 63-69% range (one line), 61-71% (two), 59-73% (three). · *Correct:* Translucent dark box (14, 10, 14, alpha ~118) with center to 66% of height and 47% of width (the buttons are left on the right), width to 76%, light text with thin outline (`levi_montar.legendar`).
- **M13. Only what the check confirmed is entered in the caption.** · *Why:* the caption is the narration: error actually gets written on the screen. · *Correction:* account of the character itself goes with "accounted for"; no trademark.

## 4. Married transitions

- **M14. Between places and times, camera whip with blur; never flash or fade.** · *Why:*The reference has neither flash nor fade (the hot flash at night pass to morning was flunked). · *Measure:*4 frames coming out and 4 entering. · *Fix:* `_chicote(cams, a, b, graus)` rises the 3 → 8 → 16 → 26° at the end of the plane and descends 26 → 16 → 8 → 3° at the beginning of the following; `borrao` 12 → 34 → 70 → 110 px and back in a filter only (12 copies add up step); blow of ~0,35 s with the filter rising, to -20 dB; final turn at ~25° (more than that passes from the sky). Alternative: focus change.
- **M15. Inside the scene, case the cut: the same sound, same gesture, same color.** · *Why:* dry cut for no reason breaks history. · *Measure:* in the first frame of use, same size (±25%) and same place (±8%) (`camera-e-luz.md`, C28); the color of what is repeated measured on both sides. · *Correct:* cut in action (the gesture starts in one plane and ends in the other); the environment crosses the cut in 3 frames.
- **M16. Nothing disappears, poses or jumps in the cut.** · *Why:* object that disappears and poses that pops in the first frame read continuity error. · *Measure:* the last frame of each plane next to the first of the following. · * Correct:* the next plane opens with the object in hand (or it was dropped before, in sight); the first frame already shows the ready pose and the action starts slowly (≥ 8 q); character only disappears after leaving the frame or at the cut; long walk turns ellipse in the cut (the root jumps in the first frame of the next plane).
- **M17. Clear that belongs to the scene (light, spark) has the peak in the first frame of the next plane.** · *Why:* outside the cut it reads light defect. · *Fix:*Mix with cream (255, 251, 236) in 0,35 → 0,75 → 0,9 (in cut) → 0,55 → 0,2.

## 5. Cartels

- **M18. Top-up box, only on standstill scenario.** · *Why:* Written on a sign that still goes down, the two read together. · *Measure:* ≥ 5% of any sign, with the set already stopped. · *Correct:* the ~11% of the height, serifada bold, cream (244, 232, 205) with dark contour and a filet (224, 96, 62) below; it enters and exits in 8 frames.
- **M19. Final Cartel on black, with chord.** · *Why:* The last plane needs breathing; text over the scene competes with it. · *Fix:* ~72 frames (3 s) in black; name the 47% and dates to 52,5% of the height; enters after 8 frames, in 12, and exits in the last 10; The final chord sounds on the first black board.

## 6

- **M20. Voice recorded by the author, or only caption; TTS only if he wants to.** · *Why:* the voice leads the feeling; exchange it for TTS without combining changes the film. · *Correction:* Without the recorded voice, the narration goes in legend and the sound is of effects and environment.
- **M21. An effect per event, only where the image shows the action.** · *Why:*No sound on the screen confuses;No sound action disappears. · *Measure:*~8 effects on each 10 s, all below the voice, each on the impact frame (the beat touches the sound frame, ≤ 3 mm). · * Correct:* source synthesized effects (`som.py`: `Mixagem(dur).por(t, som, ganho_db)`, `baque`, `toc`, `moeda`, `whoosh`, `rangido`, `sininho`, `passaros`, `sala`, `cidade`; mono, 48 kHz) or the author's recorded database:
  Blow on the whip, hit the impact, bell on the revelation, wake up short in the fright.
- **M22. I pass only when the root walks.** · *Why:* Spinning step in place with step sound reads someone walking still. · *Measure:* Switching the support foot with the root to > 1,2 cm per frame (`levi_montar.passos_do_grupo`, by `quadros.json`). · *Correct:* Step to -27 dB, only in these frames.
- **M23. Low-room tone without bass.** · *Why:* without voice, the high-room tone turns into a snoring that swallows the effects. · *Measure:* high-pass on 120 Hz. · *Correct:* -31 dB per place, with 3 cross-section frames.
- **M24. Discreet trail, below the voice; it can stop.** · *Why:* High track competes with the narration; the joke gets dry when the track stops. · *Correct:* Track from below; stop at dry time and return under the last sentence or in the card.
- **M25. The beat must read without sound.** · *Why:* on the mute cell phone, and on the blind reading sheet, the beat disappears. · *Correct:* an object reacts to the blow (jumps with the shadow stopped, slopes 6-10°, slides ~3 mm) and something moves next to the hand (the corner of the paper rises).

Starting levels in `Mixagem` (dB, 0,9 peak normalized sounds):

| sound | dB |
|---|---|
| strong beat (hammer, stamp, lever) | - 12 to - 14 |
| revelation (sink, glow), final chord, tapa | - 15 to - 16 |
| medium impact (slap ice, spinning coin) | - 18 to - 19 |
| whip blow, light touch, paper, cloth, feather | - 20 to - 24 |
| steps | -27 |
| environment (street, birds, crickets, buzzing, machines, living room) | - 27 to - 33 |

## 7. Loudness

- **M26. With narration: -14 LUFS integrated and peak ≤ -1,5 dBTP.** · *Why:* is the reference volume of the platforms; lower goes on feed. · *Measure:* 1st pass `loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json`. · *Fix:* 2nd pass with `measured_I`, `measured_TP`, `measured_LRA`, `measured_thresh`, `offset` and `linear=true`; check out `"normalization_type" : "linear"` in JSON.
- **M27. No voice: fixed gain, never loudnorm in dynamic mode.** · *Why:* in dynamic mode the bottom rises and descends alone (the environment rose in the opening and lowering 5s); forcing -14 without voice raises the tone of the room until it turns snoring. · *Measure:* the true peak before. · * Correct:* `acompressor=threshold=-22dB:ratio=3.5:attack=4:release=150`, then `alimiter=limit=<L>:attack=1:release=60:level=disabled` with L = 10^((peak − 6)/20) (without `level=disabled` the limiter renormalizes and undoes the limit) and `volume=` up to -2,0 dBTP on PCM (the AAC rises ~0,5 dB and exits ~-1,5): flat, ~-18 LUFS (`levi_montar.normalizar_e_juntar`).
- **M28. Videos from the same series come out in the same LUFS.** · *Why:* adjust only by peak left two tests in -23,5 and -20,9 LUFS. · *Measure:* on output, not in WAV: `ffmpeg -hide_banner -i final.mp4 -af loudnorm=print_format=json -f null -` (`input_i`, `input_tp`). · * Correct:* Voiceless, two-step loudnorm with `linear=true` (-16 LUFS and -1,5 dBTP in 10 s tests) only if the 2nd says `linear`; if you say `dynamic`, return to fixed gain and deepen the limiter.

## 8. Previous and final rendering

- **M29. Previous to 50%; surrender to 100% only after the "may".** · *Why:* Full rendering costs ~4× and most problems already appear in the previous. · *Measure:* Quick conference with 6-10 frames to 40% and the caption track drawn over (`SAIDA_RENDER=<pasta>` not to overwrite). · *Correction:* `render a:b 50` for the preview; `render a:b 100` with the masks for the final.
- **M30. Trace and effects scale with size: the preview is the same reduced design.** · *Why:* fixed px dash came out in half in full render (3 px instead of 6). · *Measure:* 3-4 px contour in advance of 50% and 6-8 px to 100%. · *Correction:* `CB.P.PCT = PCT` in engine; Mount rays and thicknesses written "the 1080" and multiplied by width/1080.
- **M31. Render in parallel pieces; masks only where you need them.** · *Why:*A process only leaves the machine idle; mask in every frame is waste. · * Correct:* `bash render_cena.sh <motor.py> <grupo> <n_quadros> 4` (prepared 100% with the check and rendered 4 pieces); then `mascara 0:N 100` and `luz 0:N 100` from the same engine.
- **M32. New version in new folder; remake what came before a common correction.** · *Why:* render over the folder that a reviewer reads mix versions; frame made before changing the hand, face or dash is from another character. · *Fix:*folders per version; redo the affected groups (`revisao.md`, R10-R11).

## 9. Previa in mp4 with ffmpeg

```bash
# numbered tables (all groups in order, overall numbering) -> H.264 to 24 q/s
ffmpeg -y -framerate 24 -i montagem/q%04d.png -c:v libx264 -pix_fmt yuv420p -crf 21 -preset slow -tune grain sem_som.mp4
# below without recompressing the video (<L> and <G> out of measure, M27)
ffmpeg -y -i sem_som.mp4 -i som.wav -c:v copy \
  -af "acompressor=threshold=-22dB:ratio=3.5:attack=4:release=150,alimiter=limit=<L>:attack=1:release=60:level=disabled,volume=<G>dB" \
  -ar 48000 -c:a aac -b:a 192k -shortest final.mp4
# prior to 50% to send or review
ffmpeg -y -i final.mp4 -vf scale=540:960:flags=lanczos -c:v libx264 -crf 23 -pix_fmt yuv420p -c:a copy previa_50.mp4
# loudness and peak output
ffmpeg -hide_banner -i final.mp4 -af loudnorm=print_format=json -f null - 2>&1 | grep -E '"input_(i|tp)"'
```

- `-pix_fmt yuv420p` always: from PNG, libx264 comes out at 4:4:4 and many phones do not play.
- `-crf 21` with grain (`-crf 17` with grain gave ~60 MB in 10 s); grainless, `-crf 18`.
- A single frame sequence and a code. mp4 per plane only join with `ffmpeg -f concat -safe 0 -i lista.txt -c copy` when all have the same parameters.
- Record WAV with the exact video duration (`Mixagem.salvar(wav, dur)`); `-shortest` ends at the end of the shortest.

## Check before delivering

- [ ] Time line per group (`uso`, takes, subtitles, sounds, blur, blur); median plans of ~1,5 s.
- [ ] Effects on the order fillet → blur → blur → brightness → tone → grain → caption; masks of the same preparation.
- [ ] Future Yellow Bold with Hard Shadow, 2-4 words, ≤ 17 c/s, cut switch (±2) or ≥ 8 frames.
- [ ] No caption on face, mouth, gesture or text of scene (track projected on every camera).
- [ ] Place or time passes by whip (4 + 4 frames, continuous blur, blow); no flash or fade.
- Nothing disappears, poses or jumps in the cut; married cuts measured in the first frame.
- [ ] A visible sound per action, in the frame of impact; I pass only with the root walking; room tone without serious.
- [ ] No TTS, unless the author asks; recorded narration or just caption.
- [ ] Loudness measured at output: -14 LUFS with voice; no voice, flat fixed gain; peak ≤ -1,5 dBTP.
- [ ] Opens with moving image; final card over black, with chord.
- [ ] Previed 50% checked before rendering 100%; 6-8 px contour in the final frame.
- [ ] mp4 in H.264 `yuv420p`, 1080×1920, 24 q/s, AAC 48 kHz.

## Round glass (Rules 462–537)

From the recreation of 06/12 (glass, ice cream, microwave and *The rivet*) and short *The glass that does not shatter*, whose code is in `exemplos/vidro/` (the `opus_*.py` cited). T = shot, q = frame. Index of all: `regras-indice.md`.

- **467. Caption with the jump cannot change layout.** · *Why:* "In 1947, the first oven" fit in a line to 92% and broke in two to 100%, and jumped in the 258-260 frames. · *Fixing:* Divide into pieces that fit in a row in full size.
- **480. The true peak is measured in the final file after AAC.** · *Why:*The tingling of coins to −33 dB has passed from the ceiling (−1,3 dBTP) after encoding, with the loudnorm in −1,5. · *Corriging:*Acute transient (currency, glass, Bell) enters a lower 4 dB (currency to −37); always measure with `ebur128=peak=true` in mp4 ready.
- **481. Legend does not pass in the hands that count the action.** · *Why:*In Frank's close-up laughing with the hat in both hands, the caption the 0,80 covered the tips of the fingers (the span between the hands was narrower than the phrase). · * Correct:* Measure the high of hands along the plane and place the `leg_y` above them and below the chin (in the case, 0,67).
