# भाभी का घूँघट · भाग १

[Watch with Hindi captions](Bhabhi-Ka-Ghoonghat-Part-1.mp4) · [Watch without captions](Bhabhi-Ka-Ghoonghat-Part-1-Clean.mp4) · [Cover](Cover.jpg) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

The young man goes to the kitchen for water and sees two eyes looking through the hair at the back of his sister-in-law’s head. His mother tells him what happened three years earlier. Bhabhi comes to the door to ask who held her feet. Maa covers his mouth. Part 1 ends before he answers.

The supplied 88-second film [story-2.mp4](file:///C:/Users/hp/Downloads/story-2.mp4) guided the staging and dialogue. The new animation runs 88.75 seconds at 24 frames per second. The [Hindi account](../../Story%20Options/Bhabhi-Ka-Ghoonghat.md) records where the reference ends. Keep the proposed continuation separate from this episode.

## Picture and performance

| Time | Action |
| --- | --- |
| 0–8 s | Glowing eyes behind the hair, anklets, then the face |
| 8–20 s | A lantern, the kitchen window and Bhabhi offering water |
| 20–35 s | The smile widens, he denies seeing anything and the water shakes |
| 35–47 s | Backward steps and a run to Maa’s room |
| 47–63 s | A warning, the wedding picture and a breaking bangle |
| 63–73 s | The second person and three knocks |
| 73–89 s | The door opens, the marks on her legs return and Maa silences him |

[cast.js](cast.js) contains the three new character rigs. [stage.js](stage.js) builds the house, kitchen, moonlit courtyard, wedding picture and hand inserts. [film.js](film.js) directs the camera and action. [objects.sculta](objects.sculta) supplies the rigid props. The motion is stylized. Mouth opening follows measured speech energy and approximates pronunciation. The calf marks and broken bangle are clues, with no identification of the accomplice.

The [voice sheet](work/voice-cast.json) records Bhabhi’s hf_alpha voice and Maa’s hf_beta voice. The narrator uses the project’s Chatterbox Hindi setup. [performance.py](performance.py) shapes the pitch of each performance. The [dialogue](work/performance.wav), [original music](work/score.wav) and [effects](work/effects.wav) remain separate. [mix.py](mix.py) adds room reflections and Bhabhi’s delayed lower voice, and reduces the backing under dialogue. Both editions include the project watermark. Only the captioned edition includes the on-screen prompt for Part 2.

## Rebuild

Use PowerShell in this folder. The existing takes can be reused. If rebuilding the voices, run the following first and listen for pronunciation before re-rendering.

```powershell
$env:PYTHONUTF8 = '1'
py -3.14 ../../voice/roles.py .
py -3.14 speak.py 3 5 6 9 13 14 15 16 19 21 24 27 28 29 --low-memory
py -3.14 retake.py
```

For picture and sound, use the project Python environment and the existing Praat installation from the previous production.

```powershell
$env:PYTHONUTF8 = '1'
$p = '../../.venv/Scripts/python.exe'
node build.mjs
& $p clock.py
& $p dialogue.py
py -3.11 performance.py
& $p score.py
& $p mix.py
& $p titles.py
node render.mjs -1
ffmpeg -v error -y -i work/cover-frame.jpg -vf 'ass=work/Cover.ass:shaping=complex' -frames:v 1 -q:v 2 Cover.jpg
node render.mjs full 0
& $p finish.py picture
& $p finish.py
& $p verify.py
```

See the [encoded checks](work/qa.json), [caption samples](work/subtitles.jpg), [timing](work/timing.json) and [caption bounds](work/text-bounds.json). The audio accent measurements compare the score and effects before and during each event. The loudness and peak values refer to the delivered AAC streams.
