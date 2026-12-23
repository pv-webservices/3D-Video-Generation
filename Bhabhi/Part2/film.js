// Part 2. Maa answers for him, and her neck turns.
import {film,start,render,E,t,s,u,d,a,b,say,sin,cos,PI,max,ease,pulse,e,f,since,jolt,flash,ratchet,B,W,A,v,shake,silence,glint,extra,room,doors,yard,kitchen,gate,ma,boy} from '/series/director.js'
const open=k=>gate.forEach((g,i)=>g.rotation.z=(i?1:-1)*k*1.13)
const maaNeck=()=>.12*ease(since('maaLie')/.08)+ratchet('maaTurn',.9),boyNeck=()=>ratchet('boyCrack',.3)+ratchet('boyTurn',.8)
const doorway=(p,y=.35,mood='')=>{start(t,doors,0,mood);yard.visible=true;open(1);W(p,.02,y)}
/** Hair drips between them. */
const drip=(x,y,z)=>{extra.wet.visible=true;extra.beads.forEach((o,i)=>{const q=(t*.9+i*.37)%1.3;o.position.set(x+.05*sin(i*9),y+.03*cos(i*5),z-2.6*q*q);o.visible=z-2.6*q*q>.02})}
film({
 cover:{at:()=>E.boyTurn[2]+.5,shot(){start(t,room,0,'dark');W({grin:.95,tilt:.12},.2,.34);B({twist:.8,turn:-.62,fear:1,look:.5,say:.35,blink:0},-.1,-.1);return v(.03,-.1,1.47,.86,.02,.01)}},
 1(){doorway({grin:.35+.4*f(.4,1),tilt:-.16+.2*u,pitch:.05});return v(.02,.2,1.44+.13*f(0,1),.98-.44*f(0,1),0,.01)},
 2(){start(t,room);silence(1);return v(.12,-.12,1.45,.94-.1*u,.05)},
 3(){doorway({grin:.3+.3*sin(t*.9)**2,tilt:.14*sin(t*.8),yaw:.1*sin(t*.6)});return v(.02,.2,1.5+.13*f(.1,1),1.5-.5*f(.1,1),-.1+.16*u,.02)},
 4(){start(t,room);silence(1-e(.35,1.05),{fear:.8});return v(.28,-.1,1.4,1.2-.08*u,.06-.05*u,.015)},
 5(){start(t,room);A({look:-.75+1.4*f(.45,.6),yaw:-.28+.1*u,pitch:.05,tilt:-.05,doubt:.4,fear:.75});return v(-.01,-.13,1.53,.52-.09*u,.14-.1*u,.02)},
 6(){start(t,room);const k=since('maaLie');A({twist:.12*ease(k/.08),fear:k>0?1:.6,look:k>0?.1:-.6,up:k>0?.5:0,blink:0,tilt:-.03,say:k>0?.32:.02});return shake(flash('maaLie'),0,-.12,1.51,.44-.06*u,.05,.01)},
 7(){start(t,room,1.4*flash('maaTurn',6));A({twist:maaNeck(),fear:1,look:-.5,up:.1,blink:0,say:.25+.4*flash('maaTurn',4)});return shake(flash('maaTurn',8),.0,-.1,1.51,.62-.08*u,-.06,.015)},
 8(){doorway({grin:.72+.25*f(.6,.9),tilt:.2-.33*f(.3,.75),pitch:-.03});return v(.02,.2,1.575,.5-.13*u,.1-.12*u,.02)},
 9(){start(t,room);const pull=.13*sin(t*13)*f(.12,.3)*(1-f(.6,.7));A({twist:maaNeck()-pull-.2*f(.15,.55)*(1-f(.62,.66)),fear:1,look:-.7,blink:0,say:.2+.12*sin(t*9),raise:f(.05,.25),side:-1},.2,.04)
  B({look:.9,yaw:.42,turn:.2,fear:.95},-.36,.03);return v(.0,-.05,1.42,1.12-.14*u,.02,.015)},
 10(){doorway({grin:.9,tilt:-.26,pitch:.07,yaw:-.12+.2*u});return v(.02,.2,1.6,.35-.1*u,-.08+.12*u,-.01,.05)},
 11(){start(t,room);const k=e(.3,1.1);A({twist:maaNeck(),look:-.5,fear:.95},.24,.22);B({fear:.55-.2*k,anger:.6*k,look:.2,step:s<1.15?s*6.2:0,yaw:.2*(1-k),raise:.6*k,side:-1},-.42+.36*k,.1-.3*k);return v(-.02+.03*u,-.1,1.38,1.2-.16*u,-.08,.015)},
 12(){start(t,room);A({twist:maaNeck(),fear:.95},.26,.26);B({fear:.42,anger:.85,look:.05,up:.1,pitch:.05-.07*say,raise:.55,side:-1,blink:0},-.05,-.2);return v(-.02,-.3,1.52,.62-.08*u,-.13,.02,.012*sin(t*17)*say)},
 13(){doorway({grin:.55+.3*u,tilt:.24*f(.05,.4),pitch:.04,yaw:.1});return v(.02,.2,1.55,.6-.14*u,.02,.02)},
 14(){const k=e(.15,b+.2);doorway({step:s<b?s*5.2:0,grin:.6+.35*k,tilt:.08*sin(s*2.6),pitch:-.05*k},.35-.85*k);return v(.02,-.1-.5*k,1.4+.18*k,.96-.62*k,0,-.02+.03*k)},
 15(){start(t,room,0,'dark');W({turn:-1.22,yaw:-.12,grin:.45+.2*sin(t),tilt:.03,look:-.4},.23,-.04);B({turn:1.18,yaw:.1,look:.3,fear:.95,pitch:-.06-.03*u,blink:0,say:.08+.05*sin(t*8)},-.22,-.04);drip(.2,-.2,1.42);return v(0,-.06,1.52,.78-.13*u,-.05+.1*u,.01)},
 16(){start(t,room);B({fear:.85,look:-.55+1.1*f(.45,.62),yaw:.12*sin(t*7)*u,pitch:-.02,doubt:.6});return v(0,-.11,1.55,.55-.08*u,.1-.12*u,.012)},
 17(){start(t,room,2*flash('boyCrack'));const k=since('boyCrack')>0?1:0;B({twist:ratchet('boyCrack',.3),turn:-.1*k,fear:1,look:k?.1:-.3,up:.4*k,blink:0,say:.12+.5*flash('boyCrack',3)});return shake(flash('boyCrack',5),0,-.1,1.53,.47-.06*u,.03,.01)},
 18(){start(t,room,1.2*flash('boyTurn',6));B({twist:boyNeck(),turn:-.18-.3*f(.3,.9),fear:1,look:-.2,blink:0,say:.2+.45*flash('boyTurn',4)});return shake(flash('boyTurn',8),0,-.1,1.5,.7-.1*u,-.12+.1*u,.02)},
 19(){start(t,room);W({grin:.3,tilt:-.06,yaw:-.3},.36,.42);B({twist:boyNeck(),turn:-.3,fear:.95,look:.6},-.3,-.05);return v(.03,.05,1.36,1.2-.1*u,.06-.08*u,.015)},
 20(){start(t,room);B({twist:boyNeck()+.05*jolt('again'),turn:-.55,fear:.8,anger:.3,look:.2,pitch:.04-.07*say,blink:0,raise:.5,side:1});return shake(.4*say,0,-.12,1.54,.54-.07*u,-.05,.02)},
 21(){doorway({grin:.38+.4*f(.6,1),tilt:-.2+.12*u,pitch:.1,yaw:.06});return v(.02,.2,1.58,.44-.15*u,-.1+.12*u,.01)},
 22(){const k=since('blow');if(k<0){start(t,room);return v(-.968,.63,1.22,.5-.1*u,1.12,.12)}
  start(t,doors,0,'out');yard.visible=true;open(1);W({hairOpen:.02,tilt:.12*sin(t*2)},.02,.0);glint(e(d-1.1,d-.85));return v(.02,-.1,1.5,.8-.2*u,0,.01)},
 23(){const k=since('lit');start(t,doors,0,k<0?'out':'');yard.visible=true;open(1-.08*sin(t*1.7));return v(.02,.1,1.12+.06*u,1.12-.16*u,.04*sin(t*.8),.03)},
 24(){start(t,room);B({twist:boyNeck(),turn:-.35,look:.8,fear:.85},-.3,.02);A({twist:maaNeck(),turn:-.75,look:-.8,fear:.9,raise:.85,side:-1,pitch:.03},.2,-.06);return v(.05,-.1,1.47,.96-.14*u,.05-.1*u,.015)},
 25(){start(t,room);B({twist:boyNeck(),turn:-.5,look:-.1+.3*sin(t*1.3),fear:.45,doubt:.7});return v(0,-.1,1.42+.08*u,.9-.28*u,-.16+.14*u,.015)},
 26(){start(t,room,1.6*flash('flashback'),'sad');const k=since('flashback');A({twist:k<0?0:.9*ease(k/.1)+.1*jolt('flashback'),fear:k<0?.5:1,look:k<0?-.7:-.4,say:k<0?.15:.35,blink:0});return shake(flash('flashback',6),0,-.12,1.52,.52-.06*u,.1-.1*u,.02)},
 27(){start(t,room);B({twist:boyNeck(),turn:-.6,look:0,fear:.35,blink:f(.1,.2)-f(.5,.62),pitch:-.04*f(.1,.3)});return v(0,-.12,1.555,.5-.1*u,0,.012)},
 28(){const k=since('end');start(t,room,2*flash('last'),s>b*.6?'dark':'');if(k>-.02){W({hairOpen:.02,tilt:.1},.24,.44);glint(ease(k/.12))}
  B({twist:boyNeck()+.12*ease(since('last')/.08),turn:-.62,look:k>.35?.95*ease((k-.35)/.2)-.2:-.05,up:.1,fear:.4+.6*ease(since('last')/.15),blink:0,say:.04+.3*ease((k-.3)/.4)});return shake(.6*flash('last'),.03,-.12,1.55,.62-.1*u+.08*ease(k/.4),.02,.014)},
})
