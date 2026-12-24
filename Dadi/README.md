# दादी के पाँच नियम

Horror series in five parts, one for each of Dadi's rules. The full script is in [Dadi-Ke-Paanch-Niyam.md](../Story%20Options/Dadi-Ke-Paanch-Niyam.md).

| Part | Title | State |
|------|-------|-------|
| 1 | पैर नीचे मत करना | Finished |
| 2 | मुर्गा बोलने तक | Finished with guide voices |
| 3 | संदूक में केसर | Finished with guide voices |
| 4 | जवाब मत देना | Finished with guide voices |
| 5 | आज मुझे मत रोकना | Finished with guide voices |

## Files

Part 1 is shown. Parts 2 to 5 have the same files in their own folders.

| File | Use |
|------|-----|
| `Part1/Dadi-Part-1.mp4` | The film to upload, with burned Hindi captions |
| `Part1/Dadi-Part-1-Clean.mp4` | The same film without captions |
| `Part1/Cover.jpg` | Cover |
| `Part1/Hindi.srt`, `Part1/English.srt` | Subtitles |
| `Part1/Sound-Timing.csv` | When each line and sound happens |
| `Part1/QA.json` | Results of the last check |

## Sound

### Part 1

The first 59.75 seconds are the soundtrack of the supplied clip `Story-4.mp4`: its voices, music and effects. Only the loudness was changed. The question to viewers and the call to follow and subscribe after it are new. They use the local male guide voice, with music and effects made here.

To replace sound, add one of these and run `SOUND=1 bash Dadi/Series/build.sh 1`:

- `Part1/sound/final.wav`: the finished sound of the added close, from 59.75 s on.
- `Part1/sound/score.wav` or `effects.wav`: one layer of the close.

A new recording of a closing line goes in `Part1/voice/01.wav`, `02.wav` or `03.wav`. It can change the length, so run the full build without `SOUND=1`.

### Part 2

Every voice, note and effect was made on this computer.

| Voice | Source |
|-------|--------|
| Narrator | The local male guide voice from the close of Part 1 |
| Dadi | The older female voice of the Chhutki cast, aged a little |
| Kesar | Dadi's voice, slower and lower, because she is pretending to be her |

Replace any line with `Part2/voice/NN.wav`. The number is the order of the line in `Part2/script.tsv`. Then run the full build.

### Part 3

The narrator and Dadi have the same guide voices as in Part 2, and Kesar does not speak. Replace a line with `Part3/voice/NN.wav`. The trunk shakes at the times of the knocks in `Part3/script.tsv`; if those change, change `KNOCKS` in `Series/part3.js` too.

### Part 4

The voices are the same again. When Kesar calls as Chhotu's mother (`maa` in `Part4/script.tsv`), she has a younger setting of the same older female voice. The drowning is not shown: a rope, a veil on the water and Kesar's look stand for it. Replace a line with `Part4/voice/NN.wav`.

### Part 5

The finale. Kesar speaks once as herself (`dulhan` in `Part5/script.tsv`), with a younger setting of the same female voice and no ghost effect. Grown Chhotu and his daughter are in `Series/cast5.js`; the sets are in `Series/sets5.js`. The end card says ऐसी और कहानियाँ because no part follows. Replace a line with `Part5/voice/NN.wav`.

## Cast

| Who | Look |
|-----|------|
| दादी | About 70, silver hair, white cotton sari with a red border, green blouse, tulsi beads, chin tattoo |
| छोटू | 10, white vest, blue shorts, silver amulet, black thread on the ankle, a tuft of hair that never lies down |
| केसर | Drowned bride. Part 1 shows only her wet hands, eyes and smile |

In Part 2 her back, hair and red bridal dress appear, but not her whole face. Part 3 shows her face as a living bride, in the photograph with young Dadi (`Series/cast3.js`). All three are new. The drawing style, light and hand-drawn faces come from the Chhutki series.

## Build

`bash Dadi/Series/build.sh 1` records missing lines, times them, makes the sound, draws the film and checks it.

`node Dadi/Series/render.mjs 1 sheet` draws two frames of every shot to `Part1/work/sheet1.jpg` and `sheet2.jpg`. With seconds in place of `sheet`, it draws those moments to `look1.jpg`.
