// भाग ६ · दीवार पर कौन है?
import {act,infant,cradled,mood,view,now,ease,lerp,sin,cos,PI,play,fire,key,sky,people} from './stage.js'
import * as P from './sets.js'
import {show,cut,inRoom,outside,atWell,inPit,face,above,burn} from './direct.js'
const pit=(o={})=>inPit({lamps:22,flare:.85,rope:false,...o})
const noori=(c,p,o={})=>{pit();return face('noori',c,p,o)}
const bi=(c,p,o={})=>{pit();return face('bi',c,p,{w:.54,k:.1,z:1.5,...o})}
const girl=(c,p,o={})=>{pit();return face('girl',c,p,{w:.52,k:.09,z:1.5,...o})}
const hole=()=>{show(P.hatch);P.lid.rotation.y=-1.95}
/** Her back is to us and Badi Bi looks over her shoulder. head turns only the face round. */
const embraceFromBehind=(c,head,p={},w=1.0,k=.12)=>{act('bi',{blink:head>.3?0:1,warm:.4,tear:.8,fear:.6*head,...p.bi},.2,.3,{z:.06});act('back',{yaw:PI*head,blink:0,anger:.5,up:.1,...p.aapa},-.03,-.05,{turn:PI});return view(w-k*(c.k??c.u),.02,-.1,1.43,.04)}
/** The mimic hangs head down from the rim of the pit. top is where her feet hold on. */
const hang=(c,p={},top=3.75,x=0,y=.55)=>act('shadow',{grin:.5,...p},x+.02*sin(3*c.t),y,{z:top,flip:PI,turn:.05*sin(2*c.t)})
const wall=(extra=true)=>{inPit({crowd:false,rope:false,flare:1.5});key.intensity=2.5;show(P.shades.all);P.shades.extra.visible=extra;P.shades.girls.forEach((g,i)=>{g.scale.set(1,1,1);g.rotation.y=.012*sin(1.7*now()+i*2)});P.shades.arms.rotation.y=.2*sin(2.3*now())}
play({
 1:c=>cut(c,.95,c=>{pit({crowd:false});hole();show(P.downRope,.02*sin(30*c.t)*c.hit('tug',.1),0,-.06*c.hit('tug',.1));return view(1.15-.2*c.k,0,-.35,.1,.04,.68)},c=>noori(c,{fear:.95,up:-.75+.95*c.e(1.5,2.1),pitch:.1*(1-c.e(1.5,2.1)),look:.2},{w:.52,k:.12})),
 2:c=>noori(c,{fear:.9,look:.55,yaw:.15},{w:.44,k:.05,az:-.05}),
 3:c=>{pit();return embraceFromBehind(c,0,{},1.15,.2)},
 4:c=>{pit();const q=c.e(.5,1.15);return embraceFromBehind(c,q,{aapa:{fear:.0,warm:.75*c.e(1.5,2.1),look:.0}},.95,.42)},
 5:c=>girl(c,{fear:.95,up:-.9*c.e(.8,1.3),pitch:.1*c.e(.8,1.3),look:.15},{w:.52,k:.08}),
 6:c=>{pit({crowd:false});show(P.feet,0,0,0);const k=c.e(.0,.75);act('aapa',{warm:.7,look:0,up:.05,blink:0},0,0,{z:.21});return view(1.05-.35*c.u,.02*k,.05*k,lerp(1.62,.13,k),.75*k,.05+.36*k)},
 7:c=>bi(c,{fear:.3+.6*c.u,tear:.7,up:-.45*c.u,look:-.25,warm:.3*(1-c.u)},{w:.52,k:.1}),
 8:c=>{pit({crowd:false});hole();const t=c.v1-.45,k=c.s-t,after=Math.max(0,k);show(P.cutTop,.05*sin(9*after)*Math.exp(-2*after),-.35,.62+.25*c.e(t,t+.25));show(P.cutLow,0,-.35,.62-3.2*after*after);const a=c.e(t-.35,t+.12);show(P.sickle,.75-1.15*a,-.42,.68-.12*a);P.sickle.rotation.set(.2,.5-1.1*a,0);return view(1.15-.1*c.u,.02,-.35,.62,.05,.22)},
 9:c=>{pit();const k=c.e(.15,.6);if(k<.55)act('aapa',{fear:0,anger:1,say:.9,up:.3},.05,.1+.4*k,{z:2.6*k,lean:-.3*k});else hang(c,{grin:.8,yaw:.5*sin(7*c.t)*(1-c.e(1.1,1.7))},3.75+.5*(1-c.e(.5,.95)));act('noori',{fear:1,up:.9,pitch:-.25},-.55,-.2);act('g3',{fear:1,up:.9,pitch:-.25},.55,-.1);return view(2.5-.3*c.u,0,.2,1.35+.45*c.e(.2,.9),.05,-.16)},
 10:c=>{pit();hang(c,{say:c.say,grin:.45,tilt:.2*sin(1.3*c.t),look:.1},3.55,0,.3);return view(.95-.35*c.u,0,.18,2.0,.06*sin(c.t),-.1)},
 11:c=>cut(c,c.d*.5,c=>noori(c,{fear:1,up:.85,pitch:-.13},{w:.46,k:.04}),c=>{pit();hang(c,{grin:.6+.4*c.k,say:.1},3.55,0,.3);return view(.42-.16*c.k,0,.18,1.99+.05*c.k,-.04,-.05)}),
 12:c=>bi(c,{anger:.95,up:.55,pitch:-.08},{w:.78,k:.12,z:1.44,pose:{arm:'lamp'}}),
 13:c=>{pit({lamps:27,flare:.9+.7*c.e(.3,1.3),raise:i=>c.e(.25+.02*i,.8+.02*i)});const k=c.e(.25,.95);[['girl',0,-.1],['noori',-.5,.05],['g2',.5,.1],['g1',-.95,.3],['g4',.92,.35]].forEach(([id,x,y])=>act(id,{anger:.6,fear:.2,up:.8,pitch:-.14,say:.3},x,y,{arm:'lamp'}));burn(0,.4,2.4+.1*k,3.4*k);return view(2.75-.35*c.u,0,.2,1.5+.15*k,-.05,-.06)},
 14:c=>{pit({lamps:27,flare:1.7,raise:1});const f=c.e(c.v1-.45,c.v1+.02),z=3.65-1.95*f*f;hang(c,{say:.8+.2*sin(30*c.t),grin:1,yaw:.5*sin(17*c.t)*(1-f),tilt:.3*sin(13*c.t)},z-.0,.0,.3);burn(0,.45,z-1.2,2.4+.5*sin(21*c.t)+3*c.e(c.v1-.1,c.v1+.05));return view(1.75-.2*c.u,0,.2,1.95-1.15*f,.05,-.05+.1*f)},
 15:c=>{pit({crowd:false});show(P.hairs,0,-.1,0);return view(1.05-.35*c.u,0,-.1,.05,.1,.6)},
 16:c=>cut(c,.4,c=>{pit({crowd:false});hole();return view(1.2,0,-.35,.06,.03,.66)},c=>{mood('deep');show(P.deep);fire.position.set(.2,1.6,.3);fire.intensity=1.5;act('aapa',{say:c.say,fear:.7,up:.6,pitch:-.12,tear:.5},0,2.45,{z:-1.7});return view(1.3-.22*c.k,0,2.3,-.22,0)}),
 17:c=>bi(c,{fear:.7,anger:.5,look:.6*sin(4*c.t)},{w:.52,k:.07}),
 18:c=>{pit();const ids=['g4','g1','g5'],k=c.s<c.v0+.55?0:c.s<c.v0+1.15?1:c.s<c.v0+1.8?2:3;if(k<3)return face(ids[k],{...c,k:.5},{fear:.45,up:.1,blink:0,look:[.3,-.2,0][k]},{w:.6,k:.03,z:1.5});[['girl',0,-.1],['g2',-.45,.1],['g3',.45,.08],['g6',-.88,.35],['g4',.88,.35]].forEach(([id,x,y])=>act(id,{fear:.2,warm:.3,look:.4*sin(2*c.t+x*3)},x,y,{arm:'lamp'}));return view(1.9-.2*c.u,0,.1,1.35,.04,.04)},
 19:c=>girl(c,{fear:.55+.4*c.e(1.4,2.2),look:.75*c.e(1.5,2),yaw:.28*c.e(1.5,2),up:.15},{w:.5,k:.1}),
 20:c=>{wall();return view(2.9-1.0*c.u,.06,1.0,1.5+.2*c.u,.03)},
 21:c=>{wall();return view(1.6-.35*c.u,.12,1.1,1.68+.05*c.u,-.03)},
 22:c=>{pit();show(P.wrap,0,.04,.0);const d=c.e(.35,1.1);act('noori',{fear:.6+.4*d,up:.1-1.0*d,pitch:.2*d,blink:0},0,0,{arm:'cradle'});return view(.6-.05*c.u,0,-.12,1.53,.04)},
 23:c=>cut(c,c.v1+.55,c=>{pit();show(P.wrap,0,.04,0);act('noori',{fear:1,up:-.8,pitch:.2},0,0,{arm:'cradle'});return view(.95-.38*c.k,0,-.2,1.2-.05*c.k,.03,.14)},c=>{wall();return view(1.35-.2*c.k,.14,1.1,1.82,.02)}),
},()=>P.castShadows())
