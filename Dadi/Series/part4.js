// Part 4: जवाब मत देना. Someone calls him by name, and Dadi tells what she never told.
import {clock,people,kesar,mood,show,act,view,play,now,ease,lerp,during,bump,PI,sin,cos,fire} from './stage.js'
import {heavens,roof,cots,cotEnd,blanket} from './sets.js'
import {eyes,say} from './moves.js'
import {pond,reflect,WATER,stairs,wetSteps,treads,RUN,DROP,curtain,trail,steps} from './sets2.js'
import {picture,surface,stir} from './sets3.js'
import {stool,flame,caller,quiet,old,garland,then,alive,witness,ghat,dipper,ward,mob,edge,line,slipped,adrift,bowl,swirl} from './sets4.js'
const [mine,hers]=cots.children.filter(g=>g.isGroup),asleep=hers.children.find(g=>g.name==='sleeper')
const {starts,speech}=clock,A=n=>starts[n-1],from=n=>speech[n-1][0],to=n=>speech[n-1][1],within=(n,k)=>lerp(from(n),to(n),k)
const twins=pond.children.find(g=>g.name==='mirror').children.filter(g=>['Dadi','bride'].includes(g.name))
/** The pond with nobody on the bank. */
const water=(o)=>{mood('pond',o);show(pond);reflect({beside:0,rings:0});for(const g of twins)g.visible=false}
/** The roof with the lantern beside his pillow. lit is how strongly it burns, 0 to 1. */
const LX=-1.0,LY=.66
const vigil=(lit=1,{dim=1,his=false}={})=>{mood('roof',{dim:dim*lerp(.62,1,lit)});show(heavens);show(roof);show(cots);asleep.visible=false;mine.visible=his;if(!his){show(cotEnd);blanket.visible=false}
 show(stool,LX,LY,0);flame.visible=lit>.02;flame.scale.multiplyScalar(Math.max(.05,lit));fire.position.set(LX+.05,LY-.45,1.05);fire.intensity*=.12+1.05*lit}
/** Dadi sits behind the head of the cot. */
const DX=-1.42,DY=.64,DZ=-.26
const dadi=(p,o={})=>{const a=act('dadi',p,DX,DY,{arms:'rest',z:DZ,...o});if(o.arms==='fan')people.dadi.poses.fan.fan.rotation.set(0,.24+.2*sin(now()*3.4),0);return a}
/** He sits on the cot with his knees drawn up. His face is at (HX, HY, HZ). */
const HX=-.78,HY=.12,HZ=1.375
const chhotu=(p,o={})=>act('chhotu',p,HX,HY,{arms:'huddle',z:-.155,lying:true,...o})
/** The stairs, with whoever stands at step s. */
const below=(s,dim=1)=>{mood('heard',{dim});show(heavens);show(stairs);show(wetSteps);treads.forEach((g,i)=>g.visible=i>s-1&&i<11);const z=-DROP*(s+.5);show(caller,-.02,s*RUN+.13,z+.01*Math.abs(sin(now()*1.6)));caller.rotation.set(0,.02*sin(now()*1.3),0);return [s*RUN+.13,z]}
/** Fingers of a wet hand over her shoulder. */
const grip=(x,k,h=kesar.right)=>{show(h.parent);h.rotation.set(lerp(1.5,2.15,k),0,0,'XYZ');h.position.set(x,DY-.02-.07*k,1.05+.085);h.hold(lerp(.05,.42,k),.35,now())}
const rows=[
// 1 What happened last night
[A(1),within(1,.55),(u)=>{mood('photo',{dim:.84});picture(true,'looking',{smile:ease(u*1.6),tilt:.1*u});return view(lerp(.52,.4,ease(u)),.3,.5,1.51,0,0,.03*u)}],
[within(1,.55),A(2),(u)=>{water({dim:.95});show(surface,0,-1.6,0);stir(.7,.45);eyes(0,-1.6,lerp(-.06,.02,ease(u*1.4)),{open:during(to(1)-.3,to(1)),look:0});return view(lerp(.58,.42,ease(u)),0,-1.65,.05,0,.1)}],
// 2, 3 The vigil
[A(2),A(3),(u)=>{vigil(.0,{his:true,dim:1.2});dadi({look:-.5,up:-.1,pitch:.06,fear:.3,doubt:.4},{arms:'fan'});return view(lerp(1.9,1.7,ease(u)),-1.12,.3,1.0,lerp(-.16,-.1,u),.1)}],
[A(3),A(4),(u)=>{const k=during(A(3)+.12,A(3)+.6);vigil(k,{his:true});dadi({look:lerp(.8,-.3,during(within(3,.5),within(3,.8))),up:-.6,pitch:.12,fear:.2,doubt:.3},{arms:'fan'});return view(lerp(.98,1.12,ease(u)),lerp(-1.16,-1.2,u),.5,lerp(1.02,1.0,u),.08,.05)}],
// 4 Do not answer
[A(4),to(4)+.14,(u,l)=>{vigil();dadi({...say(l),look:.12,up:-.15,pitch:.06,fear:.45,doubt:.35},{arms:'warn'});return view(lerp(.72,.56,ease(u)),DX+.02,DY-.1,lerp(1.2,1.25,u),.04,.02)}],
[to(4)+.14,from(5)-.18,(u)=>{vigil();chhotu({fear:.35,look:lerp(0,.75,during(A(5)+.1,A(5)+.4)),yaw:.18*during(A(5)+.1,A(5)+.45),doubt:.3});return view(lerp(.62,.54,u),HX,HY-.05,HZ-.02,-.06,.02)}],
// 5, 6 His mother's voice
[from(5)-.18,A(6),(u)=>{const [y,z]=below(lerp(7.6,6.2,ease(u)),1.45);return view(lerp(1.75,1.5,ease(u)),0,.7,-.05,.03,.34)}],
[A(6),A(7),(u)=>{const [y,z]=below(lerp(5.4,4.8,ease(u)),1.35);caller.rotation.y=.14*during(within(6,.5),to(6)+.2);return view(lerp(1.15,.92,ease(u)),0,y,z+1.12,.05,.2)}],
// 7, 8 He almost answers
[A(7),A(8),(u)=>{vigil(.9);chhotu({look:.5,yaw:.12,warm:.65,fear:0,tear:.55*ease(u)});return view(lerp(.52,.44,ease(u)),HX,HY-.05,HZ+.01,.04,.02)}],
[A(8),A(9),(u)=>{const k=during(to(8)+.06,to(8)+.2),open=during(within(8,.55),to(8));vigil(.9);chhotu({look:lerp(.5,-.5,k),warm:.5*(1-k),fear:.95*k,tear:.55,say:.75*open*(1-k),sweat:k,pitch:-.03*open});if(k>0){show(quiet,HX+lerp(.42,0,k),HY-.17-.05*(1-k),HZ-.098-.2*(1-k))}return view(lerp(.46,.38,ease(u)),HX+.01,HY-.05,HZ-.01,0,.0)}],
// 9, 10 It is not her
[A(9),A(10),(u,l)=>{vigil(.85);dadi({...say(.75*l),look:-.35,up:-.2,pitch:.08,yaw:-.1,fear:.75,doubt:.2});return view(lerp(.5,.44,u),DX+.01,DY-.1,1.27,-.03,.02)}],
[A(10),A(11),(u)=>{const [y,z]=below(4.2,1.1),k=during(to(10)-.05,to(10)+.15);caller.rotation.y=.2*k;eyes(.035*k,y-.1,z+1.5,{open:k,look:0,grin:during(to(10)+.15,to(10)+.55)},.92);kesar.face.parent.rotation.y=.2*k;return view(lerp(.8,.5,ease(u*1.1)),0,y,z+lerp(1.35,1.48,ease(u)),0,.12,.04*u)}],
// 11, 12 What Dadi remembers
[A(11),A(12),(u)=>{mood('past');show(old);show(garland,.0,.6,0);show(then[0],.05,lerp(1.7,1.15,u),.012*Math.abs(sin(u*PI*4)));alive.paint(now(),{look:.35*sin(now()*.9),up:-.15,warm:.75,blink:Math.pow(Math.max(0,cos(1.6*now())),120)});alive.head.rotation.set(.07,.04*sin(now()*1.4),0);return view(lerp(1.35,1.02,ease(u)),.03,1,lerp(1.24,1.36,ease(u)),lerp(-.08,.02,u),.03)}],
[A(12),within(12,.42),(u)=>{mood('past',{dim:.95});show(ghat);const k=ease(u*1.2);dipper.position.set(.0,-.12,lerp(-.12,-.02,k));dipper.rotation.set(lerp(.75,.1,k),0,0);return view(lerp(.95,.82,u),.02,0,.1,.06,lerp(.42,.36,u))}],
[within(12,.42),A(13),(u)=>{mood('past',{dim:.86});show(ward);return view(lerp(1.25,1.08,ease(u)),lerp(-.12,-.22,u),.5,.12,lerp(-.12,-.02,u),lerp(.5,.44,u))}],
[A(13),A(14),(u)=>{mood('torch',{dim:lerp(.7,1,during(A(13)+.05,A(13)+.4))});show(mob);return view(lerp(1.75,1.2,ease(u)),lerp(0,.02,u),.8,lerp(1.25,1.5,ease(u)),lerp(.05,-.03,u),lerp(-.05,-.02,u))}],
[A(14),A(15),(u)=>{mood('torch',{dim:.92});show(edge);show(surface,0,-1.3,-.17);stir(.6,.8);const k=during(within(14,.45),A(15));line.position.set(0,-.5*k,-.01*k);show(slipped,.42,.32-.32*k,0);return view(lerp(1.3,1.12,ease(u)),.1,.3,.0,lerp(.1,.02,u),.42)}],
[A(15),to(15)+.22,(u)=>{mood('torch',{dim:1.05});show(mob,0,1.6,0);show(then[0],0,0,0);alive.paint(now(),{look:-.1*(1-u),up:0,fear:.75,doubt:.35,tear:ease(u*1.2)});alive.head.rotation.set(0,.05,0);return view(lerp(.52,.4,ease(u)),0,-.1,1.5,.03,.0)}],
[to(15)+.22,A(16),(u)=>{water({dim:1.1});show(surface,0,-1.4,WATER);stir(.55,.8);show(adrift,0,-1.35,WATER+.01);adrift.rotation.z=.3+.1*u;return view(lerp(1.25,1.4,ease(u)),0,-1.35,WATER+.05,0,.55)}],
// 16, 17 What she knew
[A(16),A(17),(u)=>{mood('past',{dim:.86});show(bowl);swirl();return view(lerp(.62,.42,ease(u)),0,0,.13,.1*u,lerp(.75,1.05,ease(u)))}],
[A(17),within(17,.48),(u)=>{mood('torch');show(mob,.1,1.1,0);show(then[1],0,0,0);witness.paint(now(),{look:-.55+.1*u,up:-.1,fear:.6,doubt:.55,blink:0});witness.head.rotation.set(.05,0,.04);return view(lerp(.74,.6,ease(u)),.03,-.1,1.45,.05,.0)}],
[within(17,.48),A(18),(u,l)=>{vigil(.8);dadi({...say(l),look:-.1,up:-.55*during(to(17),to(17)+.4),pitch:.1+.06*during(to(17),to(17)+.5),fear:.35,doubt:.7,tear:ease((now()-within(17,.6))/1.1)});return view(lerp(.48,.4,ease(u)),DX,DY-.1,1.26,0,.01)}],
// 18 to 20 The voice behind her
[A(18),A(19),(u)=>{vigil(.62);const k=during(from(18)+.1,from(18)+.4);chhotu({fear:lerp(.3,1,k),look:lerp(-.1,-.45,k),up:.1*k,sweat:k,say:.12*k});return view(lerp(.6,.44,ease(u)),HX,HY-.05,HZ,-.05,.01,.03*u)}],
[A(19),A(20),(u)=>{vigil(.6);const k=ease(u*1.15);dadi({look:0,up:-.05,fear:.8,doubt:.3,blink:0});eyes(DX+lerp(.12,.215,k),DY+.12,lerp(1.2,1.415,k),{open:during(within(19,.45),within(19,.65)),look:-.5});kesar.face.parent.rotation.y=.24*k;grip(DX+.17,k);return view(lerp(.86,.66,ease(u)),DX+.06,DY-.05,1.28,.0,.02)}],
[A(20),A(21),(u)=>{vigil(.5);const s=during(to(20)-.12,to(20)+.35);dadi({look:lerp(0,.85,during(within(20,.4),within(20,.7))),fear:.95,doubt:.2,blink:0});eyes(DX+.205,DY+.1,1.4,{open:1,look:lerp(-.5,0,s),grin:s});kesar.face.parent.rotation.y=.24;grip(DX+.17,1);return view(lerp(.44,.36,ease(u)),DX+.07,DY-.1,lerp(1.2,1.3,s),0,.0,.02*sin(now()*3))}],
// 21, 22 One night is left
[A(21),A(22),(u)=>{mood('roof',{dim:.85});show(heavens);show(roof);return view(lerp(2.4,2.1,ease(u)),lerp(.75,.95,u),4,lerp(2.1,2.75,ease(u)),0,-.05)}],
[A(22),A(23),(u,l)=>{const out=during(to(22)+.08,to(22)+.24);vigil((1-out)*(.75+.2*sin(now()*19)*during(to(22)-.5,to(22))),{dim:lerp(1,.8,out)});dadi({...say(l),look:-.1,fear:.75,doubt:.35,pitch:.05});return view(lerp(.62,.5,ease(u)),DX+.12*(1-u),DY-.1,1.24,.02,.02)}],
// 23 to 25 The question. Wet prints have come up the stairs and stop behind her.
[A(23),clock.total,(u)=>{
 const t=now(),end=t>A(25);vigil(0,{dim:1.5})
 chhotu({fear:end?.65:.4,doubt:.4,look:end?-.35:.5*sin((t-A(23))*1.5),pitch:.03});dadi({look:-.2,up:-.8,pitch:.2,doubt:.6,blink:.35,tear:1},{arms:'rest'})
 show(trail,-1.26,-.02,.004);trail.rotation.z=.42;steps.forEach((g,i)=>g.visible=t>A(23)+.7+.5*(8-i));
 return view(lerp(1.72,1.55,ease(u)),-1.02,.2,lerp(.86,.8,u),lerp(.06,-.04,u),lerp(.12,.18,u))}]
]
clock.hits=[[to(8)+.12,.6],[to(10)+.08,.8],[A(13)+.1,.4],[to(15)+.35,.4],[to(20)-.1,.8],[to(22)+.08,.6]]
window.shots=rows.map(([a,b])=>[a,b])
play((t,l)=>{const [a,b,f]=rows.find(s=>t<s[1]-1e-6)||rows.at(-1);blanket.visible=mine.visible=asleep.visible=flame.visible=true;kesar.face.parent.rotation.set(0,0,0);return f(Math.min(1,Math.max(0,(t-a)/(b-a))),l)})
