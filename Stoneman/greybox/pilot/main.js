import * as T from 'three'
import {create} from '../shot.js'
import {direction,V} from '../terrain.js'
import {dress} from './look.js'
import {water} from './water.js'
import {routeOverlay} from './route.js'
const clamp=t=>Math.max(0,Math.min(1,t))
function ramp(f,a,b){const u=clamp((f-a)/(b-a));return u*u*(3-2*u)}
const cues=[
 [0,26,'In 1959,',114],[26,62,'Falguni Devi slipped',114],[62,96,'on a ridge in Bihar.',114],
 [96,143,'She was carrying water',1150],[143,166,'to her husband,',1110],[166,192,'Dashrath Manjhi.',1110],
 [192,237,'From Gehlaur,',1120],[237,270,'the hospital road',1120],[270,312,'wound around the hill.',1120]
]
export async function setup(){
 const b=await create(document.createElement('canvas'),true)
 const {renderer,cam,scene,paint,joint,root,sun}=b
 dress(b)
 const pour=water(b)
 const can=document.createElement('canvas');can.width=720;can.height=1280
 const c=can.getContext('2d')
 const pos=(p)=>{let q=p.clone().project(cam);return [360*(1+q.x),640*(1-q.y)]}
 const global=(name,p=V())=>joint(name).localToWorld(p)
 const route=routeOverlay(c,pos)
 const pot=joint('Water pot')
 function contacts(){
  const out=[]
  for(let s of [-1,1]){
   const hand=joint('Hand '+s),foot=joint('Ankle '+s)
   const sole=new T.Box3().setFromObject(foot,true)
   const grip=pot.worldToLocal(global('Hand '+s,V(s*.016,0,-.052)))
   const radius=Math.hypot(grip.x,grip.y)
   const vp=pos(hand.getWorldPosition(V()))
   out.push({s,knee:global('Knee '+s).toArray(),grip:grip.toArray(),radius,foot:sole.min.z,ankle:global('Ankle '+s).toArray(),hand:vp,toe:pos(global('Ankle '+s,V(0,-.14,-.08)))})
  }
  return out
 }
 const fog=scene.fog
 function draw(f,subtitles=true){
  scene.fog=f>=192?null:fog
  sun.castShadow=f<192
  b.pose(Math.min(191,f))
  const w=pour(f)
  if(f<96)b.film(f)
  else{
   let target,d,a,e,blur=0
   if(f<143){
    const t=ramp(f,94,143),down=ramp(f,111,148)
    target=global('Water pot',V(0,0,-.008)).lerp(w.impact,.32*down)
    d=1.18+.52*down;a=15+16*t;e=24-16*t;cam.fov=34+8*down;blur=8
   }else if(f<166){
    const t=ramp(f,143,176)
    target=V(.52,-.13,.03).lerp(V(.46,-.41,-.91),t)
    d=.94+1.93*t;a=48-32*t;e=39+12*t;cam.fov=39+13*t;blur=5*(1-t)
   }else if(f<192){
    const t=ramp(f,166,191)
    target=V(.05,.07,.48-.063*t)
    d=2.96-.29*t;a=18+14*t;e=12+4*t;cam.fov=42
   }else{
    const t=ramp(f,192,311)
    target=V(-1,-4,-9).lerp(V(-1,.5,-10),t)
    d=101+7*t;a=-7+8*t;e=69+17*t;cam.fov=54
   }
   cam.position.copy(target).addScaledVector(direction(a,e),d);cam.lookAt(target)
   cam.updateMatrixWorld();cam.updateProjectionMatrix();paint(cam,d,blur)
  }
  c.drawImage(renderer.domElement,0,0)
  const routePoints=f>=192?route(f):[]
  const [from,to,text,y]=cues.find(([a,b])=>f>=a&&f<b)
  c.font='900 50px "Arial Black", Arial';c.textAlign='center';c.lineJoin='round'
  const width=Math.min(630,c.measureText(text).width)
  if(subtitles){
   c.strokeStyle='#180f20';c.lineWidth=10;c.strokeText(text,360,y,630)
   c.fillStyle='#ffda28';c.fillText(text,360,y,630)
  }
  const info={f,subtitle:[355-width/2,y-49,365+width/2,y+17],text,points:routePoints.filter((_,i)=>i%10===0)}
  if(f<192)Object.assign(info,b.getInfo(cam),{contacts:contacts(),pot:pos(global('Water pot')),surface:pos(global('Water pot',V(0,0,.148))),rim:pos(w.rim),impact:pos(w.impact),world:w.impact.toArray(),reflection:w.reflection,hit:w.hit})
  return [info,can.toDataURL('image/jpeg',.97)]
 }
 return draw
}
