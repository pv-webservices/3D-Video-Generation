// Part 8: आखिरी रात. One function per narration cue; work/cues.json holds the clock.
import {smiles,T,V,PI,cos,sin,scene,key,rim,sky,fire,A,boy,ma,priest,papa,things,unit,inside,night,jew,glyph,swing,rope,hands,halos,shadowmap,band,elderGrip,sparkle,film,begin,view,show,stairs,raisedArms,bracelet,gripTo,ease,at,render,rosy,floor,gate,leaves,bolt,brackets,beams,patch,flash,human,sun,puffs,dish,roti,horns,lintel,ripples,burn,ashfall,bind,coils,tie} from './stage.js'
import {past7,past7At,CUES7,wink,father,void_,outside,lights,elders,palmUp,door,guard,loose,boyTear} from './part7.js'
import {past6,jolt,rings,doors,steam,room,amma,child} from './part6.js'
import {mix,NANA,nanaAtBell,smoke} from './part4.js'
const load=async f=>(await fetch('work/'+f)).json()
const cues=await load('cues.json'),lips=await load('lips.json').catch(()=>[])
function shotClock(t,n){
 const a=cues.starts[n-1],b=cues.starts[n],s=t-a,d=b-a
 return {t,s,d,u:ease(s/d),raw:s/d,say:lips[Math.round(t*24)]||0,e:(p,q)=>ease((s-p)/(q-p)),f:(p,q)=>ease((s/d-p)/(q-p))}
}
const YELLOW=[1,1],OWN=[0,0],STOPPED=5
/** Pose someone on a stopped clock: frozen by the bell, or past moving at all. */
function still(pose,clock=STOPPED){const c=film.clock;film.clock=clock;const a=pose();film.clock=c;return a}
/** Rings of sound that keep leaving the bell for as long as it hums. */
function echo(x,y,z,t,from,size,strength){
 if(t<from)return
 ripples.forEach((m,i)=>{const life=((t-from)*.55+i/3)%1;at(m,x,y,z).scale.setScalar(.15+size*life);m.rotation.x=PI/2;m.material.opacity=strength*(1-life)**1.5})
}
/** Everything goes dark for an instant. k is 1 at full dark. */
function dip(k){
 for(const l of [key,rim,sky,fire])l.intensity*=1-.97*k
 scene.background.multiplyScalar(1-.95*k);scene.fog.color.multiplyScalar(1-.95*k)
}
/** The temple step at night, Nana on his stool beside the bell. */
function atBell(t,strikes,opt={},rest=0){
 begin(t,false);const hit=nanaAtBell(t,{fear:.8,yaw:-.45,...opt},rest,strikes);door();key.color.set(0x8aa6ff);key.intensity=1.2;sky.intensity=.75;return hit
}
/** One of the old ones, on his own. */
function elder(j,x,y,z,opt={},size=1.42){const a=show(4+j,x,y,z,opt,size);horns[j].visible=true;return a}
/** The village once the sun is up. */
function morning(t,dawn=1,height=8){
 begin(t,true,dawn);sun.visible=dawn>.05;sun.position.set(-3.2,30,height);fire.color.set(0xffc987);fire.position.set(-1.5,-1.6,2.6);fire.intensity=3.6
}
/** Papa's wrists held out together, the rope wound round them. wound runs 0 to 1. */
const WRISTS=V(0,-.92,1.62)
function wrists(z=0,wound=1,shake=0){
 for(const j of [0,1]){const d=j*2-1;papa.arms[j](V(d*.1+shake,WRISTS.y/1.03,WRISTS.z/1.03),V(d*.6,-.42,1.6),1.9)}
 if(wound<=0)return
 at(bind,shake,WRISTS.y+.2,WRISTS.z+z-.02);coils.forEach((g,i)=>{at(g,0,-.05+.042*i,0);g.visible=wound*6>i});at(tie).visible=wound>.9
}
/** The temple door from inside, shut. */
function shutDoor(x=0,y=1.5){at(gate,x,y,0);bolt.visible=false;brackets.forEach(o=>o.visible=false)}
/** Nana at rest under the bell, in the first sun. */
function asleep(x,y,z,opt={}){
 const a=still(()=>show(3,x,y,z,{sit:true,fear:-.1,tilt:.1,pitch:.04,...opt}),2)
 bracelet(x-.12,y-.78,z+1.22,.8,elderGrip);gripTo(priest,0,V(-.66,-.3,1.5));return a
}
function smile(a){smiles[a===boy?0:a===ma?1:2].visible=true;a.h.getObjectByName('Lips').visible=false}
const shots={
 // ---- Recap ----
 1({raw}){raw<.55?past7(32,mix(.1,.96,raw/.55)):past7(33,mix(.1,.75,(raw-.55)/.45))},
 2({raw}){raw<.5?past7(24,mix(.35,.92,raw/.5)):past7(22,mix(.5,.95,(raw-.5)/.5))},
 3({s,d}){const n=35,from=CUES7.eye-.0;past7At(n,from+Math.min(CUES7.total-CUES7.eye-.02,s/d*(CUES7.total-CUES7.eye)))},
 // ---- One inch ----
 4({t,s,d,e}){
  const {recoil,contact}=atBell(t,[-9,-9,cues.first],{fear:1}),close=e(d-2.1,d-1.4),after=e(d-1.1,d)
  view(mix(-.2,-.5,close)+.03*recoil,.1,mix(3.4,3.75,close)+.02*recoil,mix(2.5,1.45,close)+.9*after,mix(-.22,.14,close),0);echo(-1.13,-.3,3.85,t,cues.first,2.4,.9);fire.intensity+=5*contact**12
 },
 5({t,s,u,f}){
  outside(t,.7);const wide=ease((t-cues.title+.1)/.4)
  still(()=>{
   show(3,-.62,0,0,{yaw:.55,gaze:.9,fear:1,up:.4,pitch:-.12})
   const a=elder(0,.98,.5,-.75,{yaw:-.62,grin:.85,pitch:.25,up:-.4});a.arms[0](a.body.worldToLocal(V(-.02,-.42,2.36)),a.body.worldToLocal(V(.52,-.3,2.0)),2.2);return a
  });shadowmap[4].visible=false
  at(sparkle,-.12,-.55,2.44).scale.setScalar(.25);sparkle.material.opacity=.3
  view(mix(mix(.12,.04,u),.12,wide),-.2,mix(2.5,2.75,wide),mix(2.35-.4*f(0,.6),3.0,wide)-.15*ease((t-cues.title)/1.6),mix(.06,-.02,wide),0)
  fire.color.set(0xffa050);fire.position.set(-1.5,-1.6,2.6);fire.intensity=4.6
 },
 6({t,s,u}){
  outside(t,1);lights(STOPPED,110,.2,.3);elders(STOPPED,3.9,1,5,1.15,1.42);guard(t,s);echo(.62,.2,3.7,t,cues.starts[5]-1,3.2,.55)
  view(mix(.12,.06,u),.2,2.8,2.7+.75*u,.06-.06*u,.02)
 },
 7({t,s,u}){
  const done=cues.steps.filter(a=>t>=a).length,near=[3.9,2.7,1.75,1.0][done],dark=cues.steps.reduce((v,a)=>v+Math.max(0,1-Math.abs(t-a)/.13),0)
  outside(t,1);lights(STOPPED,110,.2+.45*done,.3);still(()=>elders(STOPPED+done*3,near,1,5,1.15-.06*done,1.42));guard(t,s)
  view(.06,.2,2.85,3.45-.3*u,0,.02);dip(Math.min(1,dark))
 },
 // ---- Inside, the rope ----
 8({t,s,u,f}){
  room(t);key.intensity=1.7;const c=mix(.45,.72,u)+.14*sin(t*17)*f(.3,.6);father(0,0,0,{fear:.7,up:-.05,yaw:.08*sin(s*2.1),drop:.2+.5*u},{change:[1,Math.max(0,c)],lids:[0,wink(s,.6)]})
  view(.02,-.388,2.95,1.6-.55*u,-.06+.08*u,0);fire.position.set(1.4,-1.7,2.6);fire.intensity=4.6-1.6*u
 },
 9({t,s,u,say}){
  room(t);father(0,0,0,{talk:say*.85,fear:.85,up:-.1+.1*u,yaw:-.12},{change:[1,.6+.1*sin(t*13)],lids:[0,wink(s,.4)],look:[-.3,-.3]});wrists(0,0,.012*sin(t*31))
  view(0,-.45,2.42,2.25-.4*u,.05-.06*u,-.02);fire.position.set(-1.1,-2,2.2);fire.intensity=5
 },
 10({t,s,u,f}){
  room(t);father(0,.1,0,{fear:.8,up:-.6,pitch:.18},{change:[1,.62+.1*sin(t*13)],lids:[0,wink(s,1.4)]});papa.g.position.y=0;const pull=f(.12,.72);wrists(0,pull,.008*sin(t*29)*(1-pull))
  amma(1.12,-.35,0,{fear:.75,yaw:-.75,gaze:-.7,up:-.8,pitch:.3,drop:.2+.7*u},.96)
  ma.arms[0](ma.body.worldToLocal(V(.3+.07*sin(s*5),-.95,1.62+.09*cos(s*5))),ma.body.worldToLocal(V(.62,-.75,1.55)),2);ma.arms[1](ma.body.worldToLocal(V(.42-.07*sin(s*5),-1.02,1.5-.07*cos(s*5))),ma.body.worldToLocal(V(1.3,-.8,1.5)),2)
  view(mix(.25,.06,u),-.7,mix(2.15,1.85,u),mix(2.7,1.75,u),-.12+.1*u,.12);fire.position.set(-.7,-2.1,2.2);fire.intensity=5.4
 },
 11({t,s,u,f}){
  room(t);const hear=f(.2,.34);child(0,0,0,{fear:.35+.5*hear,yaw:.3-.85*hear,gaze:.3-.85*hear,up:.1+.15*hear,blink:wink(s,.25)});if(hear>.1)echo(-1.4,.8,2.7,t,cues.starts[10]+.6,1.6,.35)
  view(.04-.1*hear,-.388,2.62,1.55-.4*u,-.04,0);fire.intensity=4.4
 },
 12({t,u}){
  const {recoil}=atBell(t,cues.signal,{up:.5});view(-.35+.03*recoil,.1,3.55,2.35-.35*u,-.18+.26*u,-.02);rings(-1.13,-.3,3.85,t,cues.signal,false)
 },
 13({t,s,u}){
  begin(t,false);stairs();door();key.color.set(0x8aa6ff);key.intensity=1.2;show(3,NANA.x,NANA.y,NANA.z,{fear:.25,yaw:-.2+.3*u,up:.1-.15*u,tilt:.05*sin(s*1.3),blink:wink(s,.7,1.9),drop:.4+.5*u});shadowmap[3].visible=false
  view(.3+.12*u,-.1,3.38,1.7-.4*u,-.12+.14*u,0);fire.color.set(0xffa050);fire.position.set(-.8,-1.7,3.5);fire.intensity=4.8
 },
 // ---- The long night ----
 14({t,s,u,raw}){
  // The lamps and the moonlight run through a whole night while they sit.
  room(t);const v=raw*2.4;key.position.set(mix(-4,4,raw),-3,1.4+1.8*sin(PI*raw));key.color.set(0x9fb4ff);key.intensity=1.5+.5*sin(v*9);fire.intensity=4.6-2.4*raw+.8*sin(t*21);fire.position.set(-.1,-2.2,1.9)
  father(.72,.2,0,{sit:true,yaw:-.25,up:-.7,pitch:.26,fear:.6},{change:[1,.7+.15*sin(t*9)],lids:[0,.35]});papa.arms.forEach((f,j)=>f(V((j*2-1)*.1,-.95,1.35),V((j*2-1)*.55,-.4,1.55),1.9));at(bind,.72,.2-.74,.36);coils.forEach((g,i)=>at(g,0,-.05+.042*i,0));at(tie)
  const nod=.22*Math.max(0,sin(s*1.9));child(-.72,0,0,{sit:true,yaw:.2,up:.1-nod*2,pitch:nod,fear:.2,blink:Math.min(1,wink(s,.5,2.4)+nod*1.6)},.95)
  view(0,-.2,1.65,3.1-.45*u,-.1+.14*u,.05)
 },
 15({t,s}){
  const [one,two,three]=cues.count
  if(t<two){const {recoil}=atBell(t,[one+.12,-9,-9],{up:.5});view(-.95+.03*recoil,.05,3.75,1.45,.1,0);rings(-1.13,-.3,3.85,t,[one+.12],false)}
  else if(t<three){const v=ease((t-two)/(three-two));room(t);father(0,0,0,{fear:.55,up:.05,yaw:.04*sin(t*31)},{change:[1,.85]});halos[18].scale.setScalar(.45);view(0,-.4,2.98,1.15-.2*v,0,0);fire.position.set(1.4,-1.7,2.6);fire.intensity=3}
  else{const v=ease((t-three)/(cues.starts[15]-three));outside(t,.8);still(()=>elders(STOPPED,.6,1,3,1.05,1.42));view(0,-.2,4.15,2.2-.35*v,0,-.04);fire.color.set(0xff6a2c);fire.position.set(-1,-2,2.6);fire.intensity=5}
 },
 16({t,u}){
  const {recoil}=atBell(t,[...cues.weak,-9],{fear:.95,up:.2,blink:.35+.3*u,pitch:-.02,tilt:.1*u},.12*u);key.color.set(0x9f9cff);sky.color.set(0xcbb0ff);sky.intensity=1
  view(-.3+.02*recoil,.1,3.4,2.75-.4*u,-.12+.06*u,-.02);rings(-1.13,-.3,3.85,t,[...cues.weak],false)
 },
 17({t,s,u,f}){
  room(t);const wait=f(.3,.55);key.intensity=1.6-.7*u;child(0,0,0,{fear:.35+.65*wait,yaw:-.4+.4*f(.55,.75),gaze:-.5+.5*f(.5,.62),up:.1,blink:wink(s,.3)});view(0,-.388,2.66,1.7-.75*u,-.05+.06*u,0);fire.intensity=4.4-2.6*u
 },
 18({t,s,u,f}){
  const fall=f(.08,.5);atBell(t,[-9,-9,-9],{fear:.6,up:.2-1.0*fall,pitch:-.05+.33*fall,tilt:.14*fall,blink:.45+.55*f(.35,.6)},fall);sky.color.set(0xcbb0ff);swing.rotation.y=.02*sin(t*9)*(1-u)
  view(mix(-.35,.05,u),.1,mix(3.4,2.85,fall),2.6-.35*u,-.1+.08*u,0)
 },
 19({t,s,u,raw}){
  outside(t,1);scene.background.set(0x3a2a5a);scene.fog.color.set(0x2a2046);lights(t,110,.5*u,.3);elders(t*2.4,mix(4.6,1.3,raw),1,5,1.05,1.42);for(let j=0;j<5;j++)A[4+j].g.position.z+=.1*Math.abs(sin(t*4.2+j*1.3))
  view(.05,-.1,2.4+.03*sin(t*8),3.9-.7*u,-.05+.08*u,-.1);fire.color.set(0xff4a1c);fire.position.set(0,-2,1);fire.intensity=6;rim.intensity=8
 },
 // ---- Papa is gone ----
 20({t,s,u}){
  room(t);const b=t-cues.snap,free=ease(b/.14),strain=(1-free)*ease(s/.6);key.intensity=1.6
  father(0,0,0,{fear:.4,grin:.25+.45*free,up:-.5+.6*free,pitch:.2-.24*free,talk:.6*free*Math.exp(-1.5*Math.max(0,b))},{change:YELLOW})
  if(b<0)wrists(0,1,.03*sin(t*47)*strain)
  else{for(const j of [0,1]){const d=j*2-1;papa.arms[j](V(d*mix(.1,.95,free),mix(-.9,-.6,free),mix(1.57,2.2,free)),V(d*mix(.6,.9,free),mix(-.42,-.05,free),mix(1.6,1.75,free)),1.9+.9*free)}
   at(bind,0,WRISTS.y+.1,WRISTS.z);coils.forEach((g,i)=>{const a=i*2.4;at(g,b*2.6*cos(a),-.2*b,b*(2.2*sin(a)+1.4)-4.2*b*b).rotation.set(b*9+i,b*7,b*5);g.visible=b<1.1});tie.visible=false}
  const kick=b>0?Math.exp(-7*b)*sin(b*50):0;view(.03*kick,-.45,2.45+.03*kick,2.2-.2*u+.35*free,0,0);fire.position.set(1.2,-2,2.0);fire.color.set(0xff8a40);fire.intensity=4.6
 },
 21({t,s,u,f}){
  void_(t);inside.visible=true;const turn=f(.15,.4);father(0,0,0,{fear:-.2,grin:.3*f(.55,.85),yaw:.6-.62*turn,pitch:.1-.06*turn,up:.03},{change:YELLOW,look:[.9*(1-turn),.9*(1-turn)]});for(const i of [18,19])halos[i].scale.setScalar(.35+.22*turn)
  view(0,-.4,2.96,1.7-.75*u,0,0);fire.position.set(1.6,-1.7,3);fire.intensity=2.6;rim.intensity=3
 },
 22({raw}){raw<.52?past6(12,mix(.5,.98,raw/.52)):past6(15,mix(.35,.98,(raw-.52)/.48))},
 23({t,s,u,raw,f}){
  room(t);shutDoor();const y=mix(-2.6,.42,f(0,.66)),run=raw<.6;child(.02,y,0,{run,fear:.8},.95);boy.g.rotation.z=PI;if(!run)boy.arms[0](V(-.3,-.55,2.25+.45*f(.62,.9)),V(-.72,-.2,1.95),.3)
  view(.3-.2*u,-.3,1.95,3.6-1.0*u,.42-.2*u,.06);fire.position.set(1.2,y-1.6,2.6);fire.intensity=8;key.intensity=1.8
 },
 // ---- The answer ----
 24({t,s,u,say}){
  const d=jolt(t,cues.knocks),cut=cues.knocks[2]-.95;room(t)
  if(t<cut){
   shutDoor(.012*d,1.35);child(0,.25,0,{fear:.6,up:.2},.95);boy.g.rotation.z=PI;const hit=cues.knocks.reduce((v,k)=>v+ease((t-k+.16)/.14)-ease((t-k)/.2),0)
   boy.arms[0](V(-.3,-.5-.34*hit,2.55),V(-.74,-.2,2.05),.3);view(.18,-.1,2.35+.01*d,2.1-.2*u,.5,.06);rings(.25,1.1,2.5,t,cues.knocks,false);fire.position.set(1.1,-1.4,2.9);fire.intensity=7
  }else{
   // Seen from the door: he does not look round, though he knows what is behind him.
   const v=ease((t-cut)/(cues.starts[24]-cut)),k=t-cues.knocks[2],swingUp=ease((t-cut)/.6)-ease((k+.1)/.1);key.intensity=1.5
   father(mix(.78,.62,v),mix(2.4,.85,v),0,{grin:.5,fear:-.2,up:-.35,pitch:.12,yaw:-.18},{change:YELLOW});for(const j of [0,1]){const w=j*2-1;papa.arms[j](V(w*.6,-.9,2.35),V(w*.9,-.35,2.1),2.9)}
   child(-.42,0,0,{talk:say,fear:.85,up:.1,drop:.1+.8*v,blink:0},.95);boy.arms[0](V(-.36,-.95+.35*swingUp,2.3+.4*swingUp),V(-.8,-.35,2.1),2.6);boyTear()
   view(.03+.02*d,-.388,2.55+.03*d,2.2-.45*v,0,0);fire.position.set(-1.1,-1.9,2.2);fire.intensity=5+4*Math.max(0,d)
  }
 },
 25({t,s,u}){
  const k=ease((t-cues.wakes)/.16);atBell(t,[-9,-9,-9],{pitch:.3-.3*k,up:-.5+.55*k,tilt:.14-.1*k,yaw:-.1,fear:.1+.65*k,blink:1-k},1);sky.color.set(0xd8b4ff);sky.intensity=1
  const h=palmUp(3,mix(-.95,-.42,u),NANA.y-.85,3.12,.95);h.rotation.set(-.3,1.25,.3);view(NANA.x-.1,-.1,3.3,1.75-.35*u,.04,0);film.focus+=.2;fire.position.set(-.6,-1.8,3.4);fire.intensity=5
 },
 26({t,s,u,say}){
  atBell(t,[-9,-9,-9],{talk:say,fear:.6,up:-.1+.1*u,pitch:.05,yaw:.35-.2*u,gaze:.5-.3*u,drop:(s*.36+.1)%1,blink:wink(s,.3)},1);sky.color.set(0xe0b8ff);sky.intensity=1.1
  view(NANA.x+.02,-.1,3.34,1.35-.3*u,-.04+.06*u,0);fire.position.set(-.7,-1.8,3.5);fire.intensity=5.4
 },
 27({t,s,d,e}){
  const {recoil,contact}=atBell(t,[-9,-9,cues.strike],{fear:.8,talk:.5*e(d-2.2,d-1.6)}),close=e(d-2.6,d-1.8),after=e(d-1.4,d);sky.color.set(0xffc0a0);sky.intensity=1.1+.6*after;key.color.set(0xffb070);key.intensity=1.2+1.4*after
  view(mix(-.15,-.5,close)+.34*after+.05*recoil,.1,mix(3.35,3.75,close)+.04*recoil,mix(2.7,1.3,close)+1.15*after,mix(-.2,.14,close)-.1*after,0);echo(-1.13,-.3,3.85,t,cues.strike,3.2,1);fire.intensity+=8*contact**12
 },
 // ---- Morning ----
 28({t,s,u,f}){
  const dawn=f(.05,.85);morning(t,dawn,mix(1.5,7.2,dawn));sun.visible=true;rim.position.set(-1.6,5,4);rim.intensity=5+4*dawn
  still(()=>elders(STOPPED,2.0,1,5,1.1,1.42));echo(0,.6,4.6,t,cues.starts[27]-2,4.4,.6*(1-.5*u));view(0,.4,3.1,3.3+1.3*u,.04-.05*u,-.04);fire.intensity=2
 },
 29({t,s,d,u,f}){
  morning(t,1,9);const heat=f(0,.3);still(()=>elders(STOPPED,1.8,1,5,1.1,1.42))
  for(let j=0;j<5;j++){const level=mix(-.3,5.4,ease((s/d-.08)/.74-j*.03));burn(4+j,level,.4+.6*heat);horns[j].scale.setScalar(Math.max(.001,1-ease((level-2.7)/1.3)));for(const i of [8+2*j,9+2*j])halos[i].material.opacity=.57*(1-f(.45+.02*j,.6+.02*j))}
  ashfall(0,1.0,mix(.4,4.6,f(.05,.95)),t,.4+.6*heat,2.2);smoke(0,1.2,t,2.4,mix(.4,3.4,u),1.7);view(0,.4,mix(2.9,3.2,u),4.5-.5*u,-.03+.06*u,0);fire.color.set(0xff6a2c);fire.intensity=4
 },
 30({t,s,u}){
  room(t);const b=t-cues.human,shut=ease((b+.16)/.14)-ease((b-.3)/.22)+ease((b-1.0)/.08)-ease((b-1.12)/.1),own=b>0,warm=ease((b+.4)/1.2)
  father(0,0,0,{fear:.55-.25*warm,up:.05,drop:own?.1+.6*ease(b/1.5):-1,yaw:-.04},{change:own?OWN:YELLOW,lids:[shut,shut]})
  beams.forEach((o,i)=>{at(o,-.75+.75*i,.75+.15*i,2.5).scale.set(.5+.12*i,6.5,1);o.rotation.set(PI/2,0,.62);o.material.opacity=.15+.3*warm});key.color.set(0xffc071);key.position.set(-4,-2,2.6);key.intensity=1.3+1.6*warm
  view(.02,-.388,2.96,1.5-.55*u,.04-.04*u,0);fire.color.set(0xffb45a);fire.position.set(-1.7,-1.6,2.5);fire.intensity=3+3*warm
 },
 31({t,s,u,f}){
  morning(t,1,8);const apart=.02+.95*f(.05,.5);doors(0,apart,'outside',0,.35);at(lintel,0,.3,0);asleep(0,2.7,0,{blink:0});at(glyph,-.05,2.95,4.35);swing.rotation.y=.03*sin(t*2)
  key.position.set(-2,3,4);key.intensity=2.2;fire.color.set(0xffc078);fire.position.set(.1,1.3,2.2);fire.intensity=5*f(.1,.5)+1;view(0,-.2,2.35,mix(2.5,3.0,f(0,.5))-.35*f(.5,1),.04-.05*u,.02);film.focus+=2.4*f(.2,.5)
 },
 32({t,s,u}){morning(t,1,9);asleep(0,0,0,{up:.05});view(0,-.388,1.98,1.45-.4*u,-.06+.08*u,0);fire.position.set(-1.4,-1.7,2.2);fire.intensity=3.4},
 33({t,s,raw,f}){
  morning(t,1,9)
  if(raw<.42){const v=f(0,.42);child(0,0,0,{fear:.95,up:-.35,pitch:.05,blink:wink(s,.35)});view(0,-.388,2.62,1.5-.3*v,.05,0)}
  else{const v=f(.45,.85);asleep(0,0,0,{up:.05});at(patch,0,-.6,.03).scale.set(3.4,2.6,1);patch.material.opacity=.5*v;key.intensity=1.1+1.8*v;key.color.set(0xffd08a);for(const [i,x] of [-.5,.15,.8].entries()){at(beams[i],x-.4*(1-v),.6,2.4).scale.set(.7,6,1);beams[i].rotation.set(PI/2,0,.5);beams[i].material.opacity=.3*v}
   view(0,-.3,1.75,2.35-.25*v,.06-.06*v,.03);fire.color.set(0xffc46a);fire.intensity=1.5+4*v}
 },
 34({t,s,u}){morning(t,1,9);asleep(0,0,0,{up:.05});at(sparkle,-.24,-.92,1.3).scale.setScalar(.3);sparkle.material.opacity=.4+.2*sin(t*5);view(mix(-.12,0,u),-.5,mix(1.22,1.85,ease(u*1.4-.3)),mix(.95,1.55,u),-.1+.1*u,.05);fire.position.set(-1.3,-1.9,2);fire.intensity=4},
 35({t,s,u,say}){morning(t,1,9);amma(0,0,0,{talk:say*.8,fear:.6,up:-.45+.05*u,pitch:.14,yaw:-.06,tilt:.05,drop:(s*.34+.15)%1,blink:wink(s,1.7)});view(.02,-.388,2.88,1.35-.3*u,.06-.06*u,0);fire.position.set(-1.2,-1.8,2.8);fire.intensity=4},
 36({t,s,u}){
  morning(t,1,9);const b=t-cues.hush,sweep=ease((b+.75)/1.15),away=ease((b-.55)/.7),lids=ease((b+.18)/.42);asleep(0,0,0,{up:.05-.1*lids,blink:lids,fear:-.15*lids})
  const h=palmUp(1,mix(.05,.75,away)+.55*(1-ease((b+1.5)/.8)),-.72-.1*away,mix(2.2,1.78,sweep)-.1*away,.95);h.rotation.set(-.12,-1.2,0);view(0,-.388,1.95,1.45-.25*u,.05-.05*u,0);fire.position.set(-1.4,-1.8,2.4);fire.intensity=4
 },
 37({t,s,u}){
  morning(t,1,8);amma(-1.02,.55,0,{sit:true,fear:.12,yaw:.35,gaze:.5,up:-.2,blink:wink(s,1.2,3.3)},.98);father(1.0,.55,0,{sit:true,fear:.12,yaw:-.35,up:-.2},{change:OWN,lids:Array(2).fill(wink(s,.7,2.6)),look:[-.5,-.5]})
  child(0,.1,0,{sit:true,fear:.12,up:-.1,talk:.22*Math.max(0,sin(s*7))*ease((s-1.2)/.4),blink:wink(s,1.9)},.92)
  const bite=ease((s-.4)/.8),w=V(mix(.3,.1,bite),mix(-.75,-.66,bite),mix(1.2,1.53,bite));boy.arms[1](boy.body.worldToLocal(w.clone()),V(.78,-.35,1.45),2.2);at(loose,w.x-.05,w.y-.06,w.z+.1).scale.setScalar(.34);loose.rotation.x=1.1
  at(dish,0,-1.05,.02).scale.setScalar(.9);steam(0,-1.05,.12,t);smile(ma);smile(papa);view(0,-.2,1.5,3.55-.6*u,.12-.16*u,.07);fire.position.set(-.6,-2.4,2.2);fire.intensity=4.4
 },
 38({t,s,raw,f}){
  morning(t,1,9)
  if(raw<.48){const v=f(0,.48);at(dish).scale.setScalar(1);steam(0,0,.12,t);at(band,.62,.12,.07);jew.rotation.set(0,0,0);jew.position.set(0,0,0);band.children.forEach(o=>o.visible=o===jew);band.scale.setScalar(1.1);view(.12,0,.08,1.75-.4*v,-.2+.25*v,.8);fire.position.set(-1.2,-1.1,1.4);fire.intensity=3.4}
  else{const v=f(.48,1);amma(0,0,0,{fear:.12,up:-.15+.15*v,yaw:.18-.14*v,gaze:.3,tilt:.05,blink:wink(s,2.2)});smile(ma);view(0,-.388,2.9,1.4-.3*v,-.05+.06*v,0);fire.position.set(-1.2,-1.8,2.8);fire.intensity=4}
 },
 39({t,s,u}){
  morning(t,1,8);amma(-.72,.95,0,{fear:.12,yaw:.1,up:.05,blink:wink(s,2.1)});father(.78,1.1,0,{fear:.12,up:.05,yaw:-.1},{change:OWN,lids:Array(2).fill(wink(s,1.7))});child(0,0,0,{fear:.12,up:.05,yaw:.1*sin(s*1.1),blink:wink(s,1.3,3.6)},1);smile(boy);smile(ma);smile(papa)
  view(0,-.388,2.36+.14*u,2.3-.6*u,.12-.2*u,-.03+.04*u);fire.position.set(-.9,-2,2);fire.intensity=4
 },
 40({t,s,u}){
  // He holds your gaze for as long as you have been holding his.
  morning(t,1,9);const b=t-cues.blink,shut=ease(b/.2)-ease((b-.34)/.26);child(0,0,0,{fear:.2-.08*ease((b-.3)/.5),up:.03,yaw:.02,pitch:-.02,blink:shut},1);if(b>.1)smile(boy);view(0,-.388,2.74,1.5-.6*u,.02,0);fire.position.set(-1.2,-1.8,2.5);fire.intensity=3.8
 }
}
export const cueAt=t=>Math.min(cues.starts.length-1,Math.max(1,cues.starts.filter(a=>a<=t+1e-6).length))
window.cues=cues
window.draw=t=>{
 rim.position.set(2,3,3);key.position.set(-4,-3,1.7);sky.color.set(0xabbcff);loose.visible=false;smiles.forEach(o=>o.visible=false);horns.forEach(g=>g.scale.setScalar(1));for(const a of [boy,ma,papa])a.h.getObjectByName('Lips').visible=true;hands[0].children.at(-1).scale.z=1
 if(t<0)cover();else{const n=cueAt(t);shots[n](shotClock(t,n))}
 return render()
}
/** Cover: one old man, and what is standing behind him. */
function cover(){
 outside(4,1);scene.background.set(0x4a1c2c);scene.fog.color.set(0x3a1626);rim.color.set(0xff8a50);rim.position.set(1.2,5,5);rim.intensity=8;elders(4,2.0,1,3,1.1,1.6)
 show(3,0,0,0,{fear:.85,up:.05,yaw:-.06,drop:.55},1.05);bracelet(-.72,-.6,2.32,1.25,elderGrip);gripTo(priest,0,V(-.86,-.3,1.7));at(sparkle,-.82,-.8,2.44).scale.setScalar(.5);sparkle.material.opacity=.55
 view(0,0,3.05,2.75,0,-.03);fire.color.set(0xffa050);fire.position.set(-.4,-2.1,2.4);fire.intensity=9;key.intensity=1.4
}
draw(0)
