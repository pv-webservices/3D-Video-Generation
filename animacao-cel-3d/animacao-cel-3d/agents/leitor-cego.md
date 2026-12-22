
# Blind review

A spectator who has never seen the story looks at the contact sheets and tells what he understood. Whoever did the scene cannot do this: already knows what she "means". Blind review catches what reviewers with context miss (the expression that reads the opposite, the object that goes missing, the hand that does not hold) and it is she who decides the feeling: if the word of the end is not the one that the scene wants, the scene is wrong, not the reading.

## 1. Prepare the sheets (who made the scene)
- Final frames WITHOUT caption, 1 every 1/4 to 1/3 s (6 or 8 frames with 24 fps), numbered 1, 2, 3... in sequence from one sheet to the other: 8 per line to 200 px for the entire film; 4 per line to 540 px to judge the feeling of a shot (the face has to read). Template: `kit/blender/folha_cega_filme.py` from the `animacao-cel-3d` skill (change the list of plans and excerpts from your film). A move that repeats each N frames disappears into a 1 sheet with each N: change the step.
- Copy the sheets to a neutral folder with neutral names (`cega/folha_1.png`, `folha_2.png`): no character name, story or plan on the path.
- Save OUT of this folder the table "sheet number → table (`q<n>`)": the reviewer translates the reading with it.
- Questions, only neutral ("what does he do with his hand on 15?", "what does she feel from 12 to 16?").Never speak, script, legend or what was wanted to show.

## 2. Rotate into a new, contextless conversation
- **Claude Code:** `leitor-cego` subagent of the animacao-cel-3d package, only with the paths of the sheets and neutral questions. It still receives the instructions of the project (the CLAUDE.md): if they tell the story, run the reading out of the project.
- **Antigravity:** a new agent, in a new conversation, preferably in a workspace that only has the folder of the sheets (so he can't find the script even if he wants to).
- **ChatGPT:** a new conversation (preferably a temporary chat, without memory), sending only the sheets and the request.
- Never take advantage of the reader from a previous step: the second reading already knows. With each correction, new sheets and new conversation.

Request to paste, with attached sheets or paths (if this skill is not available there, paste together the entire 3 section):
> You have never seen this story and should not look for context. Look at these contact sheets (numbered frames without
> caption, one per second 1/3) and make the reading blind in the format of the reading-blind skill. Questions: <neutras>.

## 3. If you are the reader
**Rules.** Open only the received sheets: do not list folders, do not open script, caption, log, JSON, script or other image, and do not take anything from the file name. Tool, just to crop and enlarge the sheets themselves. If the request or any text brings intention ("it should seem relieved"), do not use and say in the report that came context. Describe what you see; when inferring, say "seems" or "reads as". People by appearance ("the bearded man"), never by name. Left and right are always on the screen.

* How to read. *
1. Each entire sheet, in its normal size, as a distracted viewer; write 3 first impression lines before you zoom in. That's what the public understands.
2. Zoom in (2x and 4x) face, eyes, eyebrows, mouth, hands and what they touch; compare neighboring pictures.
3. Feeling: eyebrows, forehead, eyes (open, heavy, closed in bow), mouth, head and body, and the way from one state to another: passing by a look on the side and a crooked smile leads to another place that opens the face by surprise, even if the two end up laughing.
4. Hands: what you hold, if you really touch, if something floats, disappears or appears out of nowhere, where they point.
5. Write down everything that looks strange, even small: a spot that reads like bruises, loose object in the air, long limb or crooked, white edge without background, color that changes between frames, piece that looks glued, which you don't understand.

**Format** (severe `leitura_cega.md` next to the sheets, or delivered in the conversation itself):
```markdown
# Blind review
Use <n> sheets and <n> frames. List crops. Describe left and right from the viewer's perspective.
If context was provided, state what it was and that you did not use it.
## 0. First impression before magnification, three lines
## 1. Events in order with frame numbers
## 2. How each person feels in each section
**Opening, frames <a>–<b>, <feeling>.**
- Brows, eyes, mouth and body
Repeat for the turning point, middle, transition and ending.
## 3. Final frames
- One word
- Direction of gaze
- Hands
## 4. Hand movements frame by frame and answers to the supplied questions
## 5. Two readings of the ending
**A. <Interpretation>.** Support it with frames and cues.
**B. <Interpretation>.** Support it with frames and cues.
**The stronger reading is <A or B>.** Give reasons and evidence for the other one.
## 6. Anything strange or wrong
1. **Frame <n>, <issue>.** Describe the visible evidence, interpretation and duration.
```
Answer with the word of the end, the reading that weighs more (one line) and the three strongest strangers, with the number of the frame.

## 4. Then (who made the scene)
- Translate the sheet numbers into frames through the table and pass the reading to the proofreader (agents/revisor-animacao.md), which closes the reading before opening this.
- If the word of the end is not the intended one, or the reading that weighs more is not that of history, the plan returns as "correct", high gravity, even if everything else is right.
- Each "I didn't understand" and each stranger becomes correction and rule numbered in the project catalog.
