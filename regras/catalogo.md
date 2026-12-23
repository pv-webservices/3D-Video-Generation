# Chhutki review log

Keep the two missing canines clear of the nose ring at 60 seconds. Scale the newborn mouth by its resting height before applying the expression. Check the blink and hiccup against the visible teeth at 32 seconds.

# Caramelo review log

1. Keep the levee visible while it gives way. In shot 3, the initial wave crests hid the embankment. Widen the camera framing, lower the crest amplitude, stagger the debris and check F120.
2. Anchor the hands to the halter and turn the torso toward the head. In shots 17–18 the first version stretched the vet's arms behind the body. Move the vet beside the muzzle, turn the hips and shoulders, bend the elbows and use a reverse angle in shot 18.
3. Turn the boots with the person. On the roof the ankle transform reversed the toes. Place the toes along the actor's forward axis and keep the soles on the ridge.
4. Support a seated pilot. In shots 19–20 place a visible bench beneath the hips.
5. Keep the helmet clear of the halter in inserts. Reduce the brim and keep the vet farther back while placing the gloves on the straps.
6. Separate the horse from its surroundings. Cool the shadows, warm upper edges and add atmospheric falloff behind the foreground.
7. Vary grass height, cluster the blades, smooth the trees and break up repetitive water highlights. The geometry and motion are stylized.
8. Preserve the intentional cut from the roof to the raft between F591 and F592. The original reconstruction omits the transfer. The vet at the horse's head connects the two shots.
9. Keep the pasture sign clear of the muzzle. Show the date in the wide shot and remove the marker in the final close-up.
10. Verify the story without captions. The second independent reading identified the rooftop danger, rescue, veterinary care and recovery. Silent playback alone cannot explain the precise timing, adoption or medical intervention. See the supplied narration for that context.
11. Keep the levee flashback and the intentional F591–592 jump readable. The silent pilot review read the fear and relief, but the stillness of the horse on the raft suggested death. Show visible breathing and a monitor gesture. Give the edited caption track explicit chronology and sedation context.
12. Use broader shapes for the moving flood in shots 2–5. Limit white foam to the crest, the impact area and isolated eddies. In 1, 6–9 and 17–20 lower the high-frequency highlights on the surrounding water.
13. Strengthen the rescue crew profiles, brows, knuckle lines and cloth creases in shots 10–16.
14. Use diagonal pools of light on sets to offset the flatter clinic and pasture, preserving legible faces.
15. Establish the waiting raft beside the roof before cutting to the sedated horse aboard. The cut was readable but reviewers briefly feared the horse was dead. Keep the omitted transfer explicit in the production notes.
16. Start the ring at blade entry. Anchor it to the water and fade it before the next stroke. Avoid thick, rigid ripple geometry.
17. Change angle as the veterinarian takes the weight of the horse's head. Leave enough room to see the hands and brow.
18. Reduce the contrast of the wide water highlights and eye reflections. The visual reference has flatter shadows and hand-drawn foliage.
19. Review the [revised rescue sequence](../comparison/dock/full-review.jpg) both with and without captions. The raft now arrives before the close-up. The motion review cleared the staging and paddle timing. A blind viewer still wondered whether the horse was injured. Keep the caption about sedation and the team's placement of the horse in the raft.
20. Inspect the largest frame changes in context. The [rapid pullback](../comparison/pullback.jpg) at F306–313 moves continuously above the roof. The close roof ridges move across the frame as the horse recedes.

## Stoneman • Ridge pilot

21. Keep [three views](../Stoneman/greybox/Greybox-review.pdf) at 200 pixels per metre. Mark the shale under the forward foot at the outer lip. Give the silhouette open sky and cool the shadowed rock.
22. The early blind read saw a falling stone and missed the slip. Shift the foot relative to the planted leg, pitch the torso sideways and return to the landing before the route appears. Check sari clearance at frames 17, 117 and 190.
23. Keep both palms on the pot. Check the liquid inside its neck for gaps and leaks. Align spray and runoff with the ballistic hit point. Do not position the puddle separately. Compare frames 108, 117, 143 and 152.
24. Use a top caption for the opening toe action and reaction, then move to the lower band at the pot cut. Verify the projected hand and face positions and review both [clean](../Stoneman/greybox/pilot/review/plain.jpg) and [captioned](../Stoneman/greybox/pilot/review/img.jpg) frames.
25. Label the hospital and the village in the detour shot. The diagram compresses distances. The knee landing clarifies the transition, and the next shot in the full story must explain the outcome.
26. In Falguni’s kneeling shot an open neck edge showed behind her ear. The continuous skin now bends with the skull. Use [the rig test](../Stoneman/cast/sheets/neck-and-lips.png) to check the nape, then review frame 190.
27. A separate oval and stroke made the lips look detached. Use joined upper and lower lip contours with a recessed opening. Verify the intake of breath at frame 94 and the relaxed shape in the landing. See [the pilot comparison](../Stoneman/greybox/pilot/Neck-and-lips.jpg).

## Stoneman • Cue 4

28. Continue the pilot's overhead camera into cue 4 and fade the route there. Frame 312 matches the pilot's frame 311 at 52 dB PSNR. The route renders from the shared `greybox/pilot/route.js`.
29. Keep the camera on his front-right through the whole move. The first path started behind the pot and passed through his arm. A wider swing then pushed the lens into the hill wall. The move now swings out along the path into a medium shot, and the check casts a sightline from the lens to the subject on every frame. The palm rests on the pot's rim, not in its mouth.
30. The narration captions sit at y = 1040. Over the overhead route, the first caption of cue 4 covers the Gehlaur start dot, and the same applies to the pilot's route shot from frame 192. Consider raising the captions over the map, as the pilot's own burned captions did, before the full cut.

## Stoneman • Cue 5

31. Keep an over-the-shoulder camera at least 0.7 m behind the shoulder in the portrait frame. At 0.5 m the narrow horizontal field left his head out of the shot and showed only rock and a forearm. See [the cue 5 samples](../Stoneman/greybox/cue5/review/plain.jpg).
32. Place a mark where the shoulder camera can see it, not behind the head. At x = 0.04 the groove sat directly behind his head. At x = 0.22 it lies on one facet in front of his right shoulder. The wall is a third of a metre from his eyes, so the sighting hand swings to his right and points up the slope to clear his head.
33. Shared cue code now lives in `greybox/stage.js` and `greybox/cues.mjs`. After moving cue 4 onto it, its full render matched the earlier frame hashes exactly. Compare full renders, not sample stills, which can differ slightly because each frame depends on the frames rendered before it.

## Stoneman • Cue 6

34. Close-ups of a hand need gradual finger motion. The cast builds each finger as one rigid tube, either straight or wrapped around a tool, so `greybox/hands.js` now bends the straight fingers joint by joint. At zero curl the hand is exactly the cast's. Use it for any later grip, including his hammer in cue 7.
35. Put the camera on the side the hand's contents face. From behind his shoulder his forearm filled half the frame and the hammer head sat on the thumb side toward the lens. From his right side the palm reads clearly and the goat stands behind it. Ending with his hand thumb up brings the head into view. See [the cue 6 samples](../Stoneman/greybox/cue6/review/plain.jpg).
36. Test a hand-off in the hand's own frame, not in screen pixels. In a close-up the palm is large on screen, so a 60-pixel test passed on the first frame while the rope still lay on his fingers. The check now tests whether the rope's end is on the hand.

## Stoneman • Cue 9

37. The passage is carved out of the greybox rock exactly, by `greybox/cut.js`. Every rock mass is convex, so clipping it by the planes of a convex cut volume leaves convex pieces that rebuild as hulls. Drop the slivers this leaves on shared planes. At first, zero-thickness pieces at each segment joint walled off the passage, though it looked open from above.
38. Look for a notch along the line of the cut, from below. Across the line, the greybox hill was 5–6 m high on the west and only 2–3 m on the east, so no notch showed in the skyline from any angle. `greybox/passage.js` adds an east rock shoulder for cues 9–13 only. See [the cue 9 samples](../Stoneman/greybox/cue9/review/plain.jpg).

## Stoneman • Cue 10

39. When a subject squats toward the lens, move the lens away first. In a medium close-up 1.05 m from his face, his head reached the camera as he bent to the slab. A hand that reaches before the body has lowered should go only as far as the arm allows, rather than leave the solver a target it cannot meet. See [the cue 10 samples](../Stoneman/greybox/cue10/review/plain.jpg).

## Stoneman • Cue 11

40. Scale the limb solver with the figure. The elder, women and the youth are built smaller than full size, and with full-size bone lengths the elder's hands fell a constant 8 mm short of every target. `greybox/stage.js` now multiplies the bone lengths by the figure's scale. Full-size figures are unaffected, and cues 4–6 render with the same frame hashes.
41. The valley beyond the ridge lies 14 m below the landing's edge, and from standing height in the passage it never shows. The "fields beyond the ridge" are terraces on the hills behind the valley's far ridge, high enough to read over it. See [the cue 11 samples](../Stoneman/greybox/cue11/review/plain.jpg).

## Stoneman • Cue 12

42. `greybox/walk.js` places footsteps by distance along a path, so planted feet never slide, and checks test only planted feet. When one foot steps down a kerb, carry the body over the lower foot. Otherwise the leg runs out of reach and the foot hangs: a villager's foot hung 7 cm above the footing in cue 13. See [the cue 12 samples](../Stoneman/greybox/cue12/review/plain.jpg).

## Stoneman • Cue 13

43. The greybox passage is 14 m from entrance to mouth, not the 110 m the narration gives, and cue 13 draws no length label. Cue 8 is not built: its onlooker close-up should match cue 10's opening, which is front-on and slightly to his right, 1.3 m away, with a 30° field of view. See [the cue 13 samples](../Stoneman/greybox/cue13/review/plain.jpg).

## Pishachon Ka Gaon • Part 1

44. Give the offering hand a bracelet and pinch the top of the silver bangle. Let the receiving palm stay open long enough for the audience to see the release. Check the [handoff](../Pishach/Part1/work/change.jpg).
45. Keep a lamp on the palm and angle the arm out of the frame on the nearer side. Keep the ash stroke above the eyes. See the [contact frames](../Pishach/Part1/work/contacts.jpg).
46. Offset the pursuers in depth and light their hands at road level. Attach the closed fingers to the swinging rope. Check the [pursuit and bell](../Pishach/Part1/work/motion.jpg). The running boy's open hands remain stylized.
47. Light the faces around the fire and give the frightened boy raised inner brows. Shrink the illuminated irises in the eye plane only. Scaling their depth as well can bury them inside the black sockets. Check the final eye change at 100.16 seconds.

## Pishachon Ka Gaon • Part 2

48. Keep the plate ahead of the shawl and attach the visible thumbs to the plate. Check the rising offer for a gap or a missing section of rim.
49. Tilt the palm up to support the bangle. Stagger the priest's fingertips during the wrist catch. Check both inserts and the three-quarter view of the priest in the [contact samples](../Pishach/Part2/work/contacts.jpg).
50. Use the child's red and gold in the swaddle. Keep the bundle and Amma's silver bangle visible as the chief approaches and track up toward her changing eyes. The narration identifies the family relationship.
51. A flat, shiny surface made the flour look liquid. Build irregular ridges into the flour and give the red marks a scattered edge. Show the green and gold bangles above the bowl and withdraw the hand before the overhead view.
52. The boy cannot blink. Keep the other fingers folded when the index finger reaches the lower lid. An open hand hid the eye and made it look like he was eating.
53. Separate the hands in the decision shot. Let the boy follow the frayed end with his eyes and shoulder and keep the grip attached as it drops. Check the [break and final look](../Pishach/Part2/work/snap.jpg).
54. Start the title at the first cut to the boy. On the preceding shot it crossed Amma's eyes. Check the [caption pass](../Pishach/Part2/work/subtitles.jpg) against the action.


## पिशाचों का गाँव · भाग ३

55. An empty hand between two cuts made the bangle appear from nowhere. Show it on the boy’s wrist when he pushes Nana’s hand away. Follow the silver rim through the [hand poses](../Pishach/Part3/work/contacts.jpg).
56. The stair camera dipped below the flat courtyard. Hide the courtyard marks with its floor and put the small foot shadows at the heights of the individual treads. Check the raised foot between 36.77 and 40.29 seconds.
57. During the lift, use grips on the boy’s legs to drive Nana’s wrists. Keep the boy forward of Nana until the rise and settle him across the shoulders. Check the seated face against the bell at the end of the lift.
58. Move the camera clear of the bell and widen it for the wind-up. Keep the caption off Nana’s eyes. Compare the plate and bell in the [six impacts](../Pishach/Part3/work/strikes.jpg). Leave the earlier taps quieter than the last one in each set.

## भाभी का घूँघट · भाग १

59. A frontal ankle shot hid the direction of the feet. Use a low three-quarter view and plant one foot while the other swings. Check both ankles through the crossing, especially the calf against the sari hem at 2–4 and 38–40 seconds.
60. Arms that ended in empty space made the water vessel appear to float. Frame the shirt behind both forearms and curve the fingers around the vessel. Check the grip and the liquid at 32 seconds.
61. Keep the raised index finger centred over Maa’s lips in her head space. The same hand later has to stay over the narrator’s mouth through his final glance. Compare 51 and 85 seconds in [the first episode](../Bhabhi/Part1/README.md).
62. The broken jewellery was hard to identify. Show an intact red bangle falling before the fragments bounce. Repeat the nose ring in the wedding portrait. Leave the owner of the broken bangle unresolved.
63. Put the three knocks in the pause after the narration. Use the same contact times for the leaf motion and the sound. Make the third knock heavier than the first two.

64. Hidden eyes should not reveal a strip of nose or a second pair of eyes through the part. Check the first half second and the tilt in the kitchen.
65. The lantern needs fingers wrapped around the handle. Parent the bail to the gripping hand and rotate the lamp about the bail.
66. An unexplained switch from lantern to vessel distracted the blind reader. Establish the vessel in the kitchen and show it leaving the grip before the escape.
67. A backwards step is hard to read in isolation. Show the face, hem and toe direction in the same three-quarter shot, followed by a low insert.
68. Repeated frontal portraits flatten the threat. Use a shoulder foreground and recoil, letting the distance close before cutting back to the eyes.
69. A running character carrying an open hand looked like a walker. Bend the elbows, curl the hands, vary shoulder height and let the background travel.
70. Keep the older woman's raised finger on the lips through head rotation. Draw the curled fingers and attach her wrist to the visible sleeve via the elbow.
71. A foreground blanket read as a hidden body. Keep it low and flat in conversations.
72. Tiny blank faces in the wedding portrait obscure the bride's identity. Repeat her hairline, forehead jewel, nose chain and dress, and distinguish the groom.
73. Show a bangle intact with a suggestion of where it fell from before scattering the fragments.
74. Mirror the two clasping hands. Keep their motion connected to the arms in the surrounding shot.
75. When a hand silences another character, keep both faces and the reaching elbow in view at contact before tightening. Follow the hand out in front of the sari to prevent fingers cutting through embroidery.
76. Inspect facial paint and costume accents at full size. Break rigid hair rhythms, mute mirror-like gold and use motivated warm and cool side light.
77. If the bend in a wrist changes over a cut, leave the second actor in the scene and move the camera. Place bangles along the wrist-to-elbow direction. Compare proof frames 252 and 254.
78. An insert of two similar bangled hands implied a different person on the bed. Stay on the speaking woman's gaze when identity is the question. Recheck the isolated shot and both adjacent cuts.

79. Start the feast comparison with both plates visible. Reveal the different owners before isolating the roti.
80. The chief and the boy read as doubles in identical shawls. Use different colours, collars and shoulder shapes. Give Amma her own diagonal sari border.
81. Angle shoulders toward the acting partner. Keep the window and wall lamps as depth cues behind the close-ups and distinguish the two lamp tests.
82. Test crawling contact in world space after torso rotation. Align palms to the ground, keep fingertips above it and stop the foot cycle at the bell.
83. The back rim disappears into the costume if the offering is too close. Move the hands, plate and food forward as one group.
84. The priest needs to pinch the bangle from both sides. Hide his resting hand, drive its arm to the lower rim and shake the grip with the silver.
85. Keep the boy in the temple's doorway through the final push so the eye change does not imply an unexplained return to the house.
86. Start the sari sash below the shoulder trim and keep the chief's tooth necklace darker than his eyes.
