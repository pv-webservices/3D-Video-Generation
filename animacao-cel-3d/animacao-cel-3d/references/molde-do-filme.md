# The cast of the film: how to write a new story

The `exemplos/vidro/` example is an entire movie written in this template, with 2 scenes of 360 frames, 14 taken and 2 characters. To make yours, copy the `opus_*` files, change the names and rewrite scene by scene. This guide shows what goes on in each file and the example pieces that are worth to any story.

## 1. Files

| Example file | your | What's wrong with you? |
|---|---|---|
| `opus_linha.py` | `<filme>_linha.py` | scenes, shots, subtitles, sounds and finishing by frame |
| `opus_cenario.py` | `<filme>_cenario.py` | the place, built by code, with the marks on the ground |
| `opus_objetos.py` | `<filme>_objetos.py` | the scene objects (two tones, dash, pivot where the hand grabs) |
| `opus_filme.py` | `<filme>_filme.py` | the engine: staging, camera, objects per frame, measurements and render |
| `opus_montar.py` | `<filme>_montar.py` | join the scenes, apply the finish and mix the sound |
| `opus_render.sh` | equal | the rendering of a scene in 4 Parallel Blenders |
| `opus_previa.py` | equal | the scenario with the characters stopped in the brands (the gate of the 5 phase) |

The characters register in `blender/elenco.json`: `{"edouard": ["base_anim/edouard.blend", 1.82]}`. The example uses the names `opus_edouard` and `opus_henri`, which are already in `personagem.py`.

## 2. The line (`<filme>_linha.py`)

```python
FILME = {"grupos": ["cena1", "cena2"], "titulo": "..."}
GRUPOS = {
    "cena1": {
        "n": 360,                                    # Scene frames (24 q/s)
        "cenario": ("laboratorio", {"hora": "tarde"}),  # function of <film>_cenario.py and arguments
        "tomadas": [("T1 geral: ele anota e esbarra no frasco", 0, 56, 1), ...],   # (name, even number)
        "legendas": [(0, 24, "Um dia, Bénédictus"), ...],                          # (from, up to, text)
        "sons": [("sala", 0, 360), ("esbarra", 38), ...],                          # (type, table) or (type, up to)
        "borrao": {354: 16, 355: 42, ...},           # px of whip blur per frame (the passage to the next scene)
        "desfoque": [(56, 84, "fundo", 14), ...],    # (from, until, mode, radius in px to 1080): wears masks
        "feixes": [(0, 56, 0.13), ...],              # 2D sun rays in dust: (from, up to, force 0..0,2)
    },
}
```

Line rules: one action per shot; 1,5 to 4 s takes; each caption fits in the shot in which it appears; the sounds fall into the contact frame (stitch, grab, landing, blow), measured in preparation, not kicked.

## 3. The scenario (`<filme>_cenario.py`)

Each scenario is a `nome(cena, pct, **kw)` function that returns `(col, pers, cam, info)`:
- `col` is the collection of the scenario and `pers` is the collection of the characters. The ink (the trace of Freestyle) treats the two different ways.
- `cam` is the camera.
- `info` brings the `marcas` (where each character stays, the height of the bench...) and the `limites` (walls, so the camera does not cross).

The example has a peach sunlight entering through a 3×3 window, in a blue environment with `tarde` and `dourada` variants. Test with `opus_previa.py` before writing any movement.

## 4. Objects (`<filme>_objetos.py`)

- Each object has two shades (light and shadow) and dash.
- The object has a pivot in the place where the hand grabs (the bottle neck, the hole of the hammer handle).
- The object that matters in the shot is the "hero". It shots the thick outline of the character (6 px; `_tinta_heroi`).
- `OO.mostrar(obj, sim)` turns the object on and off by frame, and `OO.virar_para` points an object to a point.
- (1.1) Rigid object (glass, tool, bottle, box) model on Sculta, by text, and enters with `objeto_glb.importar(...)` already on the plate of the house: `objetos-com-sculta.md` and the `exemplos/objetos_sculta/` example (rule 542). The handle pivot remains a void of yours, son of the father `importar` returns.

## 5. The engine (`<filme>_filme.py`)

Each scene is an entry in `ESPEC`:

```python
ESPEC = {"cena1": {"elenco": ["edouard"], "objetos": cena1_objetos, "roteiro": cena1_roteiro,
                   "camera": cena1_camera, "por_quadro": cena1_por_quadro, "foco": cena1_foco,
                   "heroi": cena1_heroi, "medir": cena1_medir, "pre_medir": _medidas_cena1}}
```

### script(cmv, ctx): the staging
1. **Record the key poses** with the whole body: no "stopped" in the middle of an arm action.
   - `PGd.registrar(nome, juntas=..., maos={"E": {"pega": "aberta"}}, alcance={"E": {"local": [...]}})`
   - `PGd.registrar_ponto(pers, marca, rumo, nome, "D", ponto, pega="pinca")` puts his hand at a point in the world.
   - `PGd.registrar_duas_pincas(...)` holds an object by both edges.
   - `PGd.registrar_agachado(...)` squats, with the root going down.
   - The grips are named `pinca`, `punho`, `cilindro`, `apoio`, `aponta`, `aberta`, `relaxada`.
2. **Put the actors in the marks:** `ae = cmv.ator(pers, marca, rumo=0.0)`.
3. **Write the keys:** `ae.chave(q, "pose", dur=12)`. In contacts use `antecipa=False, mola=False, atraso=False` (rule 515). An arm that rises more than 25° anticipates by default.
4. **Stop breathing and weight change in contacts:** `ae.sem_vida(de, ate)`. Without this, the hand slips from 2 to 7 cm and the object jumps (rule 370).
5. **Look:** `ae.olhar(q, alvo, cruza=8, tronco=True)`. The target may be another actor, a point or function of the frame (the moving object).
6. **Face:** `expressao(ae, q, ate=..., sobrancelha="contente", boca="sorriso", palpebra="aberta", olhar=(0, 14))`. Use only the layer names that the character has (`rosto/<nome>_camadas.json`). A name that does not exist falls into the mouth of the drawing (rule 498).
7. **Walking and turning:**`ae.andar_ate(...)` and `ae.virar(q, rumo, quadros=14)`.

### pre_medir(ctx, frames): seats exit poses
After the first step, measure where the hand actually came and place the object there: where it bumps, picks, lands. The engine prepares again with these places. That's what makes the object follow the hand, instead of the hand running behind the object.

### camera(cmv, frames, at, ctx): one camera per shot, measured
- `pl = CP.Plano(cmv, quadros, limites=...)` and `pl.tomada(a, b, "unico"|"dois", [atores], tamanho="close", lente=...)` record what the check must measure (head cut, edge, axis).
- `CV.trilha(cams, a, b, [pos0, pos1], [olha0, olha1], lente=..., lente_fim=...)` makes the camera walk inside the shot:
  She never stands still.
- `CV.balanco(cams, 0, N, graus=0.3, cm=1.0)` gives the camera light swing in hand.
- `_tremor(cams, q_golpe, q_golpe + 8)` is the tremor of impact, and `_chicote(cams, a, b, graus)` is the passage to the next scene.
- For close-ups, aim from the measured head: `_cabeca(ctx, nome, q)` and `_frente(ctx, nome, q)`.
- **Insert on the same side of the axis of the previous plane** (rule 508). Changed camera or lens? Check again the contacts near the camera and who enters the edge (rules 509, 511, 516).

### por_quadro(q, ctx, at): what changes in each frame
- Object in hand: the matrix comes from the bone of the hand (`PGd.osso_mundo`, `PGd.pinca_mundo`, `PGd.furo_punho`), never from an animation apart.
- Broken, stars and drops appear per frame (`hide_render`).
- Who would enter the edge of an insert comes out of the render in that stretch. `visible_camera = False` is not enough, because the trace draws the outline.
- The shadow flag (a plane that only makes shade) connects only to the insert that needs it (rule 531).

### focus, hero, measure
- `foco(q, ctx)`: the sharp objects of that frame (the blur mask).
- `heroi(ctx)`: objects that carry the thick outline.
- `medir(ctx, at)`: prints the `[medir]` lines (skin inside the object, hand to target distance, cable angle). Use `_pele_dentro(malha, obj)` to count the vertices of the skin inside an object box.

## 6. Modes

```bash
blender --factory-startup -b -P <filme>_filme.py -- <cena> preparar 40      # poses, camera, measurements and conference
blender --factory-startup -b -P <filme>_filme.py -- <cena> render 0:120 40  # frames (or "40,80,120")
blender --factory-startup -b -P <filme>_filme.py -- <cena> mascara 0:360 40 # blur masks (only the tracks)
blender --factory-startup -b -P <filme>_filme.py -- <cena> luz 0:360 40     # where the sun hits (the fillet on the edge)
```

Example debugging variables:
- `SEM_REVISAO=1` prepares without the long conference.
- `SO_POSES=1` prints the angles of the arms of each key.
- `CAM_FIXA="x,y,z;x,y,z;lente"` fixes a camera to test.
- `SAIDA_RENDER=<pasta>` renders out of the movie folder.
- `POLEGAR_TESTE="f,l,g;f;f"` only changes the thumb, to compare candidates in the plan itself.
- `ANIM_NOVA=1` (only in the example of glass): connects the long chemical transition, the exact spring accompaniment and the skipless pass, which the example leaves off to play the 1.0 film.

In your film, the three are already connected to `movimento.py` (`MV.TRANSICAO = "quintica"`, `MV.ACOMPANHAMENTO = True`, `MV.SEM_PULO = True`; 538–541 and 546–548 rules in `atuacao-e-olhar.md`). Turn off one of them just to compare, and never in the middle of a movie: the same key gives another move.

## 7. Parts of the example that are worth to any story

| part (in `opus_filme.py`) | Why? |
|---|---|
| `_golpe_nivelado` | cable tool that matches the level cable: an optimizer of the 7 arm angles that aim the tool face at the target, with the cable lying and the handle above a height (rule 510) |
| `_troca_braco` | Combine one arm’s action with a different action for the other arm in a single key pose. |
| `_polegar_no_cabo` | the thumb lying under the handle: the only one who read "closed fist" seeing behind the back of the hand (rules 518, 522) |
| `_tremor`, `_chicote` | the tremor of impact and the whipping between scenes |
| `_pele_dentro` | counts the skin inside an object, the measure of every hand that touches something |
| `_cabeca`, `_frente` | Close-up sight from the measured head |
| `opus_bancada_polegar.py` | the bench: test a grip outside the scene, with the hand alone |

## 8. Mounting (`<filme>_montar.py`)

She uses the `testes_montar.py` pieces:
- the caption Future Yellow Bold with contour, hard shadow and a jump, the 80% of height;
- the depth blur by the mask;
- The smudge of the whip, the fillet on the edge of light, the brightness of lights and the grain.

The example adds the 2D light beams and the sounds of the story, synthesized in `som.py`, without sound bank or voice. The mixing comes out in −16 LUFS and −1,5 dBTP. The output is in `../video/`.

## 9. The path of a new scene, in order

1. Write the plugs on the line.
2. Set the scene and run the preview with the characters on the brands.
3. Register poses and keys, and turn `SEM_REVISAO=1 ... preparar`. Read `[medir]` and `AVISO`, and pass the smoothness rule: `python3 medir_suavidade.py render_tripo/<pasta>/<cena>/quadros.json`. Out of contact, the goal is zero jump and zero shake; I may be able to jump in contact on purpose, but there's got to be a written motive.
4. Write `pre_medir` and place the objects in the measured places. Prepare again.
5. Make the cameras. Render 3 to 5 test frames with `SAIDA_RENDER`.
6. Turn the complete preparation (with the check) and surrender it to 40–50%.
7. Pass through the four gates (`references/revisao.md`), correct, register the rules and repeat.
