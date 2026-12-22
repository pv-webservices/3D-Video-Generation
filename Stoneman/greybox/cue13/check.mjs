// Verify the cue 13 render: files, feet on the ground and on the pedals, hands on the bars, the
// villagers entering one end while the cyclist leaves the other, and the final view of the whole cut.
import {writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
import {checkVideos,onScreen,CAPTION_TOP} from '../cues.mjs'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const FIRST=1224,LAST=1319
// The two ends of the passage, metres along the cut (passage.js: ENTRY and MOUTH + 0.4).
const SOUTH=-.4,NORTH=13.8
const {report,frames,voice}=checkVideos({cue:13,first:FIRST,last:LAST})
const end=frames.at(-1)
const result={report,voice,maxSoleErrorMM:0,maxReachMM:{},
 walkersStart:frames[0].walkerT,walkersEnd:end.walkerT,riderStart:frames[0].riderT,riderEnd:end.riderT,
 endFrame:{entrances:end.entrances,walkers:end.walkers,rider:end.rider,blocked:end.blocked}}
for(const x of frames){
 result.maxSoleErrorMM=Math.max(result.maxSoleErrorMM,...x.soles.map(z=>Math.abs(z)*1000))
 for(const [k,gap] of Object.entries(x.reachMM))result.maxReachMM[k]=Math.max(result.maxReachMM[k]??0,gap)
}
writeFileSync('review/checks.json',JSON.stringify(result,null,2))
console.log(result)

const clear=p=>onScreen(p)&&p[1]<=CAPTION_TOP-40
assert(result.maxSoleErrorMM<.5,'Planted feet stay on the ledge and floor')
assert(Object.values(result.maxReachMM).every(e=>e<1),'The cyclist\'s feet stay on the pedals and his hands on the bars')
assert(result.walkersStart.every(t=>t<SOUTH)&&result.walkersEnd.every(t=>t>SOUTH+1.5),'The villagers walk in at the south entrance')
assert(result.riderStart<NORTH-4&&result.riderEnd>NORTH+2,'The cyclist rides out of the north end')
assert(end.entrances.every(clear),'The last frame shows both entrances above the captions')
assert([...end.walkers,end.rider].every(clear),'The villagers and the cyclist are in the last frame')
assert(end.blocked.every(b=>b===null),'Nothing hides them from the high camera')
console.log('PASS cue 13')
