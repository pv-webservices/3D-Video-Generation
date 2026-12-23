// भाग ७ · पहली बार रोने दो
import {T,act,infant,cradled,mood,view,now,ease,lerp,sin,cos,PI,play,fire,key,sky,scene} from './stage.js'
import * as P from './sets.js'
import {show,cut,inRoom,outside,atWell,inPit,face,above,lookDown,rowOnRope,burn} from './direct.js'
const pit=(o={})=>inPit({lamps:22,flare:.9,rope:false,...o})
const noori=(c,p,o={})=>{pit();return face('noori',c,p,o)}
const bi=(c,p,o={})=>{pit();return face('bi',c,p,{w:.54,k:.1,z:1.5,...o})}
const hole=(open=1.95)=>{show(P.hatch);P.lid.rotation.y=-open}
const fists=(c,w,k,az=0)=>{pit();const j=c.hit('tug',.1);show(P.fists,.004*sin(23*c.t)*j,0,1.45-.05*j);P.fists.rotation.set(0,.1+.05*j,0);return view(w-k*(c.k??c.u),0,-.02,1.45,az)}
const wall=(low=0,flare=1.5)=>{inPit({crowd:false,rope:false,flare});key.intensity=2.5;show(P.shades.all);P.shades.extra.visible=true;P.shades.extra.scale.setScalar(1);P.shades.extra.position.z=0;P.shades.girls.forEach((g,i)=>{g.scale.set(1+.12*low,1,1+.42*low+.02*sin(3*now()+i));g.rotation.y=(.012+.03*low)*sin(1.9*now()+i*2)});P.shades.arms.rotation.y=.2*sin(2.3*now())}
/** Down in the lower well, looking at the ledge. */
const below=(c,{baby=true,cloth=null,open=1,jaw=.3,hic=0,hands=true}={})=>{mood('deep');show(P.deep);show(P.ledge);key.color.set(0xffc79a);key.intensity=1.9;fire.position.set(-.3,.2,.6);fire.intensity=2.8;if(hands)show(P.oldHands,0,.0,.006*sin(3*c.t));if(baby)infant(0,1.02,.03+.02*hic,{open,jaw:jaw+.6*hic,nod:-.12*hic,size:.95});if(cloth!==null)show(P.shawl,.27,.7,cloth)}
/** Two sisters on their knees, side by side at last. */
const kneeling=(c,pa,pb,w,k=.1,x=0,az=0)=>{act('aapa',pa,-.21,0,{z:-.5,turn:.22});act('bi',pb,.21,.02,{z:-.5,turn:-.22});return view(w-k*(c.k??c.u),x,-.1,.99,az)}
const morning=(open=1.5)=>{mood('dawn');show(P.room);show(P.outer);show(P.sunrise);P.door.rotation.z=open}
const yard=()=>{mood('dawn');show(P.outer);show(P.sunrise)}
play({
 1:c=>noori(c,{fear:.45,anger:.8,look:.3*sin(5*c.t)},{w:.85,k:.2,z:1.44,pose:{arm:'lamp'}}),
 2:c=>{wall(c.e(.2,1.5));return view(2.9-.35*c.u,0,1,1.6+.12*c.u,.03*sin(c.t))},
 3:c=>{wall(1);return view(1.5-.3*c.u,.12,1.1,1.7+.05*c.u,.03)},
 4:c=>{wall(1);show(P.thread);const k=c.e(.3,c.d*.85);return view(1.15-.3*c.u,.2-.1*k,.9-.9*k,2.35-2.15*k,.04,.05+.3*k)},
 5:c=>{pit({crowd:false});show(P.thread);const k=c.e(.35,.9),b=c.e(1.45,2.2);show(P.floorLamp,.62-.5*k,-.2-.03*k,0);P.thread.scale.set(1,1,1);P.thread.position.set(.0+.05*b*sin(40*c.t),.9*b,.42*b);P.thread.scale.z=1-.55*b;burn(.03,-.2,.1,.9*b*(1-c.e(2.3,2.8)));return view(1.0-.2*c.u,.1,-.15,.2+.08*b,.1,.24)},
 6:c=>cut(c,c.v1+.1,c=>{pit();hole(0);act('noori',{fear:.8,up:-.8,pitch:.2},-.55,.2,{turn:.4,arm:'lamp'});act('girl',{fear:.8,up:-.8,pitch:.2},.55,.2,{turn:-.4});return view(1.8-.45*c.k,0,-.15,.85-.15*c.k,.04,.34)},c=>{pit({crowd:false});const h=c.hit('hic',.09);hole(.07*h);return view(1.12-.12*c.k,0,-.35,.06,.04,.7)}),
 7:c=>{pit();hole(1.95*c.e(.12,.6));act('noori',{say:c.say,fear:.9,up:-.7,pitch:.2},0,.12,{z:-.42,arm:'pull'});return view(1.35-.2*c.u,0,-.15,.72,.03,.2)},
 8:c=>{below(c,{open:1});return view(1.5-.55*c.u,0,.8,-.1-.02*c.u,.0,.03)},
 9:c=>{below(c,{open:1});return view(.86-.24*c.u,.08+.08*c.u,.8,-.16-.12*c.u,.1,.04)},
 10:c=>bi(c,{fear:.55,warm:.5,tear:c.e(.2,1.1),up:-.65,pitch:.1},{w:.5,k:.11}),
 11:c=>above('shadow',c,{say:c.say,grin:.55,tilt:.16*sin(5*c.t),yaw:.1*sin(7*c.t)},{w:1.05,k:.3,z:-1.82,glow:.8}),
 12:c=>bi(c,{warm:.15,tear:1,up:-.7,pitch:.09,look:.05},{w:.46,k:.09,az:.05}),
 13:c=>bi(c,{warm:.45,tear:1,up:-.1+.2*c.u,look:-.05},{w:.48,k:.1}),
 14:c=>{below(c,{cloth:.95-1.25*c.e(.2,c.d*.95)});return view(1.45-.2*c.u,.08,.8,.02,.02,.04)},
 15:c=>cut(c,.72,c=>fists(c,.44,.04,.06),c=>bi(c,{warm:.75,tear:1,fear:.35,up:-.3},{w:.5,k:.06})),
 16:c=>noori(c,{fear:.4,anger:.7,up:.1},{w:.7,k:.13,z:1.46,pose:{arm:'pull',lean:.05}}),
 17:c=>{pit();hole();const k=c.e(.0,1.0),j=c.e(c.v1-.75,c.v1-.2);act('noori',{warm:.8*k,fear:.5,up:-.55,pitch:.15},-.5,.28,{z:-.42,turn:.5});act('bi',{fear:.5,up:-.7,pitch:.16,tear:1},.5,.28,{z:-.42,turn:-.5,arm:'pull'});infant(-.13-.08*j,-.36,-.42+.86*k,{open:1,jaw:.3,tilt:-.12});if(j>.01){show(P.wrist,.2,-.36,-.34+.62*j);P.wrist.rotation.set(-.1,.12*sin(4*c.t),-.12);P.wrist.scale.setScalar(1.15)}return view(1.35-.2*c.u,0,-.2,.55,.02,.2)},
 18:c=>{pit();return rowOnRope(c,.6+.4*sin(4.6*c.s-1.2),{w:2.9,k:.45,who:['noori','girl','g2','g5','g1','g6','g3']})},
 19:c=>{pit();const k=c.e(0,.45);act('noori',{warm:.8,tear:.5,look:.4,up:-.2},-.62,.32,{z:-.45,turn:.3});act('girl',{warm:.9,look:-.4,up:-.2},.64,.34,{z:-.45,turn:-.3});return kneeling(c,{blink:1-c.e(1,1.4),fear:.3,tear:.4,tilt:.12*(1-k),look:.7},{warm:.8,tear:1,look:-.8,blink:.0},1.6+.25*(1-k),.35)},
 20:c=>{pit();act('aapa',{say:c.say,warm:.8,tear:.8,look:.45,yaw:.2,up:.05},0,0);act('bi',{warm:.6,tear:1,blink:0,look:-.8},.36,.25,{turn:-.5});return view(.56-.09*c.u,-.0,-.12,1.5,-.05)},
 21:c=>{pit();act('bi',{say:c.say,warm:.95,tear:1,look:-.45,yaw:-.2,blink:c.e(c.v1,c.v1+.25)},0,0);act('aapa',{warm:.8,tear:.8,look:.8},-.36,.25,{turn:.5});return view(.56-.09*c.u,0,-.12,1.5,.05)},
 22:c=>{pit();const k=c.e(.5,1.4);act('noori',{warm:.4,fear:.3*k,up:-.7,pitch:.18},0,0,{arm:'cradle'});cradled({open:1-k,jaw:.3+1.0*k});return view(.8-.24*c.u,-.05*c.u,-.17,1.4-.05*c.u,.03)},
 23:c=>{pit();cradled({open:.1,jaw:1.2+.2*sin(9*c.t)});act('noori',{say:c.say,fear:1,up:.1-.6*sin(5*c.t)**2,look:.3*sin(4*c.t)},0,0,{arm:'cradle'});return view(.7-.06*c.u,0,-.14,1.43,-.04)},
 24:c=>{show(P.mothers,0,3.4,-2.05);return above('dai',c,{say:c.say,warm:.95,up:-.45,tilt:.06,tear:.5},{w:1.0,k:.16,glow:1.25})},
 25:c=>cut(c,c.v1-.1,c=>{pit();cradled({open:.0,jaw:1.0+.3*c.k});act('noori',{warm:.7,tear:c.k,up:-.55,pitch:.15,fear:.3},0,0,{arm:'cradle'});return view(.78-.06*c.k,0,-.14,1.42,.03)},c=>{pit();const w=[0,.5,.92].reduce((v,a)=>v+Math.max(0,sin(PI*Math.min(1,Math.max(0,(c.s2-.1-a)/.45)))),0);infant(0,0,1.52+.008*w,{open:.05,jaw:.6+1.25*w,tilt:-.08+.05*sin(5*c.t),nod:-.09*w});return view(.41-.09*c.k,0,-.1,1.5,.04)}),
 26:c=>{atWell(0,0,false);show(P.mothers,0,.0,0);act('dai',{warm:.8,up:-.7,pitch:.15,tear:.5},-.32,.78);act('ammi',{warm:.8,up:-.7,pitch:.15,tear:1},.34,.8);burn(0,0,.5,1.9);key.intensity=2.3;key.color.set(0xffd0a0);fire.intensity=5;fire.position.set(0,-.2,1.1);return view(3.0-.75*c.u,0,.4,1.2,-.08+.12*c.u,.12)},
 27:c=>{pit({lamps:27});[['g1',-.45,.15],['g3',.45,.12],['g4',-.85,.4],['g2',.86,.42]].forEach(([id,x,y],i)=>act(id,{warm:.95,up:.8,pitch:-.18,say:.8*Math.abs(sin(6*c.t+i)),tear:.6},x,y,{arm:i%2?'raise':undefined}));act('girl',{say:c.say,warm:.9,up:.75,pitch:-.16,tear:.9},0,-.12,{arm:'raise',size:.95});return view(1.15+.75*c.u,0,-.05,1.42,.03,-.02)},
 28:c=>cut(c,c.d*.42,c=>lookDown(c,27,{w:1.45,k:.2}),c=>{const b=c.e(c.d*.5,c.d*.93);wall(.4*(1-b),1.5+1.2*b);P.shades.extra.scale.set(1-.85*b,1,1-.85*b);P.shades.extra.position.z=1.2*.85*b;P.shades.extra.rotation.y=.12*sin(30*c.t)*b;P.shades.girls.forEach(g=>g.visible=b<.55);burn(0,.9,2.1-.3*b,3.6*Math.sin(PI*Math.min(1,b*1.02))+.01);return view(2.1-.35*c.k,0,1,2.15-.35*b,.02)}),
 29:c=>{pit({crowd:false,lamps:0});show(P.ashes,0,0,0);show(P.floorLamp,-.27,.2,0);return view(.9-.36*c.u,-.02,-.0,.06,.08,.56)},
 30:c=>{morning();show(P.hearth,.0,.2,0);act('ammi',{warm:.7,up:-.55,pitch:.12,look:-.3},.3,.35);act('noori',{say:c.say,warm:.85,look:.6,yaw:.2},-.3,.4,{turn:.25});return view(1.5-.22*c.u,0,-.02,1.28,.04,.08)},
 31:c=>{morning(1.5);const k=c.e(0,.7);show(P.visitors,.03,1.75-.55*k,.012*Math.abs(sin(6*c.s))*(1-k));return view(1.3-.22*c.u,.03,.9,1.33,.03)},
 32:c=>cut(c,c.d*.45,c=>{morning();return face('ammi',c,{warm:.95,look:-.2,up:-.05,tear:.4},{w:.54,k:.08})},c=>{morning();show(P.visitors,-.02,1.35,0);act('ammi',{say:c.say,warm:1,look:-.4,up:0},.24,.1,{turn:-.25});act('noori',{warm:.9,look:.5,up:.1},-.27,.02,{turn:.3,arm:'cradle'});const a=.3;infant(-.27-.093*cos(a)+.267*sin(a),.02-.267*cos(a)-.093*sin(a),1.26,{tilt:-.6,open:1,jaw:.3,spin:a});return view(1.25-.15*c.k,-.02,0,1.38,.0)}),
 33:c=>{yard();act('bi',{warm:.8,up:-.5,pitch:.1,look:.1},0,0,{arm:'offer'});P.bitten.scale.setScalar(1);show(P.bitten,.03,-.45,1.145);P.bitten.rotation.set(.45,0,.4);return view(.98-.2*c.u,.01,-.14,1.33,.04)},
 34:c=>{yard();const k=c.e(.5,1.3);act('bi',{warm:.95,look:-.7,yaw:-.25},.25,.03,{turn:-.45,arm:'offer'});act('aapa',{warm:.95,tear:.8,look:.6,yaw:.22,up:-.1*k},-.25,0,{turn:.45,arm:'offer'});P.bitten.scale.setScalar(.8);show(P.bitten,.09-.17*k,-.42,1.15+.03*sin(PI*k));P.bitten.rotation.set(.45,0,.4);return view(1.35-.2*c.u,0,-.1,1.35,-.03)},
 35:c=>{yard();act('noori',{warm:.95,up:-.6,pitch:.16,look:-.25,tilt:-.08},0,0,{arm:'cradle'});cradled({open:1,jaw:.35});return view(.95-.17*c.u,0,-.14,1.4,.05)},
 36:c=>cut(c,c.v1-.05,c=>{yard();infant(0,0,1.52,{open:1-.55*c.k,jaw:.4+.9*c.k,tilt:-.1+.04*sin(4*c.t)});return view(.42-.09*c.k,0,-.1,1.5,.04)},c=>{yard();const l=.62+.3*Math.abs(sin(8*c.t))*(1-c.e(c.v1+1.1,c.v1+1.6));act('noori',{warm:1,gaps:true,say:l,up:-.15,look:-.1,tilt:-.07,tear:.0},0,0,{arm:'cradle'});cradled({open:.6,jaw:1.0+.3*sin(8*c.t)});return view(.92-.2*c.k,-.0,-.14,1.4,.03)}),
},()=>P.castShadows())
