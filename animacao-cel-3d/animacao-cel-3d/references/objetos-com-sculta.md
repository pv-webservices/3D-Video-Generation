# Scene objects with Sculta

For this project's Three.js scenes, use [the local workflow](three-js-animation.md) and the project Sculta skill. The following integration is for the original Blender kit.

The Blender continues to make the character, scene and render it. What comes out of it is the modeling of the **hard scene objects** (glass, tool, bottle, box, simple mobile): instead of stacking cylinders by code, they are described in few lines of text in the Sculta, they come out as `.glb` watertight and enter the Blender already in the style of the house (`kit/blender/objeto_glb.py`). Example ready: `exemplos/objetos_sculta/` (three glass objects, side by side with the same made in Blender).

## What is and what is not

**Sculta** (formerly called Form, of `wrong-nebula/sculta` in GitHub, GPL-3.0 license) is a pure, unscreened, 3D modeling engine for AI agents: a "cano" language (`box(...) | bevel(...) | cut(...)`), a command line, a MCP server and a 1,6 MB (`sculta-3d`) npm package. It replaces the "headless" Blender only in modeling, booleans and studio preview.

He does not make** character, rig, animation, skin stoned or trace. The same author has the **BoneDry** (rig and procedural animation) and **Jolteon** (physical yield). The two were evaluated in 10/12/2026 and were left out:
- are not in npm: they need the Rust installed and to compile GitHub code;
- The Joltoon render is PBR: it does not have the hard edge of the cell or the paint contour;
- BoneDry's rig is his, procedural: it doesn't read our characters with their face in layers.

BoneDry's ideas that served as code in our kit (the exact spring and the chemical inertia, in `kit/blender/mola_exata.py`; see `atuacao-e-olhar.md`, rules 538–541 and 546–548).

## Install (once)

You only need the Node 18 or newer. The version is fixed (the project is new and changes every day):

```bash
npx -y sculta-3d@0.4.6 spec          # the language reference (~110 words)
```

To not depend on the network, download the package in a folder of its own, check the sum and run `bin` with Node. The package has no installation script or dependency:

```bash
mkdir -p ~/ferramentas/sculta && cd ~/ferramentas/sculta
curl -sSfo pkg.tgz https://registry.npmjs.org/sculta-3d/-/sculta-3d-0.4.6.tgz
openssl dgst -sha512 -binary pkg.tgz | base64      # must match with registry dist.integrity
tar xzf pkg.tgz && node package/bin/sculta.mjs spec
```

The project README suggests that you paste a command into the agent that downloads and runs an installation script. Do not rotate: install only by the checked package.

## From text to film

1. **Write the object** on a `.sculta` in meters with Z up. Each part with a short name material (`mat("vidro", ...)`, `mat("rolha", ...)`): that name is the key to the colors in Blender.
   ```
   units("m")
   vidro = revolve([(0,0),(0.026,0),(0.026,0.070),(0.018,0.084),(0.011,0.091),(0.011,0.102),(0,0.102)], segs=48) | mat("vidro", color=(0.66,0.38,0.16), alpha=0.78) | smooth(40)
   rolha = cone(0.0115, 0.0132, 0.018, z0=0.099) | bevel(top_rim, 0.002) | mat("rolha", color=(0.35,0.29,0.31))
   ```
2. **Genide `.glb` and the previous four views**, and look at the preview before going to Blender (0,1–0,2 s per object):
   ```bash
   npx -y sculta-3d@0.4.6 eval --strict --scene --out objetos/reagente.glb --render objetos/reagente.png objetos/reagente.sculta
   ```
   `--strict` refuses open mesh or dirty boolean; `--scene` exports all parts (without it, only the last).
3. **Bring to scene**in the group `objetos` function:
   ```python
   import objeto_glb as OG
   r = OG.importar(os.path.join(AQUI, "objetos", "reagente.glb"), col, "reagente",
                   cores={"vidro": ("vidro", "#a8622a", 0.78), "rolha": ("#5a4a50", "#c8a07a")})
   r["pai"].location = (x, y, z)            # the origin of the father is at the base of the object
   ```
   In `cores`, each material turns the roof of the house, `(sombra, luz)`, or the transparent glass, `("vidro", cor, alfa)`. Uninput material uses the base color of `.glb`. The dash (Freestyle) shots the object like any other, and `OO.mostrar` and `por_quadro` work with the father.
4. **Compare** with what there was (`comparar_objetos.py` does this for the three of the example) and follow the usual flow:
   the object that the hand holds continues following the hand measured (`maos-e-objetos.md`).

Measured in 10/12/2026 (Mac M-series): `spec` in 0,29 s with 68 MB; each object in 0,12–0,14 s; the comparison scene (six objects, import and render the 1600 × 1100) in 3,4 s in Blender.

## What's got better

- **Silhouette**: The amber bottle comes out with round shoulder (revolution profile) instead of the three cylinder steps of the kit. In the preview of 4 seen the difference appears before opening the Blender.
- **Chamfer**: the hammer head has a broken chin; with the dash, the shape reads as forged iron and not as a box.
- **Actual shell**: the balloon comes out hollow, with open neck (`shell(..., open_top=true)`), ready to have liquid or film inside.

## Rules (Object round, 10/12/2026)

- **542. Rigid scene object modeled on Sculta, not stacking cylinders on Blender.** · *Why:*The glass reagent bottle was five cylinders, and the shoulder read as steps. · *Correct:*Revolution profile on `.sculta`, `.glb` with `--strict --scene`, and `objeto_glb.importar` with the colors of the house. Character, cloth and the fold continue in Blender.
- **543. `cone` and `cyl` of the Sculta are born centered at the height.** · *Why:*The hammer cable (0,29 m) was turned from −0,145 to +0,145, and the head on 0,30 floated loose. · *Corrigible:*`| align_z0(0)` (or `z0=` in the primitive) and the 1 cm cable to the head.
- **544. Four-point `loft` with `subsurf` turns spindle.** · *Why:*The rectangular cable tuned to tip on both ends. · *Correct:*Conical cable (`cone(r0, r1, h) | scale(1, 0.72, 1)`) and chamfer only on the bottom end.
- **545. Glass with shell has two sides: half of the alpha.** · *Why:* the balloon with `shell` and alpha 0,30 covered twice the balloon of the kit (light crosses the outside and inside). · *Corrigible:*Alpha 0,15 in `cores`.

Language notes (version 0.4.6): there is no sum of lists (`[a] + lista`), then manages the profile points with Python and paste; `bevel(..., segs=2)` only goes in prism and border (outside this turns into 1 segment chamfer, and it warns).
