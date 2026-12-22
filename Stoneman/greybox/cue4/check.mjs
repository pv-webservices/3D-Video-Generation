// Verify the cue 4 render: files, timing, continuity with the pilot, contacts and framing.
import {writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
import {checkVideos,psnr,onScreen,CAPTION_TOP} from '../cues.mjs'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const FIRST=312,CUT=342,LAST=407
const {report,frames,voice}=checkVideos({cue:4,first:FIRST,last:LAST})
// The pilot ends on frame 311 and cue 4 starts on 312 with the same camera and route.
const join=psnr('review/pilot-311.jpg','review/plain0.jpg')

const map=frames.filter(x=>x.map),dusk=frames.filter(x=>!x.map)
assert.equal(map.length,CUT-FIRST)
const fade=map.map(x=>x.routeOpacity)
assert(fade.slice(0,4).every(a=>a===1)&&fade.at(-1)===0&&fade.every((a,i)=>!i||a<=fade[i-1]),'Route fades once, fully')

const base=dusk[0],dist=(a,b)=>1000*Math.hypot(...a.map((v,i)=>v-b[i]))
const result={join:{psnr:join},routeGoneAt:map.find(x=>x.routeOpacity===0).f,seat:report,voice,
 maxSoleErrorMM:0,maxGripDriftMM:0,maxKneeHandDriftMM:0,palmNearMM:Infinity,palmIntrusionMM:0,blocked:[],captionOverlap:[],faceFrames:0,potFrames:0}
for(const x of dusk){
 result.maxSoleErrorMM=Math.max(result.maxSoleErrorMM,...x.soles.map((z,i)=>1000*Math.abs(z-report.ankleGround[i])))
 result.maxGripDriftMM=Math.max(result.maxGripDriftMM,dist(x.grip,base.grip))
 result.maxKneeHandDriftMM=Math.max(result.maxKneeHandDriftMM,dist(x.knee,base.knee))
 result.palmNearMM=Math.min(result.palmNearMM,1000*x.palm.near)
 result.palmIntrusionMM=Math.min(result.palmIntrusionMM,1000*x.palm.deepest)
 if(x.blocked)result.blocked.push([x.f,x.blocked])
 // Each subject must clear the captions while the camera frames it: the pot until the move
 // starts, his eyes once the camera has turned to him. The pot may exit through the band.
 for(const [name,p,framed] of [['eye',x.eye,x.f>=372],['pot',x.pot,x.f<=358]]){
  if(!onScreen(p))continue
  result[name==='eye'?'faceFrames':'potFrames']++
  if(framed&&p[1]>CAPTION_TOP-40)result.captionOverlap.push([x.f,name,p.map(Math.round)])
 }
}
for(const k of Object.keys(result))if(typeof result[k]==='number')result[k]=+result[k].toFixed(3)
writeFileSync('review/checks.json',JSON.stringify(result,null,2))
console.log(result)
assert(join==='inf'||join>30,'The first frame continues the pilot overhead view')
assert(result.maxSoleErrorMM<.5&&result.maxGripDriftMM<.1&&result.maxKneeHandDriftMM<.1,'Contacts hold through the breath')
assert(result.palmNearMM<3&&result.palmIntrusionMM>-1,'The palm rests on the pot without entering it')
assert.deepEqual(result.blocked,[],'Nothing comes between the lens and the subject')
assert.deepEqual(result.captionOverlap,[],'Eyes and pot stay above the caption band')
assert(LAST+1-(FIRST+voice.speechFrames[1])>=12,'At least half a second of silence on his face')
assert(dusk.filter(x=>x.f>=390).every(x=>onScreen(x.eye)),'The hold stays on his face')
console.log('PASS cue 4')
