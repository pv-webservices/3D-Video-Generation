# Stoneman • Opening pilot

[Watch the cut](Stoneman-pilot.mp4) • [Subtitle timing](Pilot.srt) • [Frame checks](review/checks.json) • [Clean samples](review/plain.jpg) • [Captioned samples](review/img.jpg)

The 13-second pilot covers the first three narration cues. It uses 312 frames of 720 × 1280 at 24 fps, a short original instrumental and effects track, and burned-in yellow captions with a dark outline. The SRT is an editing copy. Keep player subtitles off to avoid duplicates. There is no voice-over.

| Frames | Camera and action |
| --- | --- |
| 0–20 | The shale moves under her foot, the foot slides and the stone drops. |
| 21–95 | A wider view catches the imbalance. The lens tightens onto her reaction. |
| 96–142 | The pot tips in both hands. Water crests the rim. |
| 143–165 | Follow the stream to the reflective puddle, splash and runoff. |
| 166–191 | She sinks to one knee beside the spilled water. |
| 192–311 | An illustrative route connects Gehlaur to the hospital around the hill. |

The landing comes after the spill so the route follows the injury. Dashrath is named in the captions and stays off screen. This is an original dramatization. The terrain, route, costume, loose shale and water path are staging decisions. The route does not establish precise geography. Lighting and rock surfaces are still at pilot quality.

## Opening language revision

[Four-second review](Stoneman-Hindi-English-preview.mp4) uses the approved `voice/hm_psi.mp3` reference, Hindi narration and English on-screen captions. The earlier 13-second pilot above remains a separate edit. The test covers only the first sentence. The Hindi voice was synthesized locally with [Chatterbox Multilingual ONNX](https://huggingface.co/onnx-community/chatterbox-multilingual-ONNX) using the Q4 language model. This is a different engine from the earlier English preview.

Spoken line — उन्नीस सौ उनसठ में, बिहार की एक पहाड़ी पार करते हुए फाल्गुनी देवी फिसल गईं।

For an exact remux from the saved review inputs run `node mix-hindi.mjs`. The English caption timings live in `Opening-hi.ass`. It uses a clean video from `node clean-opening.mjs` and the timing review from `py -3 -X utf8 hindi-line.py`. The speech script uses the local Hugging Face snapshot and ONNX Runtime. If you regenerate speech, measure the pauses again before using the trim points in the mixer. The saved take uses shorter pauses and a pitch-preserving tempo adjustment to fit 96 frames. The preview contains no effects or background music.

## Rebuild in this folder

Run `node sound.mjs`, `node render.mjs --full`, then `node check.mjs`. Use `node render.mjs` for 24 sample frames. The renderer shares the Sculta assets, rig and cameras with the greybox. Pilot materials, poses and shots use a separate mode. See the [parent README](../README.md) for environment generation.

[Cue 4](../cue4/README.md) continues from frame 312. It reuses `look.js`, whose stepped shading reads its key direction from the shared `celLight` value, and the route overlay in `route.js`. Both changes leave the pilot's frames visually unchanged: re-rendered frames match to at least 83 dB PSNR, and most are identical.

## Checks and limits

The checker decodes the MP4, verifies its duration, frame count, dimensions, audio and rate, and checks the animated frames against the pose data. Both palm centres are measured in pot coordinates. The foot check measures the lowest sole vertex relative to the flat walking surface outside the intentional release. The caption test compares padded eye and hand points, the pot centre and the opening toe and stone against the caption band. The check is a screen-space warning system. It cannot certify arbitrary mesh collisions. Inspect the full images as well.

The water uses a local environment cube captured at selected poses, animated normals, a level surface and a gravity-driven stream. Reflections are stylized and approximate. Inspect the liquid edge and reflections at frames 108, 117, 143 and 152 and check the water trail against the ledge. No footage beyond 13 seconds is included.
