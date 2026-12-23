// One clock per part. The part being played reads its own work folder; recaps read the clock that part was built on.
import {ease} from './stage.js'
const json=async f=>{const r=await fetch(f);if(!r.ok)throw Error('Missing '+f);return r.json()}
export const cues=await json('work/cues.json'),lips=await json('work/lips.json').catch(()=>[])
export const clock=async n=>cues.part===n?{cues,lips}:{cues:await json(`/series/clocks/part${n}.json`),lips:[]}
/** Everything one shot needs: u runs 0 to 1 over the cue, s is seconds since it began, who is speaking. */
export const clockFor=({cues,lips})=>(t,n)=>{
 const a=cues.starts[n-1],b=cues.starts[n],s=t-a,d=b-a
 return {t,s,d,u:ease(s/d),raw:s/d,say:lips[Math.round(t*24)]||0,who:cues.who[n-1],e:(p,q)=>ease((s-p)/(q-p)),f:(p,q)=>ease((s/d-p)/(q-p))}
}
