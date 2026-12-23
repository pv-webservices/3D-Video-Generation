// Part 4. What he had made himself forget.
import {film,start,E,t,s,u,d,a,b,say,sin,cos,PI,max,ease,pulse,e,f,since,jolt,flash,ratchet,B,W,A,H,L,v,shake,glint,extra as X,room,doors,yard,kitchen,gate,photo,night} from '/series/director.js'
const open=k=>gate.forEach((g,i)=>g.rotation.z=(i?1:-1)*k*1.13)
const NECK=.95
const finger=(k,giver,mood)=>{start(t,X.hand,0,mood);room.visible=true;X.giver.visible=giver;X.helper.visible=X.thread.visible=false;X.band.visible=true;X.ringAt(k)}
/** The end of the bed, that night. held: his hands are on her ankles. kick: how hard she moves. */
const bed=(held,kick=0,fl=0)=>{start(t,X.cot,fl,'dark');room.visible=true;X.cot.position.set(0,-1.3,.12);X.grips.forEach((h,i)=>{h.visible=held>0;h.position.set((i?1:-1)*.098,.115-.5*(1-held),.6+.12*(1-held))})
 X.soles.forEach((o,i)=>{const q=kick*sin(t*17+i*2.1);o.rotation.set(.055*q,.1*q,.07*q);if(held)X.grips[i].rotation.set(.1*q,.06*q,0);else X.grips[i].rotation.set(0,0,0)})}
film({
 cover:{at:()=>E.hold[0]+.7,shot(){start(t,room,0,'dark');W({grin:.9,tilt:.1},.24,.36);B({twist:.75,turn:-.5,fear:1,look:.2,up:-.6,say:.3,blink:0},-.08,-.1);return v(.04,-.1,1.47,.88,.03,.01)}},
 1(){if(s<b*.55){finger(1,false,'dark');return v(0,0,1.2,.3-.05*u,-.1+.2*u,.05)}
  start(t,room,0,'dark');B({twist:NECK,turn:-.6,look:.05,up:-.75,fear:.75,blink:0});return v(0,-.12,1.54,.52-.06*u,.03,.012)},
 2(){const k=since('white');start(t,room,2.6*pulse(k,3),k<0?'dark':'');B({twist:NECK,turn:-.6,look:0,up:-.3*(1-f(.2,.4)),fear:.8,blink:k<0?f(.18,.34):0,say:.04+.2*ease(k/.2)});return shake(.5*pulse(k,5),0,-.12,1.55+.06*f(0,.8),.56-.14*f(0,.8),0,.012)},
 3(){start(t,doors,0,'gold');yard.visible=true;open(1);const k=e(0,d);L({step:s*3.6,warm:.95,look:0,pitch:.07*(1-k),up:-.2*(1-k),tilt:.05*sin(s*2)},.02,.72-.62*k);return v(.02,.2,1.24+.12*k,1.36-.44*k,-.06+.08*u,.02)},
 4(){finger(f(.2,.62),true,'gold');return v(0,0,1.215,.38-.07*u,.14-.16*u,.05)},
 5(){start(t,room,0,'gold');L({warm:1,look:.12,tilt:.07-.05*u,pitch:.03},.02,0);return v(.02,-.1,1.51,.6-.1*u,-.05+.06*u,.015)},
 6(){start(t,X.lane,0,'gold');X.salver.visible=false;H({turn:.25*(1-f(.4,.6)),look:-.7+.7*f(.45,.6),anger:.7,lean:.04},-.3,.35);return v(.02,.4,1.16+.12*u,1.62-.4*u,-.1+.12*u,.05)},
 7(){start(t,doors,0,'dark');open(0);B({turn:-.55,yaw:-.25,look:-.5,fear:.55,doubt:.5,pitch:.05,raise:.35*f(.3,.6),side:-1},-.12,-.42);return v(.0,-.35,1.34+.05*u,1.18-.2*u,-.1+.1*u,.02)},
 8(){start(t,kitchen,0,'dawn');L({warm:.55+.45*f(.35,.7),turn:-.6*(1-f(.3,.6)),pitch:.12*(1-f(.3,.6)),look:.1},.06,-.12);return v(.04,-.1,1.38,.98-.18*u,.1-.12*u,.02)},
 9(){start(t,kitchen,0,'dawn');L({warm:1,tilt:.09,look:.06,pitch:-.02},.04,-.12);return v(.04,-.15,1.54,.5-.09*u,-.03+.04*u,.012)},
 10(){start(t,yard,0,'dark');return v(.05-.1*u,.4,1.55+.12*u,2.1-.3*u,.05*u,.03)},
 11(){start(t,room,.4*flash('wake'),'dark');A({fear:.8,anger:.55,look:.05,pitch:.1,bend:.2,raise:.6+.12*sin(t*12),side:1,blink:0},0,-.12);return shake(.9*flash('wake',4),0,-.3,1.43,.62-.1*u,.05,.12,.06)},
 12(){start(t,doors,0,'dark');yard.visible=true;open(1);A({run:.8,fear:.95,anger:.35,look:.1},.1-.12*u,.62-.95*u);return v(.0,.3-.6*u,1.36+.012*sin(s*17),1.06-.14*u,0,.02,.02*sin(s*8))},
 13(){start(t,room,0,'dark');H({heading:PI,bend:.13,fear:.4,pitch:.2},.1,-1.0);return v(.06,-.9,1.12+.06*u,1.62-.36*u,.18-.16*u,.05,.02)},
 14(){start(t,room,0,'dark');H({bend:.2,anger:.7,fear:.3,look:.6*f(.45,.6),pitch:.12*(1-f(.45,.6)),up:-.6*(1-f(.45,.6)),blink:0},0,-.05);return v(0,-.3,1.4+.02*u,.66-.1*u,-.08,.06,-.03)},
 15(){start(t,room,.5*flash('order'),'dark');H({anger:1,fear:.35,look:.05,pitch:-.06*say,bend:.12,blink:0},0,-.05);return shake(1.1*say+.6*flash('order'),0,-.2,1.5,.46-.06*u,.05,.05,.04)},
 16(){const k=since('hold');bed(ease((s-b*.45)/max(.12,(E.hold[0]-t+s)-b*.45)),k<0?.6:.35);return shake(.5*pulse(k,7),0,-1.2,.82,.7-.1*u,.04,.5)},
 17(){if(u<.52){bed(1,.55);return v(.0,-1.2,.81,.56-.06*u,-.06,.46)}
  start(t,room,0,'dark');B({bend:.18,pitch:.05,look:-.1,up:-.5,fear:1,doubt:.8,blink:0,say:.1+.06*sin(t*13)},0,-.05);return v(0,-.28,1.45,.6-.08*u,.04,.05,.03)},
 18(){start(t,room,0,'dark');L({warm:0,fear:.95,look:.1*sin(t*3),up:.25,tilt:.16,say:.14+.12*sin(t*6)*sin(t*2.3),blink:0},0,0);return v(.0,-.12,1.585,.4-.06*u,0,.01,.12)},
 19(){start(t,room,0,'dark');L({warm:.12,fear:.9,look:.03,up:.12,tilt:.2,pitch:.03,blink:f(.93,.99)},0,0);return v(0,-.12,1.55,.46-.1*u,-.02,.012,.14)},
 20(){const k=since('bang');bed(1,k<0?.5:.9*pulse(k,2.2),1.6*pulse(k,7));return shake(2*pulse(k,5),0,-1.2,.82,.62,.03,.48,.04*ease(k/.1))},
 21(){bed(1-.0*u,.05*pulse(s,2));return v(.0,-1.2,.82,.54+.12*u,.02,.5+.1*u,.02)},
 22(){start(t,kitchen,0,'dark');B({run:.9,fear:1,look:.2,blink:0,say:.3},-.4+.42*f(0,.8),.1-.32*u);return v(0,-.1,1.32+.014*sin(s*17),1.16-.16*u,-.05,.02,.02*sin(s*8))},
 23(){start(t,doors,0,'dark');const k=since('locked');open(.2*(1-ease((k+.12)/.14)));yard.visible=true;B({heading:PI,fear:1,raise:.8*ease((k-.25)/.3),side:1},-.04,-1.0);return shake(.9*pulse(k,7),0,-.4,1.26,1.42-.2*u,0,.03)},
 24(){start(t,doors,0,'dark');open(0);A({look:.05,anger:.35,fear:.3,pitch:.04,tilt:-.04},.0,-.42);return v(.01,-.5,1.5,.62-.1*u,-.04,.015)},
 25(){start(t,doors,0,'dark');open(0);B({fear:.4,doubt:.9,look:0,up:-.7*f(.35,.6),pitch:.12*f(.35,.6),tilt:.04,blink:f(.8,.9)},.0,-.42);return v(0,-.5,1.5,.64-.06*u,.05-.05*u,.02)},
 26(){start(t,photo,0,'sad');return v(.2,-.09,.89,.56+.5*u,.03,.015,.02*u)},
 27(){start(t,room,0,'dark');B({twist:NECK,turn:-.6,look:.05,up:-.35+.4*f(.5,.7),fear:.6,doubt:.8,pitch:.05-.05*f(.5,.7),blink:f(.02,.1)-f(.14,.24)},0,0);return v(0,-.12,1.54,.5-.09*u,.02,.012)},
 28(){start(t,room,1.4*flash('free',6));const k=NECK-ratchet('free',NECK);B({twist:k,turn:-.6*k/NECK,fear:.75,look:.05,blink:0,say:.12+.45*flash('free',4)});return shake(flash('free',7),0,-.1,1.51,.66-.1*u,-.05,.015)},
 29(){start(t,room,0,s>.4?'dark':'');const k=e(.55,1.1);if(s>.4){W({hairOpen:.02,tilt:.06*sin(t*2)},.25,.42);glint(k)}B({fear:.7+.3*k,look:.75*k,blink:0,say:.05},-.06,-.05);return v(.05,-.1,1.52,.74-.12*u,.02,.014)},
 30(){const k=since('smile'),g=ease(k/.6);start(t,room,1.6*flash('cut',5),'dark');W({grin:.12+.88*g,tilt:.05+.14*g,pitch:.04,yaw:-.08,look:-.4},.2,.26-.08*g);B({fear:1,look:.85,blink:0,say:.06+.04*sin(t*9)},-.17,-.12);return shake(.4*flash('smile',4),.06,-.05,1.52,.8-.22*f(0,.9),.05-.05*u,.012)},
})
