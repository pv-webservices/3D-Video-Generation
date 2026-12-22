// Cue 5, frames 408–503: Dashrath sights a line up the hill and scratches a mark into the rock,
// then the same overhead view as the pilot draws that line straight through the hill.
import {V,PI,sin} from '../terrain.js'
import {routeOverlay,dot} from '../pilot/route.js'
import {ridgeSet,ramp,clamp,MAP,SEAT_TOP,plant,armTo,handBasis,soleHeight,clearPath} from '../stage.js'
import {wallSurface,groove,scratchStone,chips} from './marks.js'

export const FIRST=408,CUT=452,LAST=503
// He stands on the path facing the wall, his feet clear of the loose rubble.
const STAND=V(-.04,.6,0)
// The mark: a vertical groove in front of his right shoulder, scratched top to bottom twice.
const MARK_X=.22,MARK_TOP=1.34,MARK_BOTTOM=1.1
const STROKES=[[434,441],[444,451]]
const TIP=s=>V(-s*.04,-.06,-.15)
const CURL=[.75,.95,1.1,1.2]

export async function setup(){
 const set=await ridgeSet()
 const {renderer,cam,root,paint,light,project:pos}=set
 set.pot()
 set.seat(SEAT_TOP)
 const wall=wallSurface(root)
 const man=set.person(0,'steady','Dashrath | sighting')
 man.rotation.z=PI;man.position.copy(STAND)
 man.updateMatrixWorld(true)
 const part=n=>man.getObjectByName(n)
 const torso=part('Torso'),head=part('Head')
 const sink=Math.min(soleHeight(man,-1),soleHeight(man,1))
 man.position.z-=sink;man.updateMatrixWorld(true)
 const ankles={'-1':part('Ankle -1').getWorldPosition(V()),'1':part('Ankle 1').getWorldPosition(V())}
 const shoulder={'-1':part('Shoulder -1').getWorldPosition(V()),'1':part('Shoulder 1').getWorldPosition(V())}
 const eye=head.localToWorld(V(0,-.1,.12))
 for(let j=0;j<4;j++)part('Finger -1 '+j).rotation.y=-CURL[j]
 const stone=scratchStone(part('Hand -1'),-1,TIP(-1))

 const mark=groove(wall,MARK_X,MARK_TOP,MARK_BOTTOM)
 root.add(mark.mesh)
 const markMid=mark.at[Math.floor(mark.at.length/2)].p
 const top=mark.at[0],bottom=mark.at.at(-1)
 const fall=chips(root,6)
 const contact=t=>{const w=wall(MARK_X,MARK_TOP+(MARK_BOTTOM-MARK_TOP)*t);return w.p.addScaledVector(w.n,.001)}

 // Hands. Rest: arms hanging, palms to the thighs. Sight: the left hand flat, thumb up, along
 // the line up the hill. Scratch: the right hand pinching the stone, its point into the rock.
 // The wall is a third of a metre from his eyes, so the hand stays close and points up its slope.
 const sight=V(.42,.91,.8).normalize()
 const rest=s=>({wrist:shoulder[s].clone().add(V(-s*.03,.05,-.55)),q:handBasis(s,V(0,.15,-1),V(s,0,0))})
 const sighting={wrist:eye.clone().addScaledVector(sight,.28).add(V(0,0,-.1)),q:handBasis(1,sight,V(1,0,0))}
 const scratchQ=handBasis(-1,top.n.clone().negate().add(V(0,0,-.55)),V(-1,0,-.35))
 const wristFor=tip=>tip.clone().sub(TIP(-1).applyQuaternion(scratchQ))
 const blend=(a,b,t)=>({wrist:a.wrist.clone().lerp(b.wrist,t),q:a.q.clone().slerp(b.q,t)})
 const lifted=.03

 function tipAt(u){
  const f=FIRST+u
  const [[a1,b1],[a2,b2]]=STROKES
  if(f<a1)return top.p.clone().addScaledVector(top.n,lifted*(1-ramp(f,a1-2,a1)))
  if(f<=b1)return contact(ramp(f,a1,b1))
  if(f<a2){
   const t=ramp(f,b1,a2)
   return contact(1).lerp(contact(0),t).addScaledVector(top.n,lifted*sin(PI*t))
  }
  return contact(ramp(f,a2,b2))
 }
 function rightHand(u){
  const reachOut=ramp(u,13,24)
  const scratch={wrist:wristFor(tipAt(u)),q:scratchQ}
  return reachOut<1?blend(rest(-1),scratch,reachOut):scratch
 }
 function leftHand(u){
  const up=ramp(u,-4,7)-ramp(u,19,28)
  return blend(rest(1),sighting,up)
 }
 function pose(f){
  const u=f-FIRST
  const lookUp=ramp(u,0,8)-ramp(u,17,26)
  head.rotation.set(-.05-.32*lookUp+.26*ramp(u,18,27),0,.05*ramp(u,18,27))
  torso.rotation.x=.07*ramp(u,13,26)
  man.updateMatrixWorld(true)
  for(const s of [-1,1])plant(man,s,ankles[s])
  const l=leftHand(u),r=rightHand(u)
  armTo(man,1,l.wrist,l.q,V(.4,.3,-.9))
  armTo(man,-1,r.wrist,r.q,V(-.5,.3,-.8))
  man.updateMatrixWorld(true)
 }
 const strokeOf=f=>STROKES.findIndex(([a,b])=>f>=a&&f<=b)
 function carve(f){
  const [[a1,b1],[a2,b2]]=STROKES
  const first=ramp(f,a1,b1),second=ramp(f,a2,b2)
  mark.cut(first,.011+.006*second)
  const events=[a1+1,a1+3,a1+5,a2+1,a2+3,a2+5].map(e=>{
   const t=e<a2?ramp(e,a1,b1):ramp(e,a2,b2)
   return {frame:e,at:contact(t),normal:wall(MARK_X,MARK_TOP+(MARK_BOTTOM-MARK_TOP)*t).n}
  })
  fall(f,events)
 }

 // Over his right shoulder, tilting from the ridge line down to the mark, then the overhead view.
 // Lens positions and aim points relative to his right shoulder and the mark, in metres.
 const lens=shoulder[-1].clone()
 const from=lens.clone().add(V(.17,-1.38,.36)),to=lens.clone().add(V(.2,-1.28,.3))
 const ridge=markMid.clone().add(V(-.12,.1,.56)),onMark=markMid.clone().add(V(-.08,0,.08))
 function shot(f){
  if(f>=CUT){
   const t=ramp(f,CUT,LAST)
   return {...MAP,d:MAP.d-4.6*t,blur:0,map:true}
  }
  const u=f-FIRST,push=ramp(u,0,CUT-FIRST)
  const pos=from.clone().lerp(to,push)
  const target=ridge.clone().lerp(onMark,ramp(u,12,28))
  return {pos,target,fov:46-4*push,blur:6}
 }
 clearPath(root,[...set.props,mark.mesh],[...Array.from({length:CUT-FIRST},(_,i)=>shot(FIRST+i).pos),...Object.values(ankles)])

 const can=document.createElement('canvas');can.width=720;can.height=1280
 const c=can.getContext('2d')
 const route=routeOverlay(c,pos)
 function overhead(f){
  const ghost=.5*ramp(f,CUT,CUT+6)
  const pts=route(294,ghost,{labels:['HOSPITAL'],dash:[.1,26]})
  const a=pos(markMid),b=pts[200],grow=ramp(f,CUT+8,CUT+34)
  const p=a.map((v,i)=>v+(b[i]-v)*grow)
  const pulse=clamp((f-CUT)/14)
  c.save()
  c.globalAlpha=1-pulse;c.strokeStyle='#fff8dd';c.lineWidth=4
  c.beginPath();c.arc(...a,16+30*pulse,0,2*PI);c.stroke()
  c.globalAlpha=1;c.lineCap='round'
  if(grow>0)for(const [width,color] of [[19,'#391f30'],[11,'#fff8e8']]){
   c.beginPath();c.moveTo(...a);c.lineTo(...p);c.lineWidth=width;c.strokeStyle=color;c.stroke()
  }
  dot(c,a,15,'#321f36');dot(c,a,10,'#fff8e8')
  if(grow>0){dot(c,p,15,'#321f36');dot(c,p,10,grow<1?'#fff8e8':'#ffad34')}
  c.restore()
  return {ghost,grow,mark:a,head:p,hospital:b}
 }
 function contacts(f){
  const tip=part('Hand -1').localToWorld(TIP(-1))
  const w=wall(tip.x,tip.z)
  return {soles:[soleHeight(man,-1),soleHeight(man,1)],tip:tip.toArray(),tipGap:tip.clone().sub(w.p).dot(w.n),stroke:strokeOf(f)}
 }
 function draw(f){
  if(f<FIRST||f>LAST)throw Error('Cue 5 covers frames '+FIRST+'–'+LAST)
  const u=Math.min(f,CUT-1)
  pose(u);carve(u)
  const s=shot(f)
  light(s.map?'day':'dusk')
  const focus=set.aim(s)
  paint(cam,focus,s.blur)
  c.drawImage(renderer.domElement,0,0)
  const info={f,map:!!s.map,fov:s.fov,focus:+focus.toFixed(4)}
  if(s.map)Object.assign(info,{d:s.d,a:s.a,e:s.e},overhead(f))
  else Object.assign(info,{mark:pos(markMid),top:pos(top.p),hand:pos(part('Hand -1').getWorldPosition(V())),sightHand:pos(part('Hand 1').getWorldPosition(V())),
   camera:cam.position.toArray(),blocked:set.blocker(cam.position,s.target)},contacts(f))
  return [info,can.toDataURL('image/jpeg',.97)]
 }
 function inspect(f,at,look,fov=34){
  pose(Math.min(f,CUT-1));carve(Math.min(f,CUT-1));light('dusk')
  return set.inspect(at,look,fov)
 }
 const report={stand:STAND.toArray(),sink:+sink.toFixed(4),ankleGround:[-1,1].map(s=>set.ground(ankles[s])),
  grooveLength:+mark.length.toFixed(3),hidden:root.userData.hidden}
 return {draw,report,inspect,blocker:set.blocker,points:{markMid,eye,ridge}}
}
