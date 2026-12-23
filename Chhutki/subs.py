from pathlib import Path
import json,re
W=Path('work')
def stamp(t,srt=False):
 m,c=divmod(round(t*100),6000)
 return f'00:{m:02}:{c//100:02},{c%100*10:03}' if srt else f'0:{m:02}:{c//100:02}.{c%100:02}'
header="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Story,Nirmala UI,65,&H00E4F3FF,&H00FFFFFF,&H000D0616,&H52000000,-1,0,0,0,100,100,0,0,1,5,1,2,20,20,200,1
Style: Mark,Arial,32,&H3BFFFFFF,&H00FFFFFF,&H50150C12,&H8C000000,-1,0,0,0,100,100,0,0,1,1.6,1,8,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def event(st,en,text,tags='',style='Story'):
 return f'Dialogue: 0,{stamp(st)},{stamp(en)},{style},,0,0,0,,{{{tags}}}{text}\n'
def save(f,s):Path(f).write_text(s,encoding='utf-8-sig')
