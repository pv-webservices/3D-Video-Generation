// Part 2: मुर्गा बोलने तक. What Chhotu hears with his eyes shut.
import {T,G,clock,scene,people,kesar,shin,worn,partner,loose,mood,show,act,view,play,now,ease,lerp,during,bump,PI,sin,cos} from './stage.js'
import {heavens,roof,cots,cotEnd,blanket,under,puddle,ripple,drip,bed,hisSheet,herSheet,ownPair,TOP} from './sets.js'
import {KNEE,SOLE,FLAT,limb,hanging,wet,hands,night,eyes,say,boy} from './moves.js'
import {lids,listen,stairs,wetSteps,treads,RUN,DROP,pond,reflect,WATER,sunrise,cock,crow,standing,stand,herCot,toes,mudFloor,trail,steps,crouch,curtain,drop,splash} from './sets2.js'
const [mine,hers]=cots.children.filter(g=>g.isGroup),asleep=hers.children.find(g=>g.name==='sleeper')
const {starts,speech}=clock,A=n=>starts[n-1],from=n=>speech[n-1][0],to=n=>speech[n-1][1],within=(n,k)=>lerp(from(n),to(n),k)
const shut={blink:1},tight={blink:1,fear:.8,doubt:.2}
/** The roof as he hears it. Her cot is empty once she is up. */
const roofAt=(name,{her=true,his=true,o}={})=>{mood(name,o);show(roof);show(name==='dawn'?sunrise:heavens);show(cots);asleep.visible=her;mine.visible=his}
const inBed=(name,p,o,m)=>{mood(name,m);return boy(p,o)}
/** Her cot, foot end towards us. */
const feetFirst=()=>{show(herCot);show(mudFloor);herCot.rotation.z=mudFloor.rotation.z=-PI/2}
/** The glow through his lids: two knocks to every heartbeat, over a slow drift. */
const knock=(x,w)=>Math.exp(-((x/w)**2)),beat=()=>{const u=((now()-A(5))*1.3)%1;return .36+.05*sin(now()*5)+.45*Math.max(knock(u-.22,.1),.7*knock(u-.46,.1))}
const rows=[
// 1 What happened last night
[A(1),within(1,.5),(u)=>{mood('cold');night();show(cotEnd);show(under);hanging(.4);const k=ease(u*1.15),x=lerp(-.12,.1,k),z=lerp(.05,SOLE-.0015,ease(k*1.3-.3)),done=k>.985;hands(x,z,{curl:.62,spread:.1,wave:now()});worn.visible=done;if(!done)show(loose,x,KNEE[1],z);return view(lerp(.64,.54,u),lerp(.03,.07,u),-.12,.19,lerp(.55,.75,u),.06)}],
[within(1,.5),A(2),(u)=>{mood('cold');night();show(cotEnd);show(under);worn.visible=true;hanging(.4);wet();const k=ease(u*1.2);return view(lerp(.42,.36,k),.1,-.12,.165,lerp(.5,1.12,k),lerp(.12,.42,k))}],
// 2, 3 The second rule
[A(2),within(2,.52),(u,l)=>{mood('roof');night();show(cots,.55,.55,0);asleep.visible=true;act('dadi',{...say(l),look:-.15,up:-.35,pitch:.12,fear:.35,doubt:.2},0,-.75,{arms:'warn'});return view(lerp(.86,.74,u),.03,-.85,1.44,.1,.03)}],
[within(2,.52),A(3),(u,l)=>{mood('roof');night();act('dadi',{...say(l),look:0,up:-.2,pitch:.07,fear:.55},0,-.75,{arms:'warn'});return view(lerp(.52,.46,u),.02,-.85,1.52,-.04,.02)}],
[A(3),A(4),(u)=>{const k=during(from(3)+.1,to(3)-.3);inBed('bed',{look:lerp(-.2,0,k),up:.25*(1-k),fear:.5,blink:during(to(3)-.35,to(3)-.1)});lids(during(to(3)-.05,A(4)-.05));return view(lerp(.66,.56,u),0,.02,1.5,0,0,.03)}],
// 4, 5 Eyes shut
[A(4),A(5),(u)=>{inBed('bed',{...tight,sweat:1,tilt:.03*sin(now()*9)*(1-u)},{arms:'clutch'},{dim:.85});return view(lerp(.6,.52,u),0,.02,1.46,0,0,lerp(-.03,.03,u))}],
[A(5),within(5,.5),(u)=>{inBed('bed',shut);lids(1,beat());return view(.5,.01*u,.02,1.5)}],
[within(5,.5),A(6),(u)=>{inBed('bed',tight,{},{dim:.8});listen(.17,-.03,1.525,.12);return view(lerp(.42,.32,ease(u)),lerp(.1,.135,u),0,1.52,.28,0,.05)}],
// 6, 7 Her cot
[A(6),A(7),(u)=>{roofAt('heard',{her:false,his:false});show(standing,-.72,.6,0);standing.rotation.z=0;const a=during(from(6)+.35,from(6)+.75),b=during(to(6)-.15,to(6)+.2);stand(a,b);return view(lerp(.76,.66,u),-.7,.55,.27,.12,.05)}],
[A(7),A(8),(u)=>{roofAt('heard',{her:false});act('dadi',{...shut,pitch:.1,tilt:.05*sin(now()*1.3)},-.45,.62,{arms:'rest',lean:-.02});return view(lerp(1.45,1.0,ease(u)),-.4,.5,lerp(1.24,1.42,ease(u)),.18,.02)}],
// 8, 9 The slipper is taken back
[A(8),A(9),(u)=>{mood('cold');night();show(cotEnd);show(under);hanging(.3);const k=1-during(within(8,.55),A(9)-.05),x=lerp(-.2,.1,k),z=lerp(.03,SOLE-.0015,ease(k*1.3-.3)),on=k>.985,reach=1-during(A(8),within(8,.45));hands(x-.3*reach,z-.07*reach,{curl:lerp(.62,.2,reach),spread:.12+.3*reach,wave:now()});worn.visible=on;if(!on)show(loose,x,KNEE[1],z);show(puddle,.1,-.12,0);ripple(1.1);return view(lerp(.68,.58,ease(u)),lerp(.05,.02,u),-.12,.18,lerp(.75,.55,u),.07)}],
[A(9),A(10),(u)=>{mood('cold');night();show(cotEnd);show(under);hanging(.2);hands(.1+.045*sin(u*PI*1.5),lerp(.25,.2,u),{curl:lerp(.65,.25,u),spread:.55,gap:.052,lift:.8,wave:now()*2});return view(lerp(.46,.4,u),.09,-.12,.215,lerp(.86,.7,u),.08)}],
// 10, 11 Down the stairs, to the pond
[A(10),within(10,.55),(u)=>{mood('heard');show(heavens);show(stairs);show(wetSteps);const s=lerp(.4,3.0,u);treads.forEach((g,i)=>g.visible=i+.25<s);people.dadi.back.visible=true;act('dadi',{},-.27,s*RUN+.1,{arms:'rest',turn:PI,z:-DROP*(s-.45)+.02*Math.abs(sin(s*PI)),tip:.03*sin(s*PI)});return view(lerp(1.7,1.55,u),0,.5,.52,.03,.36)}],
[within(10,.55),A(11),(u)=>{mood('heard',{dim:1.25});show(stairs);show(wetSteps);const s=lerp(2.2,7.2,u);treads.forEach((g,i)=>g.visible=i<s);return view(lerp(.86,.8,u),.18,lerp(.75,1.2,u),lerp(-.42,-.68,u),.06,.72)}],
[A(11),A(12),(u)=>{mood('pond');show(pond);reflect({beside:1,rings:1});act('dadi',{...shut,pitch:.06},-.3,.36,{arms:'rest',z:WATER+.15});const k=ease(u*1.55-.42);return view(lerp(1.8,1.9,k),lerp(-.2,.02,k),.3,lerp(.78,-1.12,k),0,.0)}],
// 12, 13 Silence, then a drop
[A(12),within(12,.4),(u)=>{roofAt('heard',{her:false,o:{dim:1.15}});return view(lerp(2.3,2.45,u),-.7,.6,.75,lerp(.34,.28,u),.3)}],
[within(12,.4),A(13),(u)=>{const calm=during(within(12,.5),to(12));inBed('bed',{...shut,fear:lerp(.7,0,calm),warm:.25*calm,sweat:1-calm},{arms:'clutch'},{dim:.82});return view(lerp(.68,.62,u),0,.02,1.47,0,0,-.02)}],
[A(13),A(14),(u)=>{const hit=A(13)+1.76,t=now()-hit,f=Math.max(0,Math.min(1,(t+.42)/.42)),X=.062,Z=1.487;inBed('bed',{...shut,fear:t>0?.9:.05,tear:t>.05?Math.min(1,t*1.2):0,tilt:t>0?-.05*Math.exp(-4*t)*sin(t*20):0},{},{dim:.8});if(t<0){show(drop,X,lerp(-.62,-.128,f*f),Z);drop.visible=f>0}splash(X,-.13,Z,t/.42);return view(lerp(.4,.3,ease(u)),lerp(.02,.045,u),.02,1.5,0,0,.04)}],
// 14 to 16 She speaks with Dadi’s voice
[A(14),A(15),(u)=>{inBed('bed',{...tight,sweat:1,tear:1},{},{dim:.62});show(curtain,0,lerp(-.12,.03,ease(u)),lerp(.16,0,ease(u)));curtain.rotation.y=.02*sin(now()*1.6);return view(lerp(.62,.55,u),0,.02,1.5,0,0,.02*sin(now()))}],
[A(15),A(16),(u)=>{roofAt('heard',{her:false});show(crouch,-1.5,0,TOP+.17);crouch.position.z+=.012*sin(now()*2);return view(lerp(1.35,1.1,u),-1.32,0,.72,lerp(-.3,-.12,u),.05)}],
[A(16),A(17),(u)=>{inBed('bed',{...tight,sweat:1,tear:1},{},{dim:.6});show(curtain,0,.03,0);const h=kesar.right,k=ease(u*1.3);show(h.parent);h.quaternion.setFromRotationMatrix(OVER);h.position.set(lerp(.5,.315,k),-.24,lerp(1.4,1.45,k));h.hold(lerp(.15,.4,k),.4,now());return view(lerp(.52,.46,u),.03,.02,1.49,0,0,-.03)}],
// 17, 18 But she is not here
[A(17),A(18),(u)=>{const q=Math.abs(sin(now()*23))*.05*bump(to(17),.35);inBed('bed',{blink:.965+q,fear:.85,doubt:.7,sweat:1,yaw:-.04,tear:1},{arms:'clutch'},{dim:.7});show(curtain,0,.06,0);return view(lerp(.44,.38,u),0,.02,1.52,0,0,.02)}],
[A(18),within(18,.38),(u)=>{roofAt('heard',{her:false,his:false,o:{dim:1.15}});return view(lerp(1.5,1.3,u),-1.0,1.1,.62,.3,.34)}],
[within(18,.38),A(19),(u)=>{mood('pond');show(pond);reflect({beside:u<.5?1:0,rings:1,look:.05*u});act('dadi',{...shut,pitch:.06},-.3,.36,{arms:'rest',z:WATER+.15});return view(lerp(2.5,2.2,u),.0,.3,lerp(-.3,-.45,u),0,.0)}],
// 19, 20 The smile
[A(19),A(20),(u)=>{mood('under',{dim:1.55});const talk=now()<to(19)?.12*Math.abs(sin(now()*17)):0;eyes(0,0,0,{open:0,grin:lerp(.62,1,during(to(19)-.25,to(19)+.2))-talk});return view(lerp(.235,.2,u),lerp(.012,0,u),-.08,-.105,lerp(.14,.03,u),0,.04)}],
[A(20),A(21),(u)=>{const k=ease(u);inBed('bed',{...tight,sweat:1,tear:1,tilt:.012*sin(now()*31)},{arms:'clutch'},{dim:lerp(.72,.52,k)});show(curtain,0,lerp(.03,.14,k),lerp(0,-.1,k));return view(lerp(.62,.4,k),0,.02,lerp(1.36,1.47,k),0,0,lerp(-.03,.04,u))}],
// 21, 22 Morning
[A(21),from(21)-.15,(u)=>{mood('dawn');show(sunrise);show(roof);show(cock,-.3,2.6,.85);cock.scale.setScalar(1.25);const t=now()-A(21)-.1,k=Math.max(during(A(21)+.08,A(21)+.2)*(t<.62?.55+.45*Math.abs(sin(t*13)):1)*(1-during(A(21)+1.6,A(21)+1.95)),0);crow(k);cock.rotation.z=.75;return view(lerp(1.15,1.0,u),-.34,2.4,1.12,.03,.0)}],
[from(21)-.15,A(22),(u)=>{const k=during(from(21)+.25,within(21,.75));inBed('morning',{blink:1-during(from(21)-.1,from(21)+.15),look:lerp(-.1,.9,during(from(21)+.15,from(21)+.45)),yaw:.18*k,warm:.4*k,fear:.3*(1-k)});return view(lerp(.7,.56,k),lerp(.02,.33,k),.03,1.5,0,0,.02)}],
[A(22),A(23),(u)=>{mood('morning');show(bed);show(herSheet);act('dadi',{...shut,warm:.25},0,0,{arms:'asleep',lying:true});return view(lerp(.86,.96,ease(u)),.02,.04,lerp(1.46,1.36,ease(u)))}],
// 23, 24 Her feet
[A(23),A(24),(u)=>{mood('dawn',{dim:.9});show(sunrise);show(roof);feetFirst();return view(lerp(1.3,.92,ease(u)),0,lerp(.55,.0,ease(u)),.58,lerp(-.95,-.5,ease(u)),.17)}],
[A(24),A(25),(u)=>{mood('dawn',{dim:lerp(.92,.78,u)});show(sunrise);show(roof);feetFirst();drip([[-.1,-.215,.53],[.1,-.21,.53],[-.075,-.212,.53]],.01,{speed:.8});const k=ease(u);return view(lerp(.6,.44,k),0,-.15,lerp(.59,.6,u),lerp(-.35,-.06,k),lerp(.08,.03,u))}],
// 25 to 27 The question. Her prints walk to his cot while he looks away.
[A(25),clock.total,(u)=>{
 mood('dawn');show(sunrise);show(roof);show(cotEnd);blanket.visible=false;const t=now(),asks=t<A(26),late=t>A(27)-.2
 act('chhotu',{fear:asks?.6:late?.75:.35,look:asks?.6*sin((t-A(25))*1.7):late?.1:0,up:late?-.75:0,pitch:late?.2:.03,doubt:.3},-.78,.2,{arms:'huddle',z:-.155,lying:true})
 show(trail,-.68,-.62,0);trail.rotation.z=0;steps.forEach((g,i)=>g.visible=t>A(25)+1.1+(7-i)*.72)
 return view(lerp(1.62,1.42,ease(u)),-.74,-.2,lerp(.62,.52,ease(u)),lerp(-.1,.06,u),lerp(.12,.2,ease(u)))}]
]
/** Palm towards the bed, fingers to -x: she reaches for his cheek. */
const OVER=new T.Matrix4().makeBasis(new T.Vector3(0,0,-1),new T.Vector3(0,-1,0),new T.Vector3(-1,0,0))
clock.hits=[[to(6)+.1,.4],[A(13)+1.77,.7],[from(16),.5],[to(18)+.05,.7],[to(20)+.6,.8],[from(24)+.05,.7]]
window.shots=rows.map(([a,b])=>[a,b])
play((t,l)=>{const [a,b,f]=rows.find(s=>t<s[1]-1e-6)||rows.at(-1);blanket.visible=mine.visible=asleep.visible=true;people.dadi.back.visible=false;return f(Math.min(1,Math.max(0,(t-a)/(b-a))),l)})
