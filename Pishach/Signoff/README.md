# तब तक… पलक मत झपकाना।

[Compare Episode 5 before and after](Before-and-after.mp3) · [Episode 6 voice preview](listen6.wav)

The original line plays first in the comparison. The second performance has a pause after “तब तक”, a sharper “मत” and a soft falling “झपकाना”. The same local narrator is retained. The original recording was reshaped with Praat pitch and duration controls, a breath layer built from the vowel spectrum and a short stereo decay.

- [Episode 3 alternate ending](../Part3/Suspense/Pishachon-Ka-Gaon-Part-3-Suspense.mp4) preserves the chief’s taunt. The new 3.25-second tag reprises the boy’s eyes from the same episode. The original exports are unchanged. Matching Hindi and English SRT files are in the Suspense folder.
- [Episode 4](../Part4/Pishachon-Ka-Gaon-Part-4.mp4) and [Episode 5](../Part5/Pishachon-Ka-Gaon-Part-5.mp4) have revised captioned and clean editions. [Original files](original) are preserved. The [comparison report](match.json) checks that the encoded video streams and the earlier mix samples match.
- [Episode 6 mixer](../Part6/mix.py) now uses the revised performance on the final cue. Its voice placement was tested in isolation during production. The voice preview excludes the episode score.

## Rebuild

Normal episode builds read the checked-in voice and air WAV files from this folder. Run the existing mix and finish commands in each episode directory. The original short take is still used to determine the picture duration. Keep that take unchanged. The revised audio fits the existing caption and visual reveal.

To regenerate the performance files, run these commands from the Pishach directory. The Python 3.11 dependencies are installed locally under Signoff/.tools. The remaining scripts use the project Python environment.

```powershell
py -3.11 Signoff/performance.py
../.venv/Scripts/python.exe Signoff/color.py
../.venv/Scripts/python.exe Signoff/append3.py
```

After rebuilding Episodes 4 and 5, run `../.venv/Scripts/python.exe Signoff/check.py` to compare them to the saved originals and test the Episode 6 cue independently.
