// Part 7. Three lies, one truth and a glass of water.
import {film,start,E,t,s,u,d,a,b,say,sin,cos,PI,max,ease,pulse,e,f,since,jolt,flash,ratchet,B,W,A,H,L,v,shake,glint,extra as X,room,doors,yard,kitchen,gate} from '/series/director.js'
const open=k=>gate.forEach((g,i)=>g.rotation.z=(i?1:-1)*k*1.13)
const NECK=()=>.72*ease(since('turn1')/.09)+.1*jolt('turn1')+.86*ease(since('turn2')/.09)+.1*jolt('turn2')
/** Once the neck has gone past the shoulder the head carries it alone, without the tilt of a normal twist. */
const brother=(p,x,y,z)=>H({fear:1,anger:0,blink:0,yaw:NECK(),tilt:.12,look:-.35,...p},x,y,z)
const reversed=(p,x,y,z)=>H({heading:PI,yaw:PI,fear:1,anger:0,blink:0,...p},x,y,z)
function kuan(mood=''){start(t,X.kuan,0,mood);yard.visible=false;X.slab.position.set(.52,-.3,.315);X.slab.rotation.x=1.12;X.bucket.visible=true;X.bucket.position.z=1.1;X.rope.scale.z=.42}
const glass=(mood,give,take,x=0)=>{start(t,X.offer,0,mood);kitchen.visible=true;X.givers.forEach(h=>h.visible=give);X.takers.visible=take>0;X.takers.position.y=.7*(1-take);X.steel.position.x=x}
film({
 cover:{at:()=>E.take[0]+.2,shot(){start(t,room,0,'dark');W({grin:.3,tilt:.08},.2,.28);reversed({look:-.2,say:.3},-.16,-.08);return v(.02,-.1,1.49,.86,.02,.01)}},
 1(){start(t,room,0,'dark');W({grin:.85,tilt:.12-.1*u,yaw:-.12,look:-.35,pitch:.05},.17,.1);H({fear:1,anger:0,look:.7,blink:0},-.15,-.12);return v(.04,-.05,1.52,.7-.1*u,.02,.012)},
 2(){start(t,room,.8*flash('freeze'),'dark');H({fear:1,anger:0,look:.05,up:.1,blink:0,say:.12,pitch:.01});return v(0,-.12,1.55+.06*f(0,.8),.62-.17*f(0,.8),.02,.012)},
 3(){start(t,room,0,'dark');const k=e(.1,.7);H({fear:.95,anger:.35,look:.05,pitch:-.05*say,point:0,raise:.8,side:1,step:s<.75?s*7:0,blink:0},.04,.0+.12*k);return shake(.8*say,.02,-.1,1.46,.76+.1*k,-.05,.02,.02)},
 4(){start(t,room,0,'dark');W({grin:.15,tilt:.1-.1*u,pitch:.06},0,.22-.25*u);return v(0,.0,1.57,.6-.2*u,-.03+.04*u,.012)},
 5(){start(t,room,0,'dark');H({fear:.6,anger:.9,look:.1,pitch:-.05*say,raise:.9,side:-1,blink:0});return shake(.9*say,0,-.15,1.5,.6-.06*u,.05,.02,-.02)},
 6(){start(t,room,1.4*flash('turn1',6));brother({say:.15+.5*flash('turn1',4)});return shake(1.2*flash('turn1',6),0,-.12,1.5,.66-.1*u,-.04,.015)},
 7(){start(t,room,0,'dark');brother({turn:-.42,fear:.9,anger:.45,look:.0,say,raise:.8,side:1},0,0);return shake(.9*say,0,-.15,1.5,.58-.06*u,.03,.02,.03)},
 8(){start(t,room,1.4*flash('turn2',6));brother({turn:-.42*(1-ease(since('turn2')/.15)),say:.15+.5*flash('turn2',4)},0,0);return shake(1.4*flash('turn2',6),0,-.12,1.49,.72-.1*u,.02,.015)},
 9(){start(t,room,0,'dark');brother({turn:-1.05,fear:.95,anger:.6,look:.1,say,raise:.7,side:1},0,0);return shake(1.1*say,0,-.15,1.5,.54-.08*u,-.02,.02,.04)},
 10(){start(t,room,1.5*flash('turn3',6),'dark');const k=ratchet('turn3',PI-1.58);H({heading:PI,yaw:1.58+k,fear:1,anger:0,look:.0,up:.1,blink:0,say:.15+.55*flash('turn3',3.4),tilt:.1*sin(k*2)});return shake(1.3*flash('turn3',7),0,-.1,1.43,.92-.24*f(.2,.8),.03,.015)},
 11(){start(t,room,0,'dark');const k=since('stagger');reversed({look:.5*sin(s*2.3),up:.1,raise:.75,side:-1,say:.12+.1*sin(s*7)},.12*sin(s*2.1),-1.3+.25*u);return shake(.4*flash('stagger',7),0,-1.2,1.24,1.3-.14*u,.04*sin(s),.02)},
 12(){start(t,room,0,'gold');A({twist:1.64,fear:.9,look:.2,up:.1,turn:-.1},-.3,.08);B({fear:.35,doubt:1,look:-.5,yaw:-.28,raise:.4,side:-1,pitch:.03},.24,-.12);return v(.01,-.1,1.47,.92-.12*u,-.03+.04*u,.015)},
 13(){start(t,room,0,'gold');A({twist:1.64,turn:-.74,fear:.75,doubt:1,look:.4,up:-.3,pitch:.1,blink:f(.3,.36)-f(.44,.5)+f(.82,.9)},0,0);return v(0,-.12,1.51,.54-.09*u,.0,.015)},
 14(){start(t,room,1.0*flash('free',6),'gold');const k=1.64-ratchet('free',1.64);A({twist:k,turn:-.74*k/1.64,fear:.7,doubt:.9,look:.05,up:.1-.6*f(.75,.9),pitch:.1*f(.75,.9),say:.1+.3*flash('free',4),blink:f(.8,.86)});return shake(.7*flash('free',7),0,-.1,1.48,.72-.1*u,.02,.015)},
 15(){if(s<b*.5){kuan('police');return v(0,.6,1.18,1.9-.3*u,-.08+.1*u,.1)}
  start(t,X.sheet,0,'police');return v(.0,0,.05,.6-.12*u,.1-.1*u,.85)},
 16(){start(t,X.cuffs,0,'police');yard.visible=false;const k=since('cuffs');X.irons.position.z=.34*(1-ease((k+.35)/.35));X.irons.visible=k>-.4;return shake(.35*pulse(k,8),0,0,1.17,.46-.06*u,.04-.05*u,.32)},
 17(){glass('dawn',true,0);X.steel.position.z=1.06;return v(0,0,1.12,.44-.12*u,.16-.18*u,.34)},
 18(){start(t,kitchen,0,'dawn');B({fear:.2,doubt:1,look:.02,up:.1-.2*u,pitch:.03,blink:f(.8,.86)-f(.92,.98)},0,-.15);return v(0,-.3,1.53,.56-.09*u,.03-.03*u,.014)},
 19(){const k=since('straight'),q=since('light');if(k<-.12){glass('dawn',s<.85,e(.05,.65));if(s>.85){const z=ease((s-.85)/.7);X.takers.position.y=.32*z;X.steel.position.y=.32*z}else X.steel.position.y=0;return v(0,0,1.13,.42-.05*u,.0,.3)}
  start(t,doors,2.6*pulse(q,2.6),q<0?'dark':'dawn');yard.visible=true;open(1);if(q<0)W({heading:PI,yaw:PI*(.34*ease(k/.12)+.33*ease((k-.32)/.12)+.33*ease((k-.64)/.12)),grin:.1,hairOpen:1},.02,-.05);else L({warm:.7*ease(q/.6),pitch:.03},.02,-.05);return shake(.25*pulse(k,6),.02,-.1,1.3+.12*ease((k-.4)/.9),1.24-.36*ease((k-.3)/1.4),0,.02)},
 20(){start(t,doors,0,'dawn');yard.visible=true;open(1);L({warm:1,tilt:.06-.04*u,look:.08,pitch:.02},.02,-.05);return v(.02,-.15,1.53,.52-.08*u,-.03+.04*u,.014)},
 21(){start(t,doors,0,'dawn');yard.visible=true;open(1);L({heading:PI,step:s*3.9},.02,.05+2.0*u);return v(.02,.3,1.12+.12*u,1.3+.12*u,0,.03)},
 22(){start(t,X.jail,0,'cell');X.bars.visible=true;B({fear:.15,doubt:.8,up:-.4,look:-.1,pitch:.08},-.22,.3,-.3);H({heading:0,yaw:PI,fear:.5},.36,.86);return v(.02,.2,1.22,1.5-.3*u,-.08+.08*u,.02)},
 23(){start(t,X.jail,0,'cell');X.bars.visible=false;reversed({fear:.4},0,.3);return v(.0,.2,.74+.05*u,.72-.05*u,0,.0)},
 24(){start(t,X.jail,.5*flash('see',5),'cell');X.bars.visible=false;const k=since('see'),g=since('end');reversed({fear:.35*(1-ease(g/.4)),anger:.0,look:0,up:0,warm:.7*ease(g/.5),blink:0,tilt:.1*ease(g/.4)},0,.3);const q=ease((k+.45)/.4);return shake(.4*pulse(k,6),0,.2,0.79+.75*q,.67-.09*q-.14*f(.5,1),0,.012)},
})
