// Framings the parts share: where a scene happens and how it is lit.
import {T,G,L,O,F,S,V,PI,cos,sin,gold,palette,scene,set,box,people,act,infant,cradled,mood,view,now,ease,lerp,flames,fire,key,lamp,halo,GIRLS} from './stage.js'
import * as P from './sets.js'
export const show=(g,x,y,z)=>{g.visible=true;if(x!==undefined)g.position.set(x,y??0,z??0);return g}
/** Swap to the next framing part way through a line. */
export const cut=(c,at,first,then)=>c.s<at?first({...c,k:ease(c.s/at)}):then({...c,s2:c.s-at,k:ease((c.s-at)/(c.d-at))})
export function inRoom(open=0){mood('room');show(P.room);show(P.outer);P.door.rotation.z=open}
export function outside(){mood('night');show(P.outer);P.door.rotation.z=0}
/** The front of the house by night. */
export function doorstep(open=0){mood('night');show(P.room);show(P.outer);P.door.rotation.z=open;fire.intensity=2.6;key.intensity=1.75}
export function atWell(x=0,y=0,withRope=true){outside();show(P.well,x,y,0);if(withRope)show(P.rope,x,y,0)}
export function inPit({crowd=true,lamps=27,rope=true,flare=1,raise=0}={}){mood('well',flare);show(P.pit);if(rope)show(P.pitRope);if(crowd){show(P.rows);P.rows.children.forEach((g,i)=>{g.position.z=g.userData.z??=g.position.z;g.position.z+=.008*sin(now()*2+i);g.lamp.visible=i<lamps;g.lamp.position.z=-.37+.52*(typeof raise==='function'?raise(i):raise);if(g.hand)g.hand.visible=false})}}
/** A single face, pushed in slowly. */
export function face(id,c,p={},{w=.5,k=.1,az=0,z=1.505,x=0,y=0,pose:o={},el=0}={}){
 const size=o.size??{girl:.95,g1:.88,g2:1,g3:.84,g4:.8,g5:.97,g6:.91,yb:.72}[id]??1
 act(id,{say:c.who==='narr'?0:c.say,...p},x,y,{arm:o.arm,...o})
 return view(w-k*(c.k??c.u),x,y-.12,z*size+(o.z??0),az+.06*(c.k??c.u),el)
}
/** Someone leaning over the mouth of the well, seen from the bottom. */
export function above(id,c,p={},{w=1.3,k=.22,x=0,z=-1.86,y=3.0,arm,glow=1,el=0}={}){
 mood('deep');show(P.up);key.color.set(0xffc9a0);key.intensity=2.35;fire.intensity=2.9*glow;fire.position.set(x-.45,2.3,.1)
 if(id)act(id,{pitch:.16,...p},x,y,{arm,z,lean:.1})
 return view(w-k*(c.k??c.u),x*.7,y-.1,z+1.46,0,el)
}
export function lookDown(c,lit,{w=1.5,k=.25}={}){
 mood('deep');show(P.down);fire.position.set(0,2.5,0);fire.intensity=.15+4.2*Math.min(1,lit/20);key.intensity=.35+1.1*Math.min(1,lit/20);key.color.set(0xffc08a)
 P.floorLamps.forEach((g,i)=>{const on=Math.min(1,Math.max(0,lit-i));g.lamp.flame.visible=on>.02;g.lamp.flame.scale.multiplyScalar(on)})
 return view(w-k*(c.k??c.u),0,3.3,0,0,0,.05*sin(now()*.6))
}
/** Arms of whoever stands behind, folded around the one in front. */
export const embrace={};for(const id of ['ammi','bi']){const [skin,cloth,hem]=palette[id],g=embrace[id]=set('embrace '+id)
 for(const d of [-1,1]){L(g,[[d*.25,.16,1.24],[d*.31,-.06,1.13],[d*.24,-.2,1.05]],.066,cloth,[1,1.05,.95]);L(g,[[d*.255,-.175,1.06],[d*.24,-.2,1.05],[d*.215,-.21,1.05]],.067,hem)
  L(g,[[d*.24,-.2,1.05],[d*.1,-.262+.02*d,1.06+.022*d],[-d*.03,-.272+.03*d,1.075+.03*d]],.043,skin,[1,.95,.75]);O(g,[-d*.045,-.272+.03*d,1.078+.03*d],[.042,.022,.042],skin)
  for(let j=0;j<4;j++)L(g,[[-d*.05,-.285+.03*d,1.115+.03*d-.022*j],[-d*.095,-.279+.03*d,1.114+.03*d-.022*j],[-d*.13,-.262+.03*d,1.108+.03*d-.021*j]],.0115,skin,[1.2,1,.75])
  for(let j=0;j<3;j++){const m=new T.Mesh(new T.TorusGeometry(.043,.005,8,34),new T.MeshBasicMaterial({color:'#'+(j%2?gold:hem)}));g.add(m);m.position.set(d*(.075+.013*j),-.253+.025*d,1.058+.02*d);m.quaternion.setFromUnitVectors(V(0,0,1),V(d,0,-.1).normalize())}
 }}
/** b holds a from behind. */
export function hug(front,back,c,pf={},pb={},{w=.72,k=.12,x=0,az=0,z=1.42,drop=.25}={}){
 act(front,{tilt:-.1,...pf},0,0,{z:-drop});act(back,{tilt:.2,yaw:-.12,pitch:.12,...pb},.15,.2);show(embrace[back],.03,0,-.13)
 return view(w-k*(c.k??c.u),.06+x,-.1,z,az+.05*c.u)
}
/** A flare of lamplight that swells over the frame. */
export const blaze=set('blaze'),flash=halo(blaze,[0,0,0],0xff9a3c,1);flash.material.depthTest=false;export function burn(x,y,z,size){show(blaze,x,y,z);flash.scale.setScalar(Math.max(.001,size))}
/** A row of girls on the rope, Noori first. pull 0 to 1 leans them back. */
export function rowOnRope(c,pull,{w=2.7,k=.35,az=-.3,who=['noori','girl','g2','g5','g1','g6'],el=.1,z=1.0}={}){
 show(P.haul,-.05*pull,-.03*pull,0);who.forEach((id,i)=>act(id,{fear:.35,anger:.35,blink:.15+.6*Math.abs(pull),pitch:-.05,yaw:.12*sin(i*3),say:.25+.15*sin(i+9*now()),look:-.5},-.75+.42*i,-.35+.27*i,{arm:'pull',turn:-.72,lean:.05+.2*pull+.02*sin(now()*3+i)}))
 return view(w-k*c.u,.12,.1,z,az+.1*c.u,el)
}
