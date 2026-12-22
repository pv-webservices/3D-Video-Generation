# Stoneman • Ridge crossing

Open [the five-page review](Greybox-review.pdf) or [play the camera test](Reaction.mp4). The three orthographic views share a 3.6 × 6.4 m image plane at 720 × 1280, or 200 px/m. Tilt foreshortens the figure. Only the separate site map and the moving perspective shot use different scales. The ridge and village are illustrative staging, with distances compressed for readability.

[The editable static GLB](Ridge-greybox.glb) includes Falguni, the pot, separate loose shale and grouped terrain. The camera animation lives in shot.js. In the Z-up scene the dark shale starts at (0.121, −0.146, 0.024) m below the forward toes. The outer edge is at about y = −0.20 m. The clip follows the shale, cuts at frame 29 and zooms from 52° to 26° vertical field of view. It stops at the reaction.

## Before detailing

1. Lower the repeating distant slabs behind her feet. Keep the head against open sky.
2. Clear the two pebbles ahead of the pot so only the unstable stone draws attention.
3. Recess the lower outcrop to make the drop legible. Check the knee, pot and runoff together before texturing.
4. Avoid a light seam touching her ear in the final close shot.

## Rebuild

In this folder use `node build.mjs` for changed Sculta solids, `node render.mjs --full` for the model, four views and 96-frame shot, then `node publish.mjs` for the boards and PDF. Use `node serve.mjs` to see the WebGL setup on http://127.0.0.1:4182. In the browser console use `box.frame(0)`, `box.frame(1)`, `box.frame(2)`, `box.map()` or `box.film(95)`. The three views and map are clean in review/view-0.png through view-3.png.

From Reference Videos, review/ref-57.jpg and ref-61.jpg sample How He Won the Impossible Medal Twice at 00:57 and 01:01. The overhead and reaction use She Ate Toothpaste for 39 Days at 00:37 and 00:39. The source frames appear only on review materials.
