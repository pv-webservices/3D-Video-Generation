# Voices, music and sounds

The full sound setup of every story, so that it can be used again from any account. Last updated 25 December 2026.

## If the account changes

1. **Voices:** connect the new ElevenLabs account, then find each voice by its name or ID below. They come from the ElevenLabs voice library, not from the old account. This worked for Parts 7 and 8, which were recorded from a second account. On the free plan, record one scene at a time and wait for it to finish, because the queue fills up quickly. To find Danish K, search for "Danish" only. If a voice has been removed from the library, choose one that fits its description.
2. **Music and effects:** use the saved files. They do not depend on an account and need no new credits. The prompts below are only for making new ones, and a new result will sound similar, not the same.
3. **Dadi voices:** put the new Google key in `.env` as `GEMINI_API_KEY`. The voice names stay the same.
4. Never write a password or an API key in this file.

## ElevenLabs voices

Speech model: `eleven_v4`, one take per scene, 1 to 5 lines in a take.

### Pishachon Ka Gaon (पिशाचों का गाँव)

| Character | Voice | Voice ID | Used in |
|-----------|-------|----------|---------|
| Boy, also the narrator | Vikram – Terrified & Anxious Character | `GFpI5CFNgnH2IgRGpkge` | Parts 2 to 8 |
| Nana | Danish K – Dramatic Old Voice | `r3CPEby3BZ6hrPxHG8h2` | Parts 2, 3, 6, 7, 8 |
| Amma | Savitri – Grounded and Nurturing | `q1RcEXDXpiVKpD9oeCVh` | Parts 2, 3, 6, 7, 8 |
| Mukhiya, the pishach chief | Vedish – Spine-Chilling Horror Voice | `YSadWeRA7vBAd9TINnyC` | Parts 3, 4, 5 |
| Papa | Devrath – Terrified Horror Victim | `9SQPFVFjcDOLacUOKeFv` | Parts 6, 7, 8 |

Effects added to the voices by the mixing code:

- Amma as a pishachini has a quiet low double under her voice. In Part 6 she is herself again, so she has none.
- Papa under the temple floor (Part 6) is muffled and has the low double. His warning "मुझसे दूर हट जाओ!" (Part 7) has the low double too.
- Everyone has a temple echo. It is strongest on the Mukhiya and on shouted lines.

### Bhabhi Ka Ghoonghat (भाभी का घूँघट)

| Character | Voice | Voice ID | Used in |
|-----------|-------|----------|---------|
| Devar, also the narrator | Niraj – Panicked, Anxious & Tense | `p8tbplBoSHhUGlNi0d0G` | Parts 1, 2 |
| Bhabhi | Purni | `LuqP7aL2xycOjWn1nlOK` | Parts 1, 2 |
| Maa | Savitri – Grounded and Nurturing | `q1RcEXDXpiVKpD9oeCVh` | Parts 1, 2 |

Bhabhi's ghost voice is made by `haunt()` in `Bhabhi/Part1/Director/eleven.py`: lowered pitch, a growl below it and a hiss.

### How to write the prompts

Put the emotion in square brackets before each line and a long pause between lines:

```
[scared, breathless] मुखिया राख हो रहा था, फिर भी हँस रहा था।
[long pause]
[whispering, suspicious] और मैं समझ गया, नाना कुछ छुपा रहे हैं।
```

## Background music

Made with ElevenLabs Music (`eleven_music_v2_5`), instrumental.
Folder: `Pishach/Part2/Director/work/ElevenLabs/music/`. Later parts have their own copies.

| File | Length | Use it for |
|------|--------|------------|
| `dread.mp3` | 40 s | Openings, the Mukhiya, evil presence, endings |
| `tension.mp3` | 30 s | Suspicion, secrets, creeping closer |
| `lullaby.mp3` | 40 s | Amma, grief, memories, family |
| `chase.mp3` | 20 s | Attacks and running. The mix lowers it by one semitone |
| `bride.mp3` | 32 s | Bhabhi's broken wedding theme. In `Bhabhi/Part1/Director/work/ElevenLabs/music/` |

<details>
<summary>Prompts used for the music</summary>

- **dread:** Terrifying cinematic Indian village horror underscore in D minor, instrumental. Starts immediately with dread, no intro. Very low sub drone, dark detuned tanpura, a lone bowed sarangi sliding slowly between half steps, cold high string harmonics, distant temple bell resonance, sparse deep frame drum hits like a slow heartbeat. Spacious, slow, suffocating, leaves room for a whispered narrator. No cheerful melody, no beat drop, no vocals.
- **tension:** Tense horror suspense cue in D minor, 90 BPM, instrumental, starting immediately. Ticking muted string pizzicato, a pulsing low heartbeat drum, scraping bowed metal, slowly rising dissonant string glissando, nervous tabla ghost notes, tension that keeps tightening and never resolves. Creeping down dark temple stairs toward something waiting. Minimal, sharp, cinematic. No melody hook, no vocals.
- **lullaby:** Haunting sorrowful lullaby for a horror film in D minor, 60 BPM, instrumental. A fragile, slightly out of tune music box plays a simple memorable four-note Indian lullaby motif, answered by a weeping solo sarangi and a breathy low bansuri. Soft cold string pad and a faint uneasy drone beneath. A mother who became a monster but still loves her child. Intimate, heartbreaking, eerie. Melody begins immediately. No drums, no vocals, no happy resolution.
- **chase:** Relentless horror chase cue in D minor, 140 BPM, instrumental, full intensity from the very first second. Pounding dhol and low taiko drums, aggressive staccato low strings, shrieking dissonant violin clusters, frantic sarangi, demons attacking an Indian village at night. Dark, primal, breathless cinematic horror. No intro, no electronic dance sounds, no vocals.
- **bride:** Haunted Indian bridal lament in D minor for a horror film, instrumental, starting immediately with no intro. A lone distant shehnai plays a slow broken wedding melody, slightly out of tune, over a dark tanpura drone, faint reversed bridal anklets, icy high string harmonics and a very low sub rumble. Mournful, wrong, intimate, like a dead bride humming her own wedding song in an empty house. Sparse, leaves room for whispered dialogue. No drums, no cheerful melody, no vocals.

</details>

## Sound effects

Made with ElevenLabs Sound Effects (`eleven_text_to_sound_v3`).
Folder: `Pishach/Part2/Director/work/ElevenLabs/effects/`. Later parts have their own copies.

| File | Sound | Use it for |
|------|-------|------------|
| `sting.mp3` | Shrieking violins with a deep hit | Jump scares. Reversed, it builds up to a shock |
| `growl.mp3` | Pack of demons growling | Pishach attacks. Slowed down, it is the low growl |
| `heartbeat.mp3` | Frightened heartbeat | Close, scared moments |
| `bell.mp3` | Large temple bell | Bell strikes. Slowed down, it is the deep toll at shocks |
| `crack.mp3` | Bone crack | Snaps and breaks |
| `rope.mp3` | Rope straining | Ropes and pulling |
| `giggle.mp3` | Ghostly giggle | Bhabhi. In `Bhabhi/Part2/work/ElevenLabs/effects/` |

Small sounds are the project's own, not from ElevenLabs:

- Each part's `work/effects.wav` has its steps, doors, knocks, laugh and crawling, already in time with the picture.
- `Pishach/Part2/Director/work/Final/session/music-26s-36fafc99981a.wav` is one recording of steps, bangles, a grab and a bell. Every Pishach part from Part 3 uses it. **It is only on this computer**, not in Google Drive or on GitHub.

<details>
<summary>Prompts used for the effects</summary>

- **sting** (3 s): Horror film jump scare sting, sudden shrieking violin cluster with a huge deep sub impact right at the start, fast decay into dark reverb
- **growl** (4 s): Pack of flesh-eating demons growling, deep wet guttural throat growls and low snarls, close and menacing, no music
- **heartbeat** (4 s): Slow frightened human heartbeat, deep clear lub-dub thumps, close and chest-shaking, silence between beats, no music
- **bell** (6 s): One single hard strike of a large brass Indian temple bell, loud metallic attack at the very start, long shimmering resonant decay in a stone temple
- **crack** (1.5 s): Sickening wet bone crack, neck snapping, sharp and close, single sound at the very start
- **rope** (3 s): Thick old hemp rope straining and creaking under heavy tension, fibres slowly tearing one by one, close microphone
- **giggle** (3 s): Ghostly young woman giggles very softly and slowly, breathy, close to the ear, creepy, slight empty room echo, horror film, no words, no music

</details>

## Dadi Ke Paanch Niyam (दादी के पाँच नियम), made with Google Gemini

| Character | Voice name | Chosen as |
|-----------|------------|-----------|
| Narrator, also Chhotu | `hi-in-storyteller-5` | Narrator 3 |
| Dadi | `hi-in-concierge-3` | Dadi 4 |

- **Speech model:** `gemini-3.8-flash-tts`
- **Music model:** `lyria-4`
- **Music:** `stalking.wav`, `closing_in.wav` and `terror.wav` in `Dadi/Part1/Gemini/music/`. Their prompts are in `Dadi/Part1/Gemini/music.py`.
- **Used in:** Part 1. Parts 2 to 5 still have guide voices.

## Chhutki (छुटकी)

No ElevenLabs or Gemini voices yet. The start of Part 1 has the sound of the supplied clip. Everything else has guide voices made on this computer. See `Chhutki/Series/README.md`.

## Mixing style

- **Loudness:** about −16 LUFS, with peaks below −1 dBTP.
- **Music level:** about 28 to 33 dB below full scale under speech. It rises by 6 dB when nobody speaks.
- **Big moments:** music and effects drop almost to silence just before a shock, then return at once.
- **Shared tools:** `eleven_voices.py`, `eleven_mix.py` and `eleven_export.py` in `Pishach/Part2/Director/`. Each later part has a small `eleven.py` with its own times. Keep the Part 2 and Part 3 folders, because later parts use both.

## Free plan limits

Recordings made on the free ElevenLabs plan cannot be used commercially and need "elevenlabs.io" in the title. For a monetised upload, record the voices, music and effects again on a paid plan.
