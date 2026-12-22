// Part 4: पिशाच रोते नहीं. One function per narration cue; work/cues.json holds the clock.
import {T,V,PI,cos,sin,key,rim,sky,fire,A,boy,ma,chief,priest,things,unit,inside,night,jew,lamp,flame,glyph,swing,rope,hands,halos,shadowmap,band,fist,elderGrip,wax,hold,hold2,flash,stool,drips,sun,beams,patch,puffs,sparkle,film,begin,view,show,stairs,mob,bracelet,gripTo,single,frozenMa,throat,ease,at,render} from './stage.js'
import {past} from './recap.js'
const load=async f=>(await fetch('work/'+f)).json()
const cues=await load('cues.json'),lips=await load('lips.json').catch(()=>[])
const mix=(a,b,u)=>a+(b-a)*u
const FREEZE=79.125
/** Everything one shot needs: u runs 0 to 1 over the cue, s is seconds since it began. */
function shotClock(t,n){
 const a=cues.starts[n-1],b=cues.starts[n],s=t-a,d=b-a
 return {t,s,d,u:ease(s/d),raw:s/d,say:lips[Math.round(t*24)]||0,e:(p,q)=>ease((s-p)/(q-p)),f:(p,q)=>ease((s/d-p)/(q-p))}
}
function fullHand(h,palm=true){h.children.forEach((o,i)=>o.visible=palm||i===h.children.length-1);return h}
/** Light a scene from the diya itself. */
function diyaLight(x,y,z,t,power=1.5){
 fire.position.set(x,y-.12,z+.25);fire.color.set(0xff9a34);fire.intensity=power+.1*sin(t*19)+.06*sin(t*37)
 flame.rotation.y=.12*sin(t*16);flame.scale.set(1,1,.92+.09*sin(t*13))
}
/** The boy carries the diya on one open palm. */
function carry(j,x,y,z,t,power,k=.8){
 at(lamp,x,y,z).scale.setScalar(k)
 const h=fullHand(at(hands[0],x+.055,y,z-.057));h.children.at(-1).visible=false
 h.rotation.set(-1.287,0,1.232,'ZXY');h.scale.setScalar(.84)
 boy.arms[j](boy.body.worldToLocal(V(x+.17,y+.02,z-.09)),V((2*j-1)*(j?.72:.6),-.34,1.68));boy.palms[j].visible=false
 diyaLight(x,y,z,t,power)
}
function chiefWith(opt,x=.632,y=.281){return show(2,x,y,0,opt,1.056)}
function ear(){return chief.h.localToWorld(V(.49,-.095,-.093))}
/** The diya beside the chief's left ear, held from outside the frame. */
function diyaAtEar(p,rise,t,power){
 const x=p.x+.13,y=p.y-.16,z=p.z-.47-.5*(1-rise)
 at(lamp,x,y,z).scale.setScalar(.8)
 const h=fullHand(at(hands[0],x+.05,y,z-.055));h.rotation.set(-1.287,0,1.232,'ZXY');h.scale.setScalar(.72)
 diyaLight(x,y,z,t,power)
}
const NANA={x:.46,y:.46,z:.425}
/** Nana on the stool, with his daughter's bangle ready beside the bell. */
function nanaAtBell(t,opt={},rest=0){
 stairs();at(stool,NANA.x,NANA.y,0)
 show(3,NANA.x,NANA.y,NANA.z,{fear:.86,up:.62,pitch:-.2,yaw:-.5,...opt});shadowmap[3].visible=false
 let contact=0,impulse=0,recoil=0,windup=0
 cues.strikes.forEach((a,i)=>{
  const dt=t-a,heavy=i===2,q=x=>ease(x)
  contact+=q((dt+(heavy?.3:.2))/(heavy?.3:.2))-q(dt/(heavy?.4:.26))
  if(heavy)windup=q((dt+1.1)/.75)-q((dt+.3)/.3)
  if(dt>=0){impulse+=(heavy?.216:.055)*sin(dt*9.51)*Math.exp(-dt*3.11);recoil+=(heavy?1:.26)*sin(dt*62)*Math.exp(-dt*9)}
 })
 swing.rotation.y=impulse;rope.rotation.y=-.43*impulse
 const rimPoint=swing.localToWorld(V(.398,-.015,-.647)),k=.9
 const away=1-contact
 const pos=rimPoint.clone().add(V(.166*k+(.2+.12*windup)*away,-.13*away,-.16*away+.36*windup))
 pos.lerp(V(NANA.x-.62,NANA.y-.62,2.35),rest)
 bracelet(...pos.toArray(),k,elderGrip);gripTo(priest,0,V(-.83,-.42,2.32+.36*windup+.1*contact-.45*rest))
 at(flash,...rimPoint.toArray());flash.material.opacity=Math.max(0,contact)**17*.77
 fire.position.set(-1.488,-1.411,3.873);fire.intensity=6+6*Math.max(0,contact)**14
 return {contact,windup,recoil}
}
/** All three of them caught by the second bell, the chief still gripping mother and son. */
function tableau(dawn){
 const prev=film.clock;film.clock=FREEZE
 mob();frozenMa(-.52)
 chiefWith({grin:.95,yaw:.62,pitch:.12,up:-.3,tilt:.1},.5,.281)
 at(hold,-.33,-.487,2.396)
 chief.arms[0](chief.body.worldToLocal(hold.localToWorld(V(.135,.04,0))),V(-.417,-.681,1.845));chief.palms[0].visible=false
 show(0,1.42,-.12,0,{turn:true,fear:1,yaw:-.62,up:.3},.84)
 at(hold2,1.02,-.55,1.93).scale.x=-1
 chief.arms[1](chief.body.worldToLocal(V(.9,-.5,1.93)),V(.66,-.42,1.7));chief.palms[1].visible=false
 boy.arms[0](boy.body.worldToLocal(V(1.0,-.52,2.02)),V(-.7,-.3,1.8),2.9)
 film.clock=prev
 if(dawn)rim.position.set(-3,5,2.4)
}
function sunlight(front,strength,t){
 const far=11
 at(patch,0,(front+far)/2,.018).scale.set(16,far-front,1);patch.material.opacity=.62*strength
 beams.forEach((b,i)=>{at(b,-2.2+i*2.1,front+2.6,2.1).scale.set(1.5+.3*i,5.6,1);b.rotation.set(1.02,.16-.1*i,0);b.material.opacity=strength*(.24+.05*sin(t*1.3+i))})
}
function smoke(x,y,t,amount,z0=.1,spread=.7){
 puffs.forEach((p,i)=>{
  const life=(t*.42+i/puffs.length)%1
  at(p,x+spread*sin(i*2.4)+.12*sin(t*2+i),y-.25+.16*cos(i*3.1),z0+life*1.5).scale.setScalar(.22+.6*life)
  p.material.opacity=amount*.3*sin(PI*life)
 })
}
const freezeClock=()=>{film.clock=FREEZE}
const shots={
 // ---- Recap ----
 1({t,u,raw,f}){
  if(raw<.5){
   const v=f(0,.5);begin(t,true)
   single(1,1.5-.62*v,{fear:.75,pitch:-.05,up:.12*v,yaw:-.16+.2*v,tilt:.07-.09*v,drop:.2+.4*v},-.2+.24*v,.05,2.86+.07*v);fire.intensity=3.6
  }else{
   const v=f(.5,1);begin(t,false)
   single(0,1.36-.74*v,{fear:.95,up:.05,pitch:.05*v,tilt:-.06+.09*v},.16-.15*v,.02,2.93+.05*v)
   key.intensity=1.1+.8*v;fire.intensity=2.2
  }
 },
 2({t,s,d}){
  const hit=cues.recapStrike-cues.starts[1],at0=79.125-hit,cut=hit+.5
  s<cut?past(at0+s):past(mix(79.62,81.9,(s-cut)/(d-cut)))
 },
 3({s,d,raw}){raw<.4?past(87.52+s*.55):past(mix(88.5,90.95,(raw-.4)/.6))},
 4({t,s,d,e}){
  const voice=d-1.55
  s<voice?past(93.89+Math.min(s,2.1)):(past(95.95),view(mix(.084,-.02,e(voice,d)),-.2,mix(2.75,2.78,e(voice,d)),mix(1.72,1.28,e(voice,voice+.3)),.3,-.02))
  if(s>=voice)fire.intensity=5.5*Math.exp(-3*(s-voice))+2.2
 },
 // ---- The bargain ----
 5({t,u,say}){
  begin(t,true);frozenMa(-.381)
  chiefWith({grin:.88-.34*say,talk:say,pitch:-.03+.09*u,yaw:-.12+.16*u,up:.32,tilt:.16-.27*u});throat()
  view(.26+.3*u,-.2,2.72+.13*u,2.05-.86*u,-.24+.2*u,-.09);fire.color.set(0xff5a2c);fire.position.set(.4,-1.7,2.5);fire.intensity=2.7+1.4*u
 },
 6({u}){past(73.0-2.15*u)},
 7({t,raw,f}){
  begin(t,true)
  if(raw<.48){
   const v=f(0,.48);frozenMa(-.381)
   chiefWith({grin:.75-.5*v,yaw:-.1-.62*v,gaze:-.3-.7*v,up:-.2-.4*v,pitch:.05+.14*v,tilt:.12*v},.632-.06*v);throat()
   view(.13-.08*v,-.25,2.68,2.15-.5*v,.1,-.03)
  }else{
   const v=f(.48,1);frozenMa(0);show(2,.92,.42,0,{grin:.2,yaw:-.8,gaze:-1,up:-.5,pitch:.1},1.056)
   view(-.13-.06*v,-.388,2.82-.06*v,.98-.5*v,-.16,.14);fire.position.set(-1.31,-1.98,2.569)
   at(sparkle,-.2,-.62,2.73).scale.setScalar(.12+.2*v*(.8+.2*sin(t*9)));sparkle.material.opacity=.75*v
  }
 },
 8({t,u,say}){
  begin(t,true);frozenMa(-1.7,-.1)
  chiefWith({grin:.18+.14*u,talk:say*.8,yaw:-.52+.2*u,gaze:-.85+.5*u,up:-.35,tilt:.2-.08*u,pitch:.07},0,0)
  view(-.04,-.388,3.05,1.42-.4*u,-.12+.1*u,-.02);fire.color.set(0xff6a3b);fire.intensity=2.9
 },
 9({t,u,say,f}){
  begin(t,true);frozenMa(-.381)
  chiefWith({grin:.2+.75*f(.35,1)-.3*say,talk:say,yaw:-.4+.44*f(.3,.8),gaze:-.6+.6*f(.25,.4),up:-.25+.5*u,tilt:-.16*u,pitch:.08-.1*u});throat()
  view(.2+.34*u,-.25,2.72+.22*u,1.9-.96*u,.18-.24*u,-.04);fire.color.set(0xff4a20);fire.position.set(.9,-1.7,2.3);fire.intensity=2.6+2*u
 },
 10({t,raw,f,s}){
  if(raw<.5){
   const v=f(0,.5),human=(raw>.12&&raw<.17)||raw>.24
   begin(t,true);frozenMa(0,0,{turn:!human});if(human)halos[2].visible=halos[3].visible=false
   view(-.03,-.388,2.92,1.22-.32*v,-.12+.08*v,.06);fire.color.set(0xffb066);fire.intensity=2.4+2.6*v
  }else{
   const v=f(.5,1);begin(t,false)
   single(0,1.42-.5*v,{fear:.7,up:.2+.25*v,pitch:-.03-.05*v,yaw:-.2+.2*v,talk:.18*v},-.2+.14*v,-.03,2.88+.07*v);fire.intensity=4.4+1.5*v
  }
 },
 11({t,u,f}){
  begin(t,false);single(0,.98-.24*u,{fear:.8,gaze:-.95*f(.1,.18)+1.9*f(.52,.6),yaw:-.2*f(.12,.35)+.42*f(.54,.78),up:-.1},.02,0,2.99)
  fire.intensity=3.6
 },
 12({t,raw,f}){
  if(raw<.48){
   const v=f(0,.48);begin(t,true);show(2,0,0,0,{grin:.7,yaw:-.2,tilt:.05});const p=ear()
   view(p.x-.02,p.y,p.z,.66-.24*v,.72,.05);fire.position.set(1.28,-1.23,3.11);fire.intensity=2.9
  }else{
   const v=f(.48,1);begin(t,false);stairs()
   view(-1.44+.02*v,-.92,-.27,1.25-.6*v,.42-.22*v,.2);fire.position.set(-1.45,-1.35,.25);fire.intensity=1.5+.12*sin(t*21)
  }
 },
 // ---- The plan ----
 13({t,s,d,f}){
  begin(t,false);const drop=f(.08,.5),leave=f(.56,.86),fall=f(.58,.76)
  const h=fullHand(at(hands[2],0,-.35,.62));h.rotation.x=-1.461;h.scale.setScalar(1.18)
  const x=.015+.1*(1-drop),z=.875+.36*(1-drop)-.15*fall
  bracelet(x,-.37,z,.98);jew.rotation.x=PI/2*(1-fall);fist.position.set(.203+.95*leave,.021,.62*leave)
  const w=band.localToWorld(V(.249+.95*leave,.035,.62*leave)),arm=fullHand(at(hands[0],...w.toArray()),false)
  arm.rotation.y=-2.08;arm.position.x-=.098;arm.position.z-=.064
  view(.05-.04*f(.4,1),-.34,.83,1.28-.42*f(0,1),.2-.12*f(0,1),.74+.16*f(.4,1))
  fire.position.set(-.55,-1.1,1.9);fire.intensity=2.4
 },
 14({t,u,say}){
  begin(t,false);show(3,.98,.55,.05,{fear:.75,yaw:-.5,up:-.6,pitch:.17,gaze:-.5})
  show(0,-.12,0,0,{turn:true,talk:say,fear:.55,yaw:.36-.1*u,up:.5,pitch:-.12,gaze:.35})
  view(.06-.08*u,-.388,2.86,1.72-.5*u,-.22+.14*u,-.02)
 },
 15({t,raw,f}){
  if(raw<.56){
   const v=f(0,.56);begin(t,false);nanaAtBell(t,{},1-f(.06,.4))
   view(-.1,.1,2.25+.62*v,4.1-1.3*v,-.2+.18*v,-.1);
  }else{
   const v=f(.56,1);begin(t,true);frozenMa(-.381)
   chiefWith({grin:.35+.55*v,up:.2+.7*v,pitch:-.05-.16*v,yaw:-.16*v,tilt:.05});throat()
   view(.3,-.2,2.72,2.0-.45*v,.16-.1*v,.05)
  }
 },
 16({t,s,u,say,e}){
  begin(t,true);frozenMa(-.381)
  const tap=.05*sin(s*13)*e(.2,.5)
  chiefWith({grin:.95-.3*say,talk:say,up:.5-.3*u,pitch:-.13+.1*u,yaw:-.08,tilt:.14+.06*sin(s*9)});throat()
  chief.arms[1](V(.63+tap,-.2,2.82),V(1.02,-.42,2.2),2.75)
  view(.52,-.2,2.83,1.98-.55*u,-.1+.18*u,-.05);fire.color.set(0xff5a28);fire.intensity=3.6
 },
 // ---- The boy uses the chief's deafness ----
 17({t,u}){
  begin(t,true);film.clock=FREEZE;show(4,1.75,3.1,0,{grin:.74,crawl:true},.78);film.clock=t
  show(2,-.42,0,0,{grin:.8,up:.7,pitch:-.12,yaw:-.12},1.056)
  show(0,.72-.06*u,4.1-1.7*u,0,{turn:true,crawl:true,fear:.35,up:.15},.86)
  view(.22,0,2.2-.12*u,2.55-.3*u,-.06+.1*u,.03);film.focus+=2.3*u;sky.intensity=.9;fire.intensity=1.6;halos[0].material.opacity=halos[1].material.opacity=1
 },
 18({t,s,u}){
  begin(t,true);mob();const y=5.6-3.5*u
  const a=show(0,.05+.13*sin(s*2),y,0,{turn:true,crawl:true,fear:.45,up:.1,tilt:.05*sin(s*7)},.9);a.g.rotation.z=.07*sin(s*3)
  view(.06,y-1.0,1.14+.03*sin(t*12),3.0-.75*u,-.32+.5*u,.05+.03*sin(t*6));fire.position.set(-.8,y-2.6,1.2);fire.intensity=3.1
 },
 19({t,s,u,f}){
  begin(t,true);show(2,0,0,0,{grin:.5,up:.5,pitch:-.1+.035*sin(s*15)*f(.1,.3)*(1-f(.6,.8))},1.056)
  show(0,.25,1.18-.1*u,-1.15*(1-f(.15,.7)),{turn:true,fear:.4,up:.5,pitch:-.1},.86)
  view(.1,.42,2.72,2.35-.45*u,1.18-.12*u,.02);fire.position.set(2.2,-.6,2.5);fire.intensity=3
 },
 20({t,s,u}){
  begin(t,true);const beat=Math.exp(-7*(s%.8))+.6*Math.exp(-9*((s+.55)%.8))
  show(0,0,0,0,{turn:true,fear:.45,up:.55,pitch:-.1,yaw:-.25+.1*u});view(-.02,-.388,2.84+.06*u,1.42-.42*u,.2-.26*u,-.04)
  carry(1,.42,-.8,2.02+.12*u,t,.9);fire.color.set(0xff3a1c);fire.intensity=1.6+2.2*beat
 },
 21({t,f,u}){
  begin(t,true);show(2,0,0,0,{grin:.72,yaw:-.22,up:.5,tilt:.04});const p=ear();diyaAtEar(p,f(.1,.85),t,1.2+.8*u)
  view(mix(p.x-.18,p.x+.03,u),p.y-.1,p.z-.14+.02*u,1.7-.85*u,.5+.16*u,.04);key.intensity=.7
 },
 22({t,s}){
  begin(t,true);const k=Math.min(2,Math.floor(s/cues.count)),v=ease((s-k*cues.count)/cues.count)
  if(k===0){single(0,.98-.12*v,{fear:.55,talk:.3*Math.exp(-6*s),up:.4,pitch:-.05,yaw:-.12},.12,0,2.97);diyaLight(-.3,-.95,2.75,t,1.6);key.intensity=.7}
  else if(k===1){show(2,0,0,0,{grin:.72,yaw:-.22,up:.5,tilt:.04});const p=ear();diyaAtEar(p,1,t,2);wax[1].scale.z=1+.14*v;view(p.x,p.y-.05,p.z-.09,.6-.08*v,.66,.02);key.intensity=.6}
  else{single(2,.86-.14*v,{grin:.72-.62*v,gaze:.98*ease((v-.35)*5),up:.1,yaw:.05*v},.05,0,3.0);diyaLight(.72,-.75,2.55,t,1.7);key.intensity=.7}
 },
 23({t,s,u,f}){
  begin(t,true);show(2,0,0,0,{grin:.06,yaw:-.22,tilt:.04});const p=ear();diyaAtEar(p,1,t,2.1);key.intensity=.65
  const melt=f(.04,.62),gone=f(.62,.72);wax[1].scale.set(1-.35*melt,1-.2*melt,1+.35*melt-.5*gone);wax[1].position.z=-.072-.05*melt-.9*gone**2;wax[1].visible=gone<.98
  drips.forEach((o,i)=>{const q=s-.22-i*.19;if(q<0||q>.62)return;at(o,p.x+.012*sin(i*2.6),p.y-.05-.02*(i%2),p.z-.12-2.7*q*q).scale.set(.018,.018,.034)})
  view(p.x+.01,p.y-.05,p.z-.12-.05*u,.56-.06*u,.66,.03)
 },
 24({t,raw,f,s}){
  begin(t,true)
  if(raw<.42){
   const v=f(.04,.3);show(2,0,0,0,{grin:.05+.9*f(.2,.42),yaw:-.3+.78*v,gaze:.6*v,up:-.35*v,pitch:.12*v,tilt:-.16*v},1.056);wax[1].visible=false
   view(.06,-.388,3.1,1.35-.36*v,.28*v,.02);diyaLight(.85,-.8,2.5,t,1.9);key.intensity=.9
  }else{
   const grab=f(.44,.54),shake=.02*sin(s*41)*(1-f(.55,1))
   show(2,-.66,.22,0,{grin:.96,yaw:.55,up:-.55,pitch:.15,gaze:.4,tilt:-.1},1.056);wax[1].visible=false
   show(0,.62,-.05,0,{turn:true,fear:1,yaw:-.52,up:.5,pitch:-.16},.86)
   const x=.06+shake,z=2.02+.14*grab;carry(0,x,-.86,z,t,1.7*(1-f(.6,.75)))
   lamp.rotation.y=.5*f(.58,.75);flame.visible=raw<.7;if(!flame.visible)fire.intensity=.5
   at(hold2,x+.09-.35*(1-grab),-.74,z-.3).scale.x=-1
   chief.arms[1](chief.body.worldToLocal(V(x-.03-.35*(1-grab),-.68,z-.3)),V(.72,-.5,1.75));chief.palms[1].visible=false
   view(.02,-.4,2.5,2.35-.35*f(.42,1),.05,.02);key.intensity=1.5
  }
 },
 25({t,s,u,say}){
  begin(t,true);show(2,-.98,.35,0,{grin:.9,yaw:.6,up:-.5,pitch:.1},1.056);wax[1].visible=false
  show(0,0,0,0,{turn:true,fear:1,talk:say,up:.6,pitch:-.18-.05*u,yaw:.12,tilt:.05*sin(s*9)})
  view(-.02+.012*sin(t*40),-.388,2.9,1.62-.72*u,.1-.12*u,-.09);fire.color.set(0xff6a30);fire.intensity=4
 },
 // ---- Three strikes for his daughter ----
 26({t,u}){
  begin(t,false);const {recoil}=nanaAtBell(t,{talk:0})
  view(-.3,.05,3.66+.02*recoil,2.3-.45*u,.3-.22*u,.05)
 },
 27({t,s,d,e}){
  begin(t,false);const {recoil,windup}=nanaAtBell(t,{talk:.35*e(d-1.2,d-.4),fear:1,drop:.35+.3*e(0,d)})
  const close=e(d-.62,d-.2)
  view(mix(-.24,-.5,close)+.03*recoil,.1,mix(3.42,3.78,close)+.02*recoil,mix(2.45-.45*e(0,d-.7),1.2,close),mix(-.2,.2,close),mix(-.06,.02,close))
 },
 28({t,s,u,e}){
  begin(t,true);const live=e(0,.22);film.clock=Math.min(t,cues.starts[27]+.22)
  show(2,0,0,0,{grin:.96,talk:.35,yaw:.22+.08*live,up:-.1,pitch:.05+.06*live,tilt:-.08,gaze:.3},1.056);wax[1].visible=false;film.clock=t
  view(.03,-.388,3.1,1.7-.75*u,-.2+.26*u,.02);fire.color.set(0xffb27a);fire.intensity=7*Math.exp(-2.2*s)+1.7
 },
 // ---- The bell stops him too ----
 29({t,s,d,f}){
  begin(t,true);const go=f(.08,.6),stopAt=cues.starts[28]+.6*d;film.clock=Math.min(t,stopAt)
  show(0,0,0,0,{turn:true,fear:.6+.4*f(.6,.7),up:.05-.55*f(.68,.8),pitch:-.02,yaw:.1*(1-go),talk:.3*go})
  boy.arms[1](V(.5-.22*go,-.5-.75*go,1.5+.95*go),V(.76,-.42,1.86+.1*go),2.7+.2*go);film.clock=t
  view(.08,-.6,2.72+.06*go,2.35-.85*f(0,1),-.18+.2*f(0,1),.02);fire.intensity=3.4-1.2*f(.6,.7)
 },
 30({t,s,u}){
  begin(t,true,.12*u);freezeClock();const a=show(0,0,0,0,{turn:true,fear:1,up:-.02+.03*sin(s*31)*u,gaze:.04*sin(s*37),pitch:-.02});film.clock=t
  view(-.02,-.388,2.96+.03*u,1.12-.52*u,.12-.14*u,0);for(const i of [0,1])halos[i].material.opacity=.75+.25*sin(s*8);for(const {iris} of a.eyes)iris.material.emissive.set(0xffb400)
  fire.intensity=2.3
 },
 // ---- Sunrise ----
 31({t,u}){
  begin(t,true,.32+.6*u);tableau(true);sun.visible=true;sun.position.set(-4.3,30,1.4+5*u)
  view(.2,0,2.55+.35*u,5.4-.7*u,-.02,-.015);fire.intensity=1.5;key.intensity*=.5
 },
 32({t,s,u,f}){
  begin(t,true,.75);freezeClock();const twitch=f(.7,.74)
  show(2,0,0,0,{grin:.96,yaw:.3,up:-.1+.12*twitch,pitch:.1,tilt:-.08,gaze:.45-.75*twitch},1.056);wax[1].visible=false;film.clock=t
  view(.02,-.388,3.1,1.5-.62*u,-.16+.2*u,.01);fire.color.set(0xff9248);fire.position.set(-1.8,-1.2,2.8);fire.intensity=2+3*u
 },
 33({t,s,u}){
  begin(t,true,.8+.1*u);tableau(true);sunlight(mix(4.2,-.35,u),1,t);smoke(-.5,0,t,u*1.5)
  view(.42,.5,1.35+.25*u,4.9-1.2*u,.36-.22*u,.56-.2*u);key.intensity*=.8;rim.intensity=6;fire.intensity=2.6
 },
 34({t,s,u,f}){
  begin(t,false);nanaAtBell(t,{fear:1,up:-.65+1.1*f(.55,.72),gaze:.35-.8*f(.55,.7),yaw:.14-.42*f(.55,.8),pitch:.14-.24*f(.55,.8),drop:.15+.75*u});band.position.x+=.006*sin(s*43);band.position.z+=.008*sin(s*37)
  view(.1,.1,3.36+.06*u,2.1-.6*u,-.12+.16*u,-.02);fire.color.set(0xffa050);fire.position.set(-.9,-1.7,3.6);fire.intensity=4.6;key.color.set(0xffb070)
 },
 35({t,s,u,f}){
  begin(t,true,.9);frozenMa(0);const lit=f(.2,.85)
  view(-.14-.05*u,-.388,2.84-.07*u,1.12-.62*u,-.18+.04*u,.13);fire.color.set(0xffc26a);fire.position.set(-1.5+.7*lit,-1.6,2.9);fire.intensity=1.2+7*lit
  at(sparkle,-.2,-.63,2.73).scale.setScalar(.1+.62*lit*(.85+.15*sin(t*11)));sparkle.material.opacity=.95*lit;smoke(-.1,-.35,t,.5*lit,2.1,.3)
 },
 // ---- Follow, subscribe, and one last look ----
 36({t,s,u}){
  begin(t,true,.85);freezeClock();show(0,0,0,0,{turn:true,fear:.9,up:.05,pitch:-.02});film.clock=t
  sun.visible=true;sun.position.set(-3.4,30,8.6);view(0,-.388,2.42+.03*u,1.86-.2*u,-.1+.12*u,.01);fire.color.set(0xff9a4a);fire.intensity=3.2;for(let i=0;i<1;i++)smoke(0,-.1,t,.5,1.4,.6)
 },
 37({t,s,u}){
  begin(t,true,.85);freezeClock();const b=t-cues.blink,blink=ease(b/.09)-ease((b-.15)/.12)
  const a=show(0,0,0,0,{turn:true,fear:.9,up:.03,pitch:-.02,blink});film.clock=t
  for(const i of [0,1])halos[i].material.opacity=.8*(1-blink)
  view(0,-.388,2.97,1.24-.52*u,.03,0);fire.color.set(0xff9a4a);fire.intensity=3
 }
}
export const cueAt=t=>Math.min(cues.starts.length-1,Math.max(1,cues.starts.filter(a=>a<=t+1e-6).length))
window.cues=cues
window.draw=t=>{
 if(t<0)cover();else{const n=cueAt(t);shots[n](shotClock(t,n))}
 return render()
}
/** Cover art: the frozen smile above, a mother's tear and the boy's flame below. */
function cover(){
 begin(4,true,.35)
 show(2,.08,.75,.66,{grin:.95,pitch:.1,up:-.25,tilt:-.05},1.12);shadowmap[2].visible=false
 show(1,-.62,.1,-.34,{turn:true,fear:1,yaw:.2,up:.2,tilt:-.08,drop:.45})
 show(0,.56,-.35,-.62,{turn:true,fear:.7,yaw:-.14,up:.1,tilt:.05})
 carry(0,.0,-1.3,1.72,4,4.2,1.2);at(sparkle,-.685,-.42,2.415).scale.setScalar(.3)
 view(-.02,-.41,2.52,2.4,0,.03)
}
draw(0)
