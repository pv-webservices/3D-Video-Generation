// Cue 11, frames 984–1103: the last wall of rock at the mouth of the passage. Dashrath, older now,
// strikes its foot until it breaks free and tips out onto the landing. Low sun from the far side
// floods the floor up to his feet, and the camera moves behind him as the view opens onto the
// terraced fields beyond. u counts frames from 984.
import * as T from 'three'
import {ConvexGeometry} from 'three/addons/geometries/ConvexGeometry.js'
import {V} from '../terrain.js'
import {ridgeSet,ramp,plant,soleHeight,armTo,handBasis} from '../stage.js'
import {shapeRidge,finished,along,AXIS,ACROSS,HALF,SUN} from '../passage.js'
import {headingOf} from '../walk.js'
import {WALL_RAISE,blow,hammerFrame,lift} from '../strike.js'
import {shadeRock} from '../pilot/look.js'

export const FIRST=984,LAST=1103
// The last wall: its south and north faces along the cut, and its height.
export const WALL={from:12.85,to:13.35,height:2.7}
// Choreography, in frames from 984. Three blows land at 12, 28 and 44; then the wall falls.
const BLOW=16,OFFSET=4,BLOWS_END=48,FALL=[50,67],SETTLE=[67,73],LOWER=[62,84],LOOK_UP=[66,92]
const MOVE=[44,104]
// Where he stands.
const STAND={t:12.27,w:-.1}

export async function setup(){
 const set=await ridgeSet()
 const {renderer,cam,root,paint,light,project:pos}=set
 const state=finished()
 shapeRidge(set,{...state,floors:state.floors.slice(0,1)})
 const man=set.person(1,'steady','Dashrath | the last wall','grip')
 const part=n=>man.getObjectByName(n)
 man.position.copy(along(STAND.t,STAND.w));man.rotation.z=headingOf(AXIS);man.updateMatrixWorld(true)
 man.position.z-=Math.min(soleHeight(man,-1),soleHeight(man,1));man.updateMatrixWorld(true)
 const ankles=[-1,1].map(s=>part('Ankle '+s).getWorldPosition(V()))

 const pivot=along(WALL.to,0,0),wall=lastWall(pivot)
 root.add(wall);set.props.push(wall)
 const strike=blow({tip:along(WALL.from-.004,STAND.w+.12,.92),into:AXIS,side:ACROSS,fingers:ACROSS,raise:WALL_RAISE})
 const rest=s=>{
  const sh=part('Shoulder '+s).getWorldPosition(V()),side=ACROSS.clone().multiplyScalar(-s)
  return {wrist:sh.clone().add(V(0,0,-.52)).addScaledVector(side,.03).addScaledVector(AXIS,.05),q:handBasis(s,V(0,0,-1),side.clone().negate())}
 }
 // The wall tips about its north foot: 0 standing, π/2 lying on the landing.
 function tip(u){
  const k=ramp(u,FALL[0],FALL[1])
  const fall=Math.PI/2*Math.min(1,(u-FALL[0])/(FALL[1]-FALL[0]))**2*(u>FALL[0]?1:0)
  const bounce=.05*Math.sin(Math.PI*ramp(u,...SETTLE))
  return k>=1?Math.PI/2-bounce:fall
 }
 let errors={}
 function pose(u){
  errors={}
  wall.quaternion.setFromAxisAngle(ACROSS,-tip(u));wall.updateMatrixWorld(true)
  const lower=ramp(u,...LOWER),look=ramp(u,...LOOK_UP)
  part('Torso').rotation.x=.18-.1*lower;part('Head').rotation.x=.16-.28*look
  part('Pelvis').position.z=.91-.05*(1-lower)
  man.updateMatrixWorld(true)
  ankles.forEach((a,i)=>plant(man,[-1,1][i],a))
  // Blows until the wall goes; after the last the hammer rests at the top of its swing, then drops.
  const raised=u<BLOWS_END?lift((u+OFFSET)/BLOW):0
  const hammer=hammerFrame(strike,raised),chisel=strike.chisel
  for(const [s,from] of [[-1,hammer],[1,chisel]]){
   const r=rest(s),wrist=from.wrist.clone().lerp(r.wrist,lower),q=from.q.clone().slerp(r.q,lower)
   armTo(man,s,wrist,q,s<0?V(-.5,.5,-.6):V(.4,.5,-.6))
   errors[s<0?'hammer':'chisel']=part('Hand '+s).getWorldPosition(V()).distanceTo(wrist)
  }
  man.updateMatrixWorld(true)
 }
 // Camera: from behind his right shoulder onto the blows, then back down the passage behind him.
 const A={pos:along(10.75,1.02,1.05),target:along(12.75,-.25,1.75),fov:48}
 const B={pos:along(8.85,.12,1.62),target:along(16.5,0,.95),fov:52}
 function shot(u){
  const k=ramp(u,...MOVE)
  return {pos:A.pos.clone().lerp(B.pos,k),target:A.target.clone().lerp(B.target,k),fov:A.fov+(B.fov-A.fov)*k}
 }
 // Whether the sun reaches a point: nothing in the set between it and the sun.
 const ray=new T.Raycaster()
 const sunlit=p=>{
  ray.set(p.clone().addScaledVector(SUN,.02),SUN);ray.far=40
  return !ray.intersectObject(root,true).some(h=>h.object.visible&&!man.getObjectById(h.object.id))
 }
 const can=document.createElement('canvas');can.width=720;can.height=1280
 const c=can.getContext('2d')
 const lightUp=()=>light('noon',along(12.4,0),{fog:.012,shadow:8,sun:SUN})
 function draw(f){
  if(f<FIRST||f>LAST)throw Error('Cue 11 covers frames '+FIRST+'–'+LAST)
  const u=f-FIRST
  pose(u)
  const s=shot(u)
  lightUp()
  const focus=set.aim(s)
  paint(cam,focus,0)
  c.drawImage(renderer.domElement,0,0)
  const head=part('Head').getWorldPosition(V()).add(V(0,0,.1)),feet=man.position.clone().add(V(0,0,.01))
  const info={f,angle:+tip(u).toFixed(4),head:pos(head),feet:pos(feet),wall:pos(wall.localToWorld(V(0,-.25,1.3))),
   feetLit:[-1,1].map(s=>sunlit(part('Ankle '+s).getWorldPosition(V()).setZ(.01))),
   blocked:set.blocker(cam.position,head),soles:[soleHeight(man,-1),soleHeight(man,1)],
   wallLow:+new T.Box3().setFromObject(wall,true).min.z.toFixed(4),
   reachMM:Object.fromEntries(Object.entries(errors).map(([k,v])=>[k,+(v*1000).toFixed(2)]))}
  return [info,can.toDataURL('image/jpeg',.97)]
 }
 function inspect(f,at,look,fov=34){pose(f-FIRST);lightUp();return set.inspect(at,look,fov)}
 return {draw,inspect,report:{wall:WALL,sun:SUN.toArray().map(v=>+v.toFixed(4))}}
}

// The last skin of rock across the passage, a rough slab built around its north foot (the pivot),
// wide enough to sit into both walls.
function lastWall(pivot){
 const pts=[]
 let seed=1982
 const r=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 const thick=WALL.to-WALL.from
 for(let i=0;i<=4;i++)for(const w of [-1,1])for(const y of [-thick,0]){
  const z=WALL.height*i/4,half=HALF+.06+.07*z/WALL.height
  // The north face stays flat (it lands on the floor); the south face is broken up.
  const rough=i?(y?.06*(r()-.5):-.03*r()):0
  pts.push(ACROSS.clone().multiplyScalar(w*(half-.08*r())).addScaledVector(AXIS,y+rough).setZ(i?z-.1*r():0))
 }
 const material=new T.MeshStandardMaterial({color:'#cc825e',roughness:1,flatShading:true})
 shadeRock(material);material.color.set('#cc825e')
 const m=new T.Mesh(new ConvexGeometry(pts),material)
 m.name='Last wall';m.position.copy(pivot);m.castShadow=m.receiveShadow=true
 return m
}
