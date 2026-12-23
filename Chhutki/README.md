# छुटकी के दो दाँत

[Read the story](../Story%20Options/Chhutki-Ke-Do-Daant.md) · [Cast and Hindi voice tests](Cast-Hindi.mp4) · [Character sheet](Cast.jpg) · [Part 1](Chhutki-Part-1.mp4) · [Caption-free](Chhutki-Part-1-Clean.mp4) · [Cover](Cover.jpg) · [Hindi](Hindi.srt) · [English](English.srt)

The first film uses all the dialogue, effects and music from the supplied Story-3.mp4, normalized for playback. The animation is new. No image frames from the original were composited into the film. The local casting reel is a separate test for future dialogue.

## Parts 2 to 7

- Part 2: [अट्ठाईसवीं रोटी](Part2/Chhutki-Part-2.mp4) · [Caption-free](Part2/Chhutki-Part-2-Clean.mp4) · [Cover](Part2/Cover.jpg) · [Hindi](Part2/Hindi.srt) · [English](Part2/English.srt)
- Part 3: [मेरी आवाज़ दरवाज़े पर](Part3/Chhutki-Part-3.mp4) · [Caption-free](Part3/Chhutki-Part-3-Clean.mp4) · [Cover](Part3/Cover.jpg) · [Hindi](Part3/Hindi.srt) · [English](Part3/English.srt)
- Part 4: [किसने हाथ उठाया?](Part4/Chhutki-Part-4.mp4) · [Caption-free](Part4/Chhutki-Part-4-Clean.mp4) · [Cover](Part4/Cover.jpg) · [Hindi](Part4/Hindi.srt) · [English](Part4/English.srt)
- Part 5: [रस्सी के तीन झटके](Part5/Chhutki-Part-5.mp4) · [Caption-free](Part5/Chhutki-Part-5-Clean.mp4) · [Cover](Part5/Cover.jpg) · [Hindi](Part5/Hindi.srt) · [English](Part5/English.srt)
- Part 6: [दीवार पर कौन है?](Part6/Chhutki-Part-6.mp4) · [Caption-free](Part6/Chhutki-Part-6-Clean.mp4) · [Cover](Part6/Cover.jpg) · [Hindi](Part6/Hindi.srt) · [English](Part6/English.srt)
- Part 7: [पहली बार रोने दो](Part7/Chhutki-Part-7.mp4) · [Caption-free](Part7/Chhutki-Part-7-Clean.mp4) · [Cover](Part7/Cover.jpg) · [Hindi](Part7/Hindi.srt) · [English](Part7/English.srt)

[Series](Series/README.md) explains how they are built and how to replace their guide voices and sound.

## Story continuity

The first six chapters follow the available [Darrr Naaa compilation](https://www.youtube.com/watch?v=L54i5P_MbSc). The second through sixth chapters were researched using its automatic Hindi captions. The girl at the well is a recurring representative of the group. The silhouette of the mimic and the ending after the empty wrap are original adaptation choices. The culprit who initially obtained Noori’s fangs remains unconfirmed. Keep Dai Maa, Badi Bi and the voice thief distinct.

| Part | Anchor | Last image |
|---|---|---|
| 1 | Two fangs in the palm | Ammi, the sister whom Dai Maa saved, with Chhutki |
| 2 | Twenty-seven rotis | The extra roti for Noori |
| 3 | Noori hears her own voice outside | The call for Chhutki in Ammi’s voice |
| 4 | Each girl recognises her first cry | Badi Bi’s raised hand |
| 5 | The second well and the rope code | The third tug during the reunion |
| 6 | Reversed feet and twenty-seven lamps | A rocking shadow and an empty wrap |
| 7, original | The thread connecting the wall to the ledge | Two sisters share a bite without a bucket between them |

## Cast direction

| Character | Screen identity | Performance |
|---|---|---|
| Noori | Red, loose temple strands, gold stud and freckles | Young, close and breathless when pleading. She also narrates. |
| Chhutki | Cream wrap, single curl, round cheeks | Nonverbal. Blink and recoil at the hiccup. She has no permanent fangs. |
| Ammi | Teal, fine nose hoop, matching freckles | Anxious first, then reassuring. Hide the significance of the extra roti. |
| Dai Maa | Purple, grey hair, green stone | Private warning in a low register. A confident, bright announcement outside. |
| Girl at the well | Saffron, braids, beauty spot | Curious and quick. She notices the extra shadow. |
| Badi Bi | Midnight blue turban, silver border, scar | Clipped instructions until she hears her own cry. |
| Aapa | Silver hair, slate wrap | Aged, intimate and distant from the lower well. |
| Mimic | Violet shadows and teeth | Repeat the borrowed performance exactly, then let the acoustic space give it away. |

The Hindi casting reel uses two installed Kokoro female voice bases with different blends, timing and effects. The girl and Badi Bi have age adjustments. The mimic uses Ammi’s exact test recording with extra reflections. No voice was cloned. These samples are auditions. Lip motion uses the speaking windows and audio energy, so it approximates speech. The villagers are background figures.

## Rebuild from the workspace root

On a restored checkout, fetch archived media with the project helper before generating anything. The film uses the original file in Downloads, the local voices described in [voice](../voice/README.md), the Sculta lamp from Bhabhi and the project’s Three.js, Chrome, Python and FFmpeg tools. These commands are for an intentional new render.

```powershell
New-Item -ItemType Directory -Force Chhutki/work | Out-Null
Copy-Item Bhabhi/Part1/objects.glb Chhutki/work/objects.glb
py -3.14 Chhutki/voices.py
.venv/Scripts/python Chhutki/sound.py
$env:REEL='1'
node Chhutki/render.mjs full 0
Remove-Item Env:REEL
node Chhutki/render.mjs full 0
.venv/Scripts/python Chhutki/finish.py reel film
.venv/Scripts/python Chhutki/verify.py
```

After fetching Chhutki, both saved clocks and the matching WAV tracks allow the exports to be rebuilt with finish.py without making new recordings. The actor and lighting code builds on the Bhabhi Director and series sources. The new character geometry, character colours and costume details live in cast.js. The editable Hindi audition lines are in cast.tsv. For Part 1 see captions.tsv for speaker assignments. QA.json records the duration, frame count, handle contrast, loudness and caption margins. The time ranges in the story document belong to the compilation. The 73-second first film allows a short final hold.
