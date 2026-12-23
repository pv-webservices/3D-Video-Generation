// Plays one part: finds the cue, lets the shot stage itself, adds the shake of each blow and draws the frame.
import {film,render} from './stage.js'
import {cues,clock,clockFor} from './clock.js'
const JOLT={bell:.7,soft:.18,boom:.6,sting:.5,crack:.5,thud:.6,snap:1,toll:.8,knock:.8,bolt:.7}
const blows=cues.sounds.filter(([k])=>JOLT[k]).map(([k,t,g])=>[t,JOLT[k]*g])
const kick=t=>blows.reduce((v,[a,g])=>v+(t<a||t>a+.9?0:g*Math.exp(-7*(t-a))*Math.cos(41*(t-a))),0)
export async function play({shots,cover,reset=()=>{}}){
 const at=clockFor(await clock(cues.part))
 window.cues=cues
 window.draw=t=>{
  film.now=Math.max(0,t);film.kick=t<0?0:kick(t);reset()
  if(t<0)cover();else{
   t=Math.min(t,cues.total-1e-3);const n=Math.max(1,cues.starts.findIndex(a=>a>t+1e-6))
   if(!shots[n])throw Error('No shot for cue '+n);shots[n](at(t,n))
  }
  return render()
 }
 draw(0)
}
