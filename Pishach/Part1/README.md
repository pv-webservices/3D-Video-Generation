# पिशाचों का गाँव • भाग १

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-1.mp4) · [Watch with no text](Pishachon-Ka-Gaon-Part-1-Clean.mp4) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

This episode opens with the meat and roti at the village feast and ends with the boy’s eyes changing. The source is the supplied 101-second file named `part-2.mp4`. The supplied file named `part-1.mp4` is the next episode. The Hindi lines and staging closely follow the first episode. The ending omits the spoken social follow request.

## Picture

The boy, Amma, the village chief, the priest and the five other pishachs are procedural 3D models built for this episode in [cast.js](cast.js). [film.js](film.js) builds the interiors, fire circle, village road, temple and lighting. [objects.sculta](objects.sculta) contains the bell, diya, bangle, plate and column. This project shares the previous films’ method for drawing outlines, cel lighting, tapered curves and focus. It loads no Stoneman character, animation or footage.

The [uncaptioned scene samples](work/film.jpg), [handoff](work/change.jpg) and [chase](work/motion.jpg) are taken from the 24 fps master. The acting is stylized. The running boy’s hands stay open and dialogue mouth movements are approximate. The attack ten years earlier appears as the boy’s imagined vision of Amma. Her identity is left for the next episode.

## Sound

[Voice](work/narration.wav) · [Original music](work/score.wav) · [Original effects](work/effects.wav) · [Mix](work/mix.wav)

The male narrator uses the existing local Hindi Chatterbox model and the approved voice sample. The voice also plays the characters, with pitch and room effects for dialogue. Amma’s lines, including the two the narrator quotes, now use the shared female voice from [voice](../../voice/README.md). The edition from before that change is in `work/before-amma-voice`. The recording cues in lines.txt include alternate takes. The instrumental score uses a three-note theme, bowed harmonics, drums and detuned chimes. Effects include the count, steps, the extinguished flame, metal contact and the long temple bell decay.

## Rebuild

Run these commands from this directory using the local project dependencies. The visual render uses Chrome, Three.js and FFmpeg. The score and mix use NumPy and SciPy. The cached takes in work allow a remix without running speech inference.

```powershell
node build.mjs
node render.mjs full 0 101
../../.venv/Scripts/python score.py
../../.venv/Scripts/python finish.py picture
../../.venv/Scripts/python finish.py
../../.venv/Scripts/python verify.py
```

For contact sheets, use `node render.mjs 3.5 6 10.8 32.7 37.8 47.8 55.8 58.5 62.9 73.7 90 100.6`. Times are seconds. This refreshes the temporary sheet in work. The final measurements are in [verified.json](work/verified.json).
