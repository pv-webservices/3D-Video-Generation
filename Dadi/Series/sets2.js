// Part 2: his eyelids, the stairs, the pond that shows what stands beside Dadi, the morning, and her feet.
import * as T from 'three'
import {G,M,O,L,S,F,V,PI,cos,sin,grid,halo,set,box,now,scene,cam,ease} from './stage.js'
import {LONG,TOP,WIDE,charpai} from './sets.js'
import {COLORS,ring,leg,sandal,dadi,bride} from './cast.js'
const rnd=i=>{const v=sin(i*91.7+1.3)*43758.5453;return v-Math.floor(v)}
// --- Eyelids, fixed to the camera ---
scene.add(cam)
const lid=set('eyelids',cam),upper=G(lid,'upper'),lower=G(lid,'lower'),D=-.05,skin='1c060c'
grid(upper,6,20,(i,j)=>{const x=(j/20-.5)*.03;return [x,-.0035+22*x*x+i*.006,D]},skin);grid(lower,6,20,(i,j)=>{const x=(j/20-.5)*.03;return [x,-.0035+22*x*x-i*.006,D+.0004]},skin)
const blood=halo(lid,[0,.002,D+.004],0xa01c22,.034);blood.material=blood.material.clone()
/** shut 0 to 1. glow is the light that comes through the lids. */
export function lids(shut,glow=0){lid.visible=true;upper.position.y=.028*(1-shut);lower.position.y=.0012-.0252*(1-shut);blood.visible=glow>0;blood.material.opacity=glow}
/** Rings of sound that close in on a point. */
export const sound=set('sound');const rings=[0,1,2,3].map(()=>{const m=M(sound,new T.TorusGeometry(1,.012,6,60),'edffff');m.rotation.x=PI/2;m.userData.moves=true;return m})
export function listen(x,y,z,size=.1,rate=.9){sound.visible=true;sound.position.set(x,y,z);rings.forEach((m,i)=>{const u=(now()*rate+i/4)%1,q=size*(1.15-u);m.scale.set(q,q,.25+1.1*u);m.visible=u<.93})}
// --- Prints: hers always point back the way she came ---
export function footprint(parent,p,{c='5f86d8',turn=0,size=1,left=false}={}){
 const g=G(parent,'print',p),d=left?-1:1;g.rotation.z=turn;g.scale.set(size*d,size,1)
 O(g,[0,-.085,0],[.032,.038,.0025],c);O(g,[.012,-.02,0],[.02,.05,.0025],c);O(g,[0,.045,0],[.043,.038,.0025],c);[[-.031,.1,.0135],[-.012,.107,.0105],[.005,.105,.0095],[.02,.098,.0088],[.033,.087,.008]].forEach(([x,y,r])=>O(g,[x,y,0],[r,r*1.15,.0025],c));return g
}
// --- Stairs, going down and away ---
export const stairs=set('stairs'),RUN=.27,DROP=.175,N=13
for(let i=0;i<N;i++){box(stairs,0,i*RUN+RUN/2,-DROP*i-.09,1.24,RUN,.18,['5c608a','545883'][i%2]);box(stairs,0,i*RUN+.012,-DROP*i-.002,1.24,.024,.012,'8a8fb8')}
for(const d of [-1,1]){for(let j=0;j<16;j++)for(let k=0;k<13;k++)box(stairs,d*.68,j*.3-.35+(k%2)*.15,.42-.2*k,.12,.285,.185,['6a4550','75505a','5f3f4b'][(j*3+k*5)%3]);box(stairs,d*.68,1.7,.56,.2,4.6,.08,'8a6470')}
box(stairs,0,-1.2,-.05,4,2.4,.1,'565a80');for(let i=0;i<5;i++)box(stairs,0,-.42*i-.1,.002,4,.012,.004,'3d4167');box(stairs,0,N*RUN+.3,-1.6,2.4,.05,3.4,'04060f')
export const wetSteps=set('wet steps');export const treads=Array.from({length:N},(_,i)=>footprint(wetSteps,[.3+(i%2?.075:-.075),i*RUN+.135,-DROP*i+.007],{turn:PI+(i%2?-.12:.12),left:i%2>0}))
// --- The pond. There is no water surface: the second world below the bank is the reflection ---
export const WATER=-.16,pond=set('pond'),mirror=G(pond,'mirror',[0,0,2*WATER]);mirror.scale.z=-1
function shore(g){
 O(g,[.95,9.5,3.5],[.42,.02,.42],'fffede');halo(g,[.95,9.3,3.5],0x9fc0ff,3)
 for(let i=0;i<34;i++){const x=(rnd(i)-.5)*7;O(g,[x,9.4,1.9+3.4*rnd(i+50)],[.011+.01*rnd(i+9),.004,.011+.01*rnd(i+9)],'edffff')}
 for(let i=0;i<17;i++)O(g,[-4.1+.52*i,5.4+.5*(i%3),.38+.2*rnd(i)],[.5,.3,.55+.45*rnd(i+4)],['131d43','18244f','101838'][i%3])
 for(const [x,h] of [[-1.75,2.5],[2.35,2.1]]){L(g,[[x,5,0],[x+.05,5,h*.5],[x+.16,5,h]],.05,'101838',[1.4,1,.7]);for(let i=0;i<9;i++){const a=i*.72;L(g,[[x+.16,5,h],[x+.16+.42*cos(a),5,h+.2+.16*sin(a)],[x+.16+.8*cos(a),5-.1*(i%2),h-.12+.3*sin(a)]],.035,'101838',[.7,1.2,.05])}}
}
shore(pond);shore(mirror)
box(pond,0,1.75,WATER+.02,9,3.2,.1,'4c5078');box(pond,0,.42,WATER+.09,9,.6,.12,'63678f');box(pond,0,.13,WATER+.075,9,.02,.13,'3d4167');for(let i=-9;i<10;i++)box(pond,i*.48,.42,WATER+.152,.012,.6,.004,'3d4167')
box(mirror,0,.42,WATER+.09,9,.6,.12,'3a4070')
for(const [x,y,h] of [[-1.05,.05,.7],[-1.16,.0,.95],[-.94,-.02,.6],[1.2,.02,.85],[1.3,-.05,.65],[1.12,-.06,1.0]]){for(const g of [pond,mirror]){L(g,[[x,y,WATER],[x+.02,y,WATER+h*.6],[x+.09,y,WATER+h]],.009,'24406b',[1,1,.3]);O(g,[x+.085,y,WATER+h*.97],[.015,.015,.06],'3d2a35')}}
const pads=G(pond,'lily pads',[0,0,WATER]);for(const [x,y,r] of [[-.75,-1.3,.2],[.95,-1.0,.17],[-1.15,-2.3,.26],[.75,-2.5,.2],[1.3,-1.9,.22]])O(pads,[x,y,0],[r,r*.8,.006],'1d4a52')
const pool=G(pond,'rings',[0,0,WATER]),circles=[0,1,2,3].map(()=>{const m=M(pool,new T.TorusGeometry(1,.007,6,70),'8fb0f0');m.userData.moves=true;return m})
/** The two reflections. Only one of them has anyone standing above it. */
const twin=dadi(mirror);twin.root.position.set(-.3,.36,WATER+.15);twin.poses.rest.visible=true
const other=bride(mirror);other.position.set(.34,.36,WATER+.15);other.rotation.z=.1
export function reflect({beside=1,rings=1,look=0}={}){
 const t=now();twin.root.visible=true;twin.paint(t,{blink:1});twin.head.rotation.set(.06,.01*sin(t*2),0);twin.root.rotation.y=.012*sin(t*2.1);twin.root.scale.set(1+.018*sin(t*3.1),1,1);other.visible=beside>0;other.rotation.y=.014*sin(t*1.7+1);other.rotation.z=.1+look;other.scale.set(1+.02*sin(t*2.7),1,1)
 circles.forEach((m,i)=>{const u=(t*.32+i/4)%1;m.visible=rings>0;m.position.set(.34,.0,0);m.scale.set(.1+1.5*u,.06+.95*u,1-.7*u)})
}
// --- Morning ---
export const sunrise=set('sunrise');O(sunrise,[-.75,10,1.75],[.62,.02,.62],'fff9b8');halo(sunrise,[-.75,9.8,1.75],0xff9a4f,6.5);for(let i=0;i<6;i++)L(sunrise,[[-4+1.5*i,9.7,2.9+.45*sin(i*3)],[-3.1+1.5*i,9.7,2.98+.45*sin(i*3)],[-2+1.5*i,9.7,2.9+.45*sin(i*3)]],.07,i%2?'f3b7a0':'d995a8',[.1,1,.1])
export const cock=set('rooster');{
 const g=cock,body='b4441f',dark='6f2417',gold='e8a13a'
 F(g,[[.13,.03,.05,0],[.17,.07,.12,0],[.24,.088,.15,.01],[.31,.07,.12,-.01],[.35,.03,.05,-.03]],body);for(const d of [-1,1]){O(g,[d*.075,.02,.245],[.022,.105,.062],dark);for(let i=0;i<4;i++)L(g,[[d*.09,-.04+.02*i,.27-.02*i],[d*.098,.05,.235-.022*i],[d*.085,.14,.215-.024*i]],.009,i%2?gold:dark,[1,1,.1])}
 for(let i=0;i<9;i++){const u=i/8-.5;L(g,[[u*.04,.11,.29],[u*.1,.21,.42+.05*cos(u*3)],[u*.16,.33,.4+.03*cos(u*4)],[u*.19,.38,.27+.05*i%.07]],.017,['14373d','1d5a56','0e2430'][i%3],[.7,1.2,1,.1])}
 for(const d of [-1,1]){L(g,[[d*.035,0,.16],[d*.038,.01,.08],[d*.038,0,.008]],.0095,gold);for(const a of [-.6,0,.6])L(g,[[d*.038,0,.008],[d*.038+.045*sin(a),-.05*cos(a),.005]],.007,gold,[1,.4])}
 const neck=G(g,'neck',[0,-.09,.29]);g.neck=neck;F(neck,[[-.05,.06,.07],[.04,.05,.052],[.13,.036,.038],[.17,.03,.03]],gold);for(let i=0;i<12;i++){const a=i*PI/6;L(neck,[[.03*sin(a),-.032*cos(a),.13],[.052*sin(a),-.055*cos(a),.04],[.066*sin(a),-.078*cos(a),-.055]],.009,i%2?'d07a26':gold,[.6,1,.1])}
 O(neck,[0,-.008,.19],[.036,.042,.037],body);for(let i=0;i<5;i++)O(neck,[0,-.035+.02*i,.232+.012*sin(i*1.1)],[.007,.013,.022],'c81f2c');for(const d of [-1,1]){O(neck,[d*.033,-.024,.198],[.007,.009,.009],'fff0ce');O(neck,[d*.038,-.026,.198],[.004,.005,.005],'14121d');O(neck,[d*.013,-.042,.148],[.01,.009,.024],'c81f2c')}
 F(neck,[[-.052,.001,.001],[-.03,.008,.006],[0,.015,.011]],gold).rotation.x=-PI/2;neck.children.at(-1).position.set(0,-.044,.196)
 const jaw=G(neck,'jaw',[0,-.04,.18]);g.jaw=jaw;const q=F(jaw,[[-.042,.001,.001],[0,.012,.007]],'c98328');q.rotation.x=-PI/2
}
export function crow(k){cock.neck.rotation.x=-.75*k;cock.neck.scale.z=1+.28*k;cock.jaw.rotation.x=.75*k}
// --- Dadi's feet ---
const OLD={skin:COLORS.dadi.skin,shade:'8b4a3a',thread:true},feet=(parent,mud)=>[-1,1].map(d=>{const g=leg(parent,OLD);g.scale.set(.96,d,1);if(mud)muddy(g,d);return g})
function muddy(g,d){
 const c='57432b',wet='7a6442',f=g.foot
 const cut=[[-.068,.034,.008,.008],[-.062,.035,.029,.028],[-.045,.037,.039,.039],[-.015,.043,.046,.042],[.02,.04,.042,.042],[.055,.034,.034,.045],[.09,.026,.027,.049],[.122,.02,.022,.0505],[.15,.018,.02,.047],[.172,.017,.016,.038],[.186,.016,.006,.02]]
 grid(f,cut.length-1,34,(i,j)=>{const [x,z,h,w]=cut[i],a=PI*2*j/34,top=.42+.3*sin(j*2.3+d+i*.9),s=sin(a);return [x,w*cos(a)*1.03,Math.max(.0185,z+(s>top?top:s)*h)]},c,true)
 // The sole: mud where the weight falls, skin between.
 for(const [x,y,a,b,q] of [[-.034,.002,.026,.025,c],[-.012,-.014,.022,.017,wet],[.03,-.026,.034,.01,c],[.072,-.022,.024,.018,c],[.108,.004,.026,.038,c],[.098,.026,.018,.014,wet],[.122,-.02,.013,.014,wet],[.16,-.03,.012,.011,c],[.158,.012,.01,.009,c],[.15,.032,.008,.007,wet]])O(f,[x,y,[.0125,.0135,.0125,.0095][Math.min(3,Math.floor((x+.05)/.05))]],[a,b,.0055],q)
 for(let i=0;i<13;i++)O(f,[-.05+.2*rnd(i+d*7),(rnd(i+20)-.5)*.085,.012+.05*rnd(i+33+d)],[.009+.008*rnd(i+2),.009+.007*rnd(i+5),.008],i%3?c:wet)
 for(let i=0;i<6;i++){const a=i*1.05;L(g,[[.036*cos(a),.036*sin(a),-.3-.02*rnd(i)],[.038*cos(a),.038*sin(a),-.345],[.036*cos(a),.036*sin(a),-.39]],.006,c,[.3,1,1.4])}
 L(f,[[.06,-.04,.05],[.04,.0,.066],[.02,.045,.045],[-.02,.05,.012]],.0045,'2f6b3f',[.3,1,1,.2])
}
/** Standing: bare feet under the hem, toes to the viewer. step lifts each foot. */
export const standing=set('her standing feet'),pair=feet(standing,false);pair.forEach((g,i)=>g.rotation.z=-PI/2+(i?.14:-.14));F(standing,[[.185,.29,.2],[.35,.275,.19],[.7,.25,.175],[1.3,.21,.15]],COLORS.dadi.cloth,.03);F(standing,[[.18,.295,.205],[.222,.29,.2]],COLORS.dadi.trim,.03)
export function stand(a,b){pair[0].position.set(-.09,-.035,.42+.085*(1-a));pair[1].position.set(.09,-.035,.42+.085*(1-b))}
export const herCot=set('her cot');charpai(herCot,[0,0,0]);grid(herCot,18,24,(i,j)=>{const u=i/18,a=PI*j/24;return [-1.55+1.47*u,-.33*cos(a),TOP+.02+(.16+.018*sin(u*15)+.03*u**4)*sin(a)]},'3f4f8e');grid(herCot,4,24,(i,j)=>{const a=PI*j/24;return [-.1+.03*i,-.3*cos(a),TOP+.02+(.165-.012*i)*sin(a)]},COLORS.dadi.cloth);L(herCot,Array.from({length:17},(_,j)=>{const a=PI*j/16;return [.02,-.3*cos(a),TOP+.022+.118*sin(a)]}),.009,COLORS.dadi.trim)
const resting=G(herCot,'resting',[0,0,0]);feet(resting,true).forEach((g,i)=>{g.position.set(-.2,i?.1:-.1,TOP+.065);g.rotation.set(0,-1.52,0);g.rotation.x=0});export const toes=resting.children.filter(g=>g.name==='leg')
for(let i=0;i<4;i++)O(herCot,[.0-.05*i,[.12,-.1,.16,-.05][i],TOP+.012],[.05,.045,.006],'4b3a26')
export const mudFloor=set('mud');for(const [x,y,q] of [[.27,-.12,.075],[.31,.06,.05],[.2,.13,.06]])O(mudFloor,[x,y,.004],[q,q*.75,.004],'4b3a26')
export const trail=set('trail');export const steps=Array.from({length:9},(_,i)=>footprint(trail,[(i%2?.085:-.085)+.02*sin(i),-i*.26,.007],{turn:(i%2?-.1:.1),left:i%2>0,c:'5b7fc0'}))
// --- She crouches over his cot ---
export const crouch=set('crouch');{
 const c='0a0f1f',g=crouch;F(g,[[0,.05,.05,0,.52],[.1,.17,.17,0,.44],[.24,.2,.2,0,.3],[.36,.17,.18,0,.14],[.45,.1,.12,0,.02]],c);L(g,[[.42,0,.1],[.2,0,.36],[.0,0,.42],[-.08,0,.36]],.13,c,[1,1.2,1,.7])
 for(const d of [-1,1]){L(g,[[0,d*.12,.4],[.04,d*.3,.24],[-.03,d*.33,.0]],.034,'1b3942',[1.2,1,.8]);for(let i=0;i<4;i++)L(g,[[-.03,d*.33,.0],[-.09,d*(.29+.025*i),.012],[-.13,d*(.28+.03*i),-.015]],.009,'1b3942',[1,1,.2]);for(let j=0;j<4;j++)ring(g,[-.018+.004*j,d*.33,.05+.014*j],.036,.005,'b0142c')}
 O(g,[-.12,0,.36],[.1,.1,.115],'07060d');for(let i=0;i<30;i++){const a=i*.21,r=.095;L(g,[[-.12+r*.5*cos(a),r*.5*sin(a),.44],[-.12+r*cos(a),r*sin(a),.33],[-.13+r*1.05*cos(a),r*1.1*sin(a),.17],[-.14+r*(1+.1*sin(i))*cos(a),r*1.05*sin(a),.05-.03*sin(i*5)]],.012,i%5?'07060d':'16222c',[.6,1,1,.1])}
}
/** Her hair at the edges of the frame when we look down with her. Upright, for the bed set. */
export const curtain=set('curtain');for(const d of [-1,1])for(let i=0;i<15;i++){const u=i/14,x=d*(.15+.12*u);L(curtain,[[x*1.35,-.62,1.95],[x*1.12,-.6,1.72+.05*sin(i)],[x*(.93-.06*sin(i*2)),-.52,1.5],[x*(.86-.12*rnd(i)),-.4,1.3-.12*rnd(i+4)]],.0075,i%4?'07060d':'16222c',[1.3,1.1,.9,.06])}
/** The drop on its way down, in the bed set. */
export const drop=set('drop');F(drop,[[-.012,.001,.001],[-.007,.0075,.0075],[0,.0088,.0088],[.009,.005,.005],[.022,.0006,.0006]],'cfe4ff').rotation.x=-PI/2;O(drop,[-.003,-.004,.004],[.0026,.0026,.0026],'fffede')
export const burst=set('burst');const beads=Array.from({length:8},(_,i)=>{const m=O(burst,[0,0,0],[.0035,.0035,.0035],'cfe4ff');m.userData.moves=true;return m}),crown=M(burst,new T.TorusGeometry(.02,.0022,6,30),'cfe4ff');crown.rotation.x=PI/2;crown.userData.moves=true
export function splash(x,y,z,u){burst.visible=u>0&&u<1;burst.position.set(x,y,z);beads.forEach((m,i)=>{const a=i*PI/4;m.position.set(.055*u*cos(a),-.05*sin(PI*Math.min(1,u*1.2)),.055*u*sin(a));m.scale.setScalar(.0042*(1-u))});crown.scale.setScalar(.25+1.6*u);crown.visible=u<.6}
