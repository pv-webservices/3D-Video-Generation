// Verify the cue 9 render: files, the year count and the notch, his feet and hands, and the framing.
import {writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
import {checkVideos,onScreen,CAPTION_TOP} from '../cues.mjs'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const FIRST=768,LAST=887
const {report,frames,voice}=checkVideos({cue:9,first:FIRST,last:LAST})
const result={report,voice,years:{},maxSoleErrorMM:0,maxReachMM:{},offScreen:[],low:[],blocked:[],
 levelRises:[],heapShrinks:[],yearDrops:[],finalYearAt:null}
frames.forEach((x,i)=>{
 result.years[x.year]=(result.years[x.year]??0)+1
 result.maxSoleErrorMM=Math.max(result.maxSoleErrorMM,...x.soles.map(z=>Math.abs(z)*1000))
 for(const [arm,gap] of Object.entries(x.reachMM))result.maxReachMM[arm]=Math.max(result.maxReachMM[arm]??0,gap)
 for(const [k,p] of [['notch',x.notch],['dashrath',x.dashrath]]){
  if(!onScreen(p))result.offScreen.push([x.f,k])
  else if(p[1]>CAPTION_TOP-40)result.low.push([x.f,k])
 }
 if(x.blocked)result.blocked.push([x.f,x.blocked])
 const prev=frames[i-1]
 if(prev){
  if(x.level>prev.level)result.levelRises.push(x.f)
  if(x.heap<prev.heap)result.heapShrinks.push(x.f)
  if(x.year<prev.year)result.yearDrops.push(x.f)
 }
 if(x.year===1970&&result.finalYearAt===null)result.finalYearAt=x.f
})
writeFileSync('review/checks.json',JSON.stringify(result,null,2))
console.log(result)

assert.deepEqual(Object.keys(result.years).map(Number),[1960,1961,1962,1963,1964,1965,1966,1967,1968,1969,1970],'Every year from 1960 to 1970 is shown')
assert(Object.values(result.years).every(n=>n>=4),'Each year stays up long enough to read')
assert(result.finalYearAt!==null&&result.finalYearAt<=LAST-24,'The count reaches 1970 at least a second before the cut')
assert.deepEqual([result.levelRises,result.heapShrinks,result.yearDrops],[[],[],[]],'Time only runs forward: the notch deepens and the heap grows')
assert(frames.at(-1).level<frames[0].level-2.5,'The notch sinks more than 2.5 m over the decade')
assert(result.maxSoleErrorMM<.5,'His feet stay on the notch floor')
assert(Object.values(result.maxReachMM).every(e=>e<1),'Both fists reach the chisel and hammer')
assert.deepEqual([result.offScreen,result.low,result.blocked],[[],[],[]],'Notch and Dashrath stay in frame above the captions, in clear view')
console.log('PASS cue 9')
