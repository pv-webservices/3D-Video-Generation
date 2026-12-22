# Female Hindi voices

Listen to [Amma with the narrator and score](Amma-Hindi-preview.wav) or [all 13 lines in their mixes](mixes/all-cues.wav). The full stereo soundtracks are in `mixes/Part1`, `Part2`, `Part3` and `Part6`. Each folder contains `mix.wav`, isolated speech in `narration.wav` and a cue sheet in `female-cues.json`. The original movies and their working soundtracks remain separate.

| Role | Hindi voice | Sample |
| --- | --- | --- |
| Amma in Pishach | `hf_beta` | [Listen](hf_beta.wav) |
| Other female character | `hf_alpha` | [Listen](hf_alpha.wav) |

## New dialogue

Run commands in PowerShell from the project root. To record a single line locally, use

```powershell
py -3.14 voice/hindi.py --voice hf_alpha --text "आवाज़ नीचे से आ रही है।" --output voice/example.wav
```

For a new episode, put a complete `speakers.json` beside its UTF-8 `lines.txt`. Use the actual numerical cue IDs. For example, if Amma speaks cue 7 and another woman speaks cue 12, use

```json
{"7":"amma","12":"female"}
```

The local file takes precedence over the episode map in `voice/cast.json`. Leave narration and male dialogue out of this file. For shared lines, place each quote separately on the timeline. See Part 1 cues 202 and 213 for a quote with its own ID, source line and exact text. An optional `reading` can provide pronunciation context and `segment` keeps only the specified start and end in seconds. Review the cropped word by ear.

Run `py -3.14 voice/roles.py <episode-directory>` to generate the required takes under `voice/takes`. Use the rendered 24 kHz mono takes at natural pitch when planning a new timeline. Keep the same character mapping between episodes.

## Rehearse an existing episode

```powershell
py -3.14 voice/roles.py
foreach ($n in 1,2,3,6) {
    & ./.venv/Scripts/python.exe "Pishach/Part$n/mix.py" --cast-preview
    if ($LASTEXITCODE) { throw "Mix failed for Part $n" }
}
& ./.venv/Scripts/python.exe voice/verify.py
```

For existing cuts, the original takes supply timing and level references. The `dub` call in each mixer replaces only the marked speech before room effects and lip analysis. A missing take stops the mix. With `--cast-preview` the audition goes into `voice/mixes`. A regular mix writes to the episode's `work` folder. When adapting Part 6 for a new episode, update the cast IDs and the speaker map together.

Run the comparison before replacing working soundtracks. It checks the original timestamps, audio outside the selected lines and effect tails, and peak levels, then rebuilds the listening samples and `verified.json`. Listen for clipped words and changes in emotion. For a video revision, render with updated mouth movements and check sync and the project watermark in the encoded file.

## Local runtime

The [Kokoro Hindi voices](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) run offline on CPU. The [pinned ONNX package](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/1939ad2a8e416c0acfeecc08a694d14ef25f2231) supplies `onnx/model_quantized.onnx`, `tokenizer.json`, `voices/hf_alpha.bin` and `voices/hf_beta.bin`. Keep all four directly under `voice/kokoro`. Synthesis uses Python 3.14, NumPy 2.4.4, ONNX Runtime 1.24.4 and espeakng-loader 0.2.4 installed in `voice/.tools`. Mixing uses the project's existing Python environment, SciPy and FFmpeg.
