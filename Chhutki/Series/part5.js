// भाग ५ · रस्सी के तीन झटके
import {act,infant,cradled,mood,view,now,ease,lerp,sin,cos,PI,play,fire,key,sky} from './stage.js'
import * as P from './sets.js'
import {show,cut,inRoom,outside,atWell,inPit,face,above,rowOnRope,hug} from './direct.js'
const pit=(o={})=>inPit({lamps:22,flare:.85,rope:false,...o})
const noori=(c,p,o={})=>{pit();return face('noori',c,p,o)}
const bi=(c,p,o={})=>{pit();return face('bi',c,p,{w:.54,k:.1,z:1.5,...o})}
const hole=(open=1.95)=>{show(P.hatch);P.lid.rotation.y=-open}
/** Hands on the rope. Each tug jerks it down. */
const rope=(c,w=.46,k=.07,az=-.1)=>{pit();const j=c.hit('tug',.1);show(P.fists,.004*sin(23*c.t)*j,0,1.45-.05*j);P.fists.rotation.set(0,.1+.05*j,0);return view(w-k*(c.k??c.u),0,-.02,1.45,az)}
const sisters=(c,pa={},pb={},w=.95,k=.15,az=0)=>{act('aapa',{blink:.0,...pa},-.16,.02,{turn:.95});act('bi',{blink:1,tear:1,warm:.6,tilt:-.12,...pb},.17,.05,{turn:-.95});return view(w-k*(c.k??c.u),0,-.05,1.43,az)}
play({
 1:c=>cut(c,1.15,c=>{atWell(0,0,false);show(P.pool);P.ripples.forEach((q,i)=>{const k=(c.t*.6+i/3)%1;q.scale.setScalar(.3+2.6*k)});return view(1.55-.15*c.k,0,0,.66,.2,.6)},c=>above('bi',c,{say:c.say,up:-.2,look:.4,tear:.3},{w:.86,k:.12})),
 2:c=>noori(c,{fear:.45,doubt:.6,up:.6,pitch:-.07},{w:.5,k:.08}),
 3:c=>cut(c,1.15,c=>above('bi',c,{say:c.say,tear:.6,up:-.3,warm:.3},{w:.8,k:.08}),c=>{atWell(0,0,false);show(P.pool);const q=c.e(1.2,c.v1+.12);act('ya',{fear:.8,up:-.5},0,0,{z:2.1-2.9*q*q,lean:.1});P.ripples.forEach((r,i)=>r.scale.setScalar(.4+(c.s>c.v1+.1?4*(c.s-c.v1-.1)+i*.7:.2)));return view(2.7-.5*c.k,0,0,1.25,.12,.22)}),
 4:c=>{mood('water');show(P.deepWater,0,0,.35*now()%.6);const k=c.e(.3,c.d*.62),sink=c.e(c.d*.55,c.d);act('yb',{fear:.9,up:.2,blink:0,say:.4},.02,.1,{z:1.0+1.25*k,lean:-.05,turn:.1*sin(2*c.t)});act('ya',{warm:.5*k,up:.8,pitch:-.2,fear:.3},0,-.05,{arm:'raise',z:-.05-.75*sink,turn:.08*sin(1.5*c.t)});return view(2.05-.45*c.u,.05,0,1.5-.42*sink+.12*k,.06)},
 5:c=>noori(c,{doubt:.8,fear:.35,up:.1-.9*c.e(.5,1.1),pitch:.13*c.e(.5,1.1),look:.2},{w:.5,k:.06}),
 6:c=>{pit();const o=c.e(c.v0+1.5,c.v1+.35);hole(1.95*o);act('bi',{up:-.8,pitch:.2,anger:.25},.62,-.02,{turn:-.5,arm:'pull',lean:.16+.05*sin(5*c.t)*o*(1-o)});act('noori',{up:-.7,pitch:.15,fear:.5},-.62,.2,{turn:.45});return view(2.0-.4*c.u,.02,-.1,.86,-.05,.36)},
 7:c=>{pit({crowd:false});hole();show(P.downRope,0,.0,0);return view(1.35-.95*c.u,0,-.35,.05,.06,.9)},
 8:c=>cut(c,c.d*.48,c=>bi(c,{fear:.2,tear:.35,up:-.3,look:-.2},{w:.55,k:.07}),c=>{pit();hole();show(P.potli,0,-.35,.95-1.35*c.k);act('bi',{say:c.say,up:-.8,pitch:.18},.0,.12,{arm:'pull'});return view(1.75-.3*c.k,0,-.1,1.02,.1,.2)}),
 9:c=>{pit();show(P.crumbs,.28,-.32,.7);act('girl',{say:c.say,fear:.35,up:-.5,look:.35,doubt:.3},-.08,0,{size:.95});return view(.95-.12*c.u,.05,-.12,1.3,.04)},
 10:c=>cut(c,.62,c=>rope(c,.44,.03),c=>bi(c,{anger:.25,up:-.1},{w:.5,k:.08})),
 11:c=>cut(c,.85,c=>rope(c,.42,.04,.1),c=>bi(c,{anger:.2,warm:.25,tear:.4,up:.1},{w:.46,k:.07,az:.05})),
 12:c=>noori(c,{fear:.6,doubt:.3,look:.2},{w:.44,k:.05}),
 13:c=>cut(c,.95,c=>rope(c,.4,.06),c=>bi(c,{anger:.75,fear:.2,up:-.05},{w:.46,k:.13,az:-.05})),
 14:c=>{mood('well',.6);show(P.pit);hole();show(P.downRope);act('bi',{up:-.7,pitch:.17,tear:.4,blink:c.e(1.4,1.7)*(1-c.e(2.2,2.5))},.02,.25,{z:-.52});return view(2.5-.75*c.u,0,.1,.95,.16-.12*c.u,.17)},
 15:c=>cut(c,c.d*.5,c=>{pit();hole();show(P.potli,0,-.35,.55-1.0*c.k);return view(1.15-.15*c.k,0,-.35,.2,-.05,.62)},c=>rope(c,.46,.08)),
 16:c=>cut(c,c.v1-.28,c=>bi(c,{fear:.45+.4*c.k,up:-.55,look:.1},{w:.48,k:.09}),c=>rope(c,.36,.04,.08)),
 17:c=>bi(c,{fear:.75,warm:.3,tear:c.e(.1,1),up:-.4},{w:.44,k:.07}),
 18:c=>bi(c,{fear:.9,look:.5*sin(6*c.t),anger:.2,tear:1},{w:.62,k:.1,az:.06,pose:{arm:'pull',lean:.05}}),
 19:c=>{pit({crowd:true});return rowOnRope(c,.5+.5*sin(4.2*c.s-1.2))},
 20:c=>{pit();hole();const k=c.e(.4,c.v1+.1);act('aapa',{up:-.4+.5*c.e(1.6,2.2),pitch:.42*(1-c.e(1.5,2.3)),blink:1-c.e(1.7,2)},0,-.35,{z:-1.88+1.12*k});show(P.downRope,.0,.3,0);return view(1.45-.4*c.u,0,-.3,.28+.35*k,.04,.5-.28*c.u)},
 21:c=>{pit();return face('aapa',c,{warm:.4,tear:.35,up:.05,look:.1,tilt:.09},{w:.52,k:.12,z:1.5})},
 22:c=>bi(c,{fear:.55,warm:.7,tear:1,look:-.1},{w:.46,k:.06}),
 23:c=>{pit();return sisters(c,{warm:.7,tear:.5},{},1.25,.35,-.05)},
 24:c=>cut(c,c.d*.55,c=>noori(c,{warm:.6*(1-c.k),up:-.2,look:.4-.4*c.k,fear:.3*c.k},{w:.55,k:.05}),c=>rope(c,.46,.08)),
 25:c=>rope(c,.42,.05),
 26:c=>cut(c,.42,c=>rope(c,.36,.03,.08),c=>noori(c,{fear:1,up:-.7,pitch:.08},{w:.44,k:.09})),
 27:c=>cut(c,.5,c=>rope(c,.31,.03,-.12),c=>{pit();act('bi',{blink:1,tear:1,warm:.7,tilt:-.1},.17,.14,{turn:-1.2});const g=c.e(1.1,1.9);act('aapa',{warm:.9*g,look:1.1-1.15*g,up:.05,yaw:-.62*g,blink:0,anger:.55*g},-.14,-.05,{turn:.75});return view(.9-.36*c.k,-.1-.03*c.k,-.1,1.5,0)}),
})
