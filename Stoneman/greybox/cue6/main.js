// Cue 6, frames 504–599: in Gehlaur, Dashrath hands over his goat's tether, takes coins for it and
// trades the coins for a hammer. The camera stays on his right palm. u counts frames from 504.
import * as T from 'three'
import {V,PI} from '../terrain.js'
import {ridgeSet,ramp,armTo,handBasis,plant,soleHeight} from '../stage.js'
import {articulate} from '../hands.js'
import {shadeCast} from '../pilot/look.js'
import {goat,rope,coins,hammer} from './props.js'
import {BUYER,SELLER,GRIP,spot,faceToward,holdAt,holding,lerpFrame,lerpPose,poseOf,setPose} from './trade.js'

export const FIRST=504,LAST=599
// Choreography, in frames from 504.
const ROPE={reach:[2,10],grip:[8,11],slide:[12,21],pull:[11,24],away:[24,33]}
const COIN={arrive:[28,36],drop:[36,38.5,41,43.5],fall:3,open:[36,45],leave:[46,54]}
const TAKE={arrive:[50,56],dip:[56,58],close:[58,61],pick:60,leave:[61,70]}
const TOOL={bring:[56,70],lay:[70,74],close:[74,84],release:[78,82],leave:[82,92],lift:[86,95]}
// Coin resting places on his palm, in his right hand's frame, where the palm faces +x.
const REST=[[.0081,-.006,-.05],[.0081,.012,-.063],[.0103,.002,-.057],[.0081,.009,-.037]].map(p=>V(...p))
const COIN_TURN=new T.Quaternion().setFromAxisAngle(V(0,0,1),-PI/2)
// The rope across his palm and over the little-finger edge, in his right hand's frame.
const PALM_ROPE=[[.016,.004,-.142],[.016,-.022,-.104],[.015,-.006,-.068],[.014,.022,-.058],[.006,.05,-.048],[-.012,.064,-.05]].map(p=>V(...p))
// The toolseller holds the handle 15 cm toward the head, his hand turned to face Dashrath's.
const SELLER_HOLD=V(0,-.15,0),FACING=new T.Quaternion().setFromAxisAngle(V(0,1,0),PI)
const PALM_SURFACE=.006

export async function setup(){
 const set=await ridgeSet()
 const {renderer,cam,root,paint,light,project:pos}=set
 const D=spot(set),at=(x,y,z=0)=>D.clone().add(V(x,y,z))
 const wrist0=at(.2,.3,1.06)
 const part=(m,n)=>m.getObjectByName(n)

 const people={man:set.person(0,'steady','Dashrath | trading'),buyer:set.person(BUYER,'steady','Goat buyer'),seller:set.person(SELLER,'steady','Toolseller')}
 const spots={man:[D,at(0,1)],buyer:[at(.08,.84),wrist0],seller:[at(.5,.58),wrist0]}
 const ankles={},shoulders={}
 for(const [k,m] of Object.entries(people)){
  const [p,face]=spots[k]
  m.position.copy(p);m.rotation.z=faceToward(p,face);m.updateMatrixWorld(true)
  m.position.z-=Math.min(soleHeight(m,-1),soleHeight(m,1))-D.z;m.updateMatrixWorld(true)
  ankles[k]={'-1':part(m,'Ankle -1').getWorldPosition(V()),'1':part(m,'Ankle 1').getWorldPosition(V())}
  shoulders[k]={'-1':part(m,'Shoulder -1').getWorldPosition(V()),'1':part(m,'Shoulder 1').getWorldPosition(V())}
 }
 const {man,buyer,seller}=people
 const hand=part(man,'Hand -1'),grip=part(man,'Grip -1')
 const curl={man:articulate(hand,-1),rope:articulate(part(buyer,'Hand -1'),-1),fist:articulate(part(buyer,'Hand 1'),1),
  tool:articulate(part(seller,'Hand -1'),-1),take:articulate(part(seller,'Hand 1'),1)}

 const {goat:kid,collar}=goat()
 kid.position.copy(at(-.62,1.02));kid.rotation.z=PI;root.add(kid);shadeCast(kid)
 kid.updateMatrixWorld(true)
 const collarAt=kid.localToWorld(collar.clone())
 const extras=new T.Group();extras.name='Cue 6 props';root.add(extras)
 const tether=rope(extras),money=coins(extras,4),tool=hammer(extras)
 shadeCast(extras)
 set.props.push(kid,extras)
 const handleRadius=new T.Box3().setFromObject(part(tool,'handle')).getSize(V()).x/2

 let errors={}
 function reachTo(m,s,frame,key,pole){
  armTo(m,s,frame.wrist,frame.q,pole)
  errors[key]=Math.max(errors[key]??0,part(m,'Hand '+s).getWorldPosition(V()).distanceTo(frame.wrist))
 }
 const rest=(k,s)=>{
  const m=people[k],side=V(-s,0,0).applyQuaternion(m.quaternion)
  return {wrist:shoulders[k][s].clone().add(V(0,0,-.55)).addScaledVector(side,.03),q:handBasis(s,V(0,0,-1),side.clone().negate())}
 }
 const reachFrom=(k,s,point)=>point.clone().sub(shoulders[k][s]).setZ(0).normalize()
 const lean=(m,t)=>{part(m,'Torso').rotation.x=t;m.updateMatrixWorld(true)}
 const plantAll=(k)=>{for(const s of [-1,1])plant(people[k],s,ankles[k][s])}

 // Dashrath: head bowed to his palm, the left arm hanging, the right palm up in front of him.
 // At the end he lifts the hammer and turns his hand thumb up, which brings the head into view.
 const palmQ=handBasis(-1,V(-.12,1,-.1),V(0,.12,1)),thumbUpQ=handBasis(-1,V(-.12,1,.02),V(-1,0,0))
 const palmAt=u=>wrist0.clone().add(V(0,.01,.07).multiplyScalar(ramp(u,...TOOL.lift)))
 const palmTurn=u=>palmQ.clone().slerp(thumbUpQ,ramp(u,...TOOL.lift))
 function poseMan(u){
  part(man,'Head').rotation.set(.42,0,-.08)
  lean(man,.06);plantAll('man')
  reachTo(man,1,rest('man',1),'manLeft')
  reachTo(man,-1,{wrist:palmAt(u),q:palmTurn(u)},'manRight',V(-.45,.4,-.8))
  const holdingRope=.32*(1-ramp(u,...ROPE.slide)),closing=ramp(u,...TOOL.close)
  curl.man(Math.max(holdingRope,.08+.92*closing),Math.max(.6*holdingRope,closing))
  man.updateMatrixWorld(true)
 }
 poseMan(0)
 const palm0=hand.localToWorld(V(.006,.004,-.052)),grip0=poseOf(grip)
 const ropeEdge=hand.localToWorld(PALM_ROPE.at(-1).clone()).add(V(-.05,.05,-.1))

 // The tether: its end slides off his palm through the buyer's grip, sagging to the goat's collar.
 const ropeGrip=u=>ropeEdge.clone().add(V(-.12,.28,.1).multiplyScalar(ramp(u,...ROPE.pull))).add(V(-.2,.08,-.22).multiplyScalar(ramp(u,...ROPE.away)))
 function layRope(u){
  const g=ropeGrip(u),slide=ramp(u,...ROPE.slide)
  const path=[...PALM_ROPE.map(p=>hand.localToWorld(p.clone())),g,g.clone().add(V(0,0,-.08))]
  const lengths=path.slice(1).map((p,i)=>p.distanceTo(path[i])),total=lengths.reduce((a,b)=>a+b)
  let travel=slide*(total-lengths.at(-1)*.02),i=0
  while(i<lengths.length-1&&travel>lengths[i]){travel-=lengths[i];i++}
  const end=path[i].clone().lerp(path[i+1],Math.min(1,travel/lengths[i]))
  const before=[end,...path.slice(i+1,-1)]
  const held=before.at(-1).distanceTo(g)<1e-6?before:[...before,g]
  const sag=g.clone().lerp(collarAt,.5).add(V(0,0,-.16))
  tether([...held.filter((p,k)=>!k||p.distanceTo(held[k-1])>.004),sag,collarAt])
  return {end,grip:g}
 }
 // The buyer: right hand takes the rope; left fist brings the coins and opens over his palm.
 const fistAbove=palm0.clone().add(V(0,0,.085))
 function poseBuyer(u){
  lean(buyer,.3*Math.max(ramp(u,...ROPE.reach)*(1-ramp(u,...ROPE.away)),ramp(u,...COIN.arrive)*(1-ramp(u,...COIN.leave))))
  plantAll('buyer')
  const g=ropeGrip(u)
  const take=holdAt(-1,g,reachFrom('buyer',-1,g),V(0,0,-1))
  reachTo(buyer,-1,lerpFrame(rest('buyer',-1),take,ramp(u,...ROPE.reach)),'buyerRope',V(-.4,.4,-.9))
  curl.rope(.1+.72*ramp(u,...ROPE.grip))
  const fist=holdAt(1,fistAbove,reachFrom('buyer',1,fistAbove),V(0,0,-1))
  reachTo(buyer,1,lerpFrame(rest('buyer',1),fist,ramp(u,...COIN.arrive)-ramp(u,...COIN.leave)),'buyerCoins',V(.4,.4,-.9))
  curl.fist(.76-.36*ramp(u,...COIN.open))
  buyer.updateMatrixWorld(true)
 }
 // The hammer: carried in, laid across his open palm, then seated in his closing fist.
 const seat=(k,base)=>({p:base.p.clone().add(V(PALM_SURFACE+handleRadius,0,0).multiplyScalar(1-k).applyQuaternion(base.q)),q:base.q.clone()})
 const hover=base=>{const s=seat(0,base);return {p:s.p.add(V(0,0,.065)),q:s.q}}
 const carried=base=>{const h=hover(base);return {p:h.p.add(V(.1,.16,-.1)),q:new T.Quaternion().setFromAxisAngle(V(0,0,1),.5).multiply(h.q)}}
 // The hammer held in a hand frame, the inverse of holding().
 function inHand(frame){
  const q=frame.q.clone().multiply(FACING.clone().invert())
  return {p:frame.wrist.clone().add(GRIP.clone().applyQuaternion(frame.q)).sub(SELLER_HOLD.clone().applyQuaternion(q)),q}
 }
 function hammerPose(u,base){
  if(u<TOOL.bring[1])return lerpPose(carried(base),hover(base),ramp(u,...TOOL.bring))
  if(u<TOOL.lay[1])return lerpPose(hover(base),seat(0,base),ramp(u,...TOOL.lay))
  return seat(ramp(u,...TOOL.close),base)
 }
 // The toolseller: left hand sweeps up the coins while the right brings the hammer.
 const takeAbove=palm0.clone().add(V(0,.01,.075)),takeAt=palm0.clone().add(V(0,.01,.028))
 function poseSeller(u,base){
  const reaching=Math.max(ramp(u,...TAKE.arrive)*(1-ramp(u,...TAKE.leave)),ramp(u,...TOOL.bring)*(1-ramp(u,...TOOL.leave)))
  lean(seller,.32*reaching);plantAll('seller')
  const point=takeAbove.clone().lerp(takeAt,ramp(u,...TAKE.dip)-ramp(u,TAKE.leave[0],TAKE.leave[0]+3))
  const sweep=holdAt(1,point,reachFrom('seller',1,point),V(0,0,-1))
  reachTo(seller,1,lerpFrame(rest('seller',1),sweep,ramp(u,...TAKE.arrive)-ramp(u,...TAKE.leave)),'sellerCoins',V(.4,.4,-.9))
  curl.take(.1+.6*ramp(u,...TAKE.close))
  // Before the hand moves the hammer drives it; after, the hammer's path drives the hand.
  const holdFrame=v=>holding(hammerPose(v,base),SELLER_HOLD,FACING)
  const [start]=TOOL.bring,ready=start-8
  let right,hammer
  if(u<start){right=lerpFrame(rest('seller',-1),holdFrame(start),ramp(u,ready,start));hammer=inHand(right)}
  else if(u<TOOL.leave[0]){hammer=hammerPose(u,base);right=holding(hammer,SELLER_HOLD,FACING)}
  else right=lerpFrame(holdFrame(TOOL.leave[0]),rest('seller',-1),ramp(u,...TOOL.leave))
  reachTo(seller,-1,right,'sellerTool',V(-.4,.4,-.9))
  curl.tool(1-ramp(u,...TOOL.release))
  seller.updateMatrixWorld(true)
  return hammer
 }
 // Coins: hidden in the fist, falling, resting on his palm, then carried off in the seller's hand.
 let picked
 function placeCoins(u){
  const handQ=poseOf(hand).q
  money.forEach((c,i)=>{
   const drop=COIN.drop[i],resting={p:hand.localToWorld(REST[i].clone()),q:handQ.clone().multiply(COIN_TURN)}
   c.visible=u>=drop
   if(!c.visible)return
   if(u>=TAKE.pick){
    const h=poseOf(part(seller,'Hand 1'))
    setPose(c,{p:picked[i].p.clone().applyQuaternion(h.q).add(h.p),q:h.q.clone().multiply(picked[i].q)})
    return
   }
   const t=Math.min(1,(u-drop)/COIN.fall)
   setPose(c,{p:resting.p.clone().lerp(fistAbove,1-t*t),q:resting.q})
  })
 }
 function pose(f){
  const u=f-FIRST
  errors={}
  poseMan(u)
  const base=poseOf(grip)
  poseBuyer(u)
  const carriedIn=poseSeller(u,grip0)
  const h=carriedIn??(u<TOOL.close[1]?hammerPose(u,grip0):seat(1,base))
  setPose(tool,h)
  placeCoins(u)
  return {rope:layRope(u),hammer:h}
 }
 // Where the coins sit in the seller's hand when he closes it on them.
 {
  poseMan(TAKE.pick);poseSeller(TAKE.pick,grip0)
  const h=poseOf(part(seller,'Hand 1')),inverse=h.q.clone().invert(),handQ=poseOf(hand).q
  picked=REST.map(r=>({p:hand.localToWorld(r.clone()).sub(h.p).applyQuaternion(inverse),q:inverse.clone().multiply(handQ.clone().multiply(COIN_TURN))}))
 }

 // Camera: over his right shoulder onto the palm, a slow push through the cue.
 // From his right side, so the goat and its tether show soft behind the palm.
 const lens=wrist0.clone().add(V(.3,-.15,.46))
 function shot(f){
  const t=ramp(f,FIRST,LAST),raise=ramp(f,FIRST+TOOL.lift[0]-2,LAST)
  return {pos:lens.clone().lerp(palm0,.1*t).add(V(.03,0,.06).multiplyScalar(raise)),target:palm0.clone().add(V(-.01,.02,.14).multiplyScalar(raise)),fov:34+5*raise,blur:8}
 }
 // Whether a point in the right hand's frame lies on the palm or fingers (palm faces +x there).
 const onHand=p=>Math.abs(p.x-.01)<.025&&Math.abs(p.y)<.075&&p.z<-.01&&p.z>-.18
 const can=document.createElement('canvas');can.width=720;can.height=1280
 const c=can.getContext('2d')
 function draw(f){
  if(f<FIRST||f>LAST)throw Error('Cue 6 covers frames '+FIRST+'–'+LAST)
  const state=pose(f)
  const s=shot(f)
  light('noon',D)
  const focus=set.aim(s)
  paint(cam,focus,s.blur)
  c.drawImage(renderer.domElement,0,0)
  const handPose=poseOf(hand)
  const info={f,focus:+focus.toFixed(4),palm:pos(hand.localToWorld(V(.006,.004,-.052))),blocked:set.blocker(cam.position,s.target),
   soles:Object.fromEntries(Object.entries(people).map(([k,m])=>[k,[soleHeight(m,-1),soleHeight(m,1)]])),
   coins:money.map(m=>m.visible?pos(m.getWorldPosition(V())):null),
   coinLift:money.map((m,i)=>m.visible?+(m.getWorldPosition(V()).sub(hand.localToWorld(REST[i].clone())).length()*1000).toFixed(2):null),
   ropeEnd:pos(state.rope.end),ropeGrip:pos(state.rope.grip),ropeOnHand:onHand(hand.worldToLocal(state.rope.end.clone())),hammer:pos(state.hammer.p),
   seatGap:+(state.hammer.p.distanceTo(poseOf(grip).p)*1000).toFixed(2),handZ:handPose.p.z-D.z,
   reachMM:Object.fromEntries(Object.entries(errors).map(([k,v])=>[k,+(v*1000).toFixed(2)]))}
  return [info,can.toDataURL('image/jpeg',.97)]
 }
 function inspect(f,at,look,fov=34){
  pose(f);light('noon',D)
  return set.inspect(at,look,fov)
 }
 const report={spot:D.toArray().map(v=>+v.toFixed(3)),handleRadius:+handleRadius.toFixed(4),hidden:root.userData.hidden}
 return {draw,report,inspect,blocker:set.blocker,points:{palm0,lens,collarAt,D}}
}
