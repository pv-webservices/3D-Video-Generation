"""Short English captions for the Hindi reading. All cue boundaries are at 24 fps."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
# Each row holds the start of one caption. Slashes mark deliberate line breaks.
phrases=[
 (0,'In 1959,'),
 (1,'while crossing'),
 (1.79,'a ridge in Bihar,'),
 (2.75,'Falguni Devi slipped.'),
 (4,'She was bringing/her husband,'),
 (5.29,'Dashrath Manjhi,/some water.'),
 (8,'From their village,/Gehlaur,'),
 (9.58,'the road to the hospital'),
 (11.04,'wound around the hill.'),
 (13,'Before they could/get her there,'),
 (14.83,'Falguni died.'),
 (17,'Dashrath decided'),
 (18.54,'to cut a path straight/through the hill.'),
 (21,'To buy a hammer/and chisel,'),
 (23.04,'he sold his goats.'),
 (25,'In 1960,'),
 (26.5,'Dashrath struck/the first blow.'),
 (29,'Some villagers/called him mad.'),
 (32,'Ten years later,'),
 (33.21,'they could see a notch/in the ridge.'),
 (37,'Some who’d mocked him'),
 (38.71,'even pitched in.'),
 (41,'Dashrath kept cutting'),
 (43,'until the path ran/all the way through.'),
 (46,'In 1982,'),
 (47.42,'after twenty-two years,'),
 (49,'he walked out/the other side.'),
 (51,'The passage stretched'),
 (52.58,'about 110 metres.'),
 (55,'Now, anyone/carrying water'),
 (57.33,'could walk/straight through.')
]
def stamp(frame,ass=False):
    scale=100 if ass else 1000
    t=round(frame*scale/24)
    sec,tail=divmod(t,scale)
    mm,ss=divmod(sec,60)
    if ass:return f'0:{mm:02}:{ss:02}.{tail:02}'
    return f'00:{mm:02}:{ss:02},{tail:03}'

def build():
    head="""[Script Info]
Title: Stoneman | Hindi narration with English captions
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: English,Arial Black,51,&H0028DAFF,&H0028DAFF,&H00200F18,&H70000000,-1,0,0,0,100,100,0,0,1,4,1,5,24,24,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    srt=[]
    vtt=['WEBVTT\n']
    frames=[round(t*24) for t,_ in phrases]+[1440]
    assert frames[0]==0 and min(b-a for a,b in zip(frames,frames[1:]))>=18
    for i,(_,txt) in enumerate(phrases):
        a,b=frames[i:i+2]
        timing=stamp(a)+' --> '+stamp(b)
        line=txt.replace('/','\n')
        srt.append(f'{i+1}\n{timing}\n{line}\n')
        vtt.append(timing.replace(',','.')+'\n'+line+'\n')
        text=txt.replace('/',r'\N')
        head+=f'Dialogue: 0,{stamp(a,True)},{stamp(b,True)},English,,0,0,0,,'+r'{\pos(360,1040)}'+text+'\n'
    Path('Stoneman-EN.srt').write_text('\n'.join(srt),encoding='utf-8')
    Path('Stoneman-EN.vtt').write_text('\n'.join(vtt),encoding='utf-8')
    Path('work/captions.ass').write_text(head,encoding='utf-8')
    print(len(phrases),'English cues,',frames[-1],'frames')

if __name__=='__main__':build()
