# पिशाचों का गाँव · भाग २ · अम्मा की रोटी का रहस्य

## ElevenLabs edition

[Captioned film](Pishachon-Ka-Gaon-Part-2-Director-ElevenLabs.mp4) · [Clean film](Pishachon-Ka-Gaon-Part-2-Director-ElevenLabs-Clean.mp4) · [Dialogue](work/ElevenLabs/Hindi-Dialogue.wav) · [Music](work/ElevenLabs/Music.wav) · [Effects](work/ElevenLabs/Effects.wav) · [Mix](work/ElevenLabs/Soundtrack.wav)

All 31 lines are new Eleven v4 performances: the boy is Vikram (`GFpI5CFNgnH2IgRGpkge`), Nana is Danish K (`r3CPEby3BZ6hrPxHG8h2`) and Amma is Savitri (`q1RcEXDXpiVKpD9oeCVh`). The dread, tension, lullaby and chase music is Eleven Music v2.5. The sting, growl, heartbeat, temple bell, bone crack and rope strain are Eleven Sound Effects v3. Steps, bangles, blood drips, the door, crawling and sobs are the project's own synced effects. The picture is copied unchanged.

The recordings were made on the free ElevenLabs plan on 24 December 2026, which does not allow commercial use and asks for credit to elevenlabs.io in the title. For a monetised upload, make the takes again on a paid plan.

To rebuild from the files in `work/ElevenLabs/takes`, `music` and `effects`, run `eleven_voices.py`, `eleven_mix.py` and `eleven_export.py` from this folder with the project's Python environment. The mix also needs the Foley sources listed in `sound_edit.py`.

## Fresh Hindi cast

[Captioned film](Pishachon-Ka-Gaon-Part-2-Director-Final.mp4) · [Clean film](Pishachon-Ka-Gaon-Part-2-Director-Final-Clean.mp4) · [Dialogue](work/Final/Hindi-Dialogue.wav) · [Dialogue MP3](work/Final/Hindi-Dialogue.mp3) · [Background](work/Final/Background.wav) · [Stereo mix](work/Final/Soundtrack.wav)

The narrator and Nana are new, one-off Hindi performances. The opening question comes from Amma’s approved Part 1 session. Her warning and plea combine recordings from that session with new lines performed as a continuation. The actors’ words were edited to the existing caption and animation windows. The music and effects come from the isolated project tracks and new Foley, including the metal, footsteps, temple bell and rope. There is no audio from the reference videos in these two exports. The visuals and original approximate mouth movements are unchanged.

The original guide files below provide only the picture for the two new films. Check [dialogue timing](work/Final/dialogue.json) and [export measurements](work/Final/verified.json). Both outputs have 2,595 frames and run for 108.125 seconds. The verified programme measures −16 LUFS and −1.9 dBTP.

The final mix WAV can be remuxed with `sound_export.py` on a fresh checkout after restoring the inputs. It refuses to overwrite finished movies. To revise the performance from scratch, `dialogue_edit.py` and `sound_edit.py` require the original local recording sessions, including Part 1. The archived dialogue and background tracks are aligned from frame zero and can also be edited in a DAW.

## Original guide versions

[Watch with Hindi captions](Pishachon-Ka-Gaon-Part-2-Director.mp4) · [Without captions](Pishachon-Ka-Gaon-Part-2-Director-Clean.mp4) · [Cover](Cover.jpg) · [Hindi subtitles](Hindi.srt) · [English subtitles](English.srt)

The priest stops the boy on the temple steps and tells him about a stolen child. The boy is that child, Amma is his real mother, and her blood in the roti has kept him alive and changed him.

Both films are 720 × 1280 at 24 frames a second with the same Hindi sound. The version without captions still carries the channel handle.

The spoken sign-off is an added line that uses the recording from Part 4.

To rebuild, run `bash Pishach/Series/build.sh 2`. The shared tools are described in [the series notes](../../Series/README.md). The [first edition](../) of this part is unchanged.
