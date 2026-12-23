// भाग ४ · किसने हाथ उठाया?
import {act,infant,cradled,mood,view,now,ease,sin,cos,PI,play,fire,key,GIRLS} from './stage.js'
import * as P from './sets.js'
import {show,cut,inRoom,outside,atWell,inPit,face,above} from './direct.js'
const pit=(o={})=>inPit({lamps:16,flare:.85,...o})
const noori=(c,p,o={})=>{pit();return face('noori',c,p,o)}
const withBaby=(c,p={},b={},w=.78,k=.12,az=0)=>{pit();act('noori',p,0,0,{arm:'cradle'});cradled({open:0,...b});return view(w-k*(c.k??c.u),0,-.14,1.42,az+.05*c.u,.03)}
const girl=(c,p,o={})=>{pit();return face('girl',c,p,{w:.52,k:.09,z:1.5,...o})}
const hand=(id,c,p,o={})=>{pit();return face(id,c,{fear:.4,up:.1,...p},{w:.95,k:.16,z:1.5,x:0,...o,pose:{arm:'raise'}})}
const rowsUp=n=>P.rows.children.forEach((g,i)=>{const on=i<n;g.hand.visible=on;g.lamp.visible=!on&&i<16})
play({
 1:c=>cut(c,c.d*.5,c=>{atWell(-.1,.1,false);act('shadow',{say:c.say,grin:.35,tilt:.14*sin(1.7*c.t)},.28,1.25);return view(1.5-.3*c.k,.12,1,1.34,-.08)},c=>withBaby(c,{fear:1,up:.7,look:.2,pitch:-.05},{},.7,.08,.04)),
 2:c=>above('bi',c,{say:c.say,anger:.7,fear:.35,up:-.4},{w:.95,k:.2,glow:1.15}),
 3:c=>{pit({crowd:false});show(P.grip,0,-.1,1.4);const g=c.e(.25,.6);P.grip.scale.set(1,1,1+.03*sin(6*c.t)-.05*g);return view(.36-.1*c.u,.02,-.1,1.385,.04,.05)},
 4:c=>above('bi',c,{say:c.say,anger:.35,fear:.5,look:.55-.8*c.e(.5,1.1),yaw:.3-.35*c.e(.5,1.1)},{w:.9,k:.14}),
 5:c=>noori(c,{fear:.85,up:.7,look:-.1,pitch:-.08},{w:.46,k:.06}),
 6:c=>cut(c,c.d*.45,c=>above('bi',c,{say:c.say,fear:.55,anger:.2,up:-.4},{w:.76,k:.08}),c=>{outside();act('shadow',{grin:.4+.6*c.k,tilt:.12,look:.1*sin(5*c.t)},0,.25);return view(.62-.2*c.k,0,.13,1.49,.05)}),
 7:c=>withBaby(c,{fear:.75,up:-.6,pitch:.12,look:-.35,blink:0},{jaw:.2},.8,.22,-.04),
 8:c=>cut(c,1.5,c=>{pit();infant(0,0,1.52,{tilt:-.1,open:0,jaw:.22+.05*sin(2*c.t)});return view(.4-.08*c.k,0,-.1,1.5,.05)},c=>withBaby(c,{fear:.55+.45*c.k,up:.6*c.k-.4,look:.6*c.k-.3,yaw:.2*c.k},{jaw:.2},.72,.12,.05)),
 9:c=>withBaby(c,{say:c.say,fear:1,up:.1,look:.4,yaw:.16},{jaw:.2},.6,.05,-.04),
 10:c=>{pit();act('noori',{look:-.7,yaw:-.3,fear:.6},.42,.12,{turn:-.15});const up=c.e(.75,1.25);act('girl',{fear:.4,look:.15,up:-.2+.3*up,tear:up*.4},-.18,-.1,{arm:up>.02?'raise':undefined,size:.95});return view(1.25-.22*c.u,.05,-.1,1.42,.03)},
 11:c=>hand('girl',c,{say:c.say,fear:.35,tear:.4,look:.1},{w:.86,k:.1}),
 12:c=>girl(c,{fear:.3,doubt:.2,look:-.4,up:.3,yaw:-.1,tear:.45},{w:.5,k:.06}),
 13:c=>{pit();const h=c.hit('hic',.09);act('girl',{fear:.35+.4*h,blink:.9*Math.min(1,h),tear:.6,up:.2},0,-.02,{z:.022*h,size:.95});return view(.62-.1*c.u,0,-.12,1.44,.04)},
 14:c=>girl(c,{fear:.35,warm:.15,tear:.6+.4*c.u,up:-.1,look:.05},{w:.48,k:.09,az:.05}),
 15:c=>{outside();act('shadow',{say:.35+.4*Math.abs(sin(5*c.t)),grin:.9,tilt:.3*sin(1.3*c.t),pitch:-.1},0,.25+.2*(1-c.u));return view(.85-.32*c.u,0,.15,1.49,-.08+.1*c.u)},
 16:c=>cut(c,.95,c=>{pit();act('g1',{fear:.7,look:-.3,up:.4},-.25,0);act('g5',{fear:.7,look:.3,up:.4},.27,.05);act('g4',{fear:.7,up:.5},0,.5);return view(1.12-.1*c.k,0,0,1.36)},c=>hand('g1',c,{tear:c.k*.6,look:.1},{w:.9,k:.1})),
 17:c=>{const k=Math.min(2,Math.floor(3*c.raw)),id=['g2','g5','g3'][k];return hand(id,{...c,k:3*c.raw-k},{look:[.2,-.2,.1][k],tear:.3},{w:.92,k:.07,az:[-.12,.1,-.04][k]})},
 18:c=>{pit();const n=Math.round(27*c.e(0,c.v1*.95));rowsUp(n);[['girl',-.14,-.1],['g1',-.7,.2],['g2',.36,.05],['g4',.86,.35],['g6',-1.08,.55]].forEach(([id,x,y])=>act(id,{fear:.4,up:.35,tear:.4},x,y,{arm:'raise'}));return view(1.6+1.25*c.u,.05,.2,1.42,.04,.06)},
 19:c=>noori(c,{fear:.55,look:.7-1.3*c.e(.1,1.2),yaw:.25-.45*c.e(.1,1.2),up:.1},{w:.5,k:.06}),
 20:c=>cut(c,1.55,c=>{mood('deep');show(P.up);return view(1.75-.45*c.k,0,2.9,0,0,0,.09*c.k)},c=>withBaby(c,{fear:1,up:.75,look:.1,pitch:-.08},{jaw:.2},.68,.1,.03)),
 21:c=>noori(c,{fear:.95,look:.5*sin(3*c.t),up:.3},{w:.46,k:.05,az:-.05}),
 22:c=>{pit();rowsUp(0);[['girl',-.05,-.1],['g1',-.6,.2],['g3',.5,.1],['g5',.95,.45]].forEach(([id,x,y],i)=>act(id,{fear:.6,look:.7*sin(2.4*c.t+i*2),up:.2},x,y));return view(2.4-.35*c.u,.1,.2,1.32,-.08+.12*c.u,.06)},
 23:c=>girl(c,{fear:.85,up:.1+.85*c.e(.4,1),pitch:-.18*c.e(.4,1),look:-.1},{w:.5,k:.08}),
 24:c=>above('bi',c,{fear:.25,tear:.3*c.u,up:-.5,look:-.1},{w:1.4,k:.36,arm:'raise',z:-1.95}),
 25:c=>noori(c,{fear:.5,doubt:.4,up:.7,pitch:-.1,warm:.15,look:-.05},{w:.48,k:.08}),
 26:c=>above('bi',c,{fear:.2,yaw:.26*sin(5.2*c.s)*c.e(.2,.5)*(1-c.e(c.v1,c.v1+.3)),up:-.6,tear:.5,blink:c.e(c.v1,c.v1+.25)},{w:.95,k:.12}),
 27:c=>above('bi',c,{say:c.say,fear:.3+.25*c.u,up:-.25,tear:.5+.5*c.e(.2,1.8),look:.05},{w:.82,k:.24,glow:1.1}),
})
