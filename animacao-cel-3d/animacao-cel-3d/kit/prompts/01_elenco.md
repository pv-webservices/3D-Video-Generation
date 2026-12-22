# 1 standard prompt — reference style cast sheet

**When to use it.** Create a fresh cast for every story. Avoid living people and characters from the reference or other channels. Put the whole cast on one sheet to maintain a consistent style.

**Model and parameters (Higgsfield):**`seedream_5_5`, `aspect_ratio` "16:9" (up to 4 characters) or "21:9" (5-6), `resolution` "2k", `count` 2 (choose best), `use_unlim` false. Low cost (few credits).

**STYLE References (always reference clippings, never our result):** `medias` with `role: "image_references"`:
| media_id (Higgsfield) | local file | What is it? |
|---|---|---|
| `2c44cefe-4018-4ad0-97d0-8a9a9fe31df4` | `../../referencias/recortes/menino_frente.png` | the reference boy, clean, front |
| `b4262790-1860-47d8-8d44-972644a4b67c` | `../../referencias/recortes/policial_frente.png` | the reference officer, clean |
| `636eb4b4-d44a-40f6-bd0b-362f2f56e514` | `../../referencias/recortes/diretor_frente.png` | the Director of the reference, clean |
If an id is no longer valid, re-up the local file (`media_upload` → PUT → `media_confirm`).

**Prompt (English; fill brackets; no real mark, no "Disney"/"Pixar"):**
```text
Character lineup sheet: [N] new characters standing side by side on the same ground line, full body head to toe,
front view, relaxed natural standing pose, hands visible, arms slightly away from the body, plain light gray
background, no text. Exactly the same 2D illustration style as the reference images: thick clean dark outline,
thin tapered inner lines only on folds, flat colors with almost no shading, pink skin with small orange-red blush
dots on cheeks and nose, stubble drawn as short strokes, small eyes with heavy upper eyelids, chunky simplified
anatomical masses, big expressive hands, desaturated colors. Oversized, slightly uneven heads with the small
features crowded toward the middle of the face. From left to right: (1) [idade, época, corpo, rosto, cabelo, UM
traço de memória, roupa com cores]; (2) [...]; ... All [N] clearly different in silhouette, height and color.
```
**How to write each character:** silhouette different from all (height, width, shape), a trace of memory (swinging ears, nose that enters the board before, high coke, thick glasses), clothing of the time with A accent color per character, and the colors designed for the blue environment of the ruler (hot or green accents, little brown).

**Examples that worked:** Levi (six, 29/11, approved by the author) and tests (four, 04/12):
`../../testes/elenco/folha_elenco_a.png`. Then: crop each (`../../testes/elenco/corte_*.png`, auto-cut by gray background: see `../workflow.md`, 2 step).
