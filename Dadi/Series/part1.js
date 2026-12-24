// Part 1: पैर नीचे मत करना. Shot by shot against the supplied track, then the close.
import {T,clock,scene,people,kesar,shin,worn,partner,loose,mood,show,act,view,play,now,ease,lerp,during,bump,PI,sin,cos} from './stage.js'
import {heavens,roof,cots,cotEnd,blanket,thigh,under,puddle,ripple,drip,drops,bed,hisSheet,herSheet,ownPair,placing,village,mist,TOP} from './sets.js'
import {KNEE,SOLE,FLAT,limb,hanging,wet,hands,night,eyes,say,boy} from './moves.js'
const SHOTS=[
[0,1.12,(u,l)=>{mood('roof');night();show(cots,.9,.5,0);act('dadi',{...say(l),look:-.35,up:-.3,pitch:.1,yaw:-.12,fear:.15},.1,-1,{arms:'warn'});act('chhotu',{yaw:.1,pitch:-.12},-.3,-1.75,{arms:'down',turn:PI-.25,size:.84,z:-.1});return view(lerp(1.24,1.1,u),0,-1,1.35,.05,.03)}],
[1.12,2.4,(u,l)=>{mood('roof');night();act('dadi',{...say(l),look:-.1,up:-.12,pitch:.07,doubt:.25,fear:.3},0,-1,{arms:'warn'});return view(lerp(.74,.6,u),.045,-1.1,1.49,-.05,.02)}],
[2.4,5.4,(u)=>{mood('above');show(village);show(mist);const k=ease(u);for(const m of mist.children)m.position.x=m.userData.x+.12*u;return view(lerp(3.5,.86,k),lerp(.1,-.42,k),lerp(.25,.02,k),0,lerp(.5,.1,k),lerp(1.02,1.14,k),0,.8)}],
[5.4,7.05,(u)=>{mood('roof');night();show(cots);act('dadi',{blink:1},.62,.35,{arms:'fan',turn:.5});people.dadi.root.visible=false;return view(lerp(2.35,2.1,u),-.75,.35,.62,lerp(.42,.3,u),.36)}],
[7.05,9.3,(u)=>{const k=ease(u);mood(u<.42?'roof':'cold');night();show(cots);show(under);if(u>.45)eyes(-.62,.1,.24,{open:during(8.5,8.72)*(1-bump(9.02,.05)),look:.4},.8);return view(lerp(1.75,1.0,k),lerp(-.6,-.55,k),-.3,lerp(.66,.29,k),lerp(.3,.06,k),lerp(.27,-.015,k))}],
[9.3,10.75,(u)=>{mood('roof');night();show(cots,.55,.55,0);const k=ease(u*1.25);act('dadi',{pitch:lerp(.26,.12,k),up:lerp(-.7,-.35,k),warm:.4,fear:.15},0,-.75,{arms:'slippers',z:lerp(-.62,0,k),lean:lerp(.3,0,k)});return view(1.2,.02,-.8,lerp(1.02,1.24,k),.12,.05)}],
[10.75,12.3,(u)=>{mood('roof');night();show(cots,.55,.55,0);act('dadi',{pitch:.13,up:-.55,look:lerp(.1,-.4,ease(u*2-1)),yaw:lerp(0,-.12,ease(u*2-1)),warm:.45},0,-.75,{arms:'slippers'});return view(lerp(.92,.84,u),.02,-.85,1.31,lerp(-.12,-.02,u),.03)}],
[12.3,13.6,(u)=>{mood('roof');night();act('dadi',{pitch:.13,up:-.5},0,-.75,{arms:'slippers'});return view(lerp(.5,.43,u),.045,-1.13,lerp(.98,1.0,u),lerp(.35,.12,u),.12)}],
[13.6,15.6,(u)=>{mood('bed');const p=boy({blink:u<.72?0:1,look:.75,up:-.1,yaw:.16,warm:.55});const k=1-during(13.6,14.25),o=during(14.75,15.4);show(ownPair,.475+.32*k,.19-.13*k,1.55+.12*k);show(placing,.5+.32*k+.55*o,.12-.13*k-.1*o,1.58+.12*k+.5*o);return view(lerp(.92,.86,u),.19,.05,1.43,0,0,.05)}],
[15.6,16.6,(u)=>{mood('roof',{dark:.35,from:.9,to:1.5});night();show(cots,.4,.55,0);act('dadi',{pitch:.2,up:-.85,look:.35,fear:.75,doubt:.3},0,-.75,{arms:'fan'});return view(lerp(.7,.64,u),.07,-.85,1.47,.12,.04)}],
[16.6,18.5,(u)=>{mood('bed');boy({look:lerp(-.3,.2,ease(u)),up:.35,warm:.35});return view(lerp(1.32,1.1,ease(u)),.06,.05,1.28,0,0,lerp(-.12,-.05,u))}],
[18.5,21.3,(u)=>{mood('bed');const b=during(19.9,20.5);boy({sweat:1,blink:Math.max(b,bump(19.3,.07)),up:-.15*b,yaw:lerp(-.05,-.2,ease(u)),tilt:lerp(.02,.1,ease(u)),flat:.4});return view(lerp(.66,.58,u),.01,.02,1.49,0,0,.04)}],
[21.3,23.45,(u)=>{mood('roof');night();show(cotEnd);limb(lerp(0,.1,ease(u*1.4-.5)),{back:lerp(.36,.03,during(21.6,23.1)),flex:.1*sin(now()*4)});return view(lerp(1.02,.94,u),lerp(-.02,.08,u),-.12,.56,lerp(.62,.52,u),.2)}],
[23.45,25.2,(u)=>{mood('roof',{dark:.25,from:0,to:.6});night();show(cotEnd);const f=during(23.55,23.98),s=now()-23.98;limb(f,{sway:s>0?.3*Math.exp(-2.6*s)*sin(s*7.5):0});return view(lerp(1.16,.98,ease(u)),.02,-.12,lerp(.44,.36,ease(u)),.3,.08)}],
[25.2,26.65,(u)=>{mood('cold');night();show(cotEnd);show(under);hanging();return view(lerp(.62,.52,u),.06,-.12,.23,lerp(.5,.62,u),.02)}],
[26.65,29.35,(u)=>{mood('cold');night();show(cotEnd);show(under);hanging(.4);const k=during(26.75,28.55),x=lerp(-.16,.1,k),z=lerp(.035,SOLE-.0015,ease(k*1.3-.3)),done=k>.985;hands(x,z,{curl:.62,spread:.1,wave:now()});worn.visible=done;if(!done)show(loose,x,KNEE[1],z);drip([[x-.05,-.15,z-.03],[x+.05,-.16,z-.02]],.01,{speed:1.1});return view(lerp(.7,.56,ease(u)),lerp(.02,.07,u),-.12,lerp(.17,.2,u),lerp(.55,.75,u),.06)}],
[29.35,30.75,(u)=>{mood('cold');night();show(cotEnd);show(under);worn.visible=true;hanging(.2);hands(.1+.03*sin(u*PI),.245-.05*u,{curl:lerp(.3,.75,u),spread:.55,gap:.052,lift:.8,wave:now()*2});return view(lerp(.48,.42,u),.09,-.12,.225,lerp(.72,.86,u),.08)}],
[30.75,31.8,(u)=>{mood('bed',{dim:.86});const o=during(31.05,31.17);boy({blink:1-o,fear:.75*o,yaw:-.08,tilt:.04,sweat:1});return view(lerp(.56,.48,u),0,.02,1.5,0,0,.03)}],
[31.8,35.3,(u)=>{mood('bed',{dim:.9});const k=during(32.45,33.05)*(1-during(34.45,34.85)),f=during(34.4,34.8);boy({look:lerp(-.05,.95,during(32.1,32.4)*(1-during(34.4,34.7))),yaw:.25*k,fear:lerp(.55,1,f),sweat:1,doubt:.3});return view(lerp(.62,.46,Math.max(k,.6*f)),lerp(0,.46,k),.03,lerp(1.5,1.52,k),0,0,.02*sin(u*5))}],
[35.3,36.7,(u)=>{mood('cold');night();show(cotEnd);show(under);worn.visible=true;hanging();wet();return view(lerp(.55,.45,u),.09,-.12,.19,lerp(.15,.3,u),.1)}],
[36.7,37.35,(u)=>{mood('cold');show(under);worn.visible=true;hanging();wet();return view(.46,.12,-.12,.075,.5,.34)}],
[37.35,39.35,(u)=>{mood('cold');night();show(cotEnd);show(under);worn.visible=true;hanging(.4);wet();const k=ease(u*1.35);return view(lerp(.44,.36,k),.1,-.12,.165,lerp(.35,1.12,k),lerp(.08,.42,k))}],
[39.35,41,(u,l)=>{mood('bed',{dim:.85});boy({...say(l),look:-.85,yaw:-.3*ease(u*2),fear:.85,sweat:1});return view(lerp(.62,.55,u),-.03,.02,1.49,0,0,-.05)}],
[41,44.35,(u)=>{mood('bed',{dim:.88});show(bed);show(herSheet);act('dadi',{blink:1,yaw:.05,tilt:-.03},0,0,{arms:'asleep',lying:true});return view(lerp(1.12,.8,ease(u)),.02,.04,lerp(1.32,1.46,ease(u)),0,0,lerp(.07,.02,u))}],
[44.35,48.1,(u,l)=>{mood('bed',{dim:.8,dark:.2,from:1.2,to:1.6});show(bed);show(herSheet);act('dadi',{...say(l),blink:1,yaw:.02},0,0,{arms:'asleep',lying:true});return view(lerp(.6,.46,ease(u)),0,.02,1.51,0,0,lerp(.02,-.03,u))}],
[48.1,50.7,(u)=>{mood('cold');night();show(cotEnd);show(under);worn.visible=true;hanging(.6);const k=during(48.38,49.4),x=lerp(-.55,.16,k);show(partner,x,.075,.046);partner.rotation.z=.12*(1-k);show(kesar.right.parent);const h=kesar.right,o=during(49.55,50.4);h.position.set(x-.325-.55*o,.085,.062);h.quaternion.setFromRotationMatrix(FLAT);h.hold(.12+.35*o,.35,now());show(puddle,.1,-.12,0);ripple(1.1);return view(lerp(.8,.68,u),lerp(-.02,.07,u),-.05,.17,lerp(.32,.42,u),.17)}],
[50.7,52.75,(u)=>{mood('under');show(cotEnd);blanket.visible=true;show(under);worn.visible=true;hanging(.5);show(partner,.16,.075,.046);partner.rotation.z=0;eyes(-.55,.12,.25,{open:during(51.1,51.4),look:lerp(.9,0,during(51.8,52.1)),up:.1});return view(lerp(1.02,.72,ease(u)),lerp(-.24,-.52,ease(u)),-.05,.24,lerp(.12,.02,u),.01)}],
[52.75,58.2,(u)=>{const d=1-during(57.75,58.12);mood('under',{dim:.55+.95*d});eyes(0,0,0,{open:(1-.96*bump(54.35,.07)-.96*bump(56.05,.06))*d,look:.5*sin(now()*.9)*(1-during(55.4,55.9)),up:.05},1);return view(lerp(.52,.33,u),0,-.08,lerp(-.035,-.012,u),lerp(.1,-.04,u),0,lerp(.07,-.02,u))}],
[58.2,59.75,(u)=>{const o=during(58.44,58.53);mood('under',{dim:.55+1.15*o});eyes(0,0,0,{open:1.12*o,grin:during(58.62,58.98),up:0},1);return view(lerp(.4,.33,u),0,-.08,-.035,0,0,.03*sin(now()*3))}],
[59.75,99,(u)=>{
 mood('roof',{dim:.97,dark:.72,from:.36,to:.6});night();show(cotEnd);show(under);const t=now(),asks=t<clock.starts[1];
 act('chhotu',{fear:asks?.75:.45,look:asks?.55*sin((t-59.75)*2.1):.1*sin(t),up:asks?-.35:0,pitch:asks?.12:.02,sweat:asks?1:0},-.78,.2,{arms:'huddle',z:-.155,lying:true})
 blanket.visible=false;show(partner,.1,-.35,.046);partner.rotation.z=-.5
 const e=clock.starts[2]+1.7;if(t>e-.95)eyes(-.66,.05,lerp(-.3,.27,during(e-.9,e)),{open:Math.max(0,during(e,e+.16)-.96*bump(e+1.1,.07)),look:0,grin:during(e+1.5,e+1.9)},.8)
 return view(lerp(1.42,1.3,ease(u)),-.72,-.1,lerp(.66,.6,ease(u)),lerp(.12,-.05,u),.05)}]
].map(([a,b,f])=>[a,Math.min(b,clock.total),f])
clock.hits=[[1.14,.25],[23.98,.8],[28.55,.5],[31.1,.7],[36.75,.3],[38.0,1],[49.4,.6],[51.2,.6],[58.5,1.6]]
window.shots=SHOTS.map(([a,b])=>[a,b])
play((t,l)=>{const [a,b,f]=SHOTS.find(s=>t<s[1])||SHOTS.at(-1);blanket.visible=true;return f(Math.min(1,(t-a)/(b-a)),l)})
