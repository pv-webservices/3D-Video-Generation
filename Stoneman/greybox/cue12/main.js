// Cue 12, frames 1104–1223: 1982. Where the last wall stood, the elder Dashrath lowers his hammer
// and walks out of the passage onto the sunlit landing. The camera tracks backward ahead of him
// across the exit, keeping both rock walls and the open sky in frame. u counts frames from 1104.
import * as T from 'three'
import {V} from '../terrain.js'
import {ridgeSet,ramp,armTo,handBasis,soleHeight} from '../stage.js'
import {shapeRidge,finished,along,stone,AXIS,ACROSS,MOUTH,SUN} from '../passage.js'
import {gait,line} from '../walk.js'
import {WALL_RAISE,blow,hammerFrame} from '../strike.js'
import {tag} from '../pilot/route.js'

export const FIRST=1104,LAST=1223
// Choreography, in frames from 1104. He starts where cue 11 leaves him, the hammer still up.
const LOWER=[3,26],WALK=[24,114],LOOK_UP=[84,112]
const START={t:12.27,w:-.1},END={t:15.75,w:-.02}
// The camera stays ahead of him on the cut's centre line, backing out across the mouth.
const LENS={from:13.62,to:18.15,height:1.12},AIM=.3
// Swing of the hanging hands, metres along his heading per step of lead.
const SWING=.09

export async function setup(){
 const set=await ridgeSet()
 const {renderer,cam,root,paint,light,project:pos}=set
 shapeRidge(set,finished())
 // The fallen wall has been broken up and cleared to the landing's edges.
 let seed=1982
 const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 const debris=new T.Group();debris.name='Cleared rock';root.add(debris);set.props.push(debris)
 for(let k=0;k<9;k++){
  const side=k%2?1:-1
  stone(debris,along(MOUTH+.6+k*.42+rand()*.3,side*(2.3+rand()*1.3)),.12+.2*rand(),rand)
 }
 const man=set.person(1,'steady','Dashrath | walking out','grip')
 const part=n=>man.getObjectByName(n)
 const path=line(along(START.t,START.w),along(END.t,END.w))
 gait(man,path,0,{arms:false})
 // The hammer up at his right shoulder, as the last blow in cue 11 left it.
 const strike=blow({tip:along(START.t+.53,START.w+.12,.9),into:AXIS,side:ACROSS,fingers:ACROSS,raise:WALL_RAISE})
 const raised=hammerFrame(strike,.55)
 const hang=(s,swing)=>{
  const sh=part('Shoulder '+s).getWorldPosition(V()),side=ACROSS.clone().multiplyScalar(-s)
  return {wrist:sh.clone().add(V(0,0,-.52)).addScaledVector(side,.03).addScaledVector(AXIS,.05+swing),q:handBasis(s,V(0,0,-1).addScaledVector(AXIS,swing),side.clone().negate())}
 }
 let errors={},planted
 function pose(u){
  errors={}
  const d=path.length*ramp(u,...WALK)
  const g=gait(man,path,d,{arms:false,step:.5,lift:.055})
  planted=g.planted
  const lower=ramp(u,...LOWER)
  part('Torso').rotation.x=.11-.06*ramp(u,...LOOK_UP)
  part('Head').rotation.x=.12-.3*ramp(u,...LOOK_UP)
  man.updateMatrixWorld(true)
  // Hands swing against the feet: each hand forward as the opposite foot leads.
  const lead=g.feet[1].clone().sub(g.feet[-1]).dot(AXIS)/.5
  for(const s of [-1,1]){
   const h=hang(s,SWING*Math.max(-1,Math.min(1,s<0?lead:-lead))*ramp(u,WALK[0],WALK[0]+10))
   const from=s<0?raised:strike.chisel
   const wrist=from.wrist.clone().lerp(h.wrist,lower),q=from.q.clone().slerp(h.q,lower)
   armTo(man,s,wrist,q,s<0?V(-.5,.5,-.6):V(.4,.5,-.6))
   errors[s<0?'hammer':'chisel']=part('Hand '+s).getWorldPosition(V()).distanceTo(wrist)
  }
  man.updateMatrixWorld(true)
 }
 const head=()=>part('Head').getWorldPosition(V()).add(V(0,0,.1))
 function shot(u){
  const k=ramp(u,0,LAST-FIRST),lens=along(LENS.from+(LENS.to-LENS.from)*k,0,LENS.height)
  const target=head().clone().lerp(part('Torso').getWorldPosition(V()),.35).add(V(0,0,AIM))
  return {pos:lens,target,fov:60}
 }
 const can=document.createElement('canvas');can.width=720;can.height=1280
 const c=can.getContext('2d')
 const lightUp=()=>light('noon',along(14.5,0),{fog:.012,shadow:8,sun:SUN})
 // Points on the two walls just inside the mouth, high up, for the framing check.
 // Whether the top of the frame shows open sky (a ray through it meets nothing in the set), and
 // what a ray through a point of the frame first meets.
 const ray=new T.Raycaster()
 const firstHit=(x,y)=>{ray.setFromCamera(new T.Vector2(x,y),cam);return ray.intersectObject(root,true).find(h=>h.object.visible)?.object.name??null}
 const skyAt=(x,y)=>firstHit(x,y)===null
 function draw(f){
  if(f<FIRST||f>LAST)throw Error('Cue 12 covers frames '+FIRST+'–'+LAST)
  const u=f-FIRST
  pose(u)
  const s=shot(u)
  lightUp()
  const focus=set.aim(s)
  paint(cam,focus,0)
  c.drawImage(renderer.domElement,0,0)
  tag(c,'1982',360,150)
  const h=head()
  const info={f,head:pos(h),walls:[-.85,.85].map(x=>firstHit(x,.35)),sky:[-.3,0,.3].map(x=>skyAt(x,.8)),
   lensT:+cam.position.clone().sub(along(0)).dot(AXIS).toFixed(3),lensToHead:+cam.position.distanceTo(h).toFixed(3),
   blocked:set.blocker(cam.position,h),soles:[-1,1].filter(s=>planted[s]).map(s=>soleHeight(man,s)),
   reachMM:Object.fromEntries(Object.entries(errors).map(([k,v])=>[k,+(v*1000).toFixed(2)]))}
  return [info,can.toDataURL('image/jpeg',.97)]
 }
 function inspect(f,at,look,fov=34){pose(f-FIRST);lightUp();return set.inspect(at,look,fov)}
 return {draw,inspect,report:{walk:+path.length.toFixed(3),lens:LENS}}
}
