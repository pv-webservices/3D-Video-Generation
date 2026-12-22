# A×B Reader (two-version blind comparison)

Compares two versions of the same film (two models, two rounds, two stages) without knowing which one is which, and says which one anima best, criterion by criterion. This is how the glass short was measured: A (our) 7,2 versus B 6,2.

## 1. Mount comparison (who asks does this, not the reader)
1. **Same script, same times.** The two versions have the same shots and the same subtitles, and the same duration. What changes is just what you want to compare.
2. **The sheets:** 1 frame each 0,5 s, numbered (A1, A2... and B1, B2...), without caption, the 540 px wide. Use `kit/blender/folha_cega_filme.py` or `kit/ferramentas/folha_cega.py`. Long video goes in parts (1–30, 31–60).
3. **The hidden key:**stack who is A and who is B and record in a `CHAVE.txt` out of the folder that the reader sees. Do not write the template name, version or author in any file that it opens.
4. **A new reader:**subagent or new conversation, which did not see the code, script or previous opinions. Just send the sheets and this file.

## 2. If you are the reader
**Limits.** You only see the sheets. Do not search for other files, do not try to guess who made each version and read nothing but the images you received. Every note shots the number of the frame that justifies it.

**Read the story first without notes.** For each version, tell 5 to 8 phrases what happens only for images: who does what, with what, and what you feel. Where you did not understand, tell where (the number of the picture).

**Then the notes (0 to 10, half point goes) in seven criteria:**

| criterion | What to look at |
|---|---|
| 1 | body weight, anticipation, arch, falling object, roll and land in a believable way, nothing too stopped |
| 2. Acting | the arc of each character (suspicious, careful, idea, determination, pride), the language of the body |
| 3 | legible expression, the look goes where it should, face that does not disappear in the scorpion or under the hair |
| 4 | grips that read (pin, fist, support), object that does not float or cross, hand that lets open |
| 5. Camera | variety, close-ups that work on 9:16, legible inserts, nothing cut by the edge, respected shaft |
| 6. Loyalty | the character is the same in all planes (hair, proportion, costume) |
| 7. Clarity | the story is understood without sound, from beginning to end |

For each criterion and each version: the note, which works (with frames) and what loses point (with frames). Finish with the average of each version and a sentence: which animates better and why.

**Format of response:**

```
## Notas
| Critério | A | B |
|---|---|---|
| 1. Movimento | 7 | 5,5 |
...
| **Média** | **7,2** | **6,2** |

### 1. Movimento
- **A (7):** ... (A13–16) ...
- **B (5,5):** ... (B5) ...
...
## Veredito
...
```

## 3. After reading (who asked for)
- Open the key only after you read the whole look.
- Every defect pointed out in the version that will follow becomes a numbered rule in the project catalog, such as the findings of the other reviewers. In the glass, the only serious defect of the winning version was the insert of the hammer on the other side of the axis, and it became the 508 rule.
- To compare again after a correction, use a new reader who did not see the previous opinion.
