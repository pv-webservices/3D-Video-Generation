// Verify the cue 5 render: files, timing, contacts, the mark on the rock and the overhead line.
import {writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
import {checkVideos,onScreen,CAPTION_TOP} from '../cues.mjs'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const FIRST=408,CUT=452,LAST=503
// The overhead view cue 4 leaves: distance and azimuth at its last map frame.
const CUE4_MAP={d:104.8,a:1.6,e:86}
const {report,frames,voice}=checkVideos({cue:5,first:FIRST,last:LAST})

const near=frames.filter(x=>!x.map),map=frames.filter(x=>x.map)
assert.equal(near.length,CUT-FIRST)
const clearOfCaptions=p=>onScreen(p)&&p[1]<CAPTION_TOP-40
const mm=v=>+(1000*v).toFixed(3)
const result={report,voice,maxSoleErrorMM:0,strokeGapMM:[Infinity,-Infinity],minTipGapMM:Infinity,strokeFrames:0,
 blocked:[],markHidden:[],handLow:[],sightHandFrames:0,mapStart:null,lineEnd:null,lineIssues:[]}
for(const x of near){
 result.maxSoleErrorMM=Math.max(result.maxSoleErrorMM,...x.soles.map((z,i)=>mm(Math.abs(z-report.ankleGround[i]))))
 result.minTipGapMM=Math.min(result.minTipGapMM,mm(x.tipGap))
 if(x.stroke>=0){
  result.strokeFrames++
  result.strokeGapMM=[Math.min(result.strokeGapMM[0],mm(x.tipGap)),Math.max(result.strokeGapMM[1],mm(x.tipGap))]
 }
 if(x.blocked)result.blocked.push([x.f,x.blocked])
 // Once the camera has tilted down, the mark and the scratching hand stay above the captions.
 if(x.f>=436&&!clearOfCaptions(x.top))result.markHidden.push(x.f)
 if(x.f>=434&&!clearOfCaptions(x.hand))result.handLow.push(x.f)
 if(clearOfCaptions(x.sightHand))result.sightHandFrames++
}
const [start]=map
result.mapStart={f:start.f,d:start.d,a:start.a,e:start.e}
const grow=map.map(x=>x.grow)
for(const x of map){
 for(const [name,p] of [['mark',x.mark],['head',x.head],['hospital',x.hospital]])if(!clearOfCaptions(p))result.lineIssues.push([x.f,name])
}
result.lineEnd={f:map.find(x=>x.grow===1)?.f,mark:map.at(-1).mark.map(Math.round),hospital:map.at(-1).hospital.map(Math.round)}
const secondPhrase=voice.pauseFrames.map(([,b])=>FIRST+b).find(f=>Math.abs(f-CUT)<=4)
result.secondPhrase=secondPhrase
writeFileSync('review/checks.json',JSON.stringify(result,null,2))
console.log(result)

assert(result.maxSoleErrorMM<.5,'Feet stay planted')
assert(result.strokeFrames>=14&&result.strokeGapMM[0]>=0&&result.strokeGapMM[1]<3,'The stone point rides the rock on both strokes')
assert(result.minTipGapMM>-1,'The stone never enters the rock')
assert(report.grooveLength>.2,'A mark at least 20 cm long')
assert.deepEqual(result.blocked,[],'Nothing comes between the lens and the subject')
assert.deepEqual([result.markHidden,result.handLow],[[],[]],'Mark and hand stay above the caption band')
assert(result.sightHandFrames>=12,'The sighting hand reads for half a second')
assert.deepEqual(result.mapStart,{f:CUT,...CUE4_MAP},'The overhead view is the one cue 4 left')
assert(grow.every((g,i)=>!i||g>=grow[i-1])&&result.lineEnd.f<=LAST-12,'The line draws once and holds')
assert.deepEqual(result.lineIssues,[],'Mark, line head and hospital stay on screen above the captions')
assert(secondPhrase,'"…straight through the hill" starts within 4 frames of the cut')
console.log('PASS cue 5')
