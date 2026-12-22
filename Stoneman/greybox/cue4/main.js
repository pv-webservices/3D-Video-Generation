// Cue 4, 00:13–00:17, frames 312–407. "Before they could get her there, Falguni died."
// The route fades from the pilot's overhead map. Cut to dusk on the same ridge: her empty pot,
// then Dashrath seated beside it. The camera rises from the pot to his face and holds.
import * as T from 'three'
import {V,PI,sin} from '../terrain.js'
import {routeOverlay} from '../pilot/route.js'
import {ridgeSet,ramp,bump,SEAT,SEAT_TOP,POT,MAP,plant,reach,soleHeight,clearPath} from '../stage.js'

export const FIRST=312,CUT=342,LAST=407
const HIP_Z=.465,LEAN=.22,BOW=.2,TURN=-.28

export async function setup(){
 const set=await ridgeSet()
 const {renderer,cam,root,paint,light,project:pos}=set
 const man=set.person(0,'grief','Dashrath | seated')
 man.rotation.z=PI;man.position.copy(SEAT)
 const part=n=>man.getObjectByName(n)
 const pelvis=part('Pelvis'),torso=part('Torso'),head=part('Head')
 layFlap(pelvis)
 const pot=set.pot()

 // Fixed contacts. Feet flat on the slab; the left palm on the knee, the right on the rim.
 const ankles={'-1':SEAT.clone().add(V(.14,.33,.08)),'1':SEAT.clone().add(V(-.13,.30,.08))}
 const inward=SEAT.clone().sub(POT).setZ(0).normalize()
 const normal=inward.clone().setZ(.42).normalize()
 const touch=pot.localToWorld(inward.clone().multiplyScalar(.104).setZ(.088))
 const fingers=inward.clone().multiplyScalar(.42).setZ(-1).normalize()
 const potWrist=touch.clone().addScaledVector(normal,.037).addScaledVector(fingers,-.058)
 let kneeRest
 function pose(f){
  const breath=sin(2*PI*(f-CUT)/86)
  pelvis.position.set(0,0,HIP_Z)
  torso.rotation.x=LEAN+.011*breath
  head.rotation.set(BOW-.004*breath,0,TURN)
  man.updateMatrixWorld(true)
  for(const s of [-1,1])plant(man,s,ankles[s])
  if(!kneeRest)kneeRest=part('Knee 1').localToWorld(V(-.005,-.03,.075))
  reach(man,1,kneeRest,V(.05,.75,-.66),V(-.1,.25,-1))
  reach(man,-1,potWrist,fingers,normal.clone().negate())
  // Lids: the grief rest scale, one slow blink in the hold.
  for(const s of [-1,1])part('Lids '+s).scale.z=.53*(1-.94*ramp(bump(f,393,4),0,1))
  man.updateMatrixWorld(true)
 }
 pose(CUT)
 const low=hipLow(man,SEAT)
 if(Math.abs(low-SEAT_TOP)>1e-4)throw Error('Seated hips at '+low+', expected the stone top '+SEAT_TOP)
 const seat={mesh:set.seat(low),top:+low.toFixed(4),gap:0}
 const face=()=>head.localToWorld(V(0,-.1,.12))
 const restFace=face()

 // Camera: from her pot at the cut, rising to his face. Distances in metres.
 const potTop=pot.localToWorld(V(0,0,.12))
 const start=potTop.clone().add(V(.62,.92,.36))
 const end=restFace.clone().add(V(.37,.73,-.14).normalize().multiplyScalar(.86))
 function shot(f){
  if(f<CUT){
   const t=ramp(f,FIRST,CUT-1)
   return {...MAP,d:108-3.2*t,a:1+.6*t,blur:0,map:true}
  }
  const push=ramp(f,CUT,362),move=ramp(f,358,390),hold=ramp(f,388,LAST)
  const from=potTop.clone().lerp(start,1-.08*push)
  // Swing out to a medium shot halfway, so the move shows him with the pot before closing in.
  const pos=from.clone().lerp(end,move).addScaledVector(V(1,.12,.42).normalize(),.6*sin(PI*move))
  pos.lerp(restFace,.025*hold)
  const target=potTop.clone().lerp(restFace,ramp(f,356,382))
  return {pos,target,fov:38-5*move,blur:9}
 }
 clearPath(root,set.props,Array.from({length:LAST-CUT+1},(_,i)=>shot(CUT+i).pos))

 const can=document.createElement('canvas');can.width=720;can.height=1280
 const c=can.getContext('2d')
 const route=routeOverlay(c,pos)
 function contacts(){
  const sole=s=>soleHeight(man,s)
  const grip=pot.worldToLocal(part('Hand -1').getWorldPosition(V()))
  return {soles:[sole(-1),sole(1)],grip:grip.toArray(),knee:part('Hand 1').getWorldPosition(V()).toArray(),palm:palmGap(part('Hand -1'),pot)}
 }
 function draw(f){
  if(f<FIRST||f>LAST)throw Error('Cue 4 covers frames '+FIRST+'–'+LAST)
  pose(Math.max(f,CUT))
  const s=shot(f)
  light(s.map?'day':'dusk')
  const focus=set.aim(s)
  paint(cam,focus,s.blur)
  c.drawImage(renderer.domElement,0,0)
  const info={f,map:!!s.map,fov:s.fov,focus:+focus.toFixed(4)}
  if(s.map){
   info.routeOpacity=1-ramp(f,315,337)
   if(info.routeOpacity>0)route(f,info.routeOpacity)
  }else Object.assign(info,{eye:pos(face()),pot:pos(potTop),camera:cam.position.toArray(),blocked:set.blocker(cam.position,s.target)},contacts())
  return [info,can.toDataURL('image/jpeg',.97)]
 }
 function inspect(at,look,fov=30){
  pose(CUT);light('dusk')
  paint(cam,set.aim({pos:at,target:look,fov}),0)
  return renderer.domElement.toDataURL('image/jpeg',.92)
 }
 const report={seatTop:seat.top,seatGap:seat.gap,ankleGround:[-1,1].map(s=>set.ground(ankles[s])),hidden:root.userData.hidden}
 return {draw,report,inspect,blocker:set.blocker}
}

// Seated, the dhoti's front fold lies forward over the lap instead of hanging through the thighs.
function layFlap(pelvis){
 const pivot=new T.Group();pivot.name='Front fold';pivot.position.set(0,-.142,.066)
 const flap=pelvis.children.filter(o=>o.isMesh&&new T.Box3().setFromBufferAttribute(o.geometry.attributes.position).min.z< -.12)
 if(flap.length<3)throw Error('Front fold not found')
 for(const o of flap){o.position.sub(pivot.position);pivot.add(o)}
 pivot.rotation.x=-1.36
 pelvis.add(pivot)
}
// The lowest point of the seated hips over the stone, which sets its flat top.
function hipLow(man,at){
 const hips=[]
 man.getObjectByName('Pelvis').traverse(o=>{
  if(!o.isMesh)return
  let p=o.parent
  while(p&&p!==man){if(/^(Knee|Shoulder)/.test(p.name))return;p=p.parent}
  const a=o.geometry.attributes.position
  for(let i=0;i<a.count;i++){
   const v=V().fromBufferAttribute(a,i).applyMatrix4(o.matrixWorld)
   if(Math.hypot(v.x-at.x,v.y-at.y-.04)<.17)hips.push(v.z)
  }
 })
 return Math.min(...hips)
}
// Pot outline from cast.js: [height, radius] in the pot's frame.
const PROFILE=[[-.145,.064],[-.127,.101],[-.076,.139],[-.03,.155],[.022,.153],[.069,.126],[.099,.078],[.122,.062],[.14,.066],[.148,.082],[.158,.082]]
function potRadius(z){
 for(let i=1;i<PROFILE.length;i++){
  const [z0,r0]=PROFILE[i-1],[z1,r1]=PROFILE[i]
  if(z<=z1)return r0+(r1-r0)*(z-z0)/(z1-z0)
 }
 return 0
}
// Clearance of the hand from the pot wall, in metres: the closest vertex and any intrusion.
function palmGap(hand,pot){
 let near=Infinity,deepest=0
 hand.traverse(o=>{
  if(!o.isMesh||o.parent.name.startsWith('Grip'))return
  const a=o.geometry.attributes.position
  for(let i=0;i<a.count;i++){
   const v=pot.worldToLocal(V().fromBufferAttribute(a,i).applyMatrix4(o.matrixWorld))
   if(v.z< -.14||v.z>.155)continue
   const gap=Math.hypot(v.x,v.y)-potRadius(v.z)
   near=Math.min(near,gap);deepest=Math.min(deepest,gap)
  }
 })
 return {near:+near.toFixed(4),deepest:+deepest.toFixed(4)}
}
