// Cue 10, frames 888–983: the neighbour who once mocked Dashrath bends, lifts a broken slab from
// the floor of the cut and carries it out toward the rubble heap, while Dashrath works the face
// behind him. The cue opens on the neighbour's face. u counts frames from 888.
import * as T from 'three'
import {ConvexGeometry} from 'three/addons/geometries/ConvexGeometry.js'
import {V} from '../terrain.js'
import {ridgeSet,ramp,plant,soleHeight,reach} from '../stage.js'
import {shapeRidge,cutVolumes,along,AXIS,ACROSS,ENTRY} from '../passage.js'
import {headingOf,gait,line} from '../walk.js'
import {WALL_RAISE,blow,work,lift} from '../strike.js'
import {articulate} from '../hands.js'
import {shadeRock} from '../pilot/look.js'

export const FIRST=888,LAST=983
// The early 1970s: cut to path level up to the working face, the notch of cue 9 above it.
export const FACE=3.5,NOTCH=2.4
// Choreography, in frames from 888.
const LOOK=[0,12],BEND=[10,30],ARMS=[15,30],GRIP=[29,35],RISE=[35,55],WALK=[56,95]
// Where he stands (facing the way out) and where the slab lies, in passage coordinates.
const HELPER={t:2.35,w:.38},SLAB={t:1.87,w:.4,size:[.56,.34,.12]},AWAY={t:.55,w:.78}
// Dashrath at the face, behind him.
const CUTTER={t:3.02,w:-.42},BLOW=18,OFFSET=9
// Squat at the slab: pelvis drop and forward lean. Carried, the slab rides at his belt.
const CROUCH={drop:.47,lean:1.06},CARRY={ahead:.3,up:.02}
// The longest reach the arm solver meets exactly (upper arm .298 + forearm .278, less a margin).
const ARM=.565

export async function setup(){
 const set=await ridgeSet()
 const {renderer,cam,root,paint,light,project:pos}=set
 shapeRidge(set,{volumes:[...cutVolumes({level:0,end:FACE}),...cutVolumes({level:NOTCH})],
  floors:[{from:ENTRY+.3,to:FACE-.05,level:0,seed:10}]})
 const helper=set.person(3,'steady','The neighbour | helping')
 const cutter=set.person(0,'strain','Dashrath | cutting','grip')
 const part=(m,n)=>m.getObjectByName(n)

 // The slab: a flat broken piece of the face.
 const slab=brokenSlab();root.add(slab);set.props.push(slab)
 const slabHalf=SLAB.size[0]/2
 // Ground plants for each figure.
 const stand=(m,t,w,face)=>{
  m.position.copy(along(t,w));m.rotation.z=headingOf(face);m.updateMatrixWorld(true)
  m.position.z-=Math.min(soleHeight(m,-1),soleHeight(m,1));m.updateMatrixWorld(true)
  return [-1,1].map(s=>part(m,'Ankle '+s).getWorldPosition(V()))
 }
 const out=AXIS.clone().negate()
 const cutterAnkles=stand(cutter,CUTTER.t,CUTTER.w,AXIS)
 const curl={'-1':articulate(part(helper,'Hand -1'),-1),'1':articulate(part(helper,'Hand 1'),1)}
 const strike=blow({tip:along(FACE-.004,CUTTER.w+.08,1.18),into:AXIS,side:ACROSS,fingers:ACROSS,raise:WALL_RAISE})

 // His walk out: straight from where he stands toward the heap.
 const path=line(along(HELPER.t,HELPER.w),along(AWAY.t,AWAY.w))
 const restHand=s=>{
  const sh=part(helper,'Shoulder '+s).getWorldPosition(V()),side=V(-s,0,0).applyQuaternion(helper.quaternion)
  return {wrist:sh.clone().add(V(0,0,-.55)).addScaledVector(side,.02),fingers:V(0,0,-1),palm:side.clone().negate()}
 }
 // Standing at the start of his walk is the walk's own first pose, so the walk starts seamlessly.
 gait(helper,path,0,{arms:false})
 const pelvisRest=part(helper,'Pelvis').position.z,ankle=helper.userData.gait.ankle
 let errors={}
 const holdSlab=(rise)=>{
  // The slab's pose: on the floor, or lifted to his belt and carried with his pelvis.
  const floor=along(SLAB.t,SLAB.w,SLAB.size[2]/2)
  const pelvis=part(helper,'Pelvis').getWorldPosition(V())
  const carried=pelvis.clone().addScaledVector(V(0,-1,0).applyQuaternion(helper.quaternion),CARRY.ahead).add(V(0,0,CARRY.up))
  slab.position.copy(floor.clone().lerp(carried,rise))
  slab.quaternion.copy(helper.quaternion)
  // While it is in his hands it never leaves their reach: draw it toward his shoulders as needed.
  if(rise>0)for(let i=0;i<12;i++){
   const over=[-1,1].map(s=>{const sh=part(helper,'Shoulder '+s).getWorldPosition(V());return [handOnSlab(s).wrist.distanceTo(sh)-ARM,sh]})
   const worst=Math.max(...over.map(o=>o[0]))
   if(worst<=1e-5)break
   const mid=over[0][1].clone().add(over[1][1]).multiplyScalar(.5)
   slab.position.addScaledVector(mid.sub(slab.position).normalize(),worst*1.02)
  }
  slab.updateMatrixWorld(true)
 }
 // Hand s grips the slab's near end: `side` points from that hand toward the slab.
 const handOnSlab=s=>{
  const side=V(-s,0,0).applyQuaternion(helper.quaternion)
  const contact=slab.position.clone().addScaledVector(side,-(slabHalf+.012))
  return {wrist:contact.clone().add(V(0,0,.085)).addScaledVector(side,-.03),fingers:V(0,0,-1).addScaledVector(side,.35),palm:side}
 }
 function poseHelper(u){
  const walking=u>=WALK[0]
  const bend=ramp(u,...BEND)*(1-ramp(u,...RISE))
  const g=gait(helper,path,walking?path.length*ramp(u,...WALK):0,{arms:false,step:.46,lift:.06})
  const pelvis=part(helper,'Pelvis'),torso=part(helper,'Torso')
  if(!walking)pelvis.position.z=pelvisRest-CROUCH.drop*bend
  torso.rotation.x=.12+(CROUCH.lean-.12)*bend+.06*ramp(u,...RISE)
  part(helper,'Head').rotation.x=.38-.3*ramp(u,BEND[0],BEND[1])+.1*bend-.22*ramp(u,...RISE)
  helper.updateMatrixWorld(true)
  if(!walking)for(const s of [-1,1])plant(helper,s,g.feet[s].clone().setZ(g.feet[s].z+ankle))
  holdSlab(ramp(u,...RISE))
  const reachArm=ramp(u,...ARMS)
  for(const s of [-1,1]){
   const a=restHand(s),b=handOnSlab(s),k=u>=RISE[0]?1:reachArm
   // While he is still squatting the hand goes toward the slab as far as the arm allows.
   const sh=part(helper,'Shoulder '+s).getWorldPosition(V()),goal=a.wrist.clone().lerp(b.wrist,k)
   const wrist=sh.clone().add(goal.clone().sub(sh).clampLength(0,ARM))
   const fingers=a.fingers.clone().lerp(b.fingers,k),palm=a.palm.clone().lerp(b.palm,k)
   reach(helper,s,wrist,fingers,palm,V(s*.5,.3,-.5))
   errors['helper'+s]=part(helper,'Hand '+s).getWorldPosition(V()).distanceTo(wrist)
   if(u>=RISE[0])errors['grip'+s]=wrist.distanceTo(b.wrist)
   curl[s](.15+.65*ramp(u,...GRIP))
  }
  helper.updateMatrixWorld(true)
  return walking?g.planted:{'-1':true,'1':true}
 }
 function poseCutter(u){
  part(cutter,'Torso').rotation.x=.14;part(cutter,'Head').rotation.x=.1
  part(cutter,'Pelvis').position.z=.91-.05
  cutter.updateMatrixWorld(true)
  for(const [i,s] of [[0,-1],[1,1]])plant(cutter,s,cutterAnkles[i])
  const miss=work(cutter,strike,lift((u+OFFSET)/BLOW))
  errors.chisel=miss.chisel;errors.hammer=miss.hammer
 }
 // Camera: his face from the front and a little to his right; it backs off and drops as he
 // squats to the slab, rises with him, then waits by the west wall and pans as he carries it past.
 const head=()=>part(helper,'Head').getWorldPosition(V()).add(V(0,0,.07))
 const chest=()=>part(helper,'Torso').getWorldPosition(V()).add(V(0,0,.25))
 let face0
 const CAMERA=[[0,null],[12,null],[33,[HELPER.t-1.95,-.38,1.12]],[56,[HELPER.t-1.95,-.72,1.42]],[LAST-FIRST,[.1,-1.08,1.4]]]
 function shot(u){
  face0??=head()
  const opening=face0.clone().addScaledVector(out,1.3).addScaledVector(ACROSS,-.32).add(V(0,0,-.03))
  const keys=CAMERA.map(([k,p])=>[k,p?along(...p):opening])
  let pos=keys[0][1]
  for(let i=1;i<keys.length;i++)pos=pos.clone().lerp(keys[i][1],ramp(u,keys[i-1][0],keys[i][0]))
  const h=head(),low=h.clone().lerp(slab.position,.5),body=h.clone().lerp(chest(),.6)
  const target=h.clone().lerp(low,ramp(u,BEND[0],BEND[1])*(1-ramp(u,...RISE))).lerp(body,ramp(u,RISE[0]+8,WALK[0]+6))
  return {pos,target,fov:30+12*ramp(u,BEND[0],WALK[0]+10)}
 }

 const can=document.createElement('canvas');can.width=720;can.height=1280
 const c=can.getContext('2d')
 let planted
 function pose(u){errors={};poseCutter(u);planted=poseHelper(u)}
 function draw(f){
  if(f<FIRST||f>LAST)throw Error('Cue 10 covers frames '+FIRST+'–'+LAST)
  const u=f-FIRST
  pose(u)
  const s=shot(u)
  light('noon',along(1.6,0),{fog:.03})
  const focus=set.aim(s)
  paint(cam,focus,6)
  c.drawImage(renderer.domElement,0,0)
  const h=head()
  const info={f,face:pos(h),slab:pos(slab.position),blocked:set.blocker(cam.position,h),
   lensToFace:+cam.position.distanceTo(h).toFixed(3),
   soles:{helper:[-1,1].filter(s=>planted[s]).map(s=>soleHeight(helper,s)),cutter:[-1,1].map(s=>soleHeight(cutter,s))},
   slabZ:+(slab.position.z-SLAB.size[2]/2).toFixed(4),
   reachMM:Object.fromEntries(Object.entries(errors).map(([k,v])=>[k,+(v*1000).toFixed(2)]))}
  return [info,can.toDataURL('image/jpeg',.97)]
 }
 function inspect(f,at,look,fov=34){
  pose(f-FIRST);light('noon',along(1.6,0),{fog:.03})
  return set.inspect(at,look,fov)
 }
 return {draw,inspect,report:{face:FACE,notch:NOTCH,walk:+path.length.toFixed(3)}}
}

// A flat slab of the cut rock with broken edges, its long side across the carrier's body.
function brokenSlab(){
 const [w,d,h]=SLAB.size,pts=[]
 let seed=1972
 const r=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 for(const z of [-h/2,h/2])for(let j=0;j<9;j++){
  const a=2*Math.PI*(j+.4*r())/9,k=.78+.3*r()
  pts.push(V(Math.cos(a)*w/2*k,Math.sin(a)*d/2*k,z*(.7+.5*r())))
 }
 const material=new T.MeshStandardMaterial({color:'#ce8861',roughness:1,flatShading:true})
 shadeRock(material);material.color.set('#ce8861')
 const m=new T.Mesh(new ConvexGeometry(pts),material)
 m.name='Broken slab';m.castShadow=m.receiveShadow=true
 return m
}
