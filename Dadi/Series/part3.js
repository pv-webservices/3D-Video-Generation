// Part 3: संदूक में केसर. The trunk, the wet veil and the photograph that looks back.
import {G,clock,people,kesar,mood,show,act,view,play,now,ease,lerp,during,bump,PI,sin,cos} from './stage.js'
import {heavens,roof,bed,herSheet,drip,puddle,ripple} from './sets.js'
import {boy,eyes,say} from './moves.js'
import {pond,reflect,WATER,sunrise,herCot,mudFloor,listen,trail,steps} from './sets2.js'
import {lake,sunny,room,trunk,chest,cloth,grips,photo,album,picture,inside,surface,stir} from './sets3.js'
const {starts,speech}=clock,A=n=>starts[n-1],from=n=>speech[n-1][0],to=n=>speech[n-1][1],within=(n,k)=>lerp(from(n),to(n),k)
/** Where the trunk stands in her room. */
const TX=-.72,TY=1.42
const inRoom=(o)=>{mood('room',o);show(room)}
const box=o=>{show(trunk,TX,TY,0);trunk.rotation.set(0,0,0);chest(o)}
/** The trunk jumps with each knock that is heard. The times are those in script.tsv. */
const KNOCKS=[.12,.42,.72,1.35,1.65,1.95].map(t=>A(6)+t).concat([.18,.44,.7].map(t=>to(6)+t),A(7)+.95,A(23)+.5,to(24)+.5,to(24)+.8)
const knocks=()=>KNOCKS.reduce((v,t)=>v+(now()<t?0:1.6*Math.exp(-13*(now()-t))),0)
/** The photograph lies on its back, its top away from us. */
const flat=(x,y,z,turn=0)=>{show(photo,x,y,z);photo.rotation.set(-PI/2,0,turn,'ZXY')}
/** He holds the photograph; from the front we see its blank back. */
const held=(x,y,turn=0)=>{show(photo,x,y,0);photo.position.set(x+.43*sin(turn),y-.43*cos(turn),1.14);photo.rotation.set(-.25,0,PI+turn,'ZXY');picture(false)}
const twins=pond.children.find(g=>g.name==='mirror').children.filter(g=>['Dadi','bride'].includes(g.name))
/** The pond with nobody on the bank. */
const alone=()=>{show(pond);reflect({beside:0,rings:0});for(const g of twins)g.visible=false}
const day=()=>{mood('day');show(roof);show(sunny);show(lake)}
const rows=[
// 1 What happened last night
[A(1),within(1,.62),(u)=>{mood('pond');show(pond);reflect({beside:1,rings:1});act('dadi',{blink:1,pitch:.06},-.3,.36,{arms:'rest',z:WATER+.15});const k=ease(u*1.3-.15);return view(lerp(2.0,1.9,k),lerp(-.15,.02,k),.3,lerp(.5,-1.08,k))}],
[within(1,.62),A(2),(u)=>{mood('dawn',{dim:.86});show(sunrise);show(roof);show(herCot);show(mudFloor);herCot.rotation.z=mudFloor.rotation.z=-PI/2;drip([[-.1,-.215,.53],[.1,-.21,.53]],.01,{speed:.8});return view(lerp(.62,.5,u),0,-.15,.59,lerp(-.3,-.12,u),.06)}],
// 2, 3 A silent day
[A(2),A(3),(u)=>{day();act('dadi',{},.42,1.75,{arms:'rest',turn:PI});people.dadi.back.visible=true;act('chhotu',{fear:.25,doubt:.5,look:lerp(.55,0,during(within(2,.4),within(2,.75))),yaw:lerp(.3,0,during(within(2,.4),within(2,.75))),pitch:.05},-.3,.35,{arms:'stand'});return view(lerp(1.5,1.36,ease(u)),-.02,.6,1.2,lerp(.1,.04,u),.06)}],
[A(3),within(3,.7),(u)=>{day();act('dadi',{look:.1,up:-.1,doubt:.55,fear:.3,warm:-.2},0,0,{arms:'rest'});return view(lerp(.66,.54,u),.02,-.1,1.52,-.12,.02)}],
[within(3,.7),A(4),(u)=>{day();act('dadi',{},-.4,1.5,{arms:'rest',turn:PI});people.dadi.back.visible=true;return view(lerp(1.9,1.7,u),-.12,3,1.3,.04,.12)}],
// 4 Do not look
[A(4),to(4)+.12,(u,l)=>{inRoom();box({});act('dadi',{...say(l),look:0,up:-.25,pitch:.08,fear:.45,doubt:.35},-.1,.75,{arms:'warn'});return view(lerp(.98,.8,ease(u)),-.12,.65,1.38,.08,.03)}],
[to(4)+.12,A(5),(u)=>{inRoom({dim:.95});box({});return view(lerp(1.25,1.1,u),TX+.05,TY,.33,.22,.18)}],
// 5, 6 It knocks
[A(5),A(6),(u)=>{mood('bed',{dim:.72});show(bed);show(herSheet);act('dadi',{blink:1},0,0,{arms:'asleep',lying:true});return view(lerp(.92,.8,ease(u)),.02,.04,1.42,0,0,.02)}],
[A(6),from(6)+.15,(u)=>{boy({look:.7*during(A(6)+.25,A(6)+.45),fear:.6,blink:1-during(A(6)+.12,A(6)+.24)});mood('bed',{dim:.78});listen(.17,-.03,1.525,.12,1.4);return view(lerp(.5,.42,ease(u)),.06,.02,1.51,.12,0,.03)}],
[from(6)+.15,to(6),(u)=>{inRoom({dim:.9});box({rattle:knocks()});return view(lerp(1.7,1.35,ease(u)),TX+.18,TY,lerp(.62,.45,u),.3,.14)}],
[to(6),A(7),(u)=>{inRoom({dim:.9});box({rattle:knocks()});return view(lerp(.42,.36,u),TX,TY-.27,.34,.12,.05,.03*sin(now()*7))}],
// 7, 8 The lock is open
[A(7),within(7,.62),(u)=>{inRoom();box({rattle:knocks()});const k=ease(u*1.1);act('chhotu',{},lerp(.35,-.1,k),lerp(.1,.62,k),{arms:'stand',turn:PI-.75,z:.012*Math.abs(sin(u*PI*3))});return view(lerp(1.75,1.5,u),-.2,1,.8,.1,.1)}],
[within(7,.62),A(8),(u)=>{mood('room');act('chhotu',{fear:.7,look:-.05,up:-.45,pitch:.16,sweat:1,say:.1},0,0,{arms:'fright'});return view(lerp(.66,.54,ease(u)),0,-.1,1.47,-.08,-.06)}],
[A(8),to(8)+.12,(u)=>{inRoom();box({loose:1});return view(lerp(.36,.27,ease(u)),TX,TY-.27,.33,lerp(.16,.05,u),.06)}],
[to(8)+.12,A(9),(u)=>{mood('room',{dim:lerp(.55,1.02,ease(u*1.4))});act('chhotu',{fear:.65,look:0,up:-.55,pitch:.2,sweat:1},0,.25,{arms:'push'});show(inside,0,-.62,1.36);inside.scale.set(.42,1,.42);return view(lerp(.74,.66,u),0,.1,1.36,0,-.22)}],
// 9, 10 The veil
[A(9),A(10),(u)=>{inRoom();box({open:lerp(.86,1,ease(u*2))});return view(lerp(1.1,.72,ease(u*1.1)),TX,TY-.02,lerp(.34,.27,u),lerp(.22,.06,u),lerp(.5,.78,ease(u)))}],
[A(10),A(11),(u)=>{inRoom({dim:.95});box({open:1,full:false});const k=ease(u*1.5),z=lerp(.72,1.02,k);show(cloth,TX+.1,TY-.55,z);cloth.rotation.y=.02*sin(now()*1.9);show(grips,TX+.1,TY-.575,z);drip([[TX-.1,TY-.56,z-.77],[TX+.06,TY-.56,z-.75],[TX+.25,TY-.56,z-.78],[TX+.0,TY-.56,z-.73],[TX+.17,TY-.56,z-.75]],.02,{speed:1.3,size:1.5});return view(lerp(.98,.9,u),TX+.1,TY-.55,lerp(.55,.68,k),.05,.02)}],
// 11, 12 The photograph
[A(11),A(12),(u)=>{inRoom();box({open:1,full:false});flat(TX+.02,TY-.02,.065,.16);picture(false);return view(lerp(.62,.32,ease(u)),TX+.02,TY-.02,.07,.05,lerp(.85,1.2,ease(u)),.04)}],
[A(12),A(13),(u)=>{mood('photo');picture(true,'both');const k=during(within(12,.36),within(12,.72));return view(lerp(lerp(1.28,.92,ease(u*2.2)),1.0,k),lerp(-.22,.24,k),1,lerp(1.32,1.3,k),0,.0)}],
// 13 to 15 Her feet, her face
[A(13),A(14),(u)=>{mood('photo');picture(true,'both');const k=during(within(13,.1),within(13,.5)),q=during(to(13)-.6,A(14));return view(lerp(lerp(1.04,.72,k),.56,q)-.09*u,lerp(.2,.3,k),.6,lerp(1.2,.17,k),0,.2*k)}],
[A(14),within(14,.7),(u)=>{mood('room');const k=ease(u*1.4);act('chhotu',{fear:.85,look:0,up:lerp(-.8,-.3,k),pitch:lerp(.18,.08,k),sweat:1},0,0,{arms:'hold'});return view(lerp(.52,.46,u),0,-.1,1.5,.05,-.03)}],
[within(14,.7),A(15),(u)=>{mood('photo',{dim:.95});picture(true,'both');return view(lerp(.62,.56,u),.3,.6,lerp(.85,1.5,ease(u*1.25)),0,0)}],
[A(15),A(16),(u)=>{mood('photo',{dim:lerp(.95,.72,u)});const k=during(within(15,.35),within(15,.6)),s=during(to(15)-.1,to(15)+.35);picture(true,'looking',{look:lerp(-.95,0,k),up:lerp(-.35,0,k),smile:s,tilt:lerp(.0,.16,s)});return view(lerp(.62,.34,ease(u)),.3,.5,lerp(1.5,1.525,u),0,0,.03*u)}],
// 16, 17 She has said the name
[A(16),within(16,.38),(u,l)=>{inRoom({dim:.85});act('dadi',{...say(l),fear:.55,doubt:.4,look:-.1},.15,1.66,{arms:'rest'});act('chhotu',{fear:.95,look:.7,yaw:.22},-.25,.35,{arms:'hold'});held(-.25,.35);return view(lerp(1.24,1.12,u),.0,.8,1.25,.06,.02)}],
[within(16,.38),A(17),(u,l)=>{inRoom({dim:.92});act('dadi',{...say(l),fear:.8,doubt:.35,up:-.15,pitch:.05},.15,1.5,{arms:'rest'});return view(lerp(.58,.48,ease(u)),.15,1.4,1.52,0,.0)}],
[A(17),within(17,.4),(u)=>{inRoom();const f=Math.min(1,u*1.5),z=lerp(1.0,.02,f*f);show(photo,-.05+.05*sin(f*7),.4,z);photo.rotation.set(-PI/2*ease(f*1.05),.35*sin(f*9)*(1-f),.2*f,'ZXY');picture(false);return view(.72,0,.4,lerp(.86,.1,ease(f)),.05,.32)}],
[within(17,.4),A(18),(u)=>{inRoom({dim:.95});act('dadi',{fear:.7,doubt:.3,up:-.1},.36,1.35,{arms:'rest'});act('chhotu',{fear:.9,look:.15*sin(now()*3),sweat:1,say:.08},-.2,.3,{arms:'fright'});return view(lerp(1.0,.86,ease(u)),.02,.6,1.36,.03,.02)}],
// 18 The pond wakes
[A(18),within(18,.62),(u)=>{mood('pond');alone();surface.scale.setScalar(1);show(surface,.1,-1.2,WATER);stir(.9,1);return view(lerp(2.6,2.1,u),.1,-.6,.2,.05,.16,.03*sin(now()*3))}],
[within(18,.62),A(19),(u)=>{mood('pond',{dim:.95});alone();show(surface,0,-1.6,0);stir(.7,.45);const k=ease(u*1.15);eyes(0,-1.6,lerp(-.2,.015,k),{open:during(to(18)+.05,to(18)+.3),look:0});return view(lerp(.62,.42,ease(u)),0,-1.65,.05,0,.1)}],
// 19 She knows your name
[A(19),A(20),(u,l)=>{inRoom({dim:lerp(.95,.72,u)});act('dadi',{...say(l),fear:.9,doubt:.3,up:-.1,pitch:.05,tilt:.02*sin(now()*2)},.05,.9,{arms:'warn'});return view(lerp(.56,.38,ease(u)),.05,.8,1.53,0,.01,.03*u)}],
// 20, 21 Only one of them is left
[A(20),A(21),(u)=>{inRoom({dim:.9});act('chhotu',{fear:.8,look:-.1,up:-.9,pitch:.28,sweat:1},.05,.75,{arms:'stand'});flat(-.02,.12,.012,.12);picture(false,'alone');show(puddle,-.02,.1,0);ripple(.7);return view(lerp(1.5,1.2,ease(u)),.0,.45,lerp(.86,.72,u),.0,.2)}],
[A(21),A(22),(u)=>{mood('photo',{dim:.92});picture(true,'alone');const k=during(within(21,.5),to(21)+.25);return view(lerp(1.35,.95,k),lerp(0,.26,k),.8,lerp(1.05,.9,k),0,0,.03*u)}],
// 22 to 24 The question. Wet prints lead from the photograph to the trunk behind him.
[A(22),clock.total,(u)=>{
 const t=now(),end=t>A(24);inRoom();box({open:0,rattle:knocks()});
 act('chhotu',{fear:end?.8:.55,doubt:.35,look:end?-.6:.5*sin((t-A(22))*1.5),yaw:end?-.12:0,say:0},.36,.38,{arms:'fright'})
 flat(.02,-.0,.012,.2);picture(false,'alone');show(trail,-.08,.2,.004);trail.rotation.z=.62;steps.forEach((g,i)=>{g.position.y=.145*i;g.visible=i<8&&t>A(22)+.7+.55*i})
 return view(lerp(1.75,1.55,ease(u)),-.02,.7,lerp(.78,.72,u),lerp(-.05,.08,u),lerp(.2,.26,u))}]
]
clock.hits=[[to(6)+.2,.5],[to(6)+.7,.6],[to(13)-.5,.6],[to(15)+.02,1],[A(16)+.05,.5],[to(18)+.2,.7],[to(21)-.3,.6]]
window.shots=rows.map(([a,b])=>[a,b])
play((t,l)=>{const [a,b,f]=rows.find(s=>t<s[1]-1e-6)||rows.at(-1);people.dadi.back.visible=false;return f(Math.min(1,Math.max(0,(t-a)/(b-a))),l)})
