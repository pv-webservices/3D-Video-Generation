// Part 3. Ten marks on her feet, and one of them wore a ring.
import {film,start,brand,E,t,s,u,d,a,b,say,sin,cos,PI,max,ease,pulse,e,f,since,jolt,flash,ratchet,B,W,A,v,shake,glint,extra as X,room,doors,yard,gate,photo,ghost} from '/series/director.js'
const open=k=>gate.forEach((g,i)=>g.rotation.z=(i?1:-1)*k*1.13)
const NECK=.95,MAA=1.02
const at=(name,i,r=.12)=>ease(since(name,i)/r)
const trunkAt=(x,y,k)=>{X.trunk.visible=true;X.trunk.position.set(x,y,0);X.lid.rotation.x=-1.95*k}
const sill=(p,x=0,y=.2,mood='')=>{start(t,X.sill,0,mood);yard.visible=true;W({grin:.6,...p},x,y)}
const counted=i=>{const order=[0,1,2,3,5,6,7,8],j=order.indexOf(i);return j>=0?at('count',j,.06):at('thumb',i===4?0:1,.06)}
const finger=(k,helper=true)=>{start(t,X.hand,0,'dark');room.visible=true;X.giver.visible=X.thread.visible=false;X.helper.visible=helper;X.band.visible=true;X.ringAt(k)}
film({
 cover:{at:()=>E.worn[0]+.4,shot(){start(t,room,0,'dark');W({grin:.95,tilt:-.1},-.2,.34);B({twist:.75,turn:-.5,fear:1,look:.1,up:-.5,say:.3,blink:0},.08,-.1);return v(-.02,-.1,1.47,.88,-.02,.01)}},
 1(){start(t,room,1.6*flash('recall'),'dark');const k=since('recall');B({twist:.4+(NECK-.4)*ease(k/.09)+.08*jolt('recall'),turn:-.5,fear:.95,look:.1,blink:0,say:.1+.4*flash('recall',3)});return shake(flash('recall',6),0,-.11,1.54,.6-.12*u,.05-.06*u,.012)},
 2(){if(s<b*.62){start(t,room);B({twist:NECK,turn:-.62,look:.75*f(.05,.2),up:.25*f(.05,.2),fear:.45,doubt:.6});return v(0,-.1,1.55,.56-.07*u,-.05,.012)}
  start(t,photo);const k=e(b*.62,d);return v(.02+.2*k,-.09,.86+.05*k,1.12-.62*k,-.06+.08*k,.015,-.03*k)},
 3(){start(t,room,0,'gold');A({shawl:1,twist:MAA*(1-.16*f(.3,.7)*0),fear:.7,look:-.6,raise:.95*f(.05,.3)*(1-f(.75,.95)),side:1,pitch:.05});return v(.02,-.1,1.4+.08*u,.96-.26*u,-.1+.12*u,.015)},
 4(){start(t,room,0,'gold');A({shawl:1,twist:MAA,turn:-.62,look:-.5,fear:.55,anger:.35,pitch:.06-.03*say});return v(.01,-.12,1.53,.56-.1*u,.03,.015)},
 5(){start(t,room,0,'gold');A({shawl:1,twist:MAA,fear:.6},.32,.05);B({twist:NECK,turn:-.12,look:.3,fear:.4,doubt:.8,raise:.75*f(.05,.25),side:-1},-.26,-.08);return v(-.06,-.1,1.45,.96-.14*u,-.05+.06*u,.015)},
 6(){start(t,room,0,'gold');if(u<.6){A({shawl:1,twist:MAA-.7*e(.35,.7),turn:-.5*(1-e(.35,.7)),look:-.5+1.3*e(.7,1.1),up:-.75*e(.7,1.1),fear:.75,blink:0});return v(0,-.12,1.52,.56-.06*u,.04,.012)}
  trunkAt(.05,-1.05,0);const k=(u-.6)/.4;return v(.05,-1.1,.34,1.06-.26*k,.32-.12*k,.4)},
 7(){start(t,doors,0,'dark');open(0);const k=e(.05,.95);B({twist:NECK,turn:-.35,step:k<1?s*6:0,look:-.5,fear:.95,blink:0},-.62+.62*k,-.42);return shake(.4*flash('shut',9),0,-.35,1.3+.12*f(.45,1),1.3-.36*u,-.12+.14*u,.02)},
 8(){start(t,yard,0,'dark');W({step:s*4.05},.1-.1*u,.9-.62*u);return v(.04-.04*u,.9-.62*u,.2,.7-.1*u,-.5+.2*u,.1)},
 9(){sill({step:s<1.55?s*4.1:0},-.36+.36*ease(s/1.6),.24);return v(-.06+.06*ease(s/1.6),.1,.2,.8-.12*u,0,.015)},
 10(){sill({},0,.14);return v(.03,.05,.235,.52-.16*f(.05,.8),.1-.1*u,.02)},
 11(){sill({},0,.14);brand(counted);return v(.03,.05,.235,.355,0,.02)},
 12(){sill({},0,.14);brand(counted);return v(.03-.03*u,.05,.235,.355+.03*f(.55,.9),0,.02)},
 13(){sill({},0,.14);brand(i=>.6+.4*sin(t*5+i));const k=e(.1,d);return v(0,.05,.225,.39+.2*k,-.18*k,.03)},
 14(){sill({},0,.14);brand(i=>i===7?1:0);return v(.03+.077*f(.05,.75),.06,.235+.026*f(.05,.75),.39-.255*f(.05,.8),.05*u,.02)},
 15(){sill({},0,.14);const k=since('band');return shake(.35*flash('band'),.108,.08,.262,.13-.045*f(.1,.7),.06+.1*u,.03)},
 16(){start(t,room,0,'gold');A({shawl:1,twist:MAA,raise:1,side:-1,look:-.6,fear:.6},.04,0);return v(-.06,-.3,1.33+.02*sin(t),.46-.1*u,-.08+.1*u,.03)},
 17(){const k=since('halt');sill({step:k<0?s*4.6:0},-.12+.12*ease(s/.4),.14);return v(0,.05,.2,.62-.12*u,.02,.015)},
 18(){start(t,doors,0,'dark');open(0);B({twist:NECK-.25,turn:-.5,bend:.24,fear:1,look:-.2-.4*sin(t*1.7),up:-.7,blink:0,say:.08+.05*sin(t*11)},.03,-.45);return v(.03,-.75,1.45,.56-.12*u,.04,.05,.05)},
 19(){const k=since('face');if(k<0){sill({},0,.14);return v(0,.05,.2,.5,.02,.015)}
  start(t,X.sill,2.4*pulse(k,6),'');yard.visible=true;W({lie:PI/2,grin:.55+.45*ease(k/.2),say:0,tilt:-.1+.1*u,yaw:.05*sin(t*2)},-1.604,.05,.19);return shake(1.4*flash('face',5),.0,-.1,.18,.6-.14*ease(k/1.2),0,.01)},
 20(){start(t,room,0,'dark');const k=e(.12,.6),g=e(.95,1.4);trunkAt(.4,-.42,0);B({twist:NECK,turn:-.3,bend:-.3*k,fear:1,look:.2,blink:0,say:.7*k,raise:k,side:-1},-.06,-1.05+.08*k,-.6*k-.05*g);return shake(flash('fall')+flash('bump'),.0,-1.0,1.42-.56*k-.05*g,.98-.16*k,-.12,.05)},
 21(){start(t,room,0,'dark');trunkAt(0,-1.05,ease((s-.1)/.95)+.05*pulse(s-1,6)*sin(s*30));return v(0,-1.08,.26+.03*u,1.0-.22*u,.34-.1*u,.52)},
 22(){start(t,room);trunkAt(0,-1.05,1);return v(-.02+.03*u,-1.08,.17,.76-.24*u,.16-.12*u,.93)},
 23(){start(t,room);trunkAt(0,-1.05,1);const k=f(.05,.75);X.found.rotation.z=.3+.25*u;return v(-.02+.032*k,-1.072+.012*k,.155,.5-.33*k,.05+.1*k,.95)},
 24(){start(t,room,.8*flash('yell'));A({shawl:1,twist:MAA-.2,turn:-.68,fear:.75,anger:.5,look:-.2,raise:.9,side:-1,pitch:-.05*say,blink:0},.02,-.1-.08*u);return shake(.8*say,.01,-.25,1.5,.68-.1*u,.02,.02)},
 25(){finger(f(.12,.5));const q=f(.54,.78);X.helper.position.z+=.3*q;X.helper.position.y-=.1*q;X.helper.position.x-=.08*q;return v(0,0,1.215,.36-.08*u,.12-.16*u,.05)},
 26(){finger(1,false);X.mine.rotation.y=PI+.35*sin(u*PI)*.5;const o=v(.004,0,1.2,.25-.05*u,-.1+.22*u,.05);X.mine.rotation.y=PI;return o},
 27(){const k=since('truth');start(t,room,1.2*pulse(k,6),'dark');if(k>1.25){finger(1,false);return v(.0,0,1.205,.2-.03*(k-1.25),.05,.05)}
  B({twist:NECK,turn:-.6,look:k<0?-.35:.05,up:k<0?-.85:.15,fear:.55+.45*ease(k/.12),blink:0,say:.05+.35*ease(k/.2)});return shake(.9*flash('truth',5),0,-.12,1.55,.6-.2*f(0,.6),.02,.012)},
})
