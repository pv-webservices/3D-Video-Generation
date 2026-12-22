# Caramelo rescue • Three.js edition

[Play the captioned film](caramelo/preview/Caramelo-captioned.mp4) · [Play the clean film](caramelo/preview/Caramelo.mp4) · [Compare before and after](comparison/Before-and-after.mp4) · [View all shots](caramelo/preview/storyboard.jpg) · [Story and sources](meu-caramelo/Roteiro.md)

This adaptation uses the 26 cuts of [Estilo Zelva v1.2.0](https://github.com/99phx/estilo-zelva/releases/tag/v1.2.0). It follows Caramelo from the flooded rooftops of Canoas to veterinary care and a pasture in December 2024. It is an illustrated reconstruction. The flood location, cast and gestures are illustrative, and the original edit skips the loading of the horse and subsequent road journey.

## Open the editor

Run from the project root in PowerShell.

```powershell
npm.cmd start
```

Open [http://127.0.0.1:4173](http://127.0.0.1:4173) in a WebGL 2 browser. If it is already running, use the link directly. The server listens on this computer only. It serves the animation directory and the local Three.js library. No network service, account or Blender installation is needed for playback.

- Select a shot or jump directly to frames 0, 120 or 369.
- Play or pause with the center control. Step one frame with the arrow keys outside input fields. Use the speed and loop controls to inspect gestures.
- Set the focal length and choose **Start** or **End** to edit either camera position or look-at coordinates. Distances are in meters. The opening uses offsets from its curved flight path. The four towing shots use raft-relative coordinates. Other shots use world coordinates. Z points up.
- Changes persist in the current browser. **Reset shot** restores just the selected shot. **Save shots** downloads JSON. **Import shots** restores a saved edit. The edit preserves the original 26 time intervals. Thumbnails and **Download MP4** show the default sequence. If you previously saved camera edits in this browser, these override the new defaults. Save your edits before resetting shots 10, 11, 14 and 16 to see their revised framing.
- To encode a saved edit, copy your exported JSON into the project folder and run the following commands. Replace the example file name if necessary.

```powershell
$env:SHOTS = (Resolve-Path .\caramelo-shots.json).Path
npm.cmd run render
Remove-Item Env:SHOTS
```

The edited movie is written to `caramelo/preview/Caramelo-edited.mp4`. Set `OUTPUT` to choose a different destination. Repeated renders replace the chosen movie. For a permanent default, edit `caramelo/shots.json` and reset any local browser overrides.

## Rebuild and test

The installed project uses Three.js 0.187.0, Node 24, a local Sculta 0.4.8-dev checkout, Python with NumPy, Playwright Core and Chrome. FFmpeg with libx264 is required for MP4 encoding. The supplied assets are already built. On a fresh checkout, run `npm.cmd ci` and recreate the Python environment if necessary. Keep the local Sculta checkout in `sculta/`. Set `CHROME` to the browser executable if it is outside the usual Windows installation folders.

| Command | Result |
|---|---|
| `npm.cmd run assets` | Build twelve rigid parts with Sculta in strict mode. Convert the local V4 horse profiles to JSON. |
| `npm.cmd test` | Check all 26 cuts, render midpoint thumbnails and checkpoint PNGs, and run browser interaction and responsive checks. |
| `npm.cmd run render` | Render every frame and encode a silent 720 × 1280 H.264 MP4 at 24 fps, 1,040 frames, 43.33 seconds. |
| `npm.cmd run captions` | After rendering, create a separate silent captioned MP4 and an editable ASS subtitle file from the default film. This needs FFmpeg with libass and uses Arial Black. |
| `npm.cmd start` | Run the editor at the loopback address above. |

### Editing the animation

- `caramelo/assets/props.sculta` builds the raft base, planks, paddle blade, ridge, lifebuoy, clock rim, rail, motor, visor, clasp, radio and cleat. The GLB preserves individual objects.
- `caramelo/lens.js` renders the light's depth map and the camera's colour and depth passes. `caramelo/palette.js` controls the lighting, sky, ink texture, flood and surface ripples. The editor and the exported movie use the same shaders.
- `tools/horse.py` evaluates the local horse shape recipe with geometry collectors. It does not import the desktop renderer. Only run it with the trusted project source. `caramelo/stage.js` builds the profiles, tapered hair and material shading.
- `caramelo/film.js` drives the shot camera, breathing, ears, gaze, head, leg and halter timing. `locations.js` builds the houses, levee, water, recovery room and field. `rescue.js` places the crew, solves arm poses and animates the vessels.
- `tools/render.mjs` uses browser rendering and FFmpeg. It samples exact frame numbers independently of interactive playback speed.
- [Visual comparison](comparison/README.md) identifies the six reference films and the changes made. [Review notes](regras/catalogo.md) record the corrections and intentional cuts.

### Scope and language

The active edition is a Three.js reconstruction. It preserves the source shot durations and the horse's cross-sections. Camera framing was adjusted for the breach and veterinary close-up. The actors, water, locations and materials use custom procedural approximations. No physical fluid simulation, complete Farol rig, original Cycles render, audio or .blend conversion is included.

The project-local skills are `$animacao-cel-3d` and `$sculta`. The animation skill's English documentation also describes the original upstream workflows. Their Blender commands still require Blender. For this adaptation use the npm commands above. The separate Suez lab keeps its own pinned Sculta version.

Portuguese documentation, reviewer templates, shot labels, measurement tables, prompts, comments and interface messages received an English pass. The main skill, lab manual and Caramelo script were edited directly. Some supporting files use automated translation and may need wording review. Original folder names, API identifiers, flags, asset keys, diagnostic tags and proper names remain where code or references use them. Existing recordings, binary assets and dependencies were left intact. The original text and Farol package are preserved in [the backup archive](.backups/animacao-cel-3d-v1.2.0-original-text.zip).
