# How the performance drives the cut

I used the supplied 107.2-second English short as a directing reference. The kitchen, family history and last question come from the separate Hindi film *story-2.mp4*. The new episode uses its own models, sets and camera moves. There are no Dexter frames, voices or music in the episode.

## Why the people are easy to recognise

![Six frames from the finished episode showing the grip, gaze, reveal, step, warning and contact](work/Performances.jpg)

The reference looks like an inked illustration in motion. The image alone cannot tell us which animation software made it. Three things make it feel intentional.

- **You could identify the cast in silhouette.** The first man has a loose jacket, a cloud of curls and a narrow lower face. The attacker has a nearly solid dark upper body, a high collar and a tiny light area where we hunt for his eyes. The second man wears tucked-in clothes, glasses and neatly parted hair. The friend has a wide face and short curls. Each has a different way of occupying the vertical frame.
- **The face changes the meaning of the line.** Near 48 seconds the uncovered man has heavy lids, a straight mouth and a rigid neck. The raised brows, open smile and little laugh arrive only when he needs to appear harmless. Around 57–59 seconds, the other man's smile vanishes before he acts on his suspicion. The short gives us time to compare the two expressions.
- **Small marks survive the close-up.** Short cheek hatching, a single nose plane, varied line weights, shirt creases and individual hair accents do much of the work. Folds follow the pose. Large areas stay quiet. Amber light in the garage and blue light outside preserve spatial orientation even in a fast cut. Yellow captions stay in a consistent low band while the information moves around them.

For *Bhabhi Ka Ghoonghat* I built continuous 3D heads with different jaw, temple, cheek and nose profiles. Ink for eyelids, mouth, brows, fatigue, stubble and the bride's cracks follows the sculpt during turns. The jaw moves with speech. The young man has a swept forelock, a small moustache and a petrol-blue scarf. Maa has lower lids, an older jawline, greying hair and a warm sari. The bride has an unnaturally pale face, a nose chain and a red veil. Her face stays nearly still while the parting hair and widening smile betray her. Her wedding picture repeats the jewellery and border in living colours.

## Reference viewing log

Times are approximate playback seconds. The observations come from listening to the whole mix and comparing its pictures and transitions. The right column describes decisions in the Hindi edit.

| English short | What the camera and sound do together | Bhabhi, Part 1 |
|---|---|---|
| 0–4 | An inviting second-person opening. The framing widens until the attacker enters the space behind the man. The audience sees the danger before he can respond. | Start close on two lights in the hair. Pull back to the body, then drop to the anklets while the warning continues. |
| 4–8 | A sharp electrical sound and the arched body coincide. Focus moves from the mask to the weapon. The command breaks out of the narrator's cadence, followed by a grunt and floor impact. | At 6.6 s the pause in the warning breaks on “पीछे”. Hair, lighting, camera displacement and a short low hit move together. |
| 8–17 | Floor-level shots hold on small signs of effort. The inner voice at about 15 s is closer and more urgent. A tearing sound releases the pose. | Show the lantern in the young man's fist, then the view past his shoulder. His eyes shift before the hair opens. Bhabhi inhales before she offers water. |
| 17–26 | A wide shot establishes both hands on the same object. Short action phrases alternate with impact sounds. The man's expression changes after he understands the object. | Repeat the kitchen from the young man's point of view. Give the eyes and smile their own frames as he names them. |
| 26–38 | A brief exclamation suggests safety. There is an audible gap, then the legs fail. A low dragging view and renewed impacts make the reversal physical. | His short denial leaves a pause for her laugh. The trembling water answers her. Show the moving body and turned feet before the low step insert. The vessel falls before he runs. |
| 38–48 | A receding car and a long view of the masked figure reset the pace. The new voice entering before the attacker is ready is the surprise. | Change from the blue courtyard to the warm room. The speaker changes from his shout to Maa's warning. Hold her raised finger across her lips. |
| 48–55 | The attacker's smile and little social laugh sell the lie. The reverse angle reveals what he is concealing. | A restrained smile and pause make Bhabhi's apparently helpful question uncomfortable. The camera cuts to the listener instead of keeping her centred for the whole line. |
| 55–65 | The man's arm drops. The score thins, then an object insert, shutter and reaction explain what he did about the doubt. | Maa's explanation leads to a detailed wedding portrait. The camera isolates the bride. A whole bangle falls and fragments bounce on a separate impact. |
| 65–76 | A hand through the hair, a brightening voice, a notification and renewed optimism. The fatal turn is quieter. The door closing carries the information. | Maa's gaze slips away on “दूसरे”. The two turn toward the sound. Three knocks grow heavier and the leaves give at the same times. |
| 76–83 | The friend's grief is legible in close-up before the phone changes hands. A wider police view resolves the location. | A low view of the marked ankles supplies the meaning of “मेरे पैर” before we hear the accusation. |
| 83–97 | Screen inserts, facial reactions and the earlier man's return tie the evidence together. A familiar coat and hairstyle identify him from behind. | Repeat Maa's bangles and the earlier warning gesture. Show both people when she silences him. Cut closer only after her hand lands. |
| 97–107 | The line slows. The screen sound sits behind the narrator. The smile drops and the camera pulls back to leave the man isolated. | Leave the unresolved decision with the young man. His eyes check Maa, then face forward. A brief return to the bride punctuates the Part 1 cliffhanger. |

## Measurements and limits

The English reference is 720 × 1280 with 2,569 decoded picture frames at about 23.976 fps. FFmpeg measured **−17.2 LUFS integrated and −0.9 dBTP**. I measured mono RMS in selected windows and compared it with successive-frame brightness changes. These figures describe the entire mix and picture. They cannot identify the isolated music level, individual keyframes or which sound was recorded on set.

| Reference interval | Mono RMS in dBFS | Median change in luma | Reading |
|---|---:|---:|---|
| 0–4 s | −15.5 | 5.93 | Calm setup |
| 4–8 s | −13.9 | 12.09 | First attack |
| 26–38 s | −16.0 | 10.99 | Escape and reversal |
| 48–55 s | −16.5 | 4.98 | Conversational lie |
| 55–59 s | −20.5 | 4.61 | Doubt by the car |
| 70–76 s | −20.2 | 8.75 | Return and disappearance |
| 101–107 s | −17.2 | 5.92 | Final line |

The first attack has about twice the median frame change of the opening. The scene by the car is about 6.5 dB quieter than the attack. The return through the door is quiet despite having more picture movement than the lie. Those differences informed the pacing more than a uniform shot length would. See [window measurements](work/analysis/sound-motion.csv) and [frame measurements](work/analysis/referencia.csv).

## Sound and export choices

The main cut preserves the Hindi clip's expressive performances, breaths and pauses. Its dialogue arrived mixed with effects and music. I kept the centre of that recording, reduced the stereo ambience and added the episode's own strings, plucked notes, room sound, echoes, anklets, cracks, vessel impact and knocks. Some existing sounds remain audible. This cut is useful for judging performance against the supplied story. Use it publicly only if you have permission for that recording.

The separate project-cast cut uses the previous Hindi cast and a separate mix with the episode's score and effects. It does not use either reference recording. Its wording differs slightly and it has its own speech timing. Mouth opening in both cuts is driven by filtered voice energy within selected speech windows. It is approximate, especially around breath, laughter and overlapping effects. The animation uses 3D cel shading and drawn facial details. It retains a more sculpted look than the reference.

## What to listen for in the finished cut

I decoded the exported main film and listened through the full programme. The two versions of the supplied Hindi performance measure −16.0 LUFS, peaking at −2.2 dBTP. The project-cast version measures −16.1 LUFS and −2.5 dBTP. These are whole-film results. The short comparisons below use mono RMS of the exported main mix.

| Moment | Comparison |
|---|---|
| 14.65 s, eyes in the hair | The reveal rises 3.7 dB against the preceding quarter-second. |
| 47.28 s and 50.74 s, “माँ!” and “धीरे बोल” | His call is about 7.6 dB stronger than her answer. |
| 72.21, 72.48 and 72.83 s, door | The first two knocks measure −17.8 and −18.9 dBFS. The last reaches −12.9 dBFS just before Bhabhi speaks. |
| 79.24 s, “किसने” | The stressed phrase rises 5.7 dB from the preceding pause. |
| 84.12 s, silence gesture | The hand contact and voice together rise 6.8 dB from the preceding phrase. |

The [level log](work/analysis/episode-levels.txt) lists the exact windows. A rise in these measurements can include speech, an effect and the score together.
