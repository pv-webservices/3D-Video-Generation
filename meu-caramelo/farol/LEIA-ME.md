# Farol • Cast

This local extension targets Blender 5.2. Keep the library in a separate directory. Each insertion adds an editable copy of the character at its original proportions.

## Installation

1. Use the lab's `elenco` mode to generate the characters. Leave **Farol-Elenco.zip** compressed.
2. In Blender, open **Edit → Preferences → Get Extensions**. In the upper-right arrow menu choose **Install from Disk**, select **Farol-Elenco.zip** and enable it.
3. Press **N** in the 3D viewport and open **Farol**. Choose the `elenco` directory containing `catalogo.json`, `poses.json` and the character files, or the parent Farol folder.
4. To reuse the library in new scenes, set the default cast folder in add-on preferences. A path selected in the scene takes precedence.
5. For portability, save the scene beside the `elenco` folder, in a sibling folder. Set **Library** to `//../elenco` and save again. Blender resolves the path relative to the scene.

## Hand gestures

Choose the body pose first. Under **Hand gestures**, choose **Left**, **Right** or **Both** from the character's perspective. Select **Open**, **Relaxed**, **Fist**, **Grasp**, **Point**, **Strike**, **Pinch** or **Two fingers**. For example, apply **Point** to the left and **Fist** to the right.

Each gesture rotates 15 bones per hand while preserving the wrist, arm, expression and opposite hand. With **Key on apply** enabled, only the selected finger rotations are keyed. A new body pose includes its own gestures, so reapply your hand adjustments after changing the pose.

All eight gestures ship with the plugin. To hold an object, position the hand and check finger contact.

## First shot

1. Position the 3D cursor. In Object mode click an actor's name. Blender selects the new copy's armature.
2. Combine independent body actions and reactions under **Poses** and **Expressions**. Use **Facial adjustment** to edit eyelids, gaze and other controls.
3. Move and rotate the armature at its root. Enable **Armature in front** and enter Pose mode to edit a bone. **Material preview** changes the current viewport. Check lighting and color in a scene render before approval.
4. Click **Key frame** on the first frame. Advance the timeline, enable **Key on apply** and choose another pose or expression to key only the changed group. To include root position and rotation, choose **Key frame**.
5. To revisit a copy, select one of its parts or its armature under **In scene**. For a second instance of the actor, insert again through the panel. Manual duplication can retain shared data and identifiers.
6. Run **Check actor** before rendering. Undo unwanted changes or compare with a fresh insertion. The check preserves existing files and edits.

## What the check covers

- Verifies the version and SHA-256 of the library file. When the catalog supplies a hash, insertion also requires a match.
- Compares global root scale, hierarchy, bone rest positions and scales, mesh coordinates, part scales, material base colors and direct node-input colors against the insertion state.
- Allows movement, articulation and expressions. It does not assess framing, rendered light, every texture setting or possible garment and limb intersections.
- Leaves the source library intact. Library edits do not replace characters already saved in scenes.

## Data format

The catalog contains `versao` and `atores`. Each actor specifies `id`, `nome`, `altura` in meters, `arquivo`, `colecao` and optionally `sha256`.

Each pose in `poses.json` stores absolute local rotations as W, X, Y, Z quaternions. Omitted bones return to rest rotation. Under `deslocamentos`, local X, Y, Z vectors are relative to the initial position and multiplied by nominal height divided by 1.80. Each expression starts from the initial facial values before applying its own controls.

## Technical checks

From the Farol directory with Blender on PATH, run the background test.

```sh
blender -b --factory-startup --python-exit-code 3 -P fonte/conferir.py
```

The test inserts four actors, applies the rowing pose (`Remar`) and checks each copy. It also saves low-resolution previews when V4 scenes exist.

The extension requires no network connection or external packages. The manifest's GPL-3.0-or-later license covers the add-on code. Cast files are supplied separately.

## Body library 1.2

The panel accepts the previous library. When actor and support data versions match, pelvis height comes from `apoio_por_ator` in `poses.json`. The offset brings the lowest support point near the local ground plane. Rotations stay the same across all four heights. Switching folders does not alter existing copies. Insert a fresh character from the 1.2 catalog to test changes. Static calibration still requires reviewing contacts in motion.
