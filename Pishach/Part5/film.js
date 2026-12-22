// Part 5: नाना का फैसला. One function per narration cue; work/cues.json holds the clock.
import {T,V,PI,cos,sin,scene,key,rim,sky,fire,A,boy,ma,chief,priest,things,unit,inside,night,jew,glyph,swing,rope,hands,halos,shadowmap,band,fist,elderGrip,wax,hold,hold2,flash,sun,beams,patch,sparkle,film,begin,view,show,stairs,mob,raised,raisedArms,bracelet,gripTo,single,frozenMa,ease,at,render,rosy,floor,lumps,boyPlugs,gate,leaves,bolt,boltHand,wristBangle,ripples,burn,ashfall,human} from './stage.js'
import {mix,past4,past4At,STRIKE4,NANA,nanaAtBell,fullHand,tableau,sunlight,smoke,freezeClock} from './part4.js'
const load=async f=>(await fetch('work/'+f)).json()
const cues=await load('cues.json'),lips=await load('lips.json').catch(()=>[])
function shotClock(t,n){
 const a=cues.starts[n-1],b=cues.starts[n],s=t-a,d=b-a
 return {t,s,d,u:ease(s/d),raw:s/d,say:lips[Math.round(t*24)]||0,e:(p,q)=>ease((s-p)/(q-p)),f:(p,q)=>ease((s/d-p)/(q-p))}
}
/** The echo fades from 1 at the last strike to 0 when the chief wakes. */
const echo=t=>Math.max(0,Math.min(1,(cues.echoEnd-t)/(cues.echoEnd-cues.strike)))
function ring(x,y,z,t,size,strength,flat=false){
 ripples.forEach((m,i)=>{
  const life=((t-cues.strike)*.55+i/3)%1;if(t<cues.strike)return
  at(m,x,y,z).scale.setScalar(.15+size*life);m.rotation.x=flat?0:PI/2;m.material.opacity=strength*(1-life)**1.5
 })
}
/** Morning in the village: sun up, warm rim, long light on the ground. */
function morning(t,dawn=.9){begin(t,true,dawn);fire.color.set(0xff9a4a);fire.position.set(-1.6,-1.4,2.8);fire.intensity=3}
const STILL={grin:.96,yaw:.3,up:-.1,pitch:.1,tilt:-.08,gaze:.3}
function frozenChief(x,y,opt={},size=1.056){
 const c=film.clock;freezeClock();show(2,x,y,0,{...STILL,...opt},size);film.clock=c;wax[1].visible=false
}
function otherEar(){return chief.h.localToWorld(V(-.49,-.095,-.093))}
/** An open palm from the left or right edge of frame. */
function palmFrom(i,side,x,y,z,k=.8){
 const h=fullHand(at(hands[i],x+.055*side,y,z-.057));h.rotation.set(-1.287,0,1.232*side,'ZXY');h.scale.set(k*side,k,k);return h
}
function palmUp(i,x,y,z,k=1.18){const h=fullHand(at(hands[i],x,y,z));h.rotation.x=-1.461;h.scale.setScalar(k);return h}
const stepZ=y=>y<0?.465*y:0
/** The night the gate was opened, seen from inside the village. */
function gateNight(t,slide,open,lit){
 begin(t,true);scene.background.set(0x0b0f26);scene.fog.color.set(0x0b0f26);rosy.material.opacity=0;floor.material.color.set('#23243c')
 key.color.set(0x7f9cff);key.intensity=.35+.5*lit;rim.color.set(0x86a8ff);rim.intensity=2.2;sky.intensity=.55+.35*lit
 at(gate);bolt.position.x=.62*slide;leaves.forEach((g,j)=>g.position.x=(j?1:-1)*(.92+.2*open));wristBangle.visible=lit>.5
 fire.color.set(lit>.5?0xffb060:0x5f7cff);fire.position.set(1.1,-1.3,2.3);fire.intensity=.3+2.6*lit
 if(open>.02)show(6,.02,.75,-.62,{grin:.9,fear:0,tilt:.1*open},.9)
}
const shots={
 // ---- Recap ----
 1({raw}){raw<.47?past4(36,mix(.12,.75,raw/.47)):past4(31,mix(.4,.98,(raw-.47)/.53))},
 2({t,raw}){raw<.52?past4(23,raw/.52*.93):past4At(STRIKE4+t-cues.recapStrike)},
 3({raw}){raw<.42?past4(28,mix(.42,.92,raw/.42)):past4(33,mix(.1,.85,(raw-.42)/.58))},
 4({s,d}){
  const voice=d-1.6
  s<voice*.46?past4(32,mix(.45,.98,s/voice/.46)):s<voice?past4(35,mix(.25,.98,(s/voice-.46)/.54)):past4(34,mix(.35,.95,(s-voice)/1.6))
 },
 // ---- One last strike ----
 5({t,s,d,e}){
  begin(t,false);const {recoil,windup}=nanaAtBell(t,{fear:1,talk:.3*e(d-1.8,d-1.1),drop:.5+.3*e(0,d)},0,[-9,-9,cues.strike])
  const close=e(d-1.5,d-1.05),after=e(d-.9,d)
  view(mix(-.2,-.5,close)+.03*recoil,.1,mix(3.4,3.8,close)+.02*recoil,mix(2.6-.5*e(0,d-1.6),1.25,close)+1.1*after,mix(-.24,.18,close),mix(-.05,.02,close))
  ring(-1.13,-.3,3.85,t,2.2,.9)
 },
 6({t,u,say}){
  begin(t,false);stairs();show(3,NANA.x,NANA.y,NANA.z,{talk:say,fear:.75,yaw:-.3+.36*u,up:.1-.3*u,pitch:.02+.08*u,drop:.85});shadowmap[3].visible=false
  swing.rotation.y=.12*sin(t*9.5)*echo(t);view(.2+.2*u,-.1,3.42,2.05-.6*u,-.14+.18*u,-.03);ring(-1.13,-.3,3.85,t,2,.55*echo(t));fire.color.set(0xffa050);fire.position.set(-.9,-1.7,3.6);fire.intensity=4.4
 },
 7({t,s,u,raw}){
  begin(t,false);stairs();const y=.35-2.75*raw,z=stepZ(y)
  show(3,.05,y,z,{run:true,fear:1,yaw:.1*sin(s*6)},.95);at(shadowmap[3],.05,y,z+.01).scale.set(.6,.5,.012)
  bracelet(-.52,y-.55,1.75+z+.12*sin(s*12),.85,elderGrip);gripTo(priest,0,V(-.78,-.12,1.75))
  view(.02,y*.75-.5,1.72+z*.85,4.1-1.0*u,-.42+.55*u,.12);swing.rotation.y=.1*sin(t*9.5)*echo(t);fire.color.set(0xffa050)
 },
 8({t,u}){
  morning(t);frozenChief(0,0);const p=otherEar()
  view(p.x+.3-.29*u,p.y,p.z-.02,1.75-1.1*u,-.2-.46*u,.03);fire.position.set(-1.7,-1.1,3.2);fire.intensity=3.4
 },
 9({t,f,s}){
  morning(t);frozenChief(0,0);const p=otherEar(),reach=f(0,.42),fall=f(.5,.62)
  palmFrom(2,-1,p.x-.02-.5*(1-reach),p.y-.17,p.z-.3-.2*(1-reach)-.07*f(.62,1),.78)
  wax[0].position.z=-.072-.215*fall-.07*f(.62,1);wax[0].position.y=-.077-.09*fall;wax[0].rotation.z=.2*sin(s*30)*(f(.42,.5)-f(.5,.55))
  view(p.x-.03,p.y-.08,p.z-.12,.86-.1*f(0,1),-.6,.03);fire.position.set(-1.7,-1.1,3.1);fire.intensity=3.6
 },
 10({t,s,u}){
  morning(t);palmUp(2,0,-.35,.62);at(lumps,.005+.004*sin(s*31),-.335,.735).scale.setScalar(1.12)
  view(.02,-.3,.72,.86-.28*u,.16-.12*u,.8+.08*u);fire.position.set(-.8,-1.3,1.9);fire.intensity=2.6
 },
 11({t,f,s}){
  morning(t);frozenMa(-1.02,.45);const c=film.clock;freezeClock();show(0,1.02,.3,0,{turn:true,fear:1,yaw:-.3,up:.25},.9);film.clock=c
  const look=-1+2*f(.42,.56)
  show(3,0,-.95,-.5,{fear:1,gaze:.95*look,yaw:.42*(-f(.05,.2)+2*f(.44,.62)),up:.05,drop:.25+.4*f(0,1)})
  view(.12*look,-.7,2.72,2.85-.35*f(0,1),0,.02);rim.intensity=6
 },
 12({t,u,f,s}){
  morning(t);frozenMa(0,0,{gaze:.98*f(.58,.7),up:.66-.8*f(.58,.7)+.02*sin(s*39)*(1-f(.6,.7)),drop:.59+.25*f(.7,1)})
  view(-.02,-.388,2.92,1.36-.6*u,-.14+.22*u,.03);fire.intensity=3.2;at(sparkle,-.2,-.62,2.72).scale.setScalar(.22);sparkle.material.opacity=.4*f(.7,1)
 },
 13({t,raw,f}){
  morning(t)
  if(raw<.42){
   const v=f(0,.42);show(3,0,0,0,{fear:1,up:-.35,pitch:.1+.1*v,yaw:.2*v,drop:.1+.85*v,blink:f(.2,.25)-f(.27,.33)});view(-.02,-.388,2.92,1.4-.4*v,-.12+.14*v,0)
  }else{
   const v=f(.44,.74),c=film.clock;freezeClock();show(0,0,0,0,{turn:true,fear:1,yaw:-.2});film.clock=c
   const p=boy.h.localToWorld(V(.52,-.1,-.08)),set=raw>.72;boyPlugs[1].visible=boyPlugs[0].visible=set
   palmFrom(2,1,p.x+.1+.5*(1-v)+.35*f(.8,1),p.y-.1,p.z-.13-.1*(1-v)-.15*f(.8,1),.74)
   if(!set)at(lumps,p.x+.07+.5*(1-v),p.y-.1,p.z-.03-.1*(1-v)).scale.setScalar(.95)
   view(p.x-.02,p.y-.05,p.z-.03,1.25-.45*f(.44,1),.52,.03)
  }
 },
 // ---- Silence, then he can move ----
 14({t,raw,f,s}){
  morning(t);boyPlugs.forEach(p=>p.visible=true)
  if(raw<.45){
   const v=f(0,.45),c=film.clock;freezeClock();show(0,0,0,0,{turn:true,fear:1,up:-.02+.03*sin(s*29)*v});film.clock=c;view(0,-.388,2.96,1.15-.35*v,.02,0);fire.intensity=2.2
  }else{
   const lift=f(.5,.78);show(0,0,0,0,{turn:true,fear:.9,yaw:.34*lift,gaze:.6*lift,up:-.45*lift,talk:.25*f(.7,.85)})
   boy.arms[1](V(.56-.02*lift,-.19-.6*lift,1.11+1.24*lift),V(.72,-.3*lift,1.66),2.9*lift);boy.palms[1].rotation.y=.18*sin(s*11)*f(.75,.85)
   view(.14,-.45,2.68,2.1-.35*f(.45,1),-.08+.14*f(.45,1),0)
  }
 },
 15({t,f}){
  morning(t);mob();const pull=f(.3,.72)
  frozenChief(.72,.3,{yaw:-.15,gaze:-.3});at(hold,-.02,-.45,2.4)
  chief.arms[0](chief.body.worldToLocal(hold.localToWorld(V(.135,.04,0))),V(-.6,-.55,1.9));chief.palms[0].visible=false
  const x=-.22-.62*pull;frozenMa(x,-.02,{tilt:-.113-.14*pull})
  show(0,-1.5-.35*pull,-.2,0,{turn:true,fear:.9,yaw:.62,up:.35,talk:.4*pull},.86);boyPlugs.forEach(p=>p.visible=true)
  const w=V(x-.62,-.45,1.72);boy.arms[1](boy.body.worldToLocal(w.clone()),V(.74,-.3,1.8),1.5);ma.arms[0](ma.body.worldToLocal(w.clone().add(V(.06,0,.03))),V(-.66,-.2,1.75),1.2)
  view(-.42-.25*pull,-.2,2.25,3.9-.5*f(0,1),.16-.24*f(0,1),.07);sunlight(1.6-.9*f(0,1),.8,t);rim.intensity=6
 },
 16({t,raw,f,s}){
  if(raw<.55){
   const v=f(.05,.42);morning(t,.95);palmUp(0,0,-.35,.62);fire.position.set(-2.2+1.7*v,-1.0,1.9);fire.color.set(0xffc46a);fire.intensity=.8+6.5*v;key.intensity=.5+1.6*v
   at(beams[0],-.2+.2*v,-.1,1.35).scale.set(.9,2,1);beams[0].rotation.set(1.2,.2,0);beams[0].material.opacity=.6*v
   at(sparkle,.02,-.45,.76).scale.setScalar(.2+.5*v);sparkle.material.opacity=.4*v
   view(.02,-.29,.72,.95-.25*f(0,.55),.18,.8)
  }else{
   const v=f(.55,1);morning(t,.95);show(0,0,0,0,{turn:true,fear:.7,up:-.5+.5*v,pitch:.12-.12*v,yaw:.2-.2*v});boyPlugs.forEach(p=>p.visible=true)
   view(.02,-.388,2.92,1.45-.35*v,.14-.12*v,0);fire.color.set(0xffc46a);fire.intensity=4.5;sun.visible=true;sun.position.set(-3.4,30,9)
  }
 },
 17({t,u}){
  morning(t,1);const b=t-cues.blink,shut=ease(b/.12)-ease((b-.24)/.16)+ease((b-.62)/.07)-ease((b-.7)/.09),changed=b>.18
  show(0,0,0,0,{turn:!changed,fear:.62,blink:Math.min(1,shut),up:.05});if(changed)human(boy);else for(const i of [0,1])halos[i].material.opacity=.72*(1-shut)
  boyPlugs.forEach(p=>p.visible=true);view(0,-.388,2.97,1.18-.44*u,.03,0);fire.color.set(0xffc987);fire.intensity=3.6+2.4*ease(b/.6);sun.visible=true;sun.position.set(-3.4,30,9)
 },
 18({t,raw,f}){
  if(raw<.45){
   const v=f(0,.45);begin(t,false);stairs();swing.rotation.y=.09*sin(t*9.5)*echo(t);view(-1.0+.1*v,-.093,3.95,2.3-.5*v,.2-.2*v,-.12);fire.color.set(0xffb050);fire.position.set(-2,-1.6,4);fire.intensity=9;ring(-1.13,-.3,3.85,t,1.8,.5*echo(t))
  }else{
   const v=f(.45,1),lift=f(.48,.66),out=f(.7,.8),fall=f(.82,.97);morning(t,1);show(0,0,0,0,{fear:.3,up:.15,yaw:-.18+.12*v,talk:.12*v});human(boy)
   const near=V(.58+.1*out,-.24,2.83-.35*f(.86,1));boy.arms[1](V(.56,-.19,1.11).lerp(near,lift),V(.98,-.3,1.98),2.7*lift)
   boyPlugs[0].visible=raw<.76;boyPlugs[1].visible=raw<.74;if(raw>.74&&fall<.98)at(lumps,.62,-.42,2.86-2*fall**2).scale.setScalar(.8)
   view(.1,-.388,2.86,1.75-.35*v,.12-.12*v,0);fire.color.set(0xffc987);fire.intensity=4;sun.visible=true;sun.position.set(-3.4,30,9)
  }
 },
 19({t,raw,f}){
  morning(t,1)
  if(raw<.52){
   const v=f(0,.52);palmUp(1,0,-.35,.62);fire.color.set(0xff5a1c);fire.position.set(-.4,-1.0,1.4);fire.intensity=2+6*v+.6*Math.sin(t*31);smoke(0,-.1,t,.6+1.6*v,.68,.13);ashfall(0,-.2,.74,t,.32*v,.12)
   view(.02,-.29,.76,.92-.22*v,-.12,.8)
  }else{const v=f(.52,1);frozenMa(0,0,{drop:.8,tilt:-.1-.05*v});view(-.04,-.388,2.86,1.5-.4*v,-.14+.16*v,.03);smoke(0,-.2,t,1.4,2.1,.45);fire.color.set(0xff7a30);fire.intensity=5}
 },
 // ---- The run ----
 20({t,s,raw,u}){
  morning(t,1);const y=3.6-3.6*raw,bob=.05*Math.abs(sin(t*12))
  const c=film.clock;freezeClock();show(2,.5,6.2,0,{...STILL},1.056);film.clock=c
  frozenMa(0,y,{tilt:-.2,pitch:-.05});ma.g.position.z=.16+bob;ma.g.rotation.x=-.06
  show(3,-.98,y-.05,0,{run:true,fear:1,yaw:.2});show(0,.95,y-.15,0,{run:true,fear:.8,yaw:-.2,up:.2},.86);human(boy)
  priest.arms[1](priest.body.worldToLocal(V(-.42,y-.36,1.75)),V(.7,-.3,1.72),1.3);boy.arms[0](boy.body.worldToLocal(V(.42,y-.36,1.6)),V(-.72,-.3,1.72),1.3)
  view(.0,y-.4,2.05+.03*sin(t*12),4.1-.9*u,-.2+.34*u,.06);fire.position.set(-1.4,y-2.6,2.6);smoke(0,y,t,1.3,1.2,.5);sunlight(y+1.2,.9,t);sun.visible=true;sun.position.set(-3.6,30,8)
 },
 21({t,u,f}){
  begin(t,false);stairs();const left=echo(t);swing.rotation.y=.07*sin(t*9.5)*left;rope.rotation.y=-.4*swing.rotation.y
  view(-1.05,-.093,3.86,1.95-.75*u,.24-.2*u,-.08);ring(-1.13,-.3,3.85,t,1.5,.55*Math.min(1,left*6));fire.color.set(0xffa050);fire.position.set(-2,-1.6,4);fire.intensity=1.2+6*Math.min(1,left*6);key.intensity=.7+1.4*Math.min(1,left*6)
 },
 22({t,s,u}){
  morning(t,1);const b=t-cues.wake,on=ease(b/.1),jerk=b>0?.12*sin(b*40)*Math.exp(-5*b):0,c=film.clock;if(b<0)freezeClock()
  show(2,0,0,0,{grin:mix(.96,.7,on),yaw:mix(.3,-.02,on)+jerk,pitch:mix(.1,-.03,on),tilt:mix(-.08,.16,on)-jerk,gaze:mix(.3,0,on),up:mix(-.1,.05,on),talk:.75*on*Math.exp(-1.2*Math.max(0,b))},1.056);film.clock=c
  wax[0].visible=wax[1].visible=false;view(.02+jerk*.2,-.388,3.1,1.5-.35*u-.25*on,-.1+.12*u,0);fire.color.set(0xff6a2c);fire.intensity=2.4+4*on
 },
 23({t,s,raw,u,say}){
  morning(t,1);const y=5.2-3.5*raw
  for(let j=0;j<5;j++)show(4+j,(j%2?1:-1)*(1.15+.75*Math.floor(j/2)),y+1.1+.55*j,0,{grin:.8,crawl:true,tilt:.07*j},.78)
  show(2,.04+.1*sin(s*3),y,0,{crawl:true,grin:.95-.3*say,talk:say,up:.15,tilt:.08*sin(s*7)},1.0);wax[0].visible=wax[1].visible=false
  view(.05,y-1.1,1.32+.03*sin(t*12),3.2-1.1*u,-.22+.3*u,.04+.02*sin(t*6));fire.position.set(-.8,y-2.8,1.4);fire.intensity=3.6;sun.visible=true;sun.position.set(-3.6,30,8)
 },
 24({t,s,u,say}){
  begin(t,false);frozenMa(-.86,.2,{tilt:-.2,drop:.8});ma.g.position.z=-.1
  show(0,.08,-.15,0,{talk:say,fear:-.45,up:.12,pitch:-.08-.05*u,yaw:-.02,tilt:.03*sin(s*9)});human(boy)
  view(.02+.01*sin(t*40),-.388,2.88,1.9-.75*u,.12-.14*u,-.04);fire.color.set(0xffa04a);fire.intensity=5.5
 },
 25({t,f,u}){
  begin(t,false);stairs();const cross=f(.12,.72),y=-1.25+2.0*cross,z=stepZ(y),by=y+1.0
  show(3,1.05,.95,0,{fear:1,yaw:-.45,up:-.2});show(0,.05,Math.max(.05,by),0,{fear:.7,pitch:.06,up:.1,talk:.35},.86);human(boy)
  frozenMa(0,y,{tilt:-.1});ma.g.position.z=z;ma.g.rotation.z=PI;at(shadowmap[1],0,y,z+.01).scale.set(.7,.55,.012)
  for(let j=0;j<2;j++){const d=2*j-1,g=V(d*.3,mix(y,Math.max(.05,by),.55),1.72+z*.5);boy.arms[j](boy.body.worldToLocal(g.clone()),V(d*.74,-.3,1.8),1.5);ma.arms[1-j](ma.body.worldToLocal(g.clone()),V(-d*.7,-.25,1.75),1.5)}
  const glow=Math.max(0,1-Math.abs(y)/.55);at(patch,0,-.02,.03).scale.set(3.2,.5+.8*glow,1);patch.material.opacity=.35+.65*glow
  view(-.05,-.35,1.95,4.3-1.0*u,-.5+.22*u,.13);fire.position.set(-1.3,-1.3,2.6);fire.intensity=9+9*glow;swing.rotation.y=0
 },
 26({t,f,raw,s}){
  begin(t,false);const flick=(raw>.3&&raw<.36)||(raw>.42&&raw<.45)||raw>.52,warm=f(.5,.8)
  show(1,0,0,0,{turn:!flick,fear:.75-.35*warm,pitch:-.04,up:.35-.3*warm,drop:.6+.35*f(.5,1),tilt:-.08+.08*warm,blink:f(.7,.74)-f(.77,.82),yaw:-.05});if(flick)human(ma)
  view(-.02,-.388,2.9,1.62-.6*f(0,1),-.14+.16*f(0,1),0);fire.color.set(0xffb868);fire.position.set(-.9,-1.9,2.7);fire.intensity=2.2+5*warm;key.intensity=1.2+1.4*warm
 },
 // ---- Sunlight takes the village ----
 27({t,f,raw}){
  morning(t,1);sun.visible=true;sun.position.set(-3.6,30,9)
  if(raw<.45){
   const v=f(0,.45);for(let j=0;j<5;j++){const x=(j%2?1:-1)*(.62+.8*Math.floor(j/2)),y=.9+.5*j;show(4+j,x,y,0,{grin:.5,fear:.6,crawl:true,up:.6},.84);burn(4+j,mix(-.2,1.75,ease((raw/.45-j*.07)*1.15)),.5+.5*v)}
   ashfall(0,1.2,1.0,t,.4+.6*v,1.5);smoke(0,1,t,2,.4,1.3);view(0,.6,1.35,3.7-.6*v,-.15+.2*v,.1);sunlight(-.8,1,t)
  }else{
   const v=f(.45,1);show(2,0,0,0,{grin:.35+.5*v,fear:.7,up:.6-.5*v,pitch:-.2+.2*v,yaw:.35-.35*v,talk:.5*(1-v)},1.056);wax[0].visible=wax[1].visible=false;burn(2,-.3+.5*v,.25+.6*v)
   raisedArms(chief,.75-.5*v,2.5);smoke(0,-.1,t,2,1,.7);sunlight(-1,1,t);view(0,-.3,2.35,3.4-.8*v,.14-.16*v,.02);ashfall(0,-.1,.4,t,.4*v)
  }
 },
 28({t,s,u,raw}){
  morning(t,1);sun.visible=true;sun.position.set(-3.6,30,9);const level=mix(.15,1.6,u)
  show(2,0,0,0,{grin:.95,talk:.45*(1+sin(t*24))*.8,pitch:-.12+.05*sin(t*12),up:.3,tilt:-.1+.16*u},1.056);wax[0].visible=wax[1].visible=false;burn(2,level,.85)
  ashfall(0,-.1,level,t,.85);smoke(0,-.2,t,1.6,level,.5);view(.02,-.35,2.5+.25*u,2.9-1.0*u,-.1+.14*u,-.02);fire.color.set(0xff6a2c);fire.intensity=5
 },
 29({t,raw,f,s,say}){
  if(raw<.5){
   const v=f(0,.5);morning(t,1);show(2,0,0,0,{grin:.85-.3*say,talk:say,up:.1,pitch:.02,yaw:-.1+.14*v,tilt:.1-.06*v},1.056);wax[0].visible=wax[1].visible=false;burn(2,1.75+.25*v,.9)
   ashfall(0,-.1,1.9,t,.75);view(0,-.388,3.05,1.55-.4*v,.06-.06*v,0);fire.color.set(0xff6a2c);fire.intensity=4.5
  }else{const v=f(.5,1);gateNight(t,f(.58,.8),f(.82,1),0);view(.3-.1*v,-.2,1.82,1.7-.35*v,.22-.14*v,.03)}
 },
 30({t,s,d,say,e}){
  morning(t,1);const gone=e(d-1.3,d-.45),level=mix(2.15,4.1,gone)
  show(2,0,0,0,{grin:.8-.25*say,talk:say,up:.05,pitch:.04,tilt:-.1},1.056);wax[0].visible=wax[1].visible=false;burn(2,level,1);for(const i of [4,5])halos[i].material.opacity=.42*(1-ease((gone-.45)*4))
  ashfall(0,-.1,Math.min(level,3.4),t,1,.62+.5*gone);view(0,-.388,3.1,1.25-.35*e(0,d-1.3)+.7*gone,.0,0);fire.color.set(0xff6a2c);fire.intensity=4.5*(1-.6*gone);sun.visible=gone>.3;sun.position.set(-2.2,30,8)
 },
 // ---- What Nana did ----
 31({t,f,u}){
  begin(t,false);show(3,-.72,.85,0,{fear:.55,up:-.5,pitch:.12,gaze:.5,yaw:.12});show(0,.42,-.3,0,{fear:.6,yaw:-1.0*f(.2,.6),gaze:-.7*f(.15,.35),up:.2*f(.3,.6)},.95);human(boy)
  view(.0-.16*u,-.3,2.8,2.4-.45*u,.08-.16*u,0);film.focus+=1.1*f(.5,.8);fire.intensity=3;key.intensity=1.5
 },
 32({t,s,e}){
  begin(t,false);const b=t-cues.drop,h=b<0?Math.max(0,6.2*b*b*1.2-.0):Math.abs(sin(b*9.5))*.34*Math.exp(-3.6*b)
  show(3,.05,1.15,0,{fear:.6,up:-.9});bracelet(.02+.12*Math.max(0,Math.min(b,1)),-.45,.035+Math.min(2.6,h),1.25,null)
  const spin=b<0?0:Math.exp(-2.4*b);jew.rotation.set(b<0?PI/2:PI/2*spin*Math.abs(cos(b*9)),0,b<0?0:7*(1-Math.exp(-2*b)))
  // Rest the lowest point of the tilted ring on the floor, not its centre.
  jew.updateWorldMatrix(true,true);const low=new T.Box3().setFromObject(jew).min.z,lift=Math.min(2.6,h)+.012-low;jew.position.z+=lift
  view(.08,-.35,.42-.14*e(0,1.4),1.9-.6*e(.3,2.2),.16,.34);fire.position.set(-.7,-1.5,1.3);fire.intensity=3
 },
 33({t,u,f}){
  begin(t,false);show(3,0,0,0,{fear:.8,up:-.85+.85*f(.6,.8),pitch:.22-.2*f(.55,.85),yaw:.1-.1*u,drop:.15+.7*u});const c=film.clock
  show(1,-1.0,1.35,0,{fear:.6,yaw:.35,up:-.1});human(ma);show(0,.95,1.2,0,{fear:.6,yaw:-.4,up:.25},.86);human(boy)
  view(0,-.388,2.92,1.95-.8*u,-.05+.06*u,0);key.intensity=.8+.4*f(.6,.8);fire.color.set(0xff7a30);fire.position.set(-1.6,-1.4,1.6);fire.intensity=3.2
 },
 34({t,s,u}){
  const wink=b=>ease((s-b)/.08)-ease((s-b-.12)/.1)
  begin(t,false);show(1,-.66,.95,0,{fear:.6,yaw:.12,up:.05});human(ma);show(3,.78,1.35,0,{fear:.7,up:-.7,pitch:.18,yaw:-.1})
  show(0,0,0,0,{fear:.55,up:.05,yaw:.1*sin(s*1.1),tilt:.04*sin(s*1.7),blink:wink(1.5)+wink(3.4)});human(boy);view(0,-.388,2.36+.14*u,2.3-.62*u,-.14+.22*u,.01);fire.intensity=4.6
 },
 35({t,u,s}){
  if(t<cues.gate){const v=ease(s/(cues.gate-cues.starts[34]));begin(t,false);show(3,0,0,0,{fear:.7,up:.03,drop:.9});view(0,-.388,2.99,1.2-.5*v,.02,0);key.intensity=.9;fire.color.set(0xff7a30);fire.position.set(-1.6,-1.4,1.8);fire.intensity=3.4}
  else{const v=(t-cues.gate)/(cues.total-cues.gate);gateNight(t,ease(v*1.6-.2),ease((v-.62)*3),1);view(.98+.24*v,-.25,1.68,1.75-.55*v,.1,.05)}
 }
}
export const cueAt=t=>Math.min(cues.starts.length-1,Math.max(1,cues.starts.filter(a=>a<=t+1e-6).length))
window.cues=cues
window.draw=t=>{
 if(t<0)cover();else{const n=cueAt(t);shots[n](shotClock(t,n))}
 return render()
}
/** Cover: Nana with the last of the wax, his daughter on one side and his grandson on the other. */
function cover(){
 morning(4,.8);show(1,-.78,.5,.05,{turn:true,fear:1,yaw:.2,up:.1,tilt:-.08,drop:.5});show(0,.8,.4,.22,{turn:true,fear:.9,yaw:-.2,up:.1,tilt:.05})
 show(3,0,-.55,-.55,{fear:1,up:-.1,drop:.55});priest.arms[1](V(.5,-.9,2.12),V(.86,-.42,1.62),2.9);const palm=priest.palms[1].getWorldPosition(V(0,0,0))
 at(lumps,palm.x-.01,palm.y-.12,palm.z+.09).scale.setScalar(1.7);at(sparkle,palm.x,palm.y-.2,palm.z+.12).scale.setScalar(.5);sparkle.material.opacity=.45
 view(0,-.5,2.55,2.75,0,.03);fire.position.set(-.6,-2.2,2.4);fire.intensity=5
}
draw(0)
