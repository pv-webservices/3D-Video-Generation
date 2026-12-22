"""Build the burned-in Hindi captions, recap tag, title slam and end card, plus Hindi and English SRT files."""
import json, os, re
from pathlib import Path
os.chdir(Path(__file__).parent)
cues = json.loads(Path('work/cues.json').read_text())
starts, TITLE = cues['starts'], cues['title']
VOICE_END = cues['drawn']-.05
GOLD, CREAM = '1FDDFF', 'DBF3FF'
SPOKEN = {8, 11, 15, 17, 21, 22, 32}                 # dialogue is always gold
STRESS = {(1, .42), (3, .48), (4, .5), (5, .33), (6, .42), (10, 0), (12, 0), (16, .42), (19, 0), (20, .34), (24, .3), (26, .4), (28, .28), (30, .55), (31, .42), (33, .46), (35, 0)}
TOP = set()                                       # captions moved to the top; never during the recap tag
END_CARD = 34

def rows():
    out = []
    for line in Path('captions.txt').read_text(encoding='utf8').splitlines():
        n, part, text = line.split(' ', 2)
        n, part = int(n), float(part)
        hindi, english = text.split(' / ')
        out.append(dict(n=n, part=part, t=starts[n-1]+part*(starts[n]-starts[n-1]), Hindi=hindi, English=english))
    for cur, nxt in zip(out, out[1:]+[None]):
        cur['end'] = nxt['t'] if nxt else VOICE_END
    first = next(r for r in out if r['n'] == 6)
    before = out[out.index(first)-1]
    before['end'] = TITLE                          # the title slam owns the end of the recap
    return out

def stamp(t, srt=False):
    c = int(round(100*t)); m, c = divmod(c, 6000)
    return f'00:{m:02}:{c//100:02},{c%100*10:03}' if srt else f'0:{m:02}:{c//100:02}.{c%100:02}'

def header(font, size):
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Story,{font},{size},&H001FDDFF,&H00FFFFFF,&H000E0912,&H7A000009,-1,0,0,0,100,100,0,0,1,5,3,2,20,20,212,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def event(a, b, tags, text, layer=1):
    return f'Dialogue: {layer},{stamp(a)},{stamp(b)},Story,,0,0,0,,{{{tags}}}{text}\n'

def pill(w, h, r):
    k = r*.45
    return (f'm {r} 0 l {w-r} 0 b {w-k:.0f} 0 {w} {k:.0f} {w} {r} l {w} {h-r} b {w} {h-k:.0f} {w-k:.0f} {h} {w-r} {h} '
            f'l {r} {h} b {k:.0f} {h} 0 {h-k:.0f} 0 {h-r} l 0 {r} b 0 {k:.0f} {k:.0f} 0 {r} 0')

def button(x, y, w, h, label, fill, ink, start, end, press, size):
    """A pill that pops in, dips when pressed, then stays lit."""
    ms = lambda t: int(1000*(t-start))
    p = ms(press)
    move = (r'\fscx40\fscy40\t(0,140,\fscx106\fscy106)\t(140,220,\fscx100\fscy100)'
            rf'\t({p},{p+70},\fscx88\fscy88)\t({p+70},{p+190},\fscx107\fscy107)\t({p+190},{p+270},\fscx100\fscy100)')
    glow = rf'\3c&HFFFFFF&\bord3\t({p},{p+90},\bord9)\t({p+90},{p+420},\bord4)'
    return (event(start, end, rf'\an5\pos({x},{y})\p1\1c&H{fill}&\shad0{glow}{move}\fad(60,120)', pill(w, h, h//2), 2)
            + event(start, end, rf'\an5\pos({x},{y-2})\fs{size}\1c&H{ink}&\bord0\shad0{move}\fad(60,120)', label, 3))

def extras():
    a, b = starts[END_CARD-1], starts[END_CARD]
    at = lambda f: a+f*(b-a)
    slam = r'\fscx165\fscy165\t(0,110,\fscx96\fscy96)\t(110,190,\fscx100\fscy100)'
    out = event(.12, starts[3], rf'\an8\pos(360,62)\fs50\bord4\1c&H{CREAM}&\fad(120,120)', 'पिछले भाग में')
    out += event(TITLE, starts[5], rf'\an5\pos(360,880)\fs66\bord5\1c&H{CREAM}&{slam}\fad(0,120)', 'भाग ७')
    out += event(TITLE+.12, starts[5], rf'\an5\pos(360,995)\fs150\bord7\1c&H{GOLD}&{slam}\fad(0,120)', 'पापा')
    out += event(a+.05, b, rf'\an5\pos(360,800)\fs84\bord6\1c&H{GOLD}&{slam}\fad(0,120)', 'आखिरी भाग के लिए')
    out += button(188, 925, 300, 104, 'FOLLOW', '1FB4FF', '1A0E12', at(.2), b, at(.46), 50)
    out += button(526, 925, 340, 104, 'SUBSCRIBE', '2A22E0', 'FFFFFF', at(.28), b, at(.72), 50)
    return out

def write(lang, font, size):
    ass, srt = header(font, size), ''
    if lang == 'Hindi':
        ass += extras()
    for i, r in enumerate(rows(), 1):
        text, key = r[lang], (r['n'], r['part'])
        srt += f"{i}\n{stamp(r['t'], True)} --> {stamp(r['end'], True)}\n"+text.replace('|', '\n')+'\n\n'
        if lang == 'Hindi' and r['n'] == END_CARD:
            continue                               # the end card says this line
        color = GOLD if lang == 'English' or r['n'] in SPOKEN or key in STRESS else CREAM
        longest = max(map(len, text.split('|')))
        z = size if longest <= 18 else int(size*18/longest)
        pos = r'\an8\pos(360,92)' if key in TOP else r'\pos(360,1136)'
        ass += event(r['t'], r['end'], rf'{pos}\fs{z}\1c&H{color}&\fad(41,41)', text.replace('|', r'\N'), 0)
    Path(f'work/{lang}.ass').write_text(ass, encoding='utf-8-sig')
    Path(f'{lang}.srt').write_text(srt, encoding='utf-8-sig')

if __name__ == '__main__':
    write('Hindi', 'Nirmala UI', 65)
    write('English', 'Arial Black', 49)
    assert not [r for r in rows() if (r['n'], r['part']) in TOP and r['t'] < TITLE], 'caption covers the recap tag'
    # The captions must say exactly what the voice says.
    tidy = lambda s: re.sub(r'\s', '', s.replace('|', ' '))
    assert tidy(''.join(r['Hindi'] for r in rows())) == tidy(Path('lines.txt').read_text(encoding='utf8'))
