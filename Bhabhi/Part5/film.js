// Part 5. The well remembers her face.
import {film,start,E,t,s,u,d,a,b,say,sin,cos,PI,max,min,ease,pulse,e,f,since,jolt,flash,B,W,A,H,M,L,v,shake,glint,drown,water,extra as X,room,doors,yard,gate,photo} from '/series/director.js'
const open=k=>gate.forEach((g,i)=>g.rotation.z=(i?1:-1)*k*1.13)
/** The well. k 0: lid closed, 1: lid on the ground in front of it. pull: bucket height from 0 to 1. */
function kuan(k=1,pull=.0,fl=0,mood=''){start(t,X.kuan,fl,mood);yard.visible=false
 const g=max(0,k-.62)/.38;X.slab.position.set(.52*k,.72-1.02*k,.735-.42*g*g);X.slab.rotation.x=1.12*g
 X.bucket.visible=pull>0;X.bucket.position.z=.32+.78*pull;X.rope.scale.z=max(.05,1.7-(.32+.78*pull)-.19);X.wheel.rotation.x=-pull*9}
const well=(fn,hit)=>{start(t,X.shaft);fn();water(hit)}
const lane=(car=0,mood='')=>{start(t,X.lane,0,mood);X.salver.visible=false;X.car.position.y=1.95+car}
film({
 cover:{at:()=>E.answer[0]+.2,shot(){kuan(1);W({grin:.95,tilt:.1},.15,.72,-.36);B({fear:1,look:.4,up:-.2,yaw:.2,say:.35,blink:0},-.31,-.35,-.1);return v(-.02,.1,1.25,1.05,.03,.03)}},
 1(){start(t,room,0,'dark');W({grin:.5,tilt:.1,yaw:-.12,look:-.4},.2,.2);B({fear:1,look:.8,blink:0},-.18,-.12);return v(.05,-.05,1.53,.68-.1*u,.03,.012)},
 2(){start(t,room,0,'dark');W({grin:.55,tilt:-.06},.27,.36);B({fear:1,look:.9*f(.2,.4),yaw:.25*f(.3,.8),blink:0,say:.12+.05*sin(t*9)},-.2,-.08);return v(.03,-.05,1.4+.04*u,1.12-.14*u,-.06+.06*u,.02)},
 3(){start(t,room,.9*flash('turn'),'dark');B({fear:.9,look:.2-.2*f(.3,.5),up:.1,pitch:.03,blink:f(.36,.44)-f(.5,.56)});return v(0,-.12,1.55+.06*f(0,.8),.62-.17*f(0,.8),.02,.012)},
 4(){start(t,room,0,'dark');const k=e(.0,.35);W({grin:.35,pitch:.14,tilt:.04},.3,.42);B({pitch:-.06,fear:.35,doubt:.6,up:.55,look:.3,raise:.45,side:1},-.12,-.25,-.42*k);return v(.06,-.1,1.3,.96-.12*u,-.04,.03)},
 5(){start(t,room,0,'dark');W({grin:.2,pitch:.16,tilt:.06*sin(t),raise:.55*f(.1,.4)*(1-f(.62,.85)),side:-1},.24,.12);B({pitch:-.05,fear:.6,up:.6,look:.4,blink:0},-.2,-.25,-.42);return v(.05,-.1,1.32,1.1-.12*u,.04,.02)},
 6(){start(t,room,0,'dark');W({grin:.1,tilt:.08-.1*u,pitch:.06},0,.1);return v(0,.0,1.57,.52-.14*u,-.03+.04*u,.012)},
 7(){start(t,room,0,'dark');B({fear:.3,doubt:.9,up:.45,look:.2,pitch:-.05},0,-.1,-.42);return v(0,-.2,1.12,.52-.07*u,.04,.02)},
 8(){start(t,doors,0,'dark');yard.visible=true;open(1);const k=ease(since('point')/.5+.4);W({grin:.15,point:.92*k,side:1,yaw:.5*k,look:.4,tilt:.05},-.12,-.05);return v(.06,-.05,1.34,1.24-.1*u,-.05,.02)},
 9(){kuan(0);const k=f(0,1);return v(0,.6,1.12-.06*k,2.4-.75*k,-.22+.2*k,.09)},
 10(){kuan(0);return v(0,.55,.78,1.2-.3*u,.16-.2*u,.32)},
 11(){kuan(0,0,0,'gold');A({anger:.6,fear:.25,look:.05,raise:.75+.1*sin(t*7),side:-1,pitch:.04},.16,-.1);return v(.02,.1,1.32,1.08-.12*u,-.06,.03)},
 12(){const k=since('drag'),q=ease((k+.15)/1.0);kuan(q);const push=e(.1,.45);B({bend:.34*push,raise:.6,side:1,fear:.35,anger:.9*push*(1-.6*q),look:0,up:-.4,pitch:-.1,say:.25*push,blink:0},-.03+.008*sin(t*26)*push*(1-q),1.42-.12*q);return shake(.35*pulse(k,3)+.8*pulse(k-.85,8),0,.3,1.08,1.36-.1*u,.05,.07)},
 13(){well(()=>drown(B,{fear:.6,look:.1*sin(t),up:0,blink:0,hairOpen:1},0,0),pulse(s-.3,1.6));return v(0,.0,.45,1.0-.16*u,.0,1.42,.02*sin(t*.8))},
 14(){const k=since('appear');well(()=>{drown(B,{fear:.6+.4*ease(k/.2),look:.7*ease((k-.2)/.2),blink:0},-.17,-.03);if(k>-.1)drown(L,{warm:.3,look:-.2,blink:0},.17,.04,-.02+.2*ease((k+.1)/.7))},.7*pulse(k,2.4));return v(0,.0,.45,.9-.12*u,0,1.42,.02)},
 15(){const k=since('calm');well(()=>drown(L,{warm:.35+.6*ease(k/.5),look:0,tilt:.04*sin(t),fear:0},0,0),.4*pulse(k,2));return v(0,.0,.45,.66-.12*u,0,1.44,-.02)},
 16(){start(t,room,0,'gold');L({warm:1,look:.05,tilt:.05*sin(t*1.1),pitch:.03},.0,0);return v(0,-.1,1.45+.05*u,.86-.24*u,.08-.1*u,.015)},
 17(){kuan(1);const k=ease((since('spin'))/.28);B({heading:PI*(1-k),fear:1,look:.6*sin((s-.4)*3.1)*k,blink:0,say:.2*k},0,-.42);return shake(.4*flash('spin',5),0,-.2,1.42,.98-.14*u,0,.03)},
 18(){const k=ease((s-.1)/1.2);kuan(1,.02+.98*k);if(s<b*.62){B({raise:.7+.25*sin(s*7),side:1,fear:.5,look:.1,up:-.5,bend:.12},-.36,1.3);return v(-.02,.6,1.18,1.2-.1*u,.04,.05)}
  return v(0,.6,1.11,.52-.12*f(.6,1),.12-.1*u,.75)},
 19(){if(s<b*.45){kuan(1,1);return v(.01,.56,1.14,.27-.04*u,.05,.8)}
  kuan(1,1);B({fear:.5,doubt:1,look:0,up:-.7+.6*f(.55,.8),pitch:.06,say:.03,blink:f(.72,.78)-f(.82,.88)},0,-.25);return v(0,-.3,1.54,.54-.08*u,.04,.014)},
 20(){const k=since('car'),q=1-ease((k+.7)/1.15);if(k<-.75){kuan(1,1);B({fear:.7,look:.2+.6*f(.2,.4),yaw:.3*f(.2,.4),turn:.3*f(.2,.4)},0,-.25);return v(0,-.3,1.5,.66,0,.014)}
  lane(3.2*q);X.beams.forEach(o=>o.scale.setScalar(1.15+.35*sin(t*3)*.2+.5*q));return shake(.3*pulse(k-.45,8),.03,.9,.85,2.1-.1*u,-.08,.06)},
 21(){lane();H({step:s<1.7?s*4.4:0,anger:.35,look:.1,raise:.5*f(.65,.85),side:1},-.42+.3*ease(s/1.7),.7-.42*ease(s/1.7));return v(-.02,.4,1.26+.08*u,1.5-.42*u,-.07+.08*u,.03)},
 22(){lane();const k=e(.25,1.1);M({veil:1,pitch:.12,look:0},.22,.62);H({anger:.2,look:.6*k,turn:.2*k,warm:.5},-.12-.16*k,.2);return v(.04,.3,1.38,1.0-.1*u,.02,.02)},
 23(){lane();M({veil:1,pitch:.14-.05*u,tilt:.03*sin(t*1.3)},0,.3);return v(0,.25,1.12+.34*f(.05,.95),.94-.3*u,-.08+.1*u,.02)},
 24(){kuan(1);M({veil:0,warm:.7,tilt:.07,look:.05,pitch:.04},0,-.25);return v(0,-.35,1.5,.6-.09*u,-.04+.05*u,.014)},
 25(){kuan(1);if(u<.45){M({veil:0,look:.7*f(.1,.25),yaw:.2*f(.1,.25),warm:.1,fear:.3},.24,-.2);B({fear:.9,look:-.8*f(.1,.25)+.3,yaw:-.25*f(.1,.25),blink:0},-.24,-.25);return v(0,-.3,1.44,.94-.08*u,.02,.02)}
  return v(0,.62,.78,1.02-.32*f(.45,1),-.1+.12*u,.42)},
 26(){const k=since('end'),q=ease((s-b-.1)/1.3);kuan(1,0,1.4*flash('cut',5),k>0?'dark':'');X.rope.scale.z=.05;if(s>b){W({hairOpen:k<0?.02:ease(k/.25),grin:.3+.7*ease(k/.4),tilt:.12*sin(t*1.4),say:0},0,.72,-1.7+1.15*q);if(k<.05)glint(q*(k<0?1:1-k/.05))}
  return shake(.5*flash('end',5),0,.5,.82+.2*q,.96-.12*u-.12*ease(k/.4),.04*sin(t*.6),.3-.24*q)},
})
