import {writeFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'

// Short screen-readable phrases adapted from meu-caramelo/Roteiro.md. Time in frames.
const lines=[
 [0,'How do you rescue'],[31,'a horse stranded'],[60,'on a roof?'],
 [88,'Days earlier,'],[112,'a levee broke'],[141,'in Canoas,'],[166,'stranding Caramelo.'],
 [210,'On the slippery roof,'],[247,'one wrong step'],[279,'could send him'],[304,'into the flood.'],
 [332,'Firefighters'],[358,'paddled slowly'],[383,'toward him.'],
 [408,'A vet climbed up'],[443,'and fitted him'],[473,'with a halter.'],
 [508,'With the raft'],[534,'alongside,'],[560,'they sedated him.'],
 [592,'That let the team'],[624,'lay him down'],[654,'inside a raft.'],
 [686,'A motorboat'],[710,'towed him'],[734,'to dry land.'],
 [760,'At the hospital,'],[789,'about 90 minutes'],[821,'after he arrived,'],
 [856,'Caramelo was'],[883,'back on his feet.'],
 [912,'In December,'],[943,'the university'],[974,'that cared for him'],[1006,'adopted him.']
]
const time=f=>{const t=Math.floor(f*100/24);return '0:00:'+String(Math.floor(t/100)).padStart(2,'0')+'.'+String(t%100).padStart(2,'0')}
const header='[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: Rescue,Arial Black,53,&H0031DCFF,&H0031DCFF,&H001A1016,&H7806020D,-1,0,0,0,100,100,0,0,1,4.3,2,2,28,28,242,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
const ass=header+lines.map(([f,words],i)=>'Dialogue: 0,'+time(f)+','+time(lines[i+1]?.[0]??1040)+',Rescue,,0,0,0,,{\\fad(42,42)\\fscx94\\fscy94\\t(0,100,\\fscx100\\fscy100)}'+words).join('\n')+'\n'
const dir='caramelo/preview/'
writeFileSync(dir+'Caramelo.ass',ass)
execFileSync('ffmpeg',['-y','-loglevel','error','-i',dir+'Caramelo.mp4','-vf','ass='+dir+'Caramelo.ass','-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',dir+'Caramelo-captioned.mp4'],{stdio:'inherit'})
