# Standard 3 prompt — clear a frame clipping (when recreating from a video frame)

Only when the entry of Tripo is a video frame (legend, full background, people behind). For new cast do not need (the sheet already comes in smooth background). Used in 28/11 in the reference characters (study; not publish).

**Model:**`nano_banana_2_1`, `resolution` "2k", `aspect_ratio` in character format (2:3, 4:5).
```text
Edit this frame from a hand-inked 2D cel animation. Keep the [personagem] exactly as drawn: same face, [cabelo],
[roupa com cores], the same pose [descrever], the same black ink lines and flat colors. Remove everything else: the
[legenda amarela], the [quem estiver atrás], the door, the walls, the floor and the light patches. Put him alone,
standing, on a plain flat light-gray background. Show his complete figure from the top of [cabeça] to [pés],
centered, nothing cropped. No text, no shadows on the background.
```
Without cleaning, Tripo pastes the caption into the texture and background in the model.
