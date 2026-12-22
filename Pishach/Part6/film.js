// Part 6: दरवाज़ा किसने खोला? One function per narration cue; work/cues.json holds the clock.
import {T,V,PI,cos,sin,scene,key,rim,sky,fire,A,boy,ma,chief,priest,papa,things,unit,inside,night,jew,glyph,swing,halos,shadowmap,sun,sparkle,film,begin,view,show,stairs,raisedArms,ease,at,render,rosy,floor,markings,puffs,gate,leaves,bolt,boltHand,wristBangle,elderBoltHand,brackets,ripples,wax,ashfall,human,moon,hatch,lid,hatchBolt,hatchHand,hatchElder,hatchBangle,fingers,dish,roti,peep} from './stage.js'
import {past5} from './part5.js'
import {mix,smoke} from './part4.js'
const load=async f=>(await fetch('work/'+f)).json()
const cues=await load('cues.json'),lips=await load('lips.json').catch(()=>[])
function shotClock(t,n){
 const a=cues.starts[n-1],b=cues.starts[n],s=t-a,d=b-a
 return {t,s,d,u:ease(s/d),raw:s/d,say:lips[Math.round(t*24)]||0,e:(p,q)=>ease((s-p)/(q-p)),f:(p,q)=>ease((s/d-p)/(q-p))}
}
/** One quick natural blink starting b seconds into the shot. */
const wink=(s,...at)=>at.reduce((v,b)=>v+ease((s-b)/.08)-ease((s-b-.12)/.1),0)
/** How hard the wood is still shaking from the knocks in list. */
const jolt=(t,list)=>list.reduce((v,k,i)=>v+(t<k?0:(i===2?1:.38)*Math.exp(-9*(t-k))*cos((t-k)*46)),0)
/** Rings of sound spreading from each knock. */
function rings(x,y,z,t,list,flat){
 list.forEach((k,i)=>{
  const life=(t-k)/(i===2?1.1:.7);if(life<0||life>1)return
  const m=at(ripples[i],x,y,z);m.scale.setScalar(.1+(i===2?1.9:1)*life);m.rotation.x=flat?0:PI/2;m.material.opacity=(i===2?.75:.42)*(1-life)**1.5
 })
}
/** Papa, with each eye human (0) or changed (1). */
function father(x,y,z,opt={},size=1.03,change=[0,0]){
 const a=show(9,x,y,z,opt,size)
 a.eyes.forEach((q,k)=>{
  const c=change[k];halos[18+k].visible=!!c;halos[18+k].material.opacity=.75*c;q.iris.material.emissive.set(c?0xec9900:0)
  q.iris.material.color.set(c?'#ffcc0e':'#914923');q.sclera.material.color.set(c?'#160e25':'#fff1d3');q.pupil.scale.set(c?.65:1,1,c?.65:1)
 })
 return a
}
const amma=(x,y,z,opt={},size=1)=>{const a=show(1,x,y,z,opt,size);human(ma);return a}
const child=(x,y,z,opt={},size=.92)=>{const a=show(0,x,y,z,opt,size);human(boy);return a}
const room=t=>{begin(t,false);fire.position.set(-1.3,-1.8,2.3);fire.intensity=4.6}
/** Ten years ago: a cold blue night, lit by one lantern. */
function longAgo(t,lantern=1){
 begin(t,true);scene.background.set(0x111a3c);scene.fog.color.set(0x111a3c);rosy.material.opacity=0;floor.material.color.set('#262a4a')
 key.color.set(0x8aa6ff);key.intensity=.95;rim.color.set(0x86a8ff);rim.intensity=3.6;sky.intensity=1.05
 fire.color.set(0xffa552);fire.position.set(-1.2,-2,2.4);fire.intensity=4.2*lantern
}
/** The gate. slide 0 is bolted, 1 is drawn; apart swings the leaves away from each other. */
function doors(slide,apart,who,x=0,y=0){
 at(gate,x,y,0);bolt.position.x=.62*slide;leaves.forEach((g,j)=>g.position.x=(j?1:-1)*(.92+1.5*apart))
 boltHand.visible=who==='ma';elderBoltHand.visible=who==='nana';if(who==='none')bolt.visible=false
 if(apart>.02)brackets.forEach((o,j)=>o.position.x=(j?1:-1)*(.62+1.5*apart));else brackets.forEach((o,j)=>o.position.x=j?.62:-.62)
 if(who==='outside'){bolt.visible=false;brackets.forEach(o=>o.visible=false)}
}
/** The pack in the dark, count of them, spread behind y. */
function pack(t,y,count=5,opt={},gap=1){
 const c=film.clock
 for(let j=0;j<count;j++){film.clock=t+.37*j;show(4+j,(j%2?1:-1)*(.55+.75*Math.floor(j/2))*gap,y+.55*j,0,{grin:.8,crawl:true,tilt:.08*j-.1,...opt},.84)}
 film.clock=c
}
/** Nana's plate and the hatch it stands beside. */
function cellar(shake=0,hop=0){
 key.intensity=2.7;sky.intensity=1.5;fire.color.set(0xffa050)
 at(hatch,.55,.6,0);lid.rotation.x=-.05*Math.abs(shake);lid.position.z=.05+.05*Math.abs(shake)
 at(dish,-.72,.1,.02+.16*hop).scale.setScalar(.8);dish.rotation.x=.12*shake;roti.position.z=.03+.12*hop
}
const steam=(x,y,z,t)=>puffs.slice(0,6).forEach((o,i)=>{const v=(t*.33+i/6)%1;at(o,x+.07*sin(i*2+t),y,z+.55*v).scale.setScalar(.16+.3*v);o.material.opacity=.13*sin(PI*v)})
const shots={
 // ---- Recap ----
 1({raw}){past5(28,mix(.05,.98,raw))},
 2({raw}){raw<.4?past5(30,mix(.05,.5,raw/.4)):past5(29,mix(.52,.98,(raw-.4)/.6))},
 3({raw}){past5(32,mix(.18,.98,raw))},
 4({s,d}){past5(33,mix(.1,.99,s/d))},
 // ---- The confession ----
 5({t,s,u,say}){
  room(t);show(3,.72,1.0,0,{fear:.6,up:-.7,pitch:.16,yaw:-.1})
  child(-.42,-.25,0,{talk:say,fear:.2,yaw:.45-.25*u,gaze:.4,up:.2,blink:wink(s,1.7)});view(.04-.1*u,-.3,2.62,2.35-.5*u,-.12+.16*u,.02)
 },
 6({t,s,f}){
  room(t);const step=f(.4,.72)
  show(3,-.1-.42*step,0,0,{fear:.7,up:-.4-.4*f(0,.35),pitch:.1+.1*f(0,.35),drop:.1+.6*f(0,1),yaw:.25*step},1);amma(1.75-1.1*step,.55,0,{fear:.35,yaw:-.25,gaze:-.3,up:-.1,blink:wink(s,1.9)})
  view(.02,-.388,2.86,1.65+.35*step,-.05+.08*f(0,1),0);film.focus+=.75*step
 },
 7({t,s,u,say}){room(t);amma(0,0,0,{talk:say,fear:.35,up:.05,yaw:-.12+.12*u,drop:.05+.3*u});view(-.02,-.388,2.92,1.55-.35*u,-.1+.1*u,0);fire.intensity=5},
 8({t,s,u,say,f}){room(t);amma(0,0,0,{talk:say,fear:.65,up:.1,tilt:.05*u,drop:.35+.5*u,blink:wink(s,.35)});view(.02,-.388,2.94,1.15-.32*u,.02+.05*u,0);fire.intensity=5-2.6*f(.6,1);fire.color.lerp(new T.Color(0x7f9cff),f(.55,1))},
 // ---- Ten years ago ----
 9({t,s,raw,u}){
  longAgo(t,.3);pack(t,5.2-3.2*raw);show(2,.05,7.6-3.2*raw,0,{grin:.9,run:true},1.1);wax.forEach(p=>p.visible=false)
  view(.1-.2*u,3.4-2.6*u,1.45,3.5-.6*u,-.18+.3*u,.05);fire.position.set(-.8,2.6-3.0*raw,1.7);fire.intensity=5;key.intensity=1.7
 },
 10({t,f}){
  longAgo(t);const near=f(0,.4),slide=1-ease((t-cues.shut+.38)/.38),d=jolt(t,[-9,-9,cues.shut])
  doors(slide,.55*(1-near),'nana');gate.position.x=.018*d;view(.3+.2*f(.3,1),-.2,1.9,2.6-1.1*f(.2,1),.2-.12*f(0,1),.03);fire.position.set(1.0,-1.6,2.5)
 },
 11({t,s,raw,u}){
  longAgo(t,.5);pack(t,8.5-2.6*raw);const y=3.4-3.6*raw
  father(.05,y,0,{run:true,fear:1,yaw:.75*sin(s*2.4),gaze:.5*sin(s*2.4),talk:.3});view(.02,y-.5,2.05+.03*sin(t*12),3.3-.7*u,-.2+.3*u,.04);fire.position.set(-1,y-2.2,2.4);fire.intensity=3.6
 },
 12({t,s,raw,e,f}){
  longAgo(t,.6);doors(0,0,'outside');const y=-3.4+2.35*f(0,.62),run=raw<.6
  father(.05,y,0,{run,fear:1});papa.g.rotation.z=PI
  if(!run)papa.arms[0](V(-.3,-.55-.3*sin(PI*f(.66,.98)),2.3+.45*f(.6,.8)),V(-.72,-.25,2.0),.3)
  view(.45-.25*f(0,1),-1.4,2.05,3.7-1.0*f(0,1),.62-.22*f(0,1),.08);fire.position.set(1.0,y-1.9,3);fire.intensity=9;key.intensity=1.7
 },
 13({t,s,f}){
  longAgo(t);const d=jolt(t,cues.knocks),hard=ease((t-cues.knocks[2])/.12),first=ease((t-cues.knocks[0])/.15)
  doors(0,0,'none',.012*d,1.15+.035*Math.abs(d));bolt.visible=true;boltHand.visible=false;rings(.35,1.0,2.45,t,cues.knocks,false)
  amma(-.12,-.55,0,{fear:.25+.45*first+.3*hard,yaw:.2-.3*first,gaze:.75*first*(1-hard),up:.1,talk:.35*hard,pitch:-.03*hard});view(.04,-.6,2.72+.012*d,2.55-.6*f(0,1),-.06+.08*f(0,1),0);film.focus+=.35
 },
 14({t,s,u,say}){
  longAgo(t,.7);pack(t,5.4-1.6*u,5,{},.9)
  father(0,0,0,{talk:say,fear:1,up:.1,yaw:.1*sin(s*7),pitch:-.05,drop:.1+.6*u});for(const j of [0,1]){const d=j*2-1,b=.12*Math.abs(sin(s*8+j));papa.arms[j](V(d*.62,-.75-b,2.42),V(d*.92,-.25,1.9),2.9)}
  view(0,-.388,2.82,2.15-.45*u,.05-.07*u,-.02);fire.position.set(-.7,-2,2.8);fire.intensity=5
 },
 15({t,s,u,f}){
  longAgo(t);doors(0,0,'none',0,.62);bolt.visible=true;boltHand.visible=false
  show(3,0,-.2,0,{fear:.9,yaw:.3*sin(s*5.2)*(1-f(.55,.8)),up:.05-.5*f(.6,.9),pitch:.12*f(.6,.9),drop:.05+.85*u});raisedArms(priest,.95,1.95);view(0,-.45,2.55,2.6-.65*u,.06-.08*u,0)
 },
 16({t,f}){
  longAgo(t);const slide=ease((t-cues.opened+.3)/.45);doors(slide,.06*f(.75,1),'ma');view(.55+.42*slide,-.25,1.72,1.7-.35*f(0,1),.14,.04);fire.position.set(.9,-1.5,2.4)
 },
 17({t,s,f,raw}){
  longAgo(t,.8);const open=f(0,.4),rush=f(.5,1)
  doors(1,.12+.75*open,'none');father(-.02+.1*rush,.65-.5*open,0,{fear:.2+.8*rush,up:.1,yaw:1.1*f(.45,.62)-.5*f(.8,1),gaze:.6*f(.42,.55),talk:.35*rush},.98)
  if(raw>.36)pack(t,4.6-3.1*rush,5,{},.72);view(0,-.2,2.35,3.4-.7*open+.3*rush,-.08+.1*f(0,1),.02);fire.position.set(-.8,-2.2,2.6)
 },
 18({t,s,raw,u}){
  longAgo(t,0);scene.background.set(0x4a1420);scene.fog.color.set(0x4a1420);key.color.set(0xff6a3a);key.intensity=1.2;rim.color.set(0xff5a2a);rim.intensity=5
  pack(t,2.8-1.7*raw,5,{},1.05);show(2,0,3.4-1.2*raw,0,{grin:.95,up:-.1,talk:.4*Math.abs(sin(s*11)),tilt:.08*sin(s*3)},1.15);wax.forEach(p=>p.visible=false)
  smoke(-1.7,3,t,2.4,.3,1.6);ashfall(0,.2,.8,t,.7,2);fire.color.set(0xff4a1a);fire.position.set(-1.5,-.5,1.6);fire.intensity=7+1.4*sin(t*19);key.intensity=2;view(0,.6,1.6,3.5-.8*u,-.1+.14*u,.04)
 },
 // ---- The plate ----
 19({t,s,u,say}){
  room(t);show(3,1.0,1.1,0,{fear:.8,up:-.5,pitch:.12});amma(-.25,-.1,0,{talk:say,fear:.75,yaw:.42-.12*u,gaze:.45,drop:.7+.2*u});view(.12-.12*u,-.35,2.8,2.1-.55*u,-.1+.12*u,0)
 },
 20({t,u,f,s}){room(t);show(3,0,0,0,{fear:.85,up:.15-1.0*f(.2,.6),pitch:.02+.24*f(.2,.65),yaw:.12*f(.3,.8),drop:.05+.8*u});view(0,-.388,2.86,1.45-.4*u,-.05+.06*u,0);key.intensity=1.5;fire.intensity=3.6},
 21({t,s,raw,f}){
  room(t)
  if(raw<.45){const v=f(0,.45);child(0,0,0,{fear:.2+.4*f(.2,.35),yaw:-.75*f(.1,.32),gaze:-.8*f(.06,.2),up:-.5*f(.1,.3),blink:wink(s,.2)});view(0,-.388,2.62,1.6-.2*v,.05,0)}
  else{const v=f(.45,1);cellar();lid.visible=true;view(mix(-.15,-.45,v),.15,.2,2.6-1.0*v,-.25+.15*v,.55);fire.position.set(-1.3,-1.2,1.5);fire.intensity=5}
 },
 22({t,u}){room(t);cellar();steam(-.72,.1,.1,t);at(sparkle,-.72,.02,.16).scale.setScalar(.9);sparkle.material.opacity=.16;view(-.7,.06,.08,1.2-.35*u,-.2+.3*u,.72);fire.position.set(-1.5,-.9,1.4);fire.intensity=4.6},
 23({t,s,u}){
  room(t);cellar();key.intensity=1.9;sky.intensity=1.05
  show(3,-.72,1.25,0,{sit:true,fear:.5,up:-.7,pitch:.24,yaw:.38});view(-.05,.4,1.25,4.0-.9*u,-.16+.2*u,.14);fire.position.set(-1.6,-.6,1.6);fire.intensity=3.8
 },
 24({t,s,raw,f}){
  room(t)
  if(raw<.48){const v=f(0,.48);child(0,0,0,{fear:-.3,yaw:-.18+.1*v,gaze:-.35,up:-.3,pitch:.06,blink:wink(s,.5)});view(0,-.388,2.66,1.35-.35*v,-.08+.1*v,0)}
  else{const v=f(.5,1);cellar();view(mix(-.7,.5,v),mix(.1,.42,v),.08,1.35+.55*v,mix(-.1,.12,v),.8);fire.position.set(mix(-1.4,-.2,v),-1.1,1.4);fire.intensity=3.4}
 },
 // ---- Under the floor ----
 25({t,s,raw,f}){
  room(t);const creep=raw>.55?.35*sin(t*37)*f(.55,.7)*(1-f(.85,1)):0
  if(raw<.4){const v=f(0,.4);child(-.55,.1,0,{fear:.8,up:-.7,pitch:.2*v,yaw:.2,gaze:.4});amma(.62,.35,0,{fear:.6,up:-.7,pitch:.2*v,yaw:-.2,gaze:-.3},.95);view(0,-.3,2.55,2.6-.3*v,.04,0)}
  else{cellar(creep);view(.5,.4,.08,2.15-.5*f(.4,1),.14,.72);fire.position.set(-.5,-1.0,1.5);fire.intensity=5}
 },
 26({t,u}){room(t);const d=jolt(t,cues.below);cellar(d,0);rings(.55,.5,.2,t,cues.below,true);view(.5,.4,.08+.01*d,1.65-.25*u,.12-.1*u,.85);fire.position.set(-.4,-1.0,1.5);fire.intensity=5},
 27({t,u}){
  room(t);const k=t-cues.below[2],d=jolt(t,cues.below),hop=k<0?0:Math.abs(sin(k*8.5))*Math.exp(-4*k)*1.6;cellar(1.9*d,hop);rings(.55,.5,.2,t,[-9,-9,cues.below[2]],true)
  if(k>0)puffs.forEach((o,i)=>{const v=k*1.1,a=i*PI/6;at(o,.55+(.8+.9*v)*cos(a),.6+(.7+.8*v)*sin(a),.12+.3*v).scale.setScalar(.35+.5*v);o.material.opacity=.32*Math.max(0,1-v)})
  view(.2,.34,.12+.035*d,2.05-.4*u+.3*ease(k/.1),.05,.7);fire.position.set(-.5,-1.0,1.5);fire.intensity=5
 },
 28({t,s,f}){room(t);const v=f(.1,.45);amma(0,0,0,{fear:.3+.7*v,up:-.35+.4*v,talk:.3*v,pitch:.1-.13*v,drop:.02+.75*f(.4,1),blink:wink(s,.15)});view(0,-.388,2.92,1.5-.6*f(0,1),-.06+.08*f(0,1),0);fire.intensity=4.8},
 29({t,s,u,say}){room(t);show(3,0,0,0,{talk:say,fear:.95,up:-.1+.2*u,pitch:.08-.08*u,tilt:.05*sin(s*2),drop:(s*.42)%1});amma(-1.05,1.2,0,{fear:.9,yaw:.35,gaze:.3});view(.02,-.388,2.86,1.55-.4*u,.08-.08*u,0);fire.intensity=4.2},
 30({t,s,raw,f}){
  if(raw<.45){const v=f(0,.45);begin(t,false);stairs();view(-.55+.1*v,-.1,3.0,4.6-.5*v,.2-.1*v,.04)}
  else{const v=f(.45,1);room(t);child(0,0,0,{fear:.35,up:.25-.8*v,yaw:.12,gaze:.3-.2*v,blink:wink(s,1.9)});view(0,-.388,2.64,1.45-.35*v,.08-.08*v,0)}
 },
 31({t,s,u,f}){
  begin(t,false);inside.visible=floor.visible=markings.visible=false;scene.background.set(0x040208);scene.fog.color.set(0x040208);sky.intensity=.35;key.intensity=.5
  const side=f(.34,.52);father(0,0,0,{fear:.35,up:.05,yaw:.05*sin(s*2)},1.03,[side,0]);shadowmap[9].visible=false
  fire.color.set(0xffa050);fire.position.set(1.7,-1.6,3.1);fire.intensity=6;rim.position.set(-2.6,1.4,3);rim.color.set(0x5f7cff);rim.intensity=3+3*side;view(0,-.388,2.95,1.6-.55*u,0,0)
 },
 32({t,s,u,say,f}){
  room(t);cellar();const gap=.03+.05*say+.13*f(0,.3);lid.rotation.x=-gap;key.intensity=1.7;sky.intensity=1
  at(fingers,.5,-.07,.07+1.25*gap).scale.setScalar(.85)
  at(peep,.03+.02*sin(s*1.7),.02,.06+.62*gap).scale.set(1.1,1,Math.min(1.1,.35+3.4*gap)*(1-.0*say))
  view(.28,-.05,.14,1.3-.35*u,.05,.24);fire.position.set(-.3,-1.4,1.2);fire.intensity=3.2
 },
 33({t,s,raw,f}){
  room(t);cellar();const reach=f(.05,.62),slip=f(0,.4);hatchHand.visible=true;hatchHand.position.set(.42+.75*(1-reach),-.1-.35*(1-reach),-.75*(1-reach))
  hatchBangle.position.lerpVectors(V(.1,.0,.0),wristBangle.position,slip);hatch.updateWorldMatrix(true,true);const w=hatchBangle.getWorldPosition(V(0,0,0));at(sparkle,w.x,w.y-.06,w.z+.1).scale.setScalar(.34);sparkle.material.opacity=.35
  view(1.05-.05*reach,-.02+.04*reach,.2,1.75-.5*f(.3,1),.1,.8);fire.position.set(-.1,-1.0,1.5);fire.intensity=5
 },
 34({t,s,u}){
  room(t);const down=ease((s-.4)/.8)-ease((s-3)/.7)
  amma(-.68,.95,0,{fear:.6,yaw:.12,up:.05-.7*down,pitch:.16*down,blink:wink(s,2.1)});show(3,.8,1.35,0,{fear:.8,up:-.7*down,pitch:.18*down,yaw:-.1,drop:.5});child(0,0,0,{fear:.55,up:.05-.7*down,pitch:.16*down,yaw:.08*sin(s*1.1),blink:wink(s,1.3,3.9)},1)
  view(0,-.388,2.36+.14*u,2.3-.62*u,.14-.22*u,-.03+.04*u);fire.position.set(-.9,-1.8,1.5);fire.intensity=4.8
 },
 35({t,s}){
  if(t<cues.drawn){const v=ease(s/(cues.drawn-cues.starts[34]));room(t);child(0,0,0,{fear:.5,up:.03});view(0,-.388,2.7,1.25-.4*v,.02,0);key.intensity=1.2;fire.color.set(0xff8a40);fire.position.set(-1.4,-1.5,1.6)}
  else if(t<cues.eye){const v=(t-cues.drawn)/(cues.eye-cues.drawn),go=ease((v-.2)/.5);room(t);cellar();hatchHand.visible=true;hatchBolt.position.x=.62*go;lid.rotation.x=-.16*ease((v-.72)*3.6);view(.95+.3*go,.05,.2,1.5,.1,.76);fire.position.set(-.1,-1.0,1.5);fire.intensity=5}
  else{
   const b=t-cues.eye,open=ease((b-.12)/.16);begin(t,false);inside.visible=floor.visible=markings.visible=false;scene.background.set(0x030106);scene.fog.color.set(0x030106);sky.intensity=.22;key.intensity=.12
   father(0,0,0,{blink:1-open,fear:.4*open,up:.05},1.03,[1,0]);shadowmap[9].visible=false;halos[18].material.opacity=.8*open;fire.position.set(-1.2,-1.8,3);fire.intensity=1.1+.8*open;rim.intensity=1.2;view(-.2-.02*b,-.42,3.02,.62-.05*b,0,0)
  }
 }
}
export const cueAt=t=>Math.min(cues.starts.length-1,Math.max(1,cues.starts.filter(a=>a<=t+1e-6).length))
window.cues=cues
window.draw=t=>{
 rim.position.set(2,3,3)
 if(t<0)cover();else{const n=cueAt(t);shots[n](shotClock(t,n))}
 return render()
}
/** Cover: Papa between the doors, one eye his own and one not. */
function cover(){
 longAgo(4,.6);doors(1,.3,'none');bolt.visible=false;brackets.forEach(o=>o.visible=false);father(0,.35,.05,{fear:.7,up:.05},1.12,[1,0])
 view(0,0,2.75,2.5,0,.02);fire.position.set(1.1,-1.5,3.2);fire.intensity=11;key.intensity=1.5
}
draw(0)
