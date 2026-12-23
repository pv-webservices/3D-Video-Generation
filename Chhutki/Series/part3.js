// भाग ३ · मेरी आवाज़ दरवाज़े पर
import {act,infant,cradled,mood,view,now,ease,sin,cos,PI,play,fire,key,people} from './stage.js'
import * as P from './sets.js'
import {show,cut,inRoom,outside,atWell,doorstep,inPit,face,above} from './direct.js'
const noori=(c,p,o={})=>{inPit({lamps:9,flare:.8});return face('noori',c,p,o)}
const withBaby=(c,p={},b={},w=.78,k=.12,az=0)=>{inPit({lamps:9,flare:.85});act('noori',p,0,0,{arm:'cradle'});cradled({open:0,...b});return view(w-k*(c.k??c.u),0,-.14,1.42,az+.05*c.u,.03)}
const kid=(c,p,o={})=>{inPit({lamps:14,flare:.85});return face('girl',c,p,{w:.52,k:.09,z:1.5,...o})}
/** The mimic, back to us, at Ammi's door. */
const caller=(c,p={},turn=PI,y=.52)=>act('shadow',{grin:.2,...p},.02,y,{turn,lean:.02*sin(2*c.t)})
play({
 1:c=>cut(c,c.d*.5,c=>{inPit({lamps:9});act('noori',{up:-.7,pitch:.2,warm:.5},0,0,{arm:'cradle'});cradled({open:.35*(1-c.k)});return view(2.5-.8*c.k,0,.1,1.25,.12,.08)},c=>withBaby(c,{up:-.8,pitch:.2,warm:.6,tilt:-.05+.03*sin(2*c.t)},{},.86,.12,.05)),
 2:c=>cut(c,c.v1+.08,c=>{doorstep();return view(1.9-.35*c.k,0,1,1.35,.05)},c=>{doorstep();P.door.rotation.z=.028*c.hit('knock',.07);return view(1.1-.12*c.k,0,1.05,1.42,.03)}),
 3:c=>{doorstep();P.door.rotation.z=.01;caller(c,{yaw:.12*sin(2.4*c.t),tilt:.22*c.e(.4,c.d),pitch:-.05-.06*c.say});return view(1.5-.55*c.u,0,.5,1.4,-.12+.1*c.u)},
 4:c=>noori(c,{fear:1,blink:c.s<.7?undefined:0,look:.2,up:.45,say:.1},{w:.52,k:.17}),
 5:c=>withBaby(c,{say:.75*c.say,fear:.9,up:.55,look:.35,tilt:.05},{open:.0},.66,.08,-.05),
 6:c=>kid(c,{fear:.8,doubt:.3,look:-.35,yaw:-.12,up:.1},{w:.5,k:.12,az:.06}),
 7:c=>{inPit({lamps:27});const k=c.e(1.2,1.5);[['girl',0,-.15,0],['g1',-.5,.15,.18],['g2',.52,.18,-.18]].forEach(([id,x,y,turn],i)=>act(id,{pitch:.14,up:-.7,look:-.1,warm:.2},x,y,{arm:'offer',turn}));show(P.bitten,.03-.0*k,-.57,1.085);P.bitten.rotation.set(.35,0,.3);return view(1.25-.32*c.u,.03,-.1,1.28,.02,.12)},
 8:c=>{inPit({crowd:false});show(P.crumbs,0,0,0);show(P.bitten,.02,-.01,.29+.4*(1-c.e(.1,.7)));P.bitten.rotation.set(.5*(1-c.k),.3,c.t*2*(1-c.e(.1,.7)));P.bitten.scale.setScalar(.55);return view(.86-.1*c.u,0,0,.24,.1,.62)},
 9:c=>{inPit({lamps:14});P.bitten.scale.setScalar(1);show(P.crumbs,-.3,-.35,.72);act('noori',{say:c.say,doubt:.85,look:-.45,up:-.6,pitch:.1,yaw:-.1});return view(.92-.08*c.u,-.05,-.12,1.36,.05,.05)},
 10:c=>kid(c,{doubt:.7,look:.3*sin(2*c.t),tilt:.12*c.e(.2,.7),warm:.2}),
 11:c=>noori(c,{fear:.8,doubt:.7,look:.45,yaw:.15,gaps:true},{w:.48,k:.07,az:-.06}),
 12:c=>kid(c,{warm:.45,look:-.2,pitch:.04+.07*sin(4*c.s)*(c.s<1),up:.05},{w:.5,k:.13}),
 13:c=>cut(c,c.d*.5,c=>above('bi',c,{anger:.4,up:-.4,look:.4*sin(1.5*c.t)},{w:1.7,k:.3}),c=>{inPit();act('girl',{warm:.5,up:.8,pitch:-.18},-.1,-.1,{arm:'lamp'});act('noori',{up:.8,pitch:-.18,fear:.25,look:-.1},.42,.1);act('g4',{up:.8,pitch:-.18,warm:.4},-.6,.25,{arm:'lamp',turn:.2});return view(1.5+.25*c.k,0,.1,1.3,-.06,-.02)}),
 14:c=>above('bi',c,{say:c.say,anger:.85,up:-.35,look:-.1},{w:1.05,k:.3,glow:1.15}),
 15:c=>cut(c,c.d*.45,c=>noori(c,{up:.75,fear:.7,pitch:-.1,look:.15},{w:.5,k:.06}),c=>{inRoom();show(P.empty,0,0,1.41);P.empty.rotation.set(-.2,.12*sin(3*c.t),-.074);P.dropped.forEach((f,i)=>{f.visible=true;f.position.set((i-.5)*.036,-.033,.054);f.rotation.y=i?-.57:.45});return view(.24-.02*c.k,0,0,1.46,.04,.06)}),
 16:c=>cut(c,c.d*.55,c=>above('bi',c,{say:c.say,anger:.55,fear:.2,look:.2},{w:.85,k:.1}),c=>{inRoom();P.dropped.forEach(f=>f.visible=false);show(P.empty,0,0,1.41);P.empty.rotation.set(-.2,.1*sin(5*c.t),-.074+.05*sin(3*c.t));return view(.21-.035*c.k,0,0,1.46,.04,.06)}),
 17:c=>cut(c,c.v0+(c.v1-c.v0)*.5,c=>{outside();show(P.thief,0,0,1.41);P.thief.rotation.set(-.2,.17*sin(2*c.t),-.074);P.stolen.forEach((f,i)=>{f.position.set((i-.5)*.036,-.033,.054+.004*sin(3*c.t+i));f.rotation.y=i?-.57:.45});return view(.23-.045*c.k,0,0,1.44,.05,.07)},c=>above('bi',c,{say:c.say,anger:.3,fear:.65,up:-.3},{w:.82,k:.14})),
 18:c=>{doorstep();const o=P.door.rotation;o.z=.03*c.hit('knock',.08);act('shadow',{say:c.say,grin:.35+.5*c.e(c.v1,c.d),look:.1*sin(3*c.t),tilt:.16,yaw:-.1},.02,.35);return view(.78-.3*c.u,0,.22,1.5,.08*sin(c.t))},
 19:c=>withBaby(c,{say:c.say,fear:.35,up:.5,look:.2,anger:.2},{},.7,.1,.04),
 20:c=>{doorstep();return view(1.55-.45*c.u,0,.9,1.3,-.06+.08*c.u)},
 21:c=>cut(c,c.d*.45,c=>above('bi',c,{fear:c.e(.3,.7),look:-.2+.9*c.e(.35,.6),yaw:.5*c.e(.4,.7),up:.1},{w:.95,k:.12}),c=>{atWell(-.15,.2,false);act('shadow',{grin:.1},.32,2.05-.25*c.k,{});return view(1.9-.35*c.k,.1,1,1.2,-.05)}),
 22:c=>cut(c,c.d*.5,c=>{atWell(-.1,.1,false);act('shadow',{say:c.say,grin:.3,tilt:.1*sin(2*c.t)},.3,1.35);return view(1.25-.2*c.k,.14,1,1.38,-.06)},c=>{outside();act('shadow',{say:c.say,grin:.55,tilt:-.14,look:-.1},0,.2);return view(.6-.14*c.k,0,.1,1.5,.06)}),
 23:c=>cut(c,c.v0+.55,c=>withBaby(c,{fear:1,up:-.7,pitch:.14,look:-.2},{},.6,.04),c=>{inPit({lamps:9});infant(0,0,1.52,{tilt:-.08,open:c.e(c.v1-.4,c.v1-.22),jaw:.3});return view(.42-.13*c.k,0,-.1,1.5,.05)}),
})
