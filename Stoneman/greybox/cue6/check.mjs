// Verify the cue 6 render: files, feet and hand contacts, the order of the trade and the framing.
import {writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
import {checkVideos,onScreen,CAPTION_TOP} from '../cues.mjs'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const FIRST=504,LAST=599
// Frames from 504 at which each stage of the trade must be complete (see main.js).
const ROPE_OFF=21,LAST_COIN_LANDS=47,PICK=60,SEATED=84
const {report,frames,voice}=checkVideos({cue:6,first:FIRST,last:LAST})
const ground=report.spot[2],mm=v=>+(1000*v).toFixed(3)

const result={report,voice,maxSoleErrorMM:{},maxReachMM:{},palmLow:[],palmOff:[],blocked:[],
 ropeOffPalmAt:null,coinsOnPalm:[],coinsTakenAt:null,seatGapAfterClose:0}
for(const x of frames){
 const u=x.f-FIRST
 for(const [who,soles] of Object.entries(x.soles))
  result.maxSoleErrorMM[who]=Math.max(result.maxSoleErrorMM[who]??0,...soles.map(z=>mm(Math.abs(z-ground))))
 for(const [arm,gap] of Object.entries(x.reachMM))result.maxReachMM[arm]=Math.max(result.maxReachMM[arm]??0,gap)
 if(!onScreen(x.palm))result.palmOff.push(x.f)
 else if(x.palm[1]>CAPTION_TOP-40)result.palmLow.push(x.f)
 if(x.blocked)result.blocked.push([x.f,x.blocked])
 if(!x.ropeOnHand&&result.ropeOffPalmAt===null)result.ropeOffPalmAt=u
 if(x.ropeOnHand&&result.ropeOffPalmAt!==null)result.ropeBack=u
 // Between the last coin landing and the toolseller's grab, all four coins rest where they fell.
 if(u>=LAST_COIN_LANDS&&u<PICK)result.coinsOnPalm.push(Math.max(...x.coinLift))
 if(result.coinsTakenAt===null&&u>=PICK&&x.coinLift.every(d=>d>5))result.coinsTakenAt=u
 if(u>=SEATED)result.seatGapAfterClose=Math.max(result.seatGapAfterClose,x.seatGap)
}
result.coinsOnPalm=Math.max(...result.coinsOnPalm)
writeFileSync('review/checks.json',JSON.stringify(result,null,2))
console.log(result)

assert(Object.values(result.maxSoleErrorMM).every(e=>e<.5),'All three stand with their feet planted')
assert(Object.values(result.maxReachMM).every(e=>e<1),'Every hand reaches what it holds')
assert.deepEqual([result.palmOff,result.palmLow],[[],[]],'The palm stays in frame above the captions')
assert.deepEqual(result.blocked,[],'Nothing comes between the lens and the palm')
assert(result.ropeOffPalmAt>=10&&result.ropeOffPalmAt<=ROPE_OFF+2&&!result.ropeBack,'The tether lies on his palm, then leaves it for good before the coins come')
assert(result.coinsOnPalm<.01,'The coins lie still on his palm until they are taken')
assert(result.coinsTakenAt!==null&&result.coinsTakenAt<=PICK+4,'The coins leave his palm before the hammer arrives')
assert(result.seatGapAfterClose<.01,'The handle sits in his closed fist to the end')
console.log('PASS cue 6')
