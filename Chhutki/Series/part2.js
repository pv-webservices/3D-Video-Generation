// भाग २ · अट्ठाईसवीं रोटी
import {act,infant,cradled,mood,view,now,ease,lerp,sin,cos,PI,play,fire,key,sky} from './stage.js'
import * as P from './sets.js'
import {show,cut,inRoom,outside,atWell,inPit,face,above,lookDown,hug} from './direct.js'
const inBucket=(x,y,z,p={})=>{show(P.bucket,x,y,z);infant(x,y-.02,z+.4,{open:1,jaw:.3,size:.92,...p})}
const night=(id,c,p,o={})=>{atWell(.15,1.75);return face(id,c,p,o)}
const mum={fear:.12,warm:.5}
play({
 1:c=>cut(c,1.5,c=>{atWell(0,1.6,false);inBucket(0,0,1.0,{open:c.e(.2,.6),tilt:.06*sin(3*c.t)});return view(.74-.1*c.k,0,-.1,1.36,.06)},
  c=>{atWell(0,0,false);act('ammi',{pitch:.2,look:.3,up:-.7,fear:.4},-.36,.62,{arm:'pull',turn:.12});inBucket(.08,.05,1.02-.05*c.k);return view(1.75-.3*c.k,-.08,0,1.2,.1,.14)}),
 2:c=>{atWell(0,0,false);inBucket(0,0,.92-1.5*c.e(0,c.d),{tilt:.05*sin(4*c.t),jaw:.6});return view(1.5-.35*c.u,0,0,.72,.18,.62)},
 3:c=>night('noori',c,{fear:1,up:.3,look:-.2,tilt:.05*sin(9*c.t)},{w:.5,k:.13}),
 4:c=>{mood('night');show(P.outer);const g=c.e(.25,.45);show(P.fists,.5*(1-g),0,1.45+.012*sin(20*c.t)*(1-g));P.fists.rotation.set(0,.12,0);return view(.52-.09*c.u,0,-.02,1.45,-.1)},
 5:c=>cut(c,c.d*.52,c=>night('noori',c,{fear:.8,tear:c.e(.2,1.6),look:-.4,yaw:-.2,tilt:-.05},{w:.46,k:.05}),
  c=>{atWell(0,0,false);act('noori',{say:c.say,fear:.9,look:.6,yaw:.35,tear:1},-.42,.7,{arm:'pull',turn:.35});act('ammi',{look:-.6,yaw:-.3,fear:.25},.42,.78,{turn:-.3});inBucket(0,0,.44);return view(1.5-.2*c.k,0,.3,1.28,0,.1)}),
 6:c=>night('ammi',c,{...mum,look:-.35*c.e(0,1),tilt:-.07,up:-.2},{w:.5,k:.1,az:-.08}),
 7:c=>cut(c,c.d*.45,c=>{inRoom();show(P.rotis,0,0,1.2);return view(.62-.08*c.k,0,0,1.37,.1,.36)},
  c=>night('noori',c,{doubt:.9,fear:.35,look:.2,tilt:.06},{w:.44,k:.04})),
 8:c=>cut(c,c.d*.5,c=>night('ammi',c,{...mum,up:-.1,doubt:.5},{w:.42,k:.05,az:.06}),c=>{outside();return view(3.4-.3*c.k,-.5+1*c.k,1.6,1.1,-.1+.2*c.k,.02)}),
 9:c=>cut(c,c.d*.4,c=>{outside();return view(2.6-.2*c.k,.8-.6*c.k,1.9,.9,.12,.04)},c=>night('noori',c,{doubt:.8,look:-.5+1*c.k,up:.2,fear:.3+.3*c.k},{w:.44,k:.07})),
 10:c=>{atWell(0,0);act('ammi',{say:c.say,pitch:.22,up:-.8,look:.1,warm:.4},-.3,.68);act('noori',{pitch:.12*c.u,up:-.6,look:-.2,fear:.6},.34,.72,{turn:-.12});return view(1.36-.2*c.u,0,.4,1.36,0,.16)},
 11:c=>lookDown(c,c.e(1.5,1.9),{w:1.5,k:.2}),
 12:c=>lookDown(c,1+c.e(.2,.35)+25*Math.pow(c.e(.75,c.v1+.1),1.5),{w:1.4,k:-.2}),
 13:c=>{inPit();act('girl',{warm:.8,up:.5,pitch:-.12},.0,-.2,{arm:'lamp'});act('g2',{warm:.6,up:.4},-.62,.15,{arm:'lamp',turn:.2});act('g3',{warm:.7,up:.5},.6,.1,{arm:'lamp',turn:-.2});return view(3.1-.95*c.u,0,.2,1.42-.12*c.u,.05,.08)},
 14:c=>{inPit();act('g1',{warm:1,up:.4,look:.4,say:.3*c.say},-.42,.25,{turn:.2,arm:'lamp'});act('g4',{warm:1,up:.4,look:-.4,say:.3*c.say},.42,.3,{turn:-.2,arm:'lamp'});return face('girl',c,{warm:.9,up:.55,pitch:-.1,fear:.25},{w:.8,k:.18,z:1.44,pose:{arm:'lamp'}})},
 15:c=>night('ammi',c,{...mum,fear:.3,look:.35,yaw:.14,tear:c.e(1,3)},{w:.48,k:.09,az:.05}),
 16:c=>cut(c,c.d*.48,c=>{inRoom();show(P.outer);act('dai',{warm:.8,up:-.5,pitch:.1,look:-.2});infant(.02,-.33,1.16,{tilt:-.5,open:0});return view(.78-.08*c.k,0,-.14,1.4,-.06)},
  c=>{inRoom();show(P.rotis,.02,-.42,1.06);act('ammi',{say:c.say,...mum,warm:.8,look:.1,up:-.1});return view(.82-.1*c.k,0,-.14,1.37,.06,.09)}),
 17:c=>{inPit({rope:false});const g=c.e(.3,1.1);show(P.bucket,.52,.05,.02+.0*g);act('girl',{warm:.9,up:-.8,pitch:.2,look:-.3},0,0,{arm:'cradle'});cradled({open:.9,jaw:.2,back:-.03},0,0,.95);act('g1',{warm:.9,look:.5,up:-.4,pitch:.12},-.5,.22,{turn:.35});act('g5',{warm:.8,look:-.5,up:-.4,pitch:.12},.52,.3,{turn:-.35});return view(1.35-.35*c.u,0,-.1,1.22,.08,.1)},
 18:c=>{inPit();cradled({open:1,jaw:.25},0,0,.95);return face('girl',c,{warm:.8,up:-.1+.4*c.u,look:.1},{w:.7,k:.1,z:1.38,pose:{arm:'cradle'}})},
 19:c=>above('noori',c,{warm:.7,fear:.3,say:c.say,up:-.5,tear:.8},{w:1.25,k:.25,glow:1.1}),
 20:c=>{inPit();cradled({open:1,jaw:.2},0,-.1,.95);act('girl',{say:c.say,warm:1,up:.25,look:.1},0,-.1,{arm:'cradle'});[['g1',-.42,.12,.25],['g3',.42,.1,-.25],['g5',-.72,.5,.3],['g6',.74,.5,-.3],['g2',.18,.62,0]].forEach(([id,x,y,turn],i)=>act(id,{warm:.9*c.e(.4+.2*i,1.2+.2*i),up:.2,look:-x},x,y,{turn,arm:'lamp'}));return view(1.5+.35*c.u,0,.1,1.28,-.08,.06)},
 21:c=>{outside();const k=c.e(0,c.d*1.05);act('dai',{fear:.9,say:.35+.2*sin(9*c.t),look:.1},.45*(1-k)-.02,2.1-1.9*k,{z:.03*Math.abs(sin(c.t*8)),lean:.05,turn:-.1*(1-k)});return view(1.5-.55*k,.1*(1-k),.5*(1-k),1.32,.12*(1-k))},
 22:c=>night('dai',c,{fear:.75,look:-.4+.3*sin(2*c.t),yaw:-.12,doubt:.5},{w:.5,k:.1,az:.07}),
 23:c=>night('noori',c,{fear:1,gaps:true,say:.12+.75*c.e(.5,1.2),up:-.15,look:.1},{w:.44,k:.19,z:1.49}),
 24:c=>night('ammi',c,{fear:.35,warm:.35,tear:c.e(.3,2),look:.2*c.e(1,2),up:-.35},{w:.46,k:.06,az:-.05}),
 25:c=>night('noori',c,{warm:.55,doubt:.7,fear:.2,look:-.3,yaw:-.1,tilt:.09},{w:.48,k:.07,az:.05}),
 26:c=>{atWell(.2,1.8);return hug('noori','ammi',c,{fear:.55-.3*c.u,doubt:.6,look:.3},{blink:c.e(.2,.8),warm:.5},{w:.95,k:.18})},
 27:c=>{atWell(.2,1.8);return hug('noori','ammi',c,{fear:.4+.5*c.e(c.v1,c.d),look:.25,up:.2},{say:c.say,warm:.3,up:-.5,look:-.5,tear:.9},{w:.7,k:.1,x:.03,z:1.49})},
 28:c=>cut(c,c.v1+.35,c=>{inRoom();show(P.rotis,0,0,1.2);show(P.extra,0,0,1.2+27*P.STEP+.24*(1-c.e(.25,c.v1+.13)));P.extra.rotation.set(.35*(1-c.k),0,c.k);return view(.6-.12*c.k,0,0,1.44,.06,.3)},
  c=>{atWell(.2,1.8);return hug('noori','ammi',c,{fear:.95,tear:c.e(c.d-1.1,c.d),up:.1,look:0},{blink:1,tear:1,warm:.2},{w:.5,k:.09,z:1.4,x:-.03})}),
})
