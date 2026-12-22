import {readFileSync,writeFileSync} from 'node:fs'
import {execFileSync} from 'node:child_process'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const a=JSON.parse(readFileSync('review/metrics.json'))
const movie='Stoneman-pilot.mp4'
const stats=JSON.parse(execFileSync('ffprobe',['-loglevel','error','-of','json','-show_entries','stream=codec_type,codec_name,width,height,nb_frames,duration,r_frame_rate',movie]))
const [v,audio]=stats.streams
assert.equal(a.length,312)
assert.deepEqual([v.width,v.height,v.nb_frames,v.r_frame_rate,+v.duration],[720,1280,'312','24/1',13])
assert.equal(audio.codec_type,'audio')
execFileSync('ffmpeg',['-v','error','-xerror','-i',movie,'-f','null','-'])
const result={...stats,frames:a.length,maxGripDriftMM:0,supportSoleErrorMM:0,otherSoleErrorOutsideSlipMM:0,overlap:[],cues:[],reflectionFrames:0}
const time=f=>new Date(Math.round(1000*f/24)).toISOString().slice(11,23).replace('.',',')
for(const [i,x] of a.entries()){
 assert.equal(i,x.f)
 const [l,t,r,b]=x.subtitle
 const check=([u,v],name,pad)=>{if(u>=l-pad&&u<=r+pad&&v>=t-pad&&v<=b+pad)result.overlap.push([i,name,Math.round(u),Math.round(v)])}
 if(!i||a[i-1].text!==x.text)result.cues.push({start:i,text:x.text})
 if(i>=192)continue
 if(x.reflection)result.reflectionFrames++
 for(const [j,c] of x.contacts.entries()){
  const base=a[0].contacts[j].grip
  result.maxGripDriftMM=Math.max(result.maxGripDriftMM,1000*Math.hypot(...c.grip.map((p,k)=>p-base[k])))
  if(j)result.supportSoleErrorMM=Math.max(result.supportSoleErrorMM,Math.abs(c.foot)*1000)
  if(!j&&(i<=5||i>=18))result.otherSoleErrorOutsideSlipMM=Math.max(result.otherSoleErrorOutsideSlipMM,Math.abs(c.foot)*1000)
  check(c.hand,'hand '+j,42)
  if(i<24)check(c.toe,'toe '+j,35)
 }
 check(x.eye,'eye',75);check(x.pot,'pot',52)
 if(i<19)check(x.stone,'shale',45)
}
for(const k of ['maxGripDriftMM','supportSoleErrorMM','otherSoleErrorOutsideSlipMM'])result[k]=+result[k].toFixed(4)
writeFileSync('Pilot.srt',result.cues.map(({start,text},i)=>[i+1,time(start)+' --> '+time(result.cues[i+1]?.start??312),text,''].join('\n')).join('\n'))
writeFileSync('review/checks.json',JSON.stringify(result,null,2))
console.log(result)
assert(result.maxGripDriftMM<.01&&result.supportSoleErrorMM<.01&&result.otherSoleErrorOutsideSlipMM<.01)
assert.equal(result.reflectionFrames,192)
assert.equal(result.overlap.length,0)
