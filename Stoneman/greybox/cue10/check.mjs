// Verify the cue 10 render: files, feet, hands on the slab and tools, the slab's path and framing.
import {writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
import {checkVideos,onScreen,CAPTION_TOP} from '../cues.mjs'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const FIRST=888,LAST=983
// From frame 888: the slab leaves the floor during the rise, from 35 (see main.js).
const RISE=35,OPENING=12
const {report,frames,voice}=checkVideos({cue:10,first:FIRST,last:LAST})
const result={report,voice,maxSoleErrorMM:{},maxReachMM:{},faceOff:[],faceLow:[],slabOff:[],blocked:[],
 slabMovesBeforeRise:[],slabBelowFloor:[],minLensToFace:Infinity,openingFaceOffset:0}
for(const x of frames){
 const u=x.f-FIRST
 for(const [who,soles] of Object.entries(x.soles))
  result.maxSoleErrorMM[who]=Math.max(result.maxSoleErrorMM[who]??0,...soles.map(z=>Math.abs(z)*1000))
 for(const [arm,gap] of Object.entries(x.reachMM))result.maxReachMM[arm]=Math.max(result.maxReachMM[arm]??0,gap)
 if(!onScreen(x.face))result.faceOff.push(x.f)
 else if(x.face[1]>CAPTION_TOP-40)result.faceLow.push(x.f)
 if(u>=RISE+10&&!onScreen(x.slab))result.slabOff.push(x.f)
 if(x.blocked)result.blocked.push([x.f,x.blocked])
 if(u<RISE&&x.slabZ!==0)result.slabMovesBeforeRise.push(x.f)
 if(x.slabZ<0)result.slabBelowFloor.push(x.f)
 result.minLensToFace=Math.min(result.minLensToFace,x.lensToFace)
 if(u<=OPENING)result.openingFaceOffset=Math.max(result.openingFaceOffset,Math.hypot(x.face[0]-360,x.face[1]-640))
}
writeFileSync('review/checks.json',JSON.stringify(result,null,2))
console.log(result)

assert(Object.values(result.maxSoleErrorMM).every(e=>e<.5),'Planted feet stay on the floor')
assert(Object.values(result.maxReachMM).every(e=>e<1),'Every hand reaches its target, and both hold the slab while it is off the floor')
assert(result.openingFaceOffset<120,'The cue opens on his face, centred')
assert.deepEqual([result.faceOff,result.faceLow,result.blocked],[[],[],[]],'His face stays in frame above the captions, in clear view')
assert.deepEqual(result.slabOff,[],'Once lifted, the slab stays in frame while he carries it')
assert.deepEqual([result.slabMovesBeforeRise,result.slabBelowFloor],[[],[]],'The slab lies still until he lifts it')
assert(frames.at(-1).slabZ>.6,'He ends carrying the slab at his belt')
assert(result.minLensToFace>.8,'The lens never crowds his face')
console.log('PASS cue 10')
