// Verify the cue 11 render: files, his feet and hands, the wall's fall, the sun reaching his feet
// once it is down, and the framing.
import {writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
import {checkVideos,onScreen,CAPTION_TOP} from '../cues.mjs'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const FIRST=984,LAST=1103
// From frame 984: the wall starts to tip at 50 and lies flat from 67 (see main.js).
const FALL=50,DOWN=67
const {report,frames,voice}=checkVideos({cue:11,first:FIRST,last:LAST})
const result={report,voice,maxSoleErrorMM:0,maxReachMM:{},headOff:[],headLow:[],blocked:[],
 litBeforeFall:[],shadedAfterFall:[],firstLit:null,tipsEarly:[],wallUnderFloor:[],feetLowAtEnd:[]}
for(const x of frames){
 const u=x.f-FIRST
 result.maxSoleErrorMM=Math.max(result.maxSoleErrorMM,...x.soles.map(z=>Math.abs(z)*1000))
 for(const [arm,gap] of Object.entries(x.reachMM))result.maxReachMM[arm]=Math.max(result.maxReachMM[arm]??0,gap)
 if(!onScreen(x.head))result.headOff.push(x.f)
 else if(x.head[1]>CAPTION_TOP-40)result.headLow.push(x.f)
 if(x.blocked)result.blocked.push([x.f,x.blocked])
 const lit=x.feetLit.every(Boolean)
 if(u<FALL&&x.feetLit.some(Boolean))result.litBeforeFall.push(x.f)
 if(u>=DOWN&&!lit)result.shadedAfterFall.push(x.f)
 if(lit&&result.firstLit===null)result.firstLit=u
 if(u<FALL&&x.angle!==0)result.tipsEarly.push(x.f)
 if(x.wallLow<-.002)result.wallUnderFloor.push([x.f,x.wallLow])
 if(u>=DOWN+20&&!onScreen(x.feet))result.feetLowAtEnd.push(x.f)
}
writeFileSync('review/checks.json',JSON.stringify(result,null,2))
console.log(result)

assert(result.maxSoleErrorMM<.5,'His feet stay planted')
assert(Object.values(result.maxReachMM).every(e=>e<1),'Both fists reach the chisel and hammer')
assert.deepEqual([result.headOff,result.headLow,result.blocked],[[],[],[]],'His head stays in frame above the captions, in clear view')
assert.deepEqual([result.tipsEarly,result.wallUnderFloor],[[],[]],'The wall stands until the last blow and never sinks into the floor')
assert(frames.at(-1).angle>1.5,'The wall ends lying on the landing')
assert.deepEqual(result.litBeforeFall,[],'His feet are in the wall\'s shadow while it stands')
assert(result.firstLit!==null&&result.firstLit<=DOWN&&result.shadedAfterFall.length===0,'Sunlight reaches his feet as the wall goes down and stays')
assert.deepEqual(result.feetLowAtEnd,[],'His sunlit feet are in frame at the end')
console.log('PASS cue 11')
