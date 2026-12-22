// Verify the cue 12 render: files, his feet and hands, the walk out and the framing: both walls and
// open sky in frame while the camera backs out across the mouth.
import {writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
import {checkVideos,onScreen,CAPTION_TOP} from '../cues.mjs'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const FIRST=1104,LAST=1223
// The mouth of the passage, metres along the cut (passage.js), and the frame from which rays
// through both sides of the picture must meet the rock walls.
const MOUTH=13.4,WALLS_FROM=40
const {report,frames,voice}=checkVideos({cue:12,first:FIRST,last:LAST})
const result={report,voice,maxSoleErrorMM:0,maxReachMM:{},headOff:[],headLow:[],blocked:[],noSky:[],wallsOff:[],
 lensStart:frames[0].lensT,lensEnd:frames.at(-1).lensT,minLensToHead:Infinity}
for(const x of frames){
 const u=x.f-FIRST
 result.maxSoleErrorMM=Math.max(result.maxSoleErrorMM,...x.soles.map(z=>Math.abs(z)*1000))
 for(const [arm,gap] of Object.entries(x.reachMM))result.maxReachMM[arm]=Math.max(result.maxReachMM[arm]??0,gap)
 if(!onScreen(x.head))result.headOff.push(x.f)
 else if(x.head[1]>CAPTION_TOP-40)result.headLow.push(x.f)
 if(x.blocked)result.blocked.push([x.f,x.blocked])
 if(!x.sky.every(Boolean))result.noSky.push(x.f)
 if(u>=WALLS_FROM&&!x.walls.every(n=>n==='Rock mass'))result.wallsOff.push([x.f,x.walls])
 result.minLensToHead=Math.min(result.minLensToHead,x.lensToHead)
}
writeFileSync('review/checks.json',JSON.stringify(result,null,2))
console.log(result)

assert(result.maxSoleErrorMM<.5,'Planted feet stay on the floor')
assert(Object.values(result.maxReachMM).every(e=>e<1),'Both hands reach their targets with the tools')
assert.deepEqual([result.headOff,result.headLow,result.blocked],[[],[],[]],'His face stays in frame above the captions, in clear view')
assert.deepEqual(result.noSky,[],'Open sky fills the top of every frame')
assert.deepEqual(result.wallsOff,[],'Both rock walls stay in frame once he is walking')
assert(result.lensStart>MOUTH&&result.lensStart<MOUTH+.5&&result.lensEnd>MOUTH+4,'The camera backs out across the exit')
assert(result.minLensToHead>1.2,'The lens keeps its distance')
console.log('PASS cue 12')
