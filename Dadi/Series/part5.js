// Part 5: आज मुझे मत रोकना. Dadi answers for what she did, and somebody still sets the slippers straight.
import {T,clock,people,kesar,partner,mood,show,act,view,play,now,ease,lerp,during,bump,PI,sin,cos,fire} from './stage.js'
import './cast5.js'
import {heavens,roof,cots,cotEnd,blanket,under,puddle,ripple,drip,bed,hisSheet,ownPair,placing,village,mist,TOP} from './sets.js'
import {KNEE,SOLE,FLAT,hands,eyes,say} from './moves.js'
import {pond,reflect,WATER,stairs,RUN,DROP,sunrise} from './sets2.js'
import {surface,stir} from './sets3.js'
import {stool,flame,mob,then,alive,witness,adrift} from './sets4.js'
import {moon,windows,wick,lamps,blue,smoke,herPair,betiPair,left,messy,neat,ready,herLeg,shod,lap,thread,fist,wet,joined,beyond,dawnPond,pallu,bulbs,betiCot,dreaming,betiSheet,betiLeg,betiThigh,cover,spread,fan,print} from './sets5.js'
const [mine,hers]=cots.children.filter(g=>g.isGroup),asleep=hers.children.find(g=>g.name==='sleeper')
const {starts,speech}=clock,A=n=>starts[n-1],from=n=>speech[n-1][0],to=n=>speech[n-1][1],within=(n,k)=>lerp(from(n),to(n),k)
const twins=pond.children.find(g=>g.name==='mirror').children.filter(g=>['Dadi','bride'].includes(g.name))
/** The roof with no light left but the stars. */
const dark=(o)=>{mood('newmoon',o);show(heavens);show(roof);windows.visible=wick.visible=false}
/** The roof while the lantern by his pillow still burns. */
const LX=-1.0,LY=.66
const vigil=(o)=>{mood('roof',o);show(heavens);show(roof);show(windows);show(cots);asleep.visible=mine.visible=false;show(cotEnd);blanket.visible=false;show(stool,LX,LY,0);fire.position.set(LX+.05,LY-.45,1.05)}
const DX=-1.42,DY=.64,HX=-.78,HY=.12,HZ=1.375
const dadi=(p,o={})=>act('dadi',p,DX,DY,{arms:'rest',z:-.26,...o})
const chhotu=(p,o={})=>act('chhotu',p,HX,HY,{arms:'huddle',z:-.155,lying:true,...o})
/** His cot, bare, with him on it. */
const onCot=()=>{show(cotEnd);blanket.visible=false}
/** Dadi's leg past the edge of the cot. fall 0 lies along it, 1 hangs. */
const lower=(fall,sway=0)=>{show(herLeg,KNEE[0],KNEE[1],KNEE[2]+.035*(1-fall));herLeg.rotation.set(0,-1.5*(1-fall)+sway,0);herLeg.foot.rotation.y=.25*(1-fall);show(lap);onCot()}
const hang=(k=.4)=>lower(1,k*(.03*sin(now()*1.7)+.01*sin(now()*3.9)))
/** The thread at her ankle, or on its way to the floor. */
const loosen=(u)=>{const k=u*u;show(thread,KNEE[0]+.05*u,KNEE[1]-.03*u,lerp(KNEE[2]-.33,.008,k));thread.rotation.set(.5*sin(u*PI),.6*sin(u*PI),1.4*u);thread.scale.setScalar(1+.25*Math.min(1,u*3))}
/** Night now, years later. */
const today=(o)=>{mood('roof',{dim:1.04,...o});show(heavens);show(moon);show(roof);show(windows);show(bulbs);show(betiCot)}
const sunup=(o)=>{mood('dawn',o);show(sunrise);show(roof)}
/** He watches her sleep. */
const fond={look:-.7,up:-.85,pitch:.24,yaw:-.34,tilt:-.05,warm:.95,fear:.22}
const herBed=(name,p,o)=>{mood(name,o);show(bed);show(betiSheet);act('beti',{blink:1,...p},0,0,{arms:'sleep',lying:true})}
const rows=[
// 1, 2 What happened before
[A(1),A(2),(u)=>{mood('pond',{dim:1.1});show(pond);reflect({beside:0,rings:0});for(const g of twins)g.visible=false;show(surface,0,-1.4,WATER);stir(.55,.8);show(adrift,0,-1.35,WATER+.01);adrift.rotation.z=.3+.12*u;return view(lerp(1.5,1.15,ease(u)),0,-1.35,WATER+.05,0,.52)}],
[A(2),A(3),(u)=>{mood('torch',{dim:1.05});show(mob,.1,1.1,0);show(then[1],0,0,0);witness.paint(now(),{look:-.4+.4*ease(u),up:-.1-.5*ease(u*1.4-.4),fear:.45,doubt:.6,tear:ease(u*1.2-.2)});witness.head.rotation.set(.05+.08*ease(u),0,.04);return view(lerp(.62,.5,ease(u)),.02,-.1,1.47,.04,0)}],
// 3, 4 Do not stop me
[A(3),A(4),(u,l)=>{vigil();dadi({...say(l),look:lerp(.1,.45,u),up:-.12,pitch:.06,warm:.35,doubt:.1});return view(lerp(.82,.64,ease(u)),DX+.05,DY-.1,1.22,.04,.02)}],
[A(4),to(4)+.12,(u,l)=>{vigil();dadi({...say(l),look:.35,yaw:.08,up:-.1,pitch:.05,warm:.5,tear:.4*u});return view(lerp(.48,.42,u),DX+.01,DY-.1,1.27,-.03,.01)}],
[to(4)+.12,A(5),(u)=>{vigil();chhotu({look:-.45,yaw:-.12,fear:.45,doubt:.4});return view(lerp(.6,.52,u),HX,HY-.05,HZ-.01,.06,.02)}],
// 5, 6 The village goes dark
[A(5),A(7),(u)=>{const k=ease((now()-from(5)-.35)/(to(6)+.15-from(5)-.35)),lit=lamps.length-1;mood('above',{dim:lerp(1.12,.62,ease(u))});show(village);show(mist);for(const m of mist.children)m.position.x=m.userData.x+.12*u;const gone=Math.min(lit,((now()-from(5)-.3)/(to(6)+.1-from(5)-.3))*lit);lamps.forEach(({g},i)=>{const f=gone-i;g.visible=i===lit||f<1;g.scale.setScalar(i<lit&&f>0?1-.8*Math.min(1,f)+.25*sin(now()*41)*(1-f):1+.05*sin(now()*19+i))});const q=ease(u*1.05);return view(lerp(3.7,1.5,q),lerp(.1,-.42,q),lerp(.25,0,q),0,lerp(.4,.1,q),lerp(1.0,1.16,q),0,.8)}],
// 7 The last flame
[A(7),A(8),(u)=>{const t=now(),turn=during(from(7)+.2,to(7)-.25),out=during(to(7)+.02,to(7)+.14);vigil({dim:lerp(1,.52,Math.max(.45*turn,out))});if(out>.5)windows.visible=wick.visible=false
 flame.visible=turn<.97;flame.scale.multiplyScalar(1-.75*turn);blue.visible=turn>.05&&out<1;blue.scale.setScalar(Math.max(.02,turn*(1-out)*(1+.1*sin(t*31))));smoke.visible=out>0;smoke.scale.set(1,1,.25+.9*ease((t-to(7))/.8));smoke.rotation.z=.8*t
 fire.color.setRGB(lerp(1,.24,turn),lerp(.24,.42,turn),lerp(.045,1,turn));fire.intensity*=(1-.45*turn)*(1-out)+.04;return view(lerp(.74,.5,ease(u*1.2)),LX,LY-.1,lerp(.72,.7,u),.05,.03)}],
// 8 She is ready
[A(8),A(9),(u)=>{mood('cold',{dim:1.12});dark({dim:1.0});show(cotEnd);show(under);const k=during(from(8)-.35,from(8)+.55),s=.004*sin(now()*17);for(const [h,sand,y] of [[kesar.left,partner,-.2],[kesar.right,ready,.06]]){const x=lerp(-.62,-.2,k);show(sand,x,y,.046);sand.rotation.z=0;show(h.parent);h.position.set(x-.32,y+s,.066);h.quaternion.setFromRotationMatrix(FLAT);h.hold(.16,.3,now())}
 eyes(-.62,.12,.3,{open:during(to(8)-.1,to(8)+.15)*(1-.96*bump(to(8)+.75,.06)),look:.2,up:.15},.86);return view(lerp(1.0,.82,ease(u)),lerp(-.4,-.43,u),-.07,.22,lerp(.24,.12,u),.2)}],
// 9, 10 Two pairs by the pillow
[A(9),A(10),(u)=>{mood('bed',{dim:.82});show(bed);show(hisSheet);act('chhotu',{look:.7,up:-.05,yaw:.14,fear:.2,doubt:.35,tear:.5*ease(u)},0,0,{arms:'down',lying:true});const a=A(9),e=to(9),k=1-during(a+.15,a+.95),o=during(e-.35,e+.2);show(ownPair,.475+.32*k,.19-.13*k,1.55+.12*k);show(placing,.5+.32*k+.55*o,.12-.13*k-.1*o,1.58+.12*k+.5*o);return view(lerp(.94,.88,u),.19,.05,1.43,0,0,.05)}],
[A(10),A(11),(u)=>{mood('bed',{dim:.8});show(bed);show(hisSheet);act('chhotu',{look:.8,up:-.35,yaw:.16,doubt:.5,fear:.3,tear:.6},0,0,{arms:'down',lying:true});show(ownPair,.475,.19,1.55);const a=A(10),e=to(10),k=1-during(a+.1,a+.8),o=during(e,e+.45);show(herPair,.475+.36*k,.19-.13*k,1.29+.1*k);show(placing,.5+.36*k+.55*o,.12-.13*k-.1*o,1.32+.1*k+.5*o);return view(lerp(.92,.84,ease(u)),lerp(.21,.24,u),.1,lerp(1.42,1.41,u),0,0,.03)}],
// 11, 12 The guilt was mine
[A(11),A(12),(u,l)=>{dark({dim:1.08});show(cots,.55,.55,0);act('dadi',{...say(l),look:-.1,up:-.6,pitch:.15,doubt:.45,warm:.1},0,-.75,{arms:'rest'});return view(lerp(.78,.64,ease(u)),.02,-.85,1.45,.06,.03)}],
[A(12),within(12,.5),(u,l)=>{dark({dim:1.08});act('dadi',{...say(l),look:.05,up:-.65,pitch:.14,doubt:.7,tear:ease(u*1.3)},0,-.75,{arms:'rest'});return view(lerp(.47,.42,u),0,-.85,1.51,-.03,.01)}],
[within(12,.5),A(13),(u)=>{dark({dim:.85});show(cotEnd);show(under);eyes(-.5,-.08,.27,{open:1-.95*bump(to(12)+.1,.08),look:.15,up:lerp(.1,.8,ease(u*1.5))},.9);show(partner,.0,-.2,.046);show(ready,.0,.06,.046);partner.rotation.z=ready.rotation.z=0;return view(lerp(.82,.6,ease(u)),-.42,-.08,.25,lerp(.3,.18,u),.07)}],
// 13 Her foot
[A(13),A(14),(u)=>{dark({dim:1.06});const a=from(13)+.25,b=to(13)+.05,f=during(a,b),q=Math.min(1,Math.max(0,(now()-to(13)-.22)/.42));show(under);lower(f,.02*sin(now()*2)*f);if(f>.6)loosen(q);return view(lerp(1.12,.74,ease(u*1.15)),.04,-.12,lerp(.44,.27,ease(u*1.15)),lerp(.36,.6,u),.1)}],
// 14, 15 He holds still
[A(14),within(14,.55),(u)=>{dark({dim:1.1});onCot();chhotu({look:-.5,fear:.75,doubt:.5,tear:ease(u*1.2),pitch:.03});return view(lerp(.52,.44,ease(u)),HX,HY-.05,HZ,.03,.01)}],
[within(14,.55),A(15),(u)=>{mood('newmoon',{dim:1.02});show(fist,.0015*sin(now()*43),.001*sin(now()*37),0);return view(lerp(.36,.27,ease(u)),.012,0,.125,lerp(-.16,-.02,u),.36)}],
[A(15),A(16),(u)=>{dark({dim:1.1});onCot();dadi({look:.75,yaw:.24,up:-.05,warm:.45,doubt:.25,pitch:.04*bump(within(15,.6),.2)});chhotu({look:-.75,yaw:-.22,fear:.35,doubt:.6,tear:1});return view(lerp(1.24,1.08,ease(u)),-1.1,.2,1.24,0,.03)}],
// 16, 17 Slowly, with love
[A(16),A(17),(u)=>{dark({dim:1.0});show(under);hang();const k=during(A(16)+.15,to(16)-.15),x=lerp(-.2,.103,k),z=lerp(.035,SOLE-.0015,ease(k*1.3-.3)),done=k>.985,s=.0022*sin(now()*47);hands(x+s,z-s,{curl:.62,spread:.12,wave:now()*2.4});shod.visible=done;if(!done){show(partner,x,KNEE[1],z);partner.rotation.z=0}loosen(1);return view(lerp(.76,.6,ease(u)),lerp(.02,.07,u),-.12,lerp(.18,.2,u),lerp(.6,.78,u),.08)}],
[A(17),A(18),(u)=>{dark({dim:1.05});show(under);hang(.2);shod.visible=true;const o=during(to(17)-.1,A(18)),s=.002*sin(now()*47);hands(.13-.05*o+s,lerp(.25,.2,ease(u))-.05*o,{curl:lerp(.35,.6,u),spread:.5,gap:.054,lift:.8,wave:now()*2.6});drip([[.1,-.15,.33]],.2,{speed:.55});return view(lerp(.52,.42,ease(u)),.09,-.12,.21,lerp(.75,.92,u),.1)}],
// 18 Her own face
[A(18),A(19),(u,l)=>{dark({dim:1.0});show(then[0],0,-.6,-.25);wet.visible=true;alive.paint(now(),{say:.85*l,look:.12,up:.3,warm:.3+.3*during(to(18),to(18)+.4),doubt:.5,fear:.12,tear:ease(u*1.1),blink:Math.max(.16,bump(from(18)-.1,.09),bump(to(18)+.35,.08))});alive.head.rotation.set(-.05,.05*sin(now()*1.1),.03);return view(lerp(.62,.44,ease(u)),.0,-.7,1.245,.05,.13)}],
// 19 The last smile, and the stairs
[A(19),to(19)+.5,(u,l)=>{dark({dim:1.14});onCot();dadi({...say(l),look:.45,yaw:.1,up:-.05,warm:lerp(.5,1,during(to(19)-.2,to(19)+.2)),tear:.85,pitch:.04,blink:.0});return view(lerp(.54,.44,ease(u)),DX+.01,DY-.1,1.27,-.02,.01)}],
[to(19)+.5,A(20),(u)=>{mood('heard',{dim:1.4});show(heavens);show(stairs);show(beyond);const s=lerp(.9,4.6,u),y=s*RUN+.1,z=-DROP*(s-.45),bob=k=>.018*Math.abs(sin(s*PI+k));people.dadi.back.visible=true;act('dadi',{yaw:-.12},-.29,y,{turn:PI,z:z+bob(0)});show(then[0],.27,y,z+bob(.6));then[0].rotation.z=PI;alive.paint(now(),{});alive.head.rotation.set(0,0,0);show(joined,0,y-.06,z+bob(.3));return view(lerp(1.62,1.9,ease(u)),0,.9,lerp(.45,.3,u),.0,.33)}],
// 20 to 22 Morning
[A(20),A(21),(u)=>{mood('dawn');show(sunrise);show(dawnPond);return view(lerp(2.1,1.8,ease(u)),lerp(-.1,.02,u),3,lerp(.62,.72,u),0,.16)}],
[A(21),A(22),(u)=>{mood('dawn',{dim:.98});show(dawnPond);const d=.05*u;show(adrift,-.42+d,1.72,-.004);adrift.rotation.z=.42+.06*u;show(pallu,.4-d,2.08,.004);pallu.rotation.z=.2-.06*u;return view(lerp(1.75,2.0,ease(u)),.0,1.88,0,lerp(-.06,.04,u),.95)}],
[A(22),A(23),(u)=>{sunup();onCot();chhotu({look:lerp(.4,-.1,ease(u*2)),up:lerp(0,-.75,ease(u*2)),pitch:.12*ease(u*2),fear:.2,doubt:.6,tear:ease(u*1.2)});show(fan,HX+.02,HY-.47,.8);fan.rotation.set(.12,.5,0);fan.scale.setScalar(.78);show(left,-.42,-.72,0);return view(lerp(1.15,1.85,ease(u)),lerp(HX,-.72,ease(u)),0,lerp(1.18,.86,ease(u)),.05,lerp(.04,.14,u))}],
// 23, 24 Years later
[A(23),within(23,.5),(u)=>{today();act('baba',{...fond,blink:Math.max(.26,bump(A(23)+1.1,.08))},-1.02,.68,{arms:'tuck',z:-.27});return view(lerp(1.95,1.65,ease(u)),-1.05,.3,1.0,lerp(-.12,-.04,u),.12)}],
[within(23,.5),A(24),(u)=>{herBed('bed',{warm:.35,yaw:.06,tilt:.04});return view(lerp(.86,.74,ease(u)),.02,.04,1.45,0,0,lerp(.05,.0,u))}],
[A(24),A(25),(u)=>{today({dim:1.1});show(messy,-.55,-.62,0);return view(lerp(.95,.62,ease(u)),lerp(-.6,-.55,u),-.55,lerp(.14,.05,u),lerp(-.18,-.02,u),lerp(.4,.5,u))}],
// 25 And every morning
[A(25),within(25,.55),(u)=>{herBed('morning',{warm:.4,yaw:-.08});show(betiPair,.45,.19,1.5);return view(lerp(1.0,.82,ease(u)),lerp(.12,.2,ease(u)),.05,lerp(1.42,1.46,u),0,0,.03)}],
[within(25,.55),to(25)+.6,(u)=>{sunup({dim:.95});show(betiCot);show(print,-.72,-.66,0);print.rotation.z=-.05;return view(lerp(1.3,.72,ease(u)),-.72,-.58,lerp(.2,.05,ease(u)),.03,lerp(.32,.68,ease(u)))}],
[to(25)+.6,A(26),(u)=>{sunup();const t=now(),e=to(25);show(betiCot);dreaming.visible=false;show(spread);show(betiThigh);const s=.05*sin(t*1.6);show(betiLeg,KNEE[0]-.01,KNEE[1],KNEE[2]);betiLeg.rotation.set(0,s,0)
 const w=(t-e-1.25)/.95,swing=w>0&&w<1?sin(w*PI*2)*(1-.25*w):0;show(fan,-.1,.33,.56);fan.rotation.set(0,.12+.62*swing,-.25);fan.scale.setScalar(1.05)
 const c=during(e+1.95,e+2.85);if(c>0){show(cover,KNEE[0]-.03,KNEE[1],KNEE[2]+.12);cover.scale.set(1.05,1.05,.06+.55*c);cover.rotation.y=.5*s+.12*(1-c)}return view(lerp(1.16,.98,ease(u)),.0,-.05,lerp(.58,.6,u),lerp(.42,.34,u),.09)}],
// 26, 27 The question
[A(26),within(26,.42),(u)=>{herBed('morning',{warm:lerp(.3,1,ease(u*1.6)),yaw:.05,tilt:.03});show(betiPair,.45,.19,1.5);return view(lerp(.6,.5,ease(u)),.01,.02,1.51,0,0,.02)}],
[within(26,.42),A(28),(u)=>{mood('roof');show(heavens);show(moon);show(roof);show(windows);show(cots,.55,.55,0);act('dadi',{look:.05,up:-.12,pitch:.07,warm:.95},0,-.75,{arms:'fan'});people.dadi.poses.fan.fan.rotation.set(0,.24+.2*sin(now()*3.4),0);return view(lerp(1.02,.84,ease(u)),.06,-.85,1.35,.05,.03)}],
// 28 The roof, awake to the sun
[A(28),clock.total,(u)=>{sunup();show(betiCot);act('baba',{...fond,blink:Math.max(.26,bump(A(28)+1.4,.08),bump(A(28)+4.3,.08))},-1.0,.68,{arms:'tuck',z:-.27});show(neat,-1.38,.12,0);show(fan,-.1,.33,.56);fan.rotation.set(0,.12+.05*sin(now()*1.2),-.25);fan.scale.setScalar(1.05);return view(lerp(1.95,1.8,ease(u)),-.95,.2,lerp(.74,.7,u),lerp(.05,-.03,u),lerp(.15,.19,u))}]
]
clock.hits=[[to(7)+.06,.5],[to(13)+.62,.2]]
window.shots=rows.map(([a,b])=>[a,b])
const LAMP=fire.color.clone(),VEIL=then[0].rotation.z
play((t,l)=>{const [a,b,f]=rows.find(s=>t<s[1]-1e-6)||rows.at(-1);blanket.visible=asleep.visible=mine.visible=wick.visible=flame.visible=dreaming.visible=true;blue.visible=smoke.visible=shod.visible=wet.visible=people.dadi.back.visible=false;fire.color.copy(LAMP);then[0].rotation.z=VEIL;then[1].rotation.z=0;kesar.face.parent.rotation.set(0,0,0);return f(Math.min(1,Math.max(0,(t-a)/(b-a))),l)})
