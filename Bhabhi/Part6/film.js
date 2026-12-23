// Part 6. The same words, the same night. This time he holds different feet.
import {film,start,E,t,s,u,d,a,b,say,sin,cos,PI,max,ease,pulse,e,f,since,jolt,flash,ratchet,B,W,A,H,M,L,v,shake,glint,extra as X,room,doors,yard,gate} from '/series/director.js'
const open=k=>gate.forEach((g,i)=>g.rotation.z=(i?1:-1)*k*1.13)
const MAA=1.02,maaNeck=()=>MAA+ratchet('maaTurn',.62)
function kuan(fl=0,mood=''){start(t,X.kuan,fl,mood);yard.visible=false;X.slab.position.set(.52,-.3,.315);X.slab.rotation.x=1.12;X.bucket.visible=false;X.rope.scale.z=.05}
const doorway=(k=1,mood='',fl=0)=>{start(t,doors,fl,mood);yard.visible=true;open(k)}
/** His hands on his brother's ankles: the bed end is hidden, only the grip and the pulled feet show. */
const seize=(k,pull=0)=>{start(t,X.cot,0,'dark');room.visible=true;X.cot.position.set(0,-1.3,.12);X.grips.forEach((h,i)=>{h.visible=true;h.position.set((i?1:-1)*.098,.115-.5*(1-k)-.3*pull,.6+.12*(1-k));h.rotation.set(0,0,0)});X.soles.forEach(o=>o.rotation.set(0,0,0))}
film({
 cover:{at:()=>E.eyes[0]+.5,shot(){start(t,room,0,'dark');W({grin:.95,tilt:-.1},.2,.36);H({fear:1,anger:0,look:.7,up:-.1,say:.3,blink:0},-.12,-.1);return v(.03,-.1,1.49,.88,.02,.01)}},
 1(){kuan();const k=e(b*.55,b);W({hairOpen:.02,tilt:.08*sin(t*1.5)},0,.72,-.78+.42*k);glint(k);M({fear:.25,warm:.35,look:-.6+.9*f(.5,.7),yaw:.25*f(.5,.7)},.43,-.4);B({fear:.95,look:.5,yaw:.15,blink:0},-.43,-.4);return v(0,-.1,1.28,1.5-.14*u,.0,.05)},
 2(){start(t,X.lane);X.salver.visible=false;H({warm:.5,anger:.15,fear:0,look:-.5+.6*f(.4,.6),raise:.75*f(.1,.3),side:-1,tilt:-.06,pitch:-.03},.05,.2);return v(.05,.1,1.44,.78-.1*u,-.05+.06*u,.015)},
 3(){kuan();M({fear:.35+.45*f(.1,.4),warm:0,look:.75*(1-f(.45,.6)),yaw:.3*(1-f(.45,.6)),up:.1,blink:0,tilt:.03},0,-.3);return v(0,-.4,1.55+.07*f(0,.8),.64-.18*f(0,.8),.03,.012)},
 4(){start(t,room,0,'dawn');M({warm:1,tilt:.07*sin(t*.9),pitch:.04,look:.1},.02,0);return v(.02,-.1,1.36+.12*u,.96-.26*u,-.08+.1*u,.015)},
 5(){start(t,X.hand,0,'dawn');room.visible=true;X.helper.visible=X.band.visible=false;const k=f(.42,.62);X.giver.visible=true;X.thread.visible=k>.05;X.giver.position.set(-.02+.035*sin(s*5)*(1-k),-.066-.03*k,1.232+.16*k);return v(0,0,1.16,.4-.1*u,.12-.2*u,.04)},
 6(){start(t,room,0,'dawn');M({warm:1,look:.12,tilt:.07-.05*u,pitch:.03},.02,0);return v(.02,-.1,1.51,.6-.1*u,-.05+.06*u,.015)},
 7(){start(t,room,.6*flash('same'),'dark');B({fear:.9,look:.1,up:.1,blink:0,pitch:.02});return v(0,-.12,1.56,.56-.14*u,.04,.012)},
 8(){const k=since('echo');if(k<0){start(t,room,0,'gold');L({warm:1,look:.12,tilt:.07},.02,0)}else{start(t,room,1.4*pulse(k,7),'dark');W({grin:.7,tilt:.07},.02,0)}return shake(k>0?.7*pulse(k,6):0,.02,-.1,1.53,.52-.06*u,-.02,.015)},
 9(){doorway(0,'dark');const k=since('shout');B({turn:-.5,yaw:-.2,fear:.7+.3*ease(k/.1),look:-.5,blink:0,pitch:.02},-.08,-.42-.05*ease(k/.12));return shake(.9*pulse(k,6),0,-.35,1.38,1.06-.16*u,-.08+.08*u,.02)},
 10(){start(t,room,.3*flash('slam'),'gold');H({anger:1,fear:.05,look:.3,yaw:.12,turn:.15,pitch:-.05*say,raise:.85+.1*sin(t*9),side:1,blink:0},.0,-.05);return shake(.8*say,0,-.15,1.47,.64-.08*u,-.06,.03,.02)},
 11(){doorway(1,'dark');B({run:.9,fear:.9,look:.1,blink:0,say:.25},.16-.12*u,.7-.8*u);return v(.02,.3-.5*u,1.3+.014*sin(s*17),1.16-.14*u,.02,.02,.015*sin(s*8))},
 12(){doorway(0,'dark');const k=since('block');A({shawl:1,twist:MAA,anger:.8,fear:.2,blink:0},-.62+.5*ease((k+.2)/.3),-.42);B({heading:PI,fear:1},.36,-1.2);return shake(.6*pulse(k,6),0,-.6,1.36,1.2-.12*u,-.04,.02)},
 13(){doorway(0,'dark');A({shawl:1,twist:MAA,turn:-.66,anger:.85,fear:.1,look:.1,pitch:.06-.03*say,blink:0},0,-.42);return v(0,-.52,1.53,.54-.12*u,.02,.02,.01)},
 14(){doorway(0,'dark');A({shawl:1,twist:MAA,turn:-.66,anger:.55,fear:.15,warm:.5,look:0,blink:0},0,-.42);return v(.02,-.52,1.45,.36-.05*u,.18-.2*u,.02)},
 15(){start(t,room,0,'dark');B({fear:.7,doubt:1,look:0,up:-.7*f(.3,.5),pitch:.08*f(.3,.5),blink:f(.7,.78)-f(.86,.93),raise:.0});return v(0,-.12,1.54,.58-.1*u,.05-.05*u,.014)},
 16(){if(u<.55){start(t,yard,0,'dark');return v(.05-.1*u,.4,1.55+.12*u,1.9-.3*u,.05*u,.03)}
  start(t,room,0,'dark');A({shawl:1,twist:MAA-.35,turn:-.5,fear:.4,anger:.6,bend:.2,look:.1,pitch:.08,raise:.6+.12*sin(t*12),side:1,blink:0},0,-.12);return shake(.8*flash('wake',4),0,-.3,1.43,.64,.05,.12,.05)},
 17(){start(t,room,0,'dark');A({shawl:1,twist:MAA-.35,turn:-.5,fear:.8,anger:.5,look:0,pitch:.02-.05*say,blink:0},0,0);return shake(.7*say,0,-.15,1.51,.54-.08*u,-.03,.02,.03)},
 18(){start(t,room,1.3*flash('maaTurn',6),'dark');A({twist:maaNeck(),turn:-.5,fear:1,look:-.1,up:.1,blink:0,say:.2+.5*flash('maaTurn',4),raise:.7*f(.2,.35),side:-1},0,0);return shake(1.1*flash('maaTurn',7),0,-.12,1.49,.7-.1*u,-.05,.015)},
 19(){start(t,room,0,'dark');H({heading:PI,bend:.13,fear:.4,pitch:.2},.1,-1.0);return v(.06,-.9,1.12+.06*u,1.62-.36*u,.18-.16*u,.05,.02)},
 20(){start(t,room,.5*flash('order'),'dark');H({anger:1,fear:.35,look:.05,pitch:-.06*say,bend:.12,blink:0},0,-.05);return shake(1.1*say+.6*flash('order'),0,-.2,1.5,.46-.06*u,.05,.05,.04)},
 21(){const k=since('hold');start(t,room,1.2*pulse(k,6),'dark');const q=ease((k+.18)/.2);B({fear:.35,anger:.55+.45*f(.3,.6),look:.05,up:.1-.5*f(.3,.5),pitch:-.03+.1*q,bend:.26*q,raise:.9*f(.35,.5)*(1-q),side:1,blink:0},0,-.05,-.42*q);return shake(.6*pulse(k,6),0,-.2,1.52-.4*q,.6-.06*u,0,.02)},
 22(){const k=since('pull'),q=ease(k/.5),z=since('drop');start(t,room,1.3*pulse(z,6),'dark');H({fear:.9*ease((k+.15)/.15),anger:1-ease((k+.15)/.15),up:-.5*q,look:-.4*q,pitch:.35*q,blink:0,say:.15+.6*q*(1-ease((z-.2)/.3)),raise:q,side:-1,rx:-1.42*q*q},.12,-1.75-.25*q,.1*q);B({heading:PI-.35,raise:1-q*.4,side:1},-.4,-2.15-.12*q,-.5);return shake(1.4*pulse(z,6),0,-1.6,1.1-.42*q,1.42-.12*u,-.12*q,.06+.3*q,.03*q)},
 23(){doorway(1,'dark');M({run:.9,fear:1,warm:0,look:.3,blink:0},-.12-.3*u,.75-1.15*u);B({fear:.7,anger:.5,yaw:-.4,look:-.6,pitch:-.05*say,raise:.8,side:1,blink:0},.3,-.5);return shake(.5*say,.04,-.1,1.4,1.16-.1*u,.05,.02)},
 24(){start(t,room,0,'dark');const k=e(.05,.9);H({anger:1,fear:0,look:.05,pitch:.12-.1*k,warm:.4*f(.6,.8),blink:0},0,-.1,-.5+.5*k);return v(0,-.2,1.24+.27*k,.72-.18*f(.4,1),-.05+.04*u,.1-.08*k)},
 25(){const k=since('blow');start(t,room,0,k<0?'dark':'out');H({anger:.8-.6*ease(k/.4),fear:.8*ease(k/.4),look:.8*sin((s-b)*2.6)*ease(k/.4),blink:0},0,-.1);return v(0,-.2,1.5,.62+.2*f(.4,1),0,.015)},
 26(){const k=since('eyes');start(t,room,0,'out');H({fear:.9,anger:0,look:.05,blink:0,say:.05},-.07,-.1);W({hairOpen:.02,tilt:.05*sin(t*2)},.2,.36);glint(ease(k/.14));return v(.05,-.1,1.51,.86-.14*u,.0,.014)},
 27(){const k=since('end');start(t,room,1.6*flash('cut',5),'dark');W({hairOpen:ease((s-.0)/.5),grin:.55+.45*ease(k/.5),tilt:.14,yaw:-.12,look:-.3,pitch:.05},.17,.12);H({fear:1,anger:0,look:.25+.6*ease(k/.4),up:.0,blink:0,say:.08+.04*sin(t*10)},-.15,-.12);return shake(.4*flash('end',4),.03,-.05,1.52,.74-.14*u,.03,.012)},
})
