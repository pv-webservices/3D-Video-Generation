// Part 7: पापा. One function per narration cue; work/cues.json holds the clock.
import {T,V,PI,cos,sin,scene,key,rim,sky,fire,A,boy,ma,priest,papa,things,unit,inside,night,jew,glyph,swing,rope,hands,halos,shadowmap,band,elderGrip,motherGrip,sparkle,film,begin,view,show,stairs,raised,raisedArms,bracelet,gripTo,ease,at,render,rosy,floor,markings,puffs,gate,leaves,bolt,brackets,beams,patch,wax,human,moon,hatch,lid,dish,roti,horns,boyHeart,horde,lintel} from './stage.js'
import {past6,longAgo,doors,cellar,steam,room,amma,child} from './part6.js'
import {past5} from './part5.js'
import {mix,fullHand,nanaAtBell,smoke} from './part4.js'
const load=async f=>(await fetch('work/'+f)).json()
const cues=await load('cues.json'),lips=await load('lips.json').catch(()=>[])
function shotClock(t,n){
 const a=cues.starts[n-1],b=cues.starts[n],s=t-a,d=b-a
 return {t,s,d,u:ease(s/d),raw:s/d,say:lips[Math.round(t*24)]||0,e:(p,q)=>ease((s-p)/(q-p)),f:(p,q)=>ease((s/d-p)/(q-p))}
}
/** One quick natural blink starting b seconds into the shot. */
const wink=(s,...list)=>list.reduce((v,b)=>v+ease((s-b)/.08)-ease((s-b-.12)/.1),0)
const HUMAN={iris:new T.Color('#914923'),white:new T.Color('#fff1d3')},CHANGED={iris:new T.Color('#ffcc0e'),white:new T.Color('#160e25')}
/** Papa. His two eyes live separate lives: change turns each one, lids closes it, look aims it. */
function father(x,y,z,opt={},{change=[1,0],lids=[0,0],look=null,size=1.03}={}){
 const a=show(9,x,y,z,opt,size)
 a.eyes.forEach((q,k)=>{
  const c=change[k],open=1-lids[k],o=halos[18+k];o.visible=c>.02;o.material.opacity=.75*c*open;o.scale.setScalar(.35)
  q.iris.material.emissive.set(0xec9900).multiplyScalar(c);q.iris.material.color.copy(HUMAN.iris).lerp(CHANGED.iris,c);q.sclera.material.color.copy(HUMAN.white).lerp(CHANGED.white,c)
  q.pupil.scale.set(1-.35*c,1,1-.35*c);q.e.scale.z*=1-.96*lids[k];if(look)q.pupil.position.x=look[k]*.052-q.s*.003
 })
 // Pishachs do not cry, so his tear falls from the human eye.
 const tear=a.h.getObjectByName('Tear');tear.position.x=Math.abs(tear.position.x);return a
}
/** Nothing but dark around one face. */
function void_(t){
 begin(t,false);inside.visible=floor.visible=markings.visible=false;scene.background.set(0x030106);scene.fog.color.set(0x030106);sky.intensity=.3;key.intensity=.3
 fire.color.set(0xffa050);fire.position.set(1.7,-1.6,3.1);fire.intensity=4;rim.color.set(0x5f7cff);rim.intensity=2
}
/** The hatch thrown open, its lid leaning back against the dark. */
function openHatch(){cellar();lid.rotation.x=-1.78;at(dish,-.72,.1,.02).scale.setScalar(.8)}
/** Night outside the temple: cold, moonlit, no village lamps lit. */
function outside(t,moonlight=1){
 longAgo(t,.5);key.intensity=.85*moonlight;rim.intensity=3.4*moonlight
}
/** Light n pairs of eyes; each new pair opens as the count passes it. */
function lights(t,count,near=0,lift=0){
 horde.forEach((g,i)=>{
  const born=count-i;if(born<=0)return
  const {x,y,z,k}=g.userData,blinkless=ease(Math.min(1,born*(i<10?1:.35)))
  at(g,x,y-near*(y-1.5)*.4,z+lift).scale.set(k,k,k*blinkless)
 })
}
/** The old ones, upright and horned, black against the sky. */
function elders(t,y,rise,count=5,gap=1,size=1.42){
 const c=film.clock
 for(let j=0;j<count;j++){
  film.clock=t*.45+.9*j;const x=(j%2?1:-1)*Math.ceil(j/2)*1.42*gap,back=j?.7*Math.ceil(j/2):0
  show(4+j,x,y+back,-4.6*(1-rise)-(j?.25*Math.ceil(j/2):0),{grin:.5,up:-.4,pitch:.12,tilt:.05*sin(t*.6+j)},size*(1-.05*Math.ceil(j/2)));horns[j].visible=true;shadowmap[4+j].visible=false
 }
 film.clock=c
}
/** An open palm, fingers forward, for lifting and setting down. */
function palmUp(i,x,y,z,k=1){const h=fullHand(at(hands[i],x,y,z));h.rotation.x=-1.461;h.scale.setScalar(k);return h}
/** Father and son on the temple floor with the plate between them. */
function supper(t,p={},b={},eyes={}){
 room(t);key.intensity=2.3;at(dish,.02,-.62,.02).scale.setScalar(.86)
 father(.72,.15,0,{sit:true,yaw:-.42,gaze:-.3,...p},eyes);if(b)child(-.74,.1,0,{sit:true,yaw:.42,gaze:.3,...b},.95)
}
const shots={
 // ---- Recap ----
 1({raw}){raw<.45?past6(25,mix(.45,.95,raw/.45)):past6(32,mix(.06,.7,(raw-.45)/.55))},
 2({raw}){raw<.45?past6(27,mix(.0,.6,raw/.45)):past6(28,mix(.12,.9,(raw-.45)/.55))},
 3({raw}){raw<.52?past6(33,mix(.15,.85,raw/.52)):past6(35,mix(.6,.785,(raw-.52)/.48))},
 // ---- Two eyes in the dark ----
 4({t,s,u,f}){
  void_(t);const open=f(.2,.3),k=.62+.28*u
  father(0,0,0,{fear:.35,up:.05},{lids:[1-open,1],look:[.35*sin(s*1.1),0]});shadowmap[9].visible=false;halos[18].material.opacity=.9*open;halos[18].scale.setScalar(.35+.2*f(.2,.5))
  fire.intensity=.5+.9*open;rim.intensity=1;view(-.2,-.42,3.03,k,0,0)
 },
 5({t,s,d,f}){
  void_(t);const hold=cues.title-cues.starts[4],v=ease(s/hold),open=ease((s-.45)/.18),b=wink(s,1.35,1.72)
  father(0,0,0,{fear:.4,up:.05},{lids:[0,Math.min(1,1-open+b)],look:[0,0]});shadowmap[9].visible=false
  fire.intensity=1+3.4*open;fire.position.set(1.5,-1.8,3);rim.intensity=1+1.5*open;const wide=ease((s-hold)/.35);view(mix(.2*(1-.6*v),0,wide),-.41,mix(3.03,2.86,wide),mix(.75+.35*v,1.75,wide)-.12*ease((s-hold)/1.5),0,0)
 },
 6({t,s,u,f}){
  void_(t);const sweep=f(.3,.62);father(0,0,0,{fear:.35,yaw:.16-.34*sweep,gaze:.15,up:.05,drop:-1},{lids:[0,wink(s,.7,2.5)]});shadowmap[9].visible=false
  fire.position.set(mix(-1.8,1.9,sweep),-1.6,3.0);fire.color.set(0xffa050);fire.intensity=6;rim.position.set(-2.6,1.4,3);rim.intensity=3.2;view(0,-.388,2.94,1.5-.38*u,mix(-.16,.16,sweep),0)
 },
 7({t,s,u,raw,f}){
  room(t);openHatch();const rise=f(.02,.55),z=mix(-3.35,-1.0,rise)
  father(.55,.3,z,{fear:.35,yaw:-.1-.42*f(.4,.62),gaze:-.6*f(.38,.5),up:.35*f(.4,.6),pitch:-.1*f(.4,.6)},{lids:[0,wink(s,2.6)]});shadowmap[9].visible=false
  for(const j of [0,1]){const d=j*2-1;papa.arms[j](V(d*.72,-.42,(.2-z)/1.03),V(d*.86,.02,(.62-z)/1.03),2.6)}
  amma(-.98,.25,0,{fear:.75,yaw:.5,gaze:.5,up:-.65,pitch:.2,drop:.1+.8*f(.4,1),blink:wink(s,.6)})
  view(mix(.35,-.12,f(.1,.6)),-.1,mix(.55,1.75,rise),mix(2.0,3.0,rise),.12-.12*u,mix(.4,.06,rise));fire.position.set(-.2,-1.9,2.0);fire.intensity=6
 },
 8({t,s,u,say}){room(t);amma(0,0,0,{talk:say,fear:.75,yaw:.2-.05*u,gaze:.3,up:-.3+.2*u,pitch:.07-.04*u,drop:(s*.38+.1)%1,blink:wink(s,1.5)});view(.02,-.388,2.9,1.3-.35*u,-.1+.08*u,0);fire.intensity=4.8},
 // ---- The hunger ----
 9({t,s,u,f}){
  room(t);const near=cues.beats.reduce((v,b)=>v+(t<b?0:Math.exp(-6.5*(t-b))),0);key.intensity=2.2-.9*u
  child(0,0,0,{fear:.55,yaw:-.22,gaze:-.35,up:.1,blink:wink(s,.5)});at(boyHeart,.13,-.46,1.62).scale.setScalar(.55+.55*near);boyHeart.material.opacity=.35+.6*near
  view(.02,-.388,mix(2.55,2.1,u),1.75-.45*u,-.08+.1*u,0);fire.intensity=4-1.6*u
 },
 10({t,s,u}){
  room(t);const k=t-cues.turn,snap=ease(k/.13);key.intensity=1.5;sky.intensity=.8
  father(0,0,0,{fear:.25,yaw:-.24+.05*sin(s*2),up:.05},{look:[-1.35+2.85*snap+.08*sin(t*41)*snap,-.95+.12*sin(s*1.3)],lids:[0,wink(s,.35)]});halos[18].scale.setScalar(.35+.32*Math.max(0,ease(k/.1)*Math.exp(-1.6*Math.max(0,k))))
  view(-.02-.1*snap*u,-.4,2.98,1.2-.4*u-.12*snap,.03,0);fire.position.set(1.4,-1.7,2.6);fire.intensity=3.4
 },
 11({t,s,u,say,f}){
  room(t);const back=f(.05,.6),shake=.012*sin(t*43);father(.05+shake,.1+.75*back,0,{talk:say,fear:1,grin:.12,yaw:.3-.62*f(.25,.55),pitch:.06,up:-.1},{look:[1.2,-.4]});for(const j of [0,1]){const d=j*2-1;papa.arms[j](V(d*mix(.56,.72,back),mix(-.19,-.8,back),mix(1.11,2.3+.08*j,back)),V(d*mix(.64,.95,back),mix(.017,-.25,back),mix(1.66,1.82,back)),2.9*back)}
  view(.02,-.3,2.72,2.2-.15*u,.06-.08*u,0);fire.position.set(-1.2,-1.8,2.4);fire.intensity=5.4;key.intensity=1.8
 },
 12({t,s,u,f}){
  room(t);const step=f(.15,.62);child(-.02,.5-.55*step,0,{fear:.35-.3*step,up:.25,pitch:-.05,blink:wink(s,.25)},.95);view(0,-.388,2.55+.1*u,1.85-.45*u,.1-.12*u,-.02);fire.intensity=5
 },
 13({t,s,f}){
  room(t);cellar();const reach=f(.02,.4),lift=f(.45,.95);lid.rotation.x=-1.78
  const x=-.7+.22*lift,y=.06-.28*lift,z=.075+.62*lift;roti.position.set(.02,-.05*lift,.03);roti.visible=false
  steam(x,y,z+.05,t);const r=at(loose,x,y,z);r.rotation.set(.12*lift,-.1*lift,.4*lift)
  palmUp(0,x+.04,y-.55*(1-reach)-.02,z-.06+.05*(1-reach),.95);hands[0].rotation.x=-1.95+.35*lift;hands[0].children.at(-1).scale.z=2.2
  view(mix(-.68,-.5,lift),-.1,mix(.12,.62,lift),1.75-.25*lift,-.12+.16*lift,mix(.72,.36,lift));fire.position.set(-1.5,-1.1,1.6);fire.intensity=5
 },
 14({t,s,u,f}){
  supper(t,{fear:.55,up:-.2-.5*f(.4,.65),pitch:.05+.14*f(.4,.65)},{fear:.15,up:-.7+.75*f(.6,.85),pitch:.2-.18*f(.6,.85),blink:wink(s,.4)},{lids:[0,wink(s,1.1)],look:[-.5,-.5]})
  const put=f(0,.42);dish.position.set(.02-.42*(1-put),-.62+.05*(1-put),.02+.55*(1-put));const hold=1-f(.46,.62);if(hold>0){const w=dish.position.clone().add(V(-.36,.02,.05));boy.arms[1](boy.body.worldToLocal(w).lerp(V(.401,-.628,1.318),1-hold),V(.72,-.3,1.55),1.1+.5*hold)}
  steam(dish.position.x,dish.position.y,dish.position.z+.1,t);view(0,-.1,1.3,3.1-.35*u,-.1+.12*u,.1);fire.position.set(-.1,-1.9,1.9);fire.intensity=6.4
 },
 15({t,s,u,say}){room(t);child(0,0,0,{sit:true,talk:say,fear:.1,yaw:.2,gaze:.25,up:.2,tilt:.07*u,blink:wink(s,1.35)},.95);view(0,-.388,1.98,1.35-.32*u,-.08+.06*u,0);fire.position.set(-1.1,-1.8,1.7);fire.intensity=5},
 16({t,s,u,f}){
  room(t);father(0,.05,0,{sit:true,fear:.45+.5*f(.4,.8),up:-.85,pitch:.24-.06*f(.5,1),drop:f(.42,1)},{lids:[0,wink(s,1.0,2.2)]});at(dish,0,-.85,.02).scale.setScalar(.86);steam(0,-.85,.1,t)
  view(0,-.2,mix(1.25,1.95,f(.15,.8)),mix(2.35,1.35,f(.15,.8)),.08-.1*u,mix(.16,.02,f(.15,.8)));fire.position.set(1.1,-1.8,1.7);fire.intensity=5.4
 },
 // ---- The name ----
 17({t,s,u,say}){room(t);father(0,0,0,{sit:true,talk:say*.8,fear:.75,up:.05+.12*u,yaw:-.16,drop:.35+.5*u},{look:[-.3,-.3],lids:[0,wink(s,.2)]});halos[18].material.opacity=.5;view(.02,-.388,2.06,1.15-.35*u,.06-.06*u,0);fire.position.set(1.3,-1.7,2.2);fire.intensity=5.2;key.intensity=1.7},
 18({t,s,u,raw,f}){
  room(t);const turn=f(.08,.24)-f(.52,.68);child(0,0,0,{sit:true,fear:.1+.25*f(.6,.8),yaw:.15-.95*turn,gaze:-.5*turn+.3*f(.6,.7),up:.1,blink:wink(s,.35,s>2?3.1:9)},.95)
  beams.forEach((b,i)=>{at(b,-.75+.75*i,.75+.15*i,2.5).scale.set(.5+.12*i,6.5,1);b.rotation.set(PI/2,0,.62);b.material.opacity=(.34+.05*sin(t*1.4+i))*(.45+.55*turn)});key.position.set(-4,-2,2.6);key.color.set(0xffc071);key.intensity=2.4+.9*turn
  view(-.12*turn,-.388,2.0,1.6-.4*u,-.04+.06*u,0);fire.position.set(-1.9,-1.2,2.3);fire.color.set(0xffb45a);fire.intensity=4+3*turn
 },
 19({t,s,u,f}){room(t);child(0,0,0,{sit:true,fear:.3,yaw:.1,up:.12,blink:wink(s,.9),drop:.05+.85*f(.25,1)},.95);boyTear();view(0,-.388,2.02,1.05-.3*u,0,0);fire.position.set(-1.1,-1.7,2);fire.color.set(0xffb45a);fire.intensity=5.4+2*f(.1,.5)},
 20({t,s,u,f}){
  supper(t,{fear:.6,up:-.35,pitch:.1,drop:.3+.6*u},{fear:.25,up:.3,pitch:-.05,drop:.2+.7*f(.2,1),blink:wink(s,1.2,3.1)},{lids:[0,wink(s,.7,2.6)],look:[-.5,-.5]});boyTear()
  const reach=f(.08,.42),w=V(mix(.3,-.33,reach),-.36,mix(1.2,1.36,reach));papa.arms[0](papa.body.worldToLocal(w),V(-.72,-.36,1.72),2.5);papa.palms[0].rotation.z=.5*reach
  amma(-1.55,1.35,0,{fear:.6,yaw:.3,up:-.5,pitch:.14,drop:.5});show(3,1.6,1.5,0,{fear:.7,yaw:-.3,up:-.5,pitch:.14,drop:.7})
  view(.02,-.1,mix(1.75,1.85,u),3.0-.75*u,.1-.14*u,.04);fire.position.set(-.1,-1.8,1.9);fire.color.set(0xffa850);fire.intensity=6.6
 },
 // ---- The cure ----
 21({t,s,u,say}){room(t);amma(-.72,.75,0,{fear:.55,yaw:.4,gaze:.4,blink:wink(s,1.1)});show(3,.3,0,0,{talk:say,fear:.65,yaw:-.28+.1*u,gaze:-.3,up:.05});view(.05,-.388,2.84,2.05-.45*u,.08-.08*u,0);fire.intensity=4.8},
 22({t,s,raw,say,f}){
  if(raw<.42){const v=f(0,.42);room(t);show(3,0,0,0,{talk:say,fear:.7,up:.25*v,pitch:-.04*v,yaw:.1});view(0,-.388,2.92,1.25-.2*v,-.06+.06*v,0)}
  else{const v=f(.42,1);begin(t,false);stairs();swing.rotation.y=.07*sin(t*2.2);rope.rotation.y=-.05*sin(t*2.2+.5);view(mix(-.9,-1.1,v),-.1,mix(3.6,3.85,v),2.5-.75*v,-.22+.16*v,-.08);fire.color.set(0xffb050)}
 },
 23({raw}){raw<.4?past5(5,mix(.82,.99,raw/.4)):past5(17,mix(.1,.95,(raw-.4)/.6))},
 // ---- Night ----
 24({t,s,u,f}){
  void_(t);inside.visible=true;const k=t-cues.starts[23],flick=f(.45,.92),c=Math.max(0,Math.min(1,flick*.82+.16*sin(t*23)*f(.4,.55)*(1-f(.85,1))))
  father(0,0,0,{fear:.55+.4*flick,up:.1,yaw:.05*sin(s*2.4),talk:.18*f(.6,.8)},{change:[1,c],lids:[0,.0+wink(s,.8)*(1-flick)]});sky.color.set(0xabbcff);sky.intensity=mix(.9,.45,u);key.color.set(0x7f9cff);key.intensity=1.1
  fire.color.set(0xffa050);fire.position.set(1.5,-1.7,2.6);fire.intensity=mix(4.6,1.6,u);view(.04*u,-.388,2.95,1.45-.62*u,.06-.05*u,0)
 },
 25({t,s,u}){outside(t,.75);const c=ease((t-cues.eyes[0])/.22);lights(t,c);view(.1,1,1.75,3.6-1.2*u,-.05+.05*u,.03);fire.intensity=1},
 26({t,s,u}){
  outside(t,.7);const [,ten,all]=cues.eyes,c=t<ten?1:t<all?1+9*ease((t-ten)/.5):10+100*ease((t-all)/1.05);lights(t,c,.25*u);view(.1,1,mix(1.75,2.1,u),2.4+1.9*u,.0,.03);fire.intensity=1
 },
 27({t,s,u,raw,f}){
  outside(t,.5);scene.background.set(0x2a1020);scene.fog.color.set(0x2a1020);rim.color.set(0xff6a3a);show(2,0,.5,0,{grin:.92,up:-.1,yaw:.06*sin(s*2),tilt:.06},1.056);wax.forEach(p=>p.visible=false)
  const c=film.clock;for(let j=0;j<4;j++){film.clock=t+.37*j;show(4+j,(j%2?1:-1)*(.95+.7*Math.floor(j/2)),1.3+.5*j,0,{grin:.8,crawl:true},.84)}film.clock=c
  smoke(0,1.6,t,1.4,.3,1.8);view(0,-.1,2.3+.25*u,3.3-1.0*u,.05-.06*u,-.02);fire.color.set(0xff5a24);fire.position.set(-1.2,-1.5,2);fire.intensity=5.5
 },
 28({t,s,u,f}){
  outside(t,1);scene.background.set(0x33306a);scene.fog.color.set(0x26224c);const up=f(0,.55);rim.color.set(0xa8bcff);rim.position.set(1.2,5,5);rim.intensity=9;key.intensity=.6
  show(2,0,-.2,0,{grin:.3,up:.6*up,pitch:-.16*up,fear:.4},.82);wax.forEach(p=>p.visible=false);elders(t,1.9,up,5,1.02,1.5);lights(t,110,.1,.4)
  view(0,.6,mix(2.0,3.15,up),mix(2.4,4.5,up)-.3*f(.55,1),0,-.05-.05*up);fire.color.set(0xff4a1c);fire.position.set(0,-1.6,.8);fire.intensity=5
 },
 // ---- Someone has to stand outside ----
 29({t,u}){begin(t,false);stairs();key.color.set(0x8aa6ff);key.intensity=1.3;sky.intensity=.8;swing.rotation.y=.06*sin(t*2.1);rope.rotation.y=.16*sin(t*2.1+.7);view(mix(-1.3,-1.12,u),-.12,mix(3.75,3.42,u),1.55-.55*u,.22-.2*u,.04);fire.position.set(-1.9,-1.5,3.0);fire.intensity=5.5},
 30({t,s,u,f}){
  room(t);key.intensity=1.8;child(-.02,-.1,0,{fear:.6,yaw:-.3+.75*f(.3,.45),gaze:.3*f(.3,.45),up:.25,blink:wink(s,1.0)},.92);amma(-.95,.55,0,{fear:.7,yaw:.25,gaze:.5,blink:wink(s,2.1)});show(3,.95,.6,0,{fear:.35,up:-.75+.75*f(.62,.82),pitch:.16-.16*f(.62,.82),yaw:-.05,drop:.4})
  view(mix(-.15,.5,f(.35,.95)),-.2,2.6,2.75-.75*u,-.05+.06*u,0);fire.intensity=4.6
 },
 31({t,s,raw,f}){
  if(raw<.42){
   const v=f(0,.42),lift=f(.05,.3);room(t);show(3,.1,.25,0,{fear:.4,up:-.35+.2*lift,pitch:.08,yaw:-.25,gaze:-.5});bracelet(-.42,-.55,mix(1.75,2.42,lift),.85,elderGrip);gripTo(priest,0,V(-.8,-.42,1.75));at(sparkle,-.46,-.78,mix(1.8,2.47,lift)).scale.setScalar(.35);sparkle.material.opacity=.4
   view(-.12,-.388,2.62,1.75-.4*v,.08-.06*v,0)
  }else{const v=f(.42,1);threshold(t,mix(.62,.2,v),{fear:.45,up:-.05,yaw:.06*sin(s*2)},0);view(0,-.2,2.3,2.75-.55*v,.05-.05*v,0)}
 },
 32({t,s,u,say}){
  const shut=ease((t-cues.closed+.5)/.5),d=t<cues.closed?0:Math.exp(-9*(t-cues.closed))*cos((t-cues.closed)*46)
  threshold(t,mix(.2,.13,ease(s/(cues.closed-cues.starts[31]-.5)))*(1-shut),{talk:say,fear:.5,up:.05,drop:.2+.6*u},.014*d);view(0,-.3,2.72+.01*d,1.75-.55*u,0,0)
 },
 33({t,s,u}){
  outside(t,.9);lights(t,110,.6*u);guard(t,s);view(mix(.12,.05,u),.2,mix(2.75,2.85,u),2.6+.95*u,.05-.05*u,.02)
 },
 34({t,s,u}){
  room(t);const down=ease((s-.4)/.8)-ease((s-2.6)/.7);key.intensity=1.9
  amma(-.68,.95,0,{fear:.7,yaw:.12,up:.05,drop:.5,blink:wink(s,2.1)});father(.74,1.15,0,{fear:.75,up:.05-.6*down,pitch:.14*down,yaw:-.1},{change:[1,.35+.1*sin(t*9)],lids:[0,wink(s,1.7)]})
  child(0,0,0,{fear:.6,up:.05,yaw:.12*sin(s*1.1),blink:wink(s,1.3,3.6)},1);view(0,-.388,2.36+.14*u,2.3-.62*u,-.14+.22*u,-.03+.04*u);fire.position.set(-.9,-1.8,1.5);fire.intensity=4.6
 },
 35({t,s}){
  if(t<cues.drawn){const v=ease(s/(cues.drawn-cues.starts[34]));room(t);child(0,0,0,{fear:.55,up:.03,drop:-1});view(0,-.388,2.7,1.25-.4*v,.02,0);key.intensity=1.2;key.color.set(0x9fb0ff);fire.color.set(0xff8a40);fire.position.set(-1.4,-1.5,1.6)}
  else if(t<cues.eye){
   begin(t,false);const {recoil}=nanaAtBell(t,{fear:.9,yaw:-.45},0,[-9,cues.strike,cues.strike+9]);door();key.color.set(0x8aa6ff);key.intensity=1.2;sky.intensity=.75;const v=(t-cues.drawn)/(cues.eye-cues.drawn)
   view(-.3+.02*recoil,.1,3.35,2.5-.5*ease(v),-.16,-.04)
  }else{
   // It was already standing there.
   const b=t-cues.eye,open=ease((b-.22)/.12);outside(t,.35);at(shadowmap[3],-.62,-.1,.01);show(3,-.62,-.1,0,{fear:.6});priest.g.rotation.z=PI
   const a=show(4,.44,1.35,-1.12,{grin:.35+.5*open,pitch:.1,yaw:-.1},1.42);horns[0].visible=true;a.eyes.forEach((q,k)=>{q.e.scale.z*=Math.max(.04,open);halos[8+k].material.opacity=.9*open;halos[8+k].scale.setScalar(.6)})
   view(.02,.2,2.98,2.55-.4*ease(b/1.1),0,0);fire.color.set(0xffa050);fire.position.set(-1.4,-1.4,2.4);fire.intensity=1.4;rim.color.set(0x86a8ff);rim.position.set(2.4,4.5,4.5);rim.intensity=5
  }
 }
}
/** The roti on its own, once it leaves the plate. */
const loose=roti.clone();things.add(loose);loose.visible=false;loose.scale.setScalar(.8)
function boyTear(){boy.h.getObjectByName('Tear').position.x=-.215}
/** The temple's own door, closed behind whoever stands on the step. */
function door(){at(gate,0,1.5,0).scale.set(.86,1,1.08);bolt.visible=false;brackets.forEach(o=>o.visible=false)}
/** Seen from inside: Nana out in the cold, the two leaves drawing together. */
function threshold(t,apart,opt,jog){
 longAgo(t,.9);doors(0,apart,'outside',jog,.35);at(lintel,0,.3,0);show(3,0,1.15,0,opt);raisedArms(priest,.0,1.2)
 for(const j of [0,1]){const d=j*2-1,e=.5*apart+.28;priest.arms[j](V(d*Math.min(.95,.42+1.3*apart),-.62,1.75),V(d*.86,-.1,1.72),1.5)}
 key.color.set(0x9fb0ff);key.intensity=1.5;fire.color.set(0xffa050);fire.position.set(-.5,-1.7,2.7);fire.intensity=5.6
}
/** Seen from behind: one old man, one bell, and everything that is coming. */
function guard(t,s){
 at(glyph,.62,.35,4.32);swing.rotation.y=.04*sin(t*3)
 show(3,-.32,-.1,0,{fear:.6,yaw:.05*sin(s*1.4),tilt:.03});priest.g.rotation.z=PI
 bracelet(.36,.3,3.12+.07*sin(s*1.1),.85,elderGrip);gripTo(priest,0,V(-.86,-.3,2.45))
 fire.color.set(0xffa050);fire.position.set(-1.2,-1.6,2.6);fire.intensity=4.4
}
export const cueAt=t=>Math.min(cues.starts.length-1,Math.max(1,cues.starts.filter(a=>a<=t+1e-6).length))
window.cues=cues
window.draw=t=>{
 rim.position.set(2,3,3);key.position.set(-4,-3,1.7);sky.color.set(0xabbcff);loose.visible=false;hands[0].children.at(-1).scale.z=1
 if(t<0)cover();else{const n=cueAt(t);shots[n](shotClock(t,n))}
 return render()
}
/** Cover: father and son, and what stands behind them. */
function cover(){
 outside(4,1);scene.background.set(0x1a1436);scene.fog.color.set(0x1a1436);rim.position.set(1.2,5,5);rim.intensity=7;elders(4,2.6,1,3,1.15,1.62)
 father(.4,.2,0,{fear:.7,up:.05,yaw:-.1,drop:.55},{change:[1,0],size:1.06});child(-.58,-.35,0,{fear:.6,up:.05,yaw:.08},.8);halos[18].scale.setScalar(.6);halos[18].material.opacity=.95
 view(0,0,2.95,3.0,0,-.03);fire.color.set(0xffa050);fire.position.set(-.2,-2.1,2.4);fire.intensity=9;key.intensity=1.3
}
draw(0)
