# पिशाचों का गाँव · भाग १

## Complete Hindi series edition

[Captioned film](Pishachon-Ka-Gaon-Part-1-Director-Series-Cast.mp4) · [Clean film](Pishachon-Ka-Gaon-Part-1-Director-Series-Cast-Clean.mp4) · [All eight episodes](../../Series/Watch.html)

The approved local narrator fills the missing lines. The cast includes Amma, Nana and the chief, with the closing warning from Part 2. Both editions keep the original picture and use the same new soundtrack. No reference-video audio is included. The existing animation and captions can differ slightly from the spoken delivery.

## Earlier character preview without narration

[Character preview](Part-1-Series-Cast-Preview.mp4) · [101-second assembly](Part-1-Dialogue-Assembly.mp4) · [Missing lines and timing](work/SeriesCast/Narration.csv)

These are listening copies. The 101-second assembly keeps every frame of the captioned Director cut. It has Amma’s approved voice, Nana from the Part 2 recording session, a separate chief, and the narrator's closing warning from Part 2. The score and effects come from isolated project tracks. The remaining narration is absent. Neither the supplied recording nor the previous project narrator is in these files.

The aligned [character track](work/SeriesCast/Characters.wav) and [music and character mix](work/SeriesCast/Characters-and-score.wav) both start at frame zero. The earlier exports below are unchanged.

## Final cut with the approved Hindi performance

[Full film](Pishachon-Ka-Gaon-Part-1-Director-Final.mp4) · [Without captions](Pishachon-Ka-Gaon-Part-1-Director-Final-Clean.mp4) · [Project cast](Pishachon-Ka-Gaon-Part-1-Director-Final-Project-Cast.mp4)

All three editions use the four lines from [the approved Hindi audition](Amma-Hindi-Audition.wav) at their recorded pitch and pace. The [scene preview](Amma-Hindi-Audition.mp4) includes the warning, the shout, the call to keep running and the question outside the temple. The main and caption-free cuts use the supplied narration. The project cast keeps the local male performance. The picture streams match the earlier Director exports, including the approximate mouth animation.

To rebuild these files from the original Director mix session and the approved WAV, run `../../../.venv/Scripts/python.exe approved_amma.py` from this directory. The script checks the approved WAV's SHA-256, the samples outside the four dialogue windows before compression, the encoded video streams and the finished sound levels. See [verification results](work/Amma/Approved/verified.json).

## Earlier Amma dialogue revision

[Four scenes, 18 seconds](Amma-Preview.mp4) · [Full film](Pishachon-Ka-Gaon-Part-1-Director-Amma.mp4) · [Without captions](Pishachon-Ka-Gaon-Part-1-Director-Amma-Clean.mp4) · [Project cast](Pishachon-Ka-Gaon-Part-1-Director-Amma-Project-Cast.mp4)

These editions use the original four dry Hindi recordings named in `../work/female-cues.json`. They retain the synthetic voice. Sound prevented saving a new voice. The warning has a quieter delivery, the escape has a more emphatic vowel and a faster instruction, and the final question has a pause after बेटा. The main mix keeps the breath in that pause from the supplied recording. Early reflections replace the multiple delayed copies of the words. Mouth animation is unchanged and remains approximate.

To reproduce the dialogue revision after building the original editions, run `py -3.11 amma_edit.py D`, then `& $python amma_mix.py D` and `& $python amma_export.py`. The scripts require the original local takes in `../../../voice/takes`, the first mix session, Praat via Parselmouth and FFmpeg. The mixing check compares samples outside the four windows before AAC encoding. [Video checks](work/Amma/verified.json) compare the compressed picture and stream durations for each complete film.

## Earlier Director editions

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-1-Director.mp4) · [Watch without captions](Pishachon-Ka-Gaon-Part-1-Director-Clean.mp4) · [Project voice cast](Pishachon-Ka-Gaon-Part-1-Director-Project-Cast.mp4)

[Cover](Cover.jpg) · [Hindi SRT](Hindi.srt) · [English SRT](English.srt) · [Earlier edition](../README.md) · [Style reference](../../../Bhabhi/Part1/Director/README.md)

![Selected frames](work/Performances.jpg)

## Editorial decisions

The new cut runs 101 seconds. It keeps the feast, Amma's warning, the lamp test, the flight to the temple and the boy's final transformation. The mystery of the bangle stays open for Part 2. In the last shot the camera continues moving toward the boy under the temple bell. The final line plays over the change in his eyes.

The boy's forelock, amber kurta, freckles and red scarf appear in every location. Amma has a green sari, greying hair, gold nose ring and a worried gaze. The chief has a split forehead, a dark collar with teeth and narrow pupils. The priest has white temple marks, a saffron drape and a white moustache. The animated features are drawn directly onto a moving, sculpted head. The lamps, plate, bell and bangle come from the existing Sculta asset.

| Seconds | Picture and sound |
|---|---|
| 0–11.5 | Both plates in one shot. The boy looks toward Amma before she warns him. The cut to the chief holds his eyes open. |
| 11.5–23.4 | The fire circle reveals the crowd. Amma's palm passes across the boy's forehead and leaves ash. The searching eye appears between the shutters. |
| 23.4–36.4 | Over the boy's shoulder, the chief closes the distance. The flame and the three beats of the count divide the close-ups. |
| 36.4–46.9 | A tear rolls down his cheek. The chief smiles. Amma blows the flame out and tells him to run. |
| 46.9–61.7 | The bangle lands in his hand. The pursuit drops to ground level. He reaches the temple and pulls the rope. The bell rings at 58.96 seconds and the pursuers halt. |
| 61.7–79 | The priest grips the shaking bracelet and recognises it. A second lamp test reveals the boy has stopped blinking. |
| 79–92 | The roti comes back in close-up. Amma appears outside with the plate and calls to him. |
| 92–101 | The boy's question leads back to the temple entrance. His eyes turn gold at about 100.1 seconds. |

## Audio versions

The main and caption-free films use the narrator and male dialogue from the supplied Hindi source, which is named `part-2.mp4` in Downloads. It is the first episode of this story. I kept the breaths and pauses, replaced the narrator's four Amma quotations with the project's established female takes, and removed the spoken follow request. Music and effects are edited from the existing Pishach and Bhabhi stems, including the bell, anklets, impacts, moving air and rising strings. Some music and effects are embedded in the supplied recording and remain in this version. Use that recording publicly only if you have the rights.

The project-cast edition uses the earlier local male performance and Amma's female performance. Its wording differs slightly and it has no burned-in dialogue. It uses the same story and a separate mouth-opening track. Neither version uses the English reference's audio. Mouth shapes are estimated from filtered audio energy within selected speech windows. They may be less exact around breaths and effects. All three movies carry the channel handle.

## Rebuild in PowerShell

The parent project's narration, score, effects, timing data and Sculta model are required. Restore only missing media with the repository storage helper. Keep `Downloads/part-2.mp4` or the local working audio for the main cut. The shared instrument and effects files are in `Bhabhi/Part1/Director/work`. The earlier recordings and the earlier movies stay in their existing locations.

```powershell
$python = "../../../.venv/Scripts/python.exe"
New-Item -ItemType Directory -Force work/proof | Out-Null
& $python cut.py
py -3.11 acting.py
& $python mix.py
& $python titles.py
node render.mjs review
node render.mjs -1
ffmpeg -v error -y -i work/cover-frame.jpg -vf "ass=work/Cover.ass:shaping=complex" -frames:v 1 -q:v 2 Cover.jpg
node render.mjs full 0
& $python finish.py picture
& $python finish.py
& $python verify.py
& $python samples.py
& $python samples.py review
```

## Review

All three encodes contain 2,424 frames at 24 fps, 720 × 1280, with 48 kHz stereo audio. The main mix measures −16.0 LUFS with a −2.0 dB true peak. The project cast measures −16.1 LUFS with a −2.1 dB true peak. The captioned and caption-free versions share the same audio.

The final silent review used 30 frames sampled from the rendered film. A viewer identified the different meal, Amma's bangle, the temple escape and the change in the boy's eyes under the bell. The lamp test, count, chase, bell and final line were also checked by ear in the main MP4.

The files [verified.json](work/verified.json) and [qa.json](work/qa.json) contain the measured durations, frame counts, programme levels and watermark results. The review sheets and decoded final samples serve different checks. For each new pass, set a new `$env:REVIEW` folder and create it before running the review command.
