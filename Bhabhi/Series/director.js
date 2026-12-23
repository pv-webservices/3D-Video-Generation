// Shared direction: one clock, one set of live values, one place() per character.
import {render,start,boy,ma,ghost,bhaiya,meera,living,gag,attach,glint,extra} from './stage.js'
export * from './stage.js'
const json=async f=>(await fetch('work/'+f+'.json')).json()
export const cues=window.cues=await json('cues'),lips=await json('lips').catch(()=>[]),E=cues.events
export const {PI,sin,cos,exp,abs,max,min}=Math
/** t film time, n cue, s seconds into the cue, u fraction of it, d its length. a and b are the words' start and end within the cue. */
export let t=0,n=1,s=0,u=0,d=1,a=0,b=0,say=0
export const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x)
export const pulse=(x,r)=>x>=0?exp(-r*x):0
export const e=(p,q)=>ease((s-p)/(q-p)),f=(p,q)=>ease((u-p)/(q-p))
export const since=(name,i=0)=>t-(E[name]?.[i]??1e9)
/** Decaying shake summed over every event of a name. */
export const jolt=(name,rate=9,hz=33)=>(E[name]||[]).reduce((z,x)=>z+pulse(t-x,rate)*cos(hz*(t-x)),0)
export const flash=(name,rate=7)=>(E[name]||[]).reduce((z,x)=>z+pulse(t-x,rate),0)
/** A neck that turns in hard clicks. Each event adds an equal share with a small overshoot. */
export const ratchet=(name,angle)=>{const list=E[name]||[];return list.reduce((z,x)=>z+angle/list.length*(ease((t-x)/.085)+.16*pulse(t-x-.05,10)*sin(40*(t-x))),0)}
const blinkAt=k=>{const p=(t*.31+k)%1;return p>.955?sin((p-.955)/.045*PI):0}
const heard=role=>cues.who[n-1]===role&&s>=a-.05&&s<=b+.05?say:0
const bent=(p,k)=>k?{...p,yaw:(p.yaw||0)+k,tilt:(p.tilt||0)+.17*k,look:(p.look||0)-.55*k}:p
function put(actor,x,y,p,z=0){actor.g.visible=true;actor.g.position.set(x,y,z);actor.pose(t,p);if(p.rx){actor.g.rotation.x=p.rx}}
/** Placement helpers. p.twist is the twist in the neck. */
export const B=(p={},x=0,y=0,z=0)=>put(boy,x,y,bent({fear:.72,look:.07*sin(6*t),up:.05,say:max(heard('boy'),.03+.025*sin(t*5)),blink:blinkAt(.1),...p},p.twist),z)
export const W=(p={},x=0,y=0,z=0)=>put(ghost,x,y,bent({grin:.6,tilt:.02*sin(t*2.26),hairOpen:1,say:heard('ghost'),...p},p.twist),z)
export const A=(p={},x=0,y=0,z=0)=>put(ma,x,y,bent({fear:.7,look:-.3,up:.05,say:heard('ma'),blink:blinkAt(.45),...p},p.twist),z)
export const H=(p={},x=0,y=0,z=0)=>put(bhaiya,x,y,bent({fear:.05,anger:.5,look:.05*sin(4*t),say:heard('bhaiya'),blink:blinkAt(.7),...p},p.twist),z)
export const M=(p={},x=0,y=0,z=0)=>put(meera,x,y,{fear:.1,warm:.5,veil:0,look:.05*sin(3*t),say:heard('meera'),blink:blinkAt(.25),...p},z)
export const L=(p={},x=0,y=0,z=0)=>put(living,x,y,{fear:0,warm:.75,look:.05*sin(3*t),say:heard('ghost'),blink:blinkAt(.6),...p},z)
export const v=(x,y,z,w,az=0,el=0,roll=0)=>render(x,y,z,w,az,el,roll)
/** A handheld frame for shocks. */
export const shake=(k,x,y,z,w,az=0,el=0,roll=0)=>render(x+.012*k*sin(44*t),y,z+.01*k*cos(38*t),w,az,el,roll+.03*k)
/** Maa's hand on the narrator's mouth, as Part 1 ended. k is 0 away, 1 pressed. */
export function silence(k,p={}){
 B({blink:0,look:-.05+.7*sin(t*2.3),pitch:0,up:.3,say:.02,fear:.98,...p})
 gag.visible=true;gag.position.set(.048+.304*(1-k),-.158-.125*(1-k)-.096*sin(PI*k),-.084-.46*(1-k));gag.rotation.set(.049,1.49,.004)
 A({look:-.86,pitch:.085,tilt:-.061,yaw:-.31,turn:-.19,fear:.97,say:.03},.609,0);ma.g.position.z=-.043;attach(gag)
}
/** Place an actor face up under the well water. */
export const drown=(fn,p,x=0,y=0,z=.22)=>fn({...p,rx:-PI/2},x,-1.604+y,z)
export function water(hit=0){const m=extra.water.material.uniforms;m.time.value=t;m.hit.value=hit}
export {start,glint}
export function film(shots){
 window.draw=sec=>{
  const c=cues;t=sec<0?shots.cover.at():min(sec,c.total-.001)
  n=c.starts.findIndex(x=>x>t);s=t-c.starts[n-1];d=c.starts[n]-c.starts[n-1];u=s/d;[a,b]=c.speech[n-1].map(x=>x-c.starts[n-1])
  say=lips[Math.round(t*24)]??.18;glint(0)
  return sec<0?shots.cover.shot():shots[n]()
 }
}
