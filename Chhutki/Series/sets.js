// Places and props. The birth room and the well head are Part 1's.
import {T,G,M,O,L,S,F,V,PI,cos,sin,ink,gold,cream,palette,palm,tooth,halo,scene,box,set,lamp,flames,mini,ease,now,bangles} from './stage.js'
const STONE=['536181','645c71','464968','343f5d'],rnd=i=>{const v=sin(i*127.1)*43758.5453;return v-Math.floor(v)}
// --- The house from Part 1 ---
export const room=set('room'),door=G(room,'door',[-.56,1.18,0]),outer=set('outer')
for(let d of [-1,1]){
 box(room,d*1.54,1.4,1.4,1.86,.18,3.2,'693739')
 for(let i=0;i<16;i++)for(let j=0;j<5;j++)box(room,d*(.79+j*.365+.18*(i%2)),1.29,i*.183,.356,.08,.175,['994836','874134','763439','aa5836'][(19*i+7*j)%4])
 box(room,d*.609,1.19,1.35,.11,.162,2.7,'562437');box(room,d*.548,1.142,1.35,.024,.065,2.7,'c36c35')
 lamp(room,[d*.72,.94,1.44]);box(room,d*.72,1,1.397,.244,.33,.076,'48202e')
}
for(let k=0;k<9;k++)box(door,(k+.5)*.124,0,1.33,.121,.077,2.66,k%2?'135068':'183d57')
for(let z of [.15,.95,1.94,2.3]){box(door,.56,-.05,z,1.11,.035,.068,'632e26');for(let i=0;i<9;i++)O(door,[.062+.124*i,-.074,z],[.012,.009,.012],gold)}
for(let i=0;i<11;i++){const x=(i-5)*.153,z=2.18+.43*x*x;O(room,[x,1.047,z],[.047,.038,.044],i%2?'e15225':'ffb53d');L(room,[[x,1.043,z],[x-.021,1.04,z-.09],[x,1.05,z-.14]],.022,'a52d25',[1,.94,.1])}
for(let k=0;k<15;k++){box(outer,(k-7)*.64,3,1,.62,.8,2.15+.53*sin(k*13.41),'192441');for(let z of [1.1,1.62])box(outer,(k-7)*.64,2.58,z,.143,.05,.225,'e18b48')}
box(outer,0,0,-.1,13,13,.18,'242b45')
export const sunrise=set('sunrise');{const d=halo(sunrise,[.5,5.5,2.1],0xffd58a,4.4);O(sunrise,[.5,5.6,2.05],[.42,.02,.42],'fffede');d.renderOrder=-1}
// --- The well head ---
export const well=set('well')
for(let i=0;i<4;i++)for(let j=0;j<20;j++){const a=(j+i*.5)*PI/10;box(well,.73*sin(a),-.73*cos(a),i*.18+.09,.23,.21,.174,STONE[(i+3*j)%4]).rotation.z=a}
O(well,[0,0,.29],[.707,.707,.014],'0b091b')
for(let d of [-1,1])box(well,d*.879,0,1,.109,.13,2,'653c37')
box(well,0,0,1.97,2.16,.154,.142,'754433')
export const wellGlow=halo(G(scene,'glow'),[0,0,.75],0xff9a3c,1.7);wellGlow.parent.visible=false
const ROPE='d7984c'
export const rope=set('rope');L(rope,[[0,0,1.97],[.012,0,1.6],[-.008,0,1.1],[0,0,.6]],.019,ROPE)
function pail(g,c='8a4a2c'){
 F(g,[[0,.17,.17],[.02,.18,.18],[.3,.235,.235],[.32,.24,.24]],c);F(g,[[.3,.215,.215],[.1,.19,.19]],'3a1c22')
 for(const z of [.05,.27])M(g,new T.TorusGeometry(.187+.17*z,.009,8,44),'f6bd65',[0,0,z])
 L(g,[[-.235,0,.3],[-.2,0,.56],[0,0,.72],[.2,0,.56],[.235,0,.3]],.011,'59485c')
}
export const bucket=set('bucket');pail(bucket);L(bucket,[[0,0,.72],[.006,0,1.2],[0,0,3.2]],.016,ROPE)
// --- Inside the dry well ---
export const pit=set('pit'),RW=1.95
for(let i=0;i<20;i++)for(let j=0;j<24;j++){const a=(j+.5*(i%2)-12)*.125;box(pit,RW*sin(a),RW*cos(a)-.45,i*.185+.09,.235,.16+.05*rnd(i*31+j),.178,['4d4a6b','5f5470','413f60','6d5a68'][(i*3+j*7)%4]).rotation.z=-a}
O(pit,[0,.2,-.05],[5.2,5.2,.06],'4a3346')
for(let i=0;i<60;i++){const a=rnd(i)*6.28,q=.5+1.3*rnd(i+90),x=q*sin(a),y=q*cos(a)*.7+.2;if(x*x+(y+.35)**2>.42)L(pit,[[x,y,.012],[x+.07*cos(i),y+.05*sin(i),.02],[x+.15*cos(i),y+.09*sin(i),.012]],.0045,'b98a45')}
for(const [a,z] of [[-.98,1.5],[-.5,2.05],[.52,2.02],[1,1.45],[-.02,2.5]]){const x=1.79*sin(a),y=1.79*cos(a)-.45;box(pit,x,y,z-.03,.26,.2,.05,'48202e').rotation.z=-a;lamp(pit,[x,y-.03*cos(a),z],.95,.8)}
/** Quilts, a water pot and a line of small dupattas: people live here. */
for(let i=0;i<4;i++)F(pit,[[.0,.32,.22,.72,-1.12],[.05+.05*i,.31,.21,.72,-1.12],[.07+.05*i,.28,.18,.72,-1.12]],['a5394d','d99a3c','3f7a86','7a3f7f'][i],.03)
F(pit,[[0,.09,.09,.9,1.12],[.14,.17,.17,.9,1.12],[.27,.13,.13,.9,1.12],[.32,.07,.07,.9,1.12],[.36,.09,.09,.9,1.12]],'b4532f')
export const pitRope=set('pit rope');L(pitRope,[[0,.55,4.6],[.02,.55,2.8],[-.01,.55,.9]],.017,ROPE)
export const rows=set('rows');for(let i=0;i<13;i++){const a=(i-6)*.205;mini(rows,i,[1.45*sin(a),1.45*cos(a)-.45,.66+.05*sin(i*5)]).rotation.z=-a*.7}
for(let i=0;i<14;i++){const a=(i-6.5)*.18;mini(rows,i+4,[1.72*sin(a),1.62*cos(a)-.42,1.12+.05*sin(i*3)]).rotation.z=-a*.7}
// The hatch to the lower well, in front of the rope.
export const hatch=set('hatch'),lid=G(hatch,'lid',[-.4,-.35,.03]);
for(let j=0;j<18;j++){const a=j*PI/9;box(hatch,.47*sin(a),-.35-.47*cos(a),.02,.17,.13,.07,STONE[j%4]).rotation.z=a}
O(hatch,[0,-.35,.012],[.42,.42,.034],'05040f')
for(let j=0;j<6;j++)box(lid,.07+.133*j,0,.02,.128,.62-.045*Math.abs(j-2.5)**1.6,.045,j%2?'6d4030':'7f4c34')
for(const y of [-.16,.16])box(lid,.4,y,.052,.76,.07,.025,'48202e');M(lid,new T.TorusGeometry(.05,.011,8,30),'f6bd65',[.68,0,.075])
export const downRope=set('down rope');L(downRope,[[0,-.35,2.6],[.01,-.35,1.4],[0,-.35,-.4]],.017,ROPE);['a87440','7b5236','4b3129','261a24','100b16'].forEach((c,i)=>L(downRope,[[0,-.35,.34-.06*i],[0,-.35,.31-.06*i],[0,-.35,.27-.06*i]],.0185+.0004*i,c))
// --- Shafts, built along the lens so the camera can look straight up or down ---
function shaft(name,tint,n=14){const g=set(name);for(let i=0;i<n;i++)for(let j=0;j<18;j++){const a=(j+.5*(i%2))*PI/9;box(g,.9*sin(a),i*.2,.9*cos(a),.31,.19,.17+.05*rnd(i*17+j),tint[(i*3+j*5)%4]).rotation.y=a}return g}
export const up=shaft('looking up',['3a4468','4a4560','2f3553','272d4a'])
for(let j=0;j<11;j++){const a=(j-5)*.21;box(up,.98*sin(a),2.72,-.92*cos(a),.24,.3,.22+.04*rnd(j+3),STONE[j%4]).rotation.y=-a}
O(up,[0,5.2,0],[3,.02,3],'1b2c5c');for(let i=0;i<34;i++){const a=rnd(i+7)*6.28,q=1.5*rnd(i+50);O(up,[q*sin(a),5.1,q*cos(a)],[.011,.004,.011],'edffff')}
O(up,[-.42,5.12,.5],[.2,.01,.2],'edffff');halo(up,[-.42,5.05,.5],0xa9c8ff,1.3)
export const down=shaft('looking down',['4d4a6b','5f5470','413f60','6d5a68'],18)
O(down,[0,3.75,0],[1.2,.03,1.2],'3b2a3c')
/** Twenty-seven lamps on the floor, with the faces above them looking up. */
export const floorLamps=Array.from({length:27},(_,i)=>{const ring=i<9?0:1,a=ring?(i-9)*PI/9:i*PI*2/9+.2,q=ring?.76:.42,g=mini(down,i,[q*sin(a),ring?3.45:3.22,q*cos(a)],{withLamp:false});g.scale.setScalar(.62);g.lamp=lamp(g,[0,-.42,-.17],.8,.62);return g})
export const deep=shaft('lower well',['26304f','2f2c47','1d2440','191d36'],16)
O(deep,[0,3.4,0],[1.2,.02,1.2],'04030c')
export const ledge=set('ledge');box(ledge,0,1.28,-.44,1.02,.42,.13,'59617f');for(let i=0;i<5;i++)box(ledge,-.4+.2*i,1.06,-.45+.012*(i%2),.19,.05,.12,STONE[i%4])
/** Two old hands that come up from below and hold Chhutki on the ledge. */
export const oldHands=set('old hands')
for(const d of [-1,1]){
 const c=palette.aapa[0]
 L(oldHands,[[d*.36,.98,-1.1],[d*.33,.93,-.62],[d*.25,.87,-.24],[d*.17,.83,-.1]],.052,c,[1.3,1.1,.9,.85]);L(oldHands,[[d*.37,1,-1.2],[d*.355,.965,-.86],[d*.335,.935,-.64]],.078,palette.aapa[1])
 for(let i=0;i<4;i++)L(oldHands,[[d*.17,.83,-.11-.022*i+.03],[d*.11,.795,-.09-.026*i+.03],[d*.045,.8,-.085-.027*i+.03]],.0135,c,[1.35,1,.75])
 L(oldHands,[[d*.18,.82,-.09],[d*.14,.78,-.02],[d*.1,.785,.03]],.015,c,[1.4,1,.75])
}
for(let i=0;i<4;i++)L(oldHands,[[.19,.86,-.23-.018*i],[.25,.8,-.235-.018*i],[.31,.87,-.25-.018*i],[.26,.94,-.25-.018*i],[.19,.86,-.23-.018*i]],.013,i%2?'b9402f':'fff0ce')
L(oldHands,[[.25,.8,-.26],[.29,.77,-.33],[.27,.79,-.41]],.016,'fff0ce',[1,1.5,.4])
// --- Bread ---
const roti=(g,x,y,z,q=1,i=0)=>{O(g,[x,y,z],[.115*q,.115*q,.006],'e9bd7c');for(let k=0;k<7;k++){const a=rnd(k+i*7)*6.28,m=.085*q*rnd(k+i*5+3);O(g,[x+m*cos(a),y+m*sin(a),z+.0052],[.013*q*(.5+rnd(k+i)),.011*q,.0022],'8c4a26')}}
export const rotis=set('rotis'),STEP=.0125
O(rotis,[0,0,-.012],[.2,.2,.012],'b8bccb');M(rotis,new T.TorusGeometry(.195,.008,8,60),'dfe3ee',[0,0,-.004]);box(rotis,0,.1,-.07,2,1,.1,'6b3a2e')
for(let i=0;i<27;i++)roti(rotis,.006*sin(i*4),.006*cos(i*3),i*STEP,1,i)
export const extra=set('one more');roti(extra,0,0,0,1.02,40)
export const bitten=set('first bite');{const g=bitten;roti(g,0,0,0,.9,51);O(g,[.085,-.055,.002],[.04,.036,.012],'d8a35f')}
export const crumbs=set('bucket of bites');pail(crumbs);for(let i=0;i<19;i++){const a=i*2.4,q=.045*Math.sqrt(i);O(crumbs,[q*cos(a),q*sin(a),.25+.01*(i%3)],[.038,.032,.013],i%3?'e9bd7c':'c98d4e').rotation.set(rnd(i),rnd(i+5),a)}
/** A clay stove, a pan and dough on a board. */
export const hearth=set('hearth')
box(hearth,0,-.42,.42,1.25,.52,.84,'8d4b35');F(hearth,[[.84,.24,.2,-.42,-.32],[.98,.22,.18,-.42,-.32],[1,.17,.14,-.42,-.32]],'b4633f');O(hearth,[-.32,-.42,1.012],[.19,.17,.012],'221a26');roti(hearth,-.32,-.42,1.03,1.1,5)
O(hearth,[.24,-.5,.86],[.22,.19,.02],'c98d4e');roti(hearth,.24,-.5,.884,1.2,60);O(hearth,[.49,-.36,.9],[.075,.07,.055],'f0d3a0')
const pin=set('rolling pin');export {pin};L(pin,[[-.2,0,0],[-.12,0,0],[.12,0,0],[.2,0,0]],.024,'a5653a',[.5,1.1,1.1,.5])
// --- Hands and feet ---
export function handOf(name,skin,hem){const g=set(name),a=palm(g,skin,!!hem);a.rotation.set(0,PI,PI);a.scale.x=-1;if(hem)bangles(a,hem);return g}
export const thief=handOf('thief',palette.shadow[0]),empty=handOf('empty fist',palette.dai[0],'642570'),wrist=handOf('her wrist',palette.aapa[0]),stolen=[tooth(thief),tooth(thief)],dropped=[tooth(empty),tooth(empty)]
L(thief,[[0,-.002,-.045],[0,-.006,-.14],[0,-.014,-.34]],.066,palette.shadow[1],[.92,1.05,1.3])
/** One small finger held in a smaller fist. */
export const grip=set('grip')
{const c=palette.noori[0],k='fbb48a';L(grip,[[.3,.02,-.05],[.16,.01,-.02],[.06,0,0],[-.035,0,.004]],.0155,c,[2.1,1.35,1,.8]);O(grip,[-.036,0,.004],[.0125,.0125,.0125],c);O(grip,[-.04,-.008,.008],[.007,.006,.007],'f7bb8e')
 for(let j=1;j<4;j++)L(grip,[[.17,.02,-.035*j],[.12,-.012,-.03*j],[.155,-.02,-.026*j-.01],[.2,.01,-.03*j]],.0155,c)
 O(grip,[.012,.022,-.004],[.031,.022,.034],k);for(let j=0;j<4;j++)L(grip,[[-.014+.0165*j,.026,.03],[-.015+.0165*j,-.006,.026],[-.015+.0165*j,-.022,.003],[-.014+.0165*j,-.012,-.017]],.0088,k,[1,1.05,1,.85]);L(grip,[[.045,.02,-.03],[.024,-.015,-.031],[.002,-.021,-.021]],.009,k)
 L(grip,[[.012,.03,-.03],[.006,.05,-.1],[-.02,.07,-.2]],.034,k,[.75,1,1.1]);L(grip,[[-.004,.052,-.12],[-.02,.07,-.21],[-.03,.09,-.3]],.05,'fff0ce',[1,1.1,1.2])}
/** Both fists on a taut rope, seen close. The rope runs down the frame. */
export const fists=set('fists')
{const c=palette.noori[0];L(fists,[[0,0,.6],[0,0,0],[0,0,-.6]],.019,ROPE);for(let i=0;i<38;i++)S(fists,[[-.017,-.009,-.58+.031*i],[0,-.0205,-.571+.031*i],[.017,-.009,-.562+.031*i]],.0022,'8c5a2c')
 for(const [z,d] of [[.07,1],[-.06,-1]]){O(fists,[d*.018,.03,z],[.047,.026,.052],c);for(let j=0;j<4;j++)L(fists,[[d*.045,.02,z+.036-.024*j],[d*.024,-.026,z+.037-.024*j],[-d*.012,-.033,z+.036-.024*j],[-d*.031,-.012,z+.034-.024*j]],.0142,c,[1.1,1.05,1,.8]);L(fists,[[d*.05,.0,z+.03],[d*.03,-.038,z+.05],[-d*.004,-.043,z+.05]],.015,c,[1.1,1,.75])
  L(fists,[[d*.045,.035,z-.004],[d*.13,.05,z-.05],[d*.34,.09,z-.2]],.043,c,[.78,1,1.2]);for(let j=0;j<5;j++)M(fists,new T.TorusGeometry(.043,.0052,8,34),j%2?gold:'841635',[d*(.125+.012*j),.05+.002*j,z-.046-.008*j]).quaternion.setFromUnitVectors(V(0,0,1),V(d*.8,.12,-.5).normalize())}}
/** The false sister's feet: heels where the toes should be. */
export const feet=set('feet')
{const c=palette.aapa[0];F(feet,[[.27,.33,.24],[.31,.335,.245],[.7,.31,.23],[1.2,.24,.18]],palette.aapa[1],.05);F(feet,[[.255,.334,.244],[.275,.336,.246]],'dddae6',.05)
 for(const d of [-1,1]){const g=G(feet,'foot',[d*.125,0,0]);g.rotation.z=-d*.17
  L(g,[[0,0,.33],[0,0,.2],[0,-.012,.1]],.05,c,[1.1,.85,.95]);O(g,[0,-.035,.05],[.05,.056,.05],c);L(g,[[0,-.03,.05],[0,.09,.06],[0,.2,.035]],.052,c,[.9,1,.92]);for(const k of [-1,1])O(g,[k*.047,0,.115],[.014,.018,.018],'b5715a')
  for(let j=0;j<5;j++)L(g,[[(j-2)*.021,.2,.03],[(j-2)*.026,.25-.007*Math.abs(j-1),.025],[(j-2)*.027,.275-.012*j,.018]],.0135,c,[1,1,.8])
  S(g,[[-.03,-.083,.05],[0,-.091,.056],[.03,-.083,.05]],.0025,'8b4a42');S(g,[[-.024,-.086,.034],[0,-.0915,.038],[.024,-.086,.034]],.002,'8b4a42');M(g,new T.TorusGeometry(.052,.006,8,40),'d5dce9',[0,-.006,.155])}}
/** Cut black hair, and later the ash with two fangs in it. */
export const hairs=set('hair on the floor');for(let i=0;i<70;i++){const a=rnd(i)*6.28,q=.3*rnd(i+33);L(hairs,[[q*cos(a),q*sin(a)*.7,.012],[q*cos(a+.7)+.05,q*sin(a+.7)*.7,.03+.03*rnd(i+4)],[q*cos(a+1.5),q*sin(a+1.5)*.8,.02],[1.25*q*cos(a+2.2),1.1*q*sin(a+2.2),.008]],.007,i%5?'110e20':'3d2a4a',[.4,1,1,.1])}
export const ashes=set('ashes');O(ashes,[0,0,0],[.33,.26,.022],'4d4456');for(let i=0;i<50;i++){const a=rnd(i+11)*6.28,q=.3*Math.sqrt(rnd(i+71));O(ashes,[q*cos(a),q*sin(a)*.8,.016],[.02+.02*rnd(i),.017,.008],['6b6072','393143','857a88'][i%3])}
for(const d of [-1,1]){const f=tooth(ashes);f.scale.setScalar(4.2);f.position.set(d*.075,-.03+.03*d,.075);f.rotation.set(.2,d*1.25,d*.45)}
/** The empty wrap Noori is left with. */
export const wrap=set('empty wrap');{const c=cream;for(let i=0;i<5;i++)L(wrap,[[-.21+.012*i,-.24,1.2-.03*i],[-.09,-.36-.012*i,1.13-.03*i],[.06,-.39,1.12-.026*i],[.17,-.33,1.14-.03*i]],.036,i%2?'f7cf9c':c,[.6,1.1,1,.5]);L(wrap,[[-.02,-.39,1.08],[-.05,-.41,.93],[-.02,-.4,.78]],.045,c,[1,1.1,.3]);L(wrap,[[.05,-.39,1.06],[.07,-.41,.95],[.05,-.41,.86]],.035,'f7cf9c',[1,1,.2]);for(let i=0;i<3;i++)L(wrap,[[-.12,-.39-.01*i,1.15-.04*i],[0,-.43,1.11-.04*i],[.1,-.41,1.13-.04*i]],.004,'e68b46')}
// --- The village at the well, each with a lamp ---
export const mothers=set('mothers');for(let i=0;i<9;i++){const a=(i-4)*.36;mini(mothers,i,[1.55*sin(a),1.35*cos(a)-.1,1.42+.06*sin(i*3.6)],{fangs:true,seated:false,cloth:['581e42','22457a','264963','422e61','133d57'][i%5]}).rotation.z=-a*.6}
/** Shadows on the curved wall. Built after the shading pass so that they stay flat. */
export const shades={}
export function castShadows(){
 const ink=new T.MeshBasicMaterial({color:0x120c24,fog:false,side:T.DoubleSide}),pale=new T.MeshBasicMaterial({color:0x1f1838,fog:false,side:T.DoubleSide})
 const flat=(g,pts,mat=ink,y=0)=>{const s=new T.Shape(new T.SplineCurve([...pts,pts[0]].map(p=>new T.Vector2(...p))).getPoints(pts.length*6));const m=new T.Mesh(new T.ShapeGeometry(s),mat);m.rotation.x=PI/2;m.position.y=y;g.add(m);return m}
 shades.all=set('shadows');shades.girls=[]
 // Seven hooded girls, low on the wall.
 for(const [i,a] of [-1.06,-.84,-.6,.64,.84,1.02,1.2].entries()){
  const g=new T.Group();g.position.set(1.66*sin(a),1.66*cos(a)-.45,0);g.rotation.z=-a;shades.all.add(g);shades.girls.push(g);const h=.1*sin(i*2.7)
  flat(g,[[-.29,.04],[.29,.04],[.27,.55+h],[.2,.8+h],[.15,.9+h],[.17,1.06+h],[.1,1.22+h],[0,1.27+h],[-.1,1.22+h],[-.17,1.06+h],[-.15,.9+h],[-.2,.8+h],[-.27,.55+h]],pale)
 }
 // The one too many, in profile: a bent head, hair to the floor, and a bundle that rocks.
 const s=new T.Group();s.position.set(-.1,1.2,0);shades.all.add(s);shades.extra=s
 flat(s,[[-.52,.42],[-.1,.36],[.3,.38],[.62,.46],[.6,.62],[.3,.74],[.1,.86],[.13,1.1],[.13,1.34],[.02,1.5],[-.02,1.56],[-.24,1.52],[-.36,1.3],[-.4,.9]])
 flat(s,[[-.03,1.52],[.05,1.56],[.13,1.575],[.165,1.62],[.158,1.66],[.215,1.69],[.185,1.75],[.18,1.82],[.13,1.93],[.02,1.99],[-.12,1.96],[-.21,1.84],[-.22,1.66],[-.14,1.54]])
 for(let i=0;i<9;i++){const w=-.02*i;flat(s,[[-.06+w,1.9-.012*i],[-.2+w,1.72],[-.27+1.5*w,1.3],[-.33+2*w,.85],[-.36+2.3*w,.42-.02*(i%3)],[-.315+2.3*w,.44],[-.27+2*w,.9],[-.2+1.5*w,1.35],[-.13+w,1.7]],ink,-.002)}
 const arms=new T.Group();arms.position.set(.12,-.006,1.28);s.add(arms);shades.arms=arms
 const put=pts=>flat(arms,pts.map(([x,z])=>[x-.12,z-1.28]))
 put([[-.16,1.36],[-.08,1.44],[.12,1.2],[.36,1.03],[.6,1.1],[.66,1.18],[.7,1.13],[.66,1.03],[.42,.92],[.1,1.0]])
 put([[.1,1.12],[.24,1.0],[.48,1.02],[.66,1.18],[.62,1.34],[.44,1.32],[.24,1.28]])
 // The baby in profile, face up: brow, nose, lips, chin, with one small fist in the air.
 put([[.5,1.3],[.47,1.4],[.5,1.475],[.575,1.52],[.65,1.515],[.69,1.5],[.7,1.475],[.735,1.465],[.725,1.44],[.74,1.42],[.725,1.4],[.725,1.37],[.68,1.31],[.6,1.26]].map(([x,z])=>{const a=.75,u=x-.6,v=z-1.38;return [.6+u*Math.cos(a)-v*Math.sin(a),1.38+u*Math.sin(a)+v*Math.cos(a)]}))
 put([[.36,1.28],[.355,1.4],[.33,1.45],[.345,1.5],[.385,1.515],[.42,1.49],[.42,1.445],[.4,1.4],[.42,1.28]])
}
/** The thread of hair from the shadow to the floor. */
export const thread=set('thread');L(thread,[[.16,1.12,1.36],[.3,.95,.95],[.24,.5,.4],[.1,.1,.06],[.03,-.2,.03]],.012,'0a0715')
// --- Rope, water and what goes down on them ---
for(let i=0;i<4;i++)L(wrist,[[-.05,-.012,-.03-.017*i],[0,-.05,-.036-.017*i],[.05,-.012,-.03-.017*i],[0,.045,-.034-.017*i],[-.05,-.012,-.03-.017*i]],.012,i%2?'b9402f':'fff0ce');L(wrist,[[.03,-.045,-.07],[.05,-.06,-.13],[.035,-.055,-.2]],.017,'fff0ce',[1,1.5,.4])
L(wrist,[[0,0,-.13],[0,-.01,-.24],[0,-.016,-.42]],.068,palette.aapa[1],[.95,1.1,1.3])
export const haul=set('hauling rope');L(haul,Array.from({length:8},(_,i)=>[-1.05+.42*(i-1.6),-.69+.27*(i-1.6),1.05+.012*sin(i*2)]),.019,ROPE)
export const pool=set('water');O(pool,[0,0,.52],[.69,.69,.012],'2d7fa6');export const ripples=[0,1,2].map(i=>M(pool,new T.TorusGeometry(.2,.008,6,44),'b9ecff',[0,0,.535]))
export const deepWater=set('under water');for(let i=0;i<46;i++)O(deepWater,[1.6*(rnd(i)-.5),.9*rnd(i+9)-.45,2.9*rnd(i+20)],Array(3).fill(.008+.022*rnd(i+3)),'b9ecff');for(let i=0;i<7;i++)L(deepWater,[[(i-3)*.42,1.3,3.6],[(i-3)*.36+.1,1.4,2],[(i-3)*.5,1.3,.4]],.03,'2f7f9f',[.3,1,.2])
export const potli=set('bundle');F(potli,[[0,.05,.05],[.02,.11,.11],[.09,.14,.14],[.16,.1,.1],[.2,.035,.035],[.24,.06,.06],[.28,.085,.07]],cream,.05);for(let i=0;i<3;i++)M(potli,new T.TorusGeometry(.043,.009,8,30),'b9402f',[0,0,.193+.011*i]);for(let i=0;i<4;i++)L(potli,[[-.1,-.09,.04+.03*i],[0,-.143,.05+.03*i],[.1,-.09,.04+.03*i]],.004,'e68b46');L(potli,[[0,0,.2],[0,0,3.2]],.014,ROPE)
export const cutTop=set('rope above'),cutLow=set('rope below');L(cutTop,[[0,0,0],[0,0,1.6]],.019,ROPE);L(cutLow,[[0,0,0],[0,0,-1.6]],.019,ROPE)
for(const [g,d] of [[cutTop,-1],[cutLow,1]])for(let i=0;i<7;i++)L(g,[[.01*cos(i),.01*sin(i),0],[.025*cos(i),.025*sin(i),d*.05]],.0035,'e8b878')
export const sickle=set('sickle');{const m=M(sickle,new T.TorusGeometry(.17,.013,6,40,PI*1.15),'d5dce9');m.rotation.x=PI/2;m.scale.set(1,1,.5);L(sickle,[[.17,0,0],[.18,.0,-.09],[.19,0,-.2]],.021,'7f4c34')}
export const shawl=set('lowered shawl');for(let i=0;i<4;i++)L(shawl,[[-.03+.022*i,-.01*i,2.4],[-.045+.026*i,.01*i,1.2],[-.03+.024*i,0,.35],[-.02+.016*i,0,.04]],.03,i%2?'2f4f86':'4a72b0',[1.6,1.3,1.4,.9]);L(shawl,[[.03,-.04,2.4],[.045,-.035,1.2],[.03,-.035,.05]],.005,'dddae6');O(shawl,[0,0,.02],[.055,.05,.05],'1d304f')
export const floorLamp=set('lamp on the floor');lamp(floorLamp,[0,0,0],1.25,.95).traverse(o=>{if(o.isSprite)o.material.depthTest=false})
// --- Morning ---
export const visitors=set('visitors');for(const [i,x,c] of [[1,-.24,'22457a'],[3,.26,'581e42']]){const g=mini(visitors,i,[x,0,1.42],{fangs:true,seated:false,withLamp:false,cloth:c});S(g,[[-.03,-.149,-.058],[0,-.158,-.07],[.03,-.149,-.058]],.004,'7a2a36')
 const s=['e8a578','f0b086'][i>1?1:0];for(const d of [-1,1])L(g,[[d*.19,-.02,-.3],[d*.21,-.19,-.44],[d*.09,-.31,-.4]],.036,s,[1.1,1,.8])}
O(visitors,[-.24,-.33,1.06],[.2,.045,.2],'221a26');M(visitors,new T.TorusGeometry(.2,.009,8,44),'59485c',[-.24,-.35,1.06]).rotation.x=PI/2;F(visitors,[[.86,.1,.09,-.33,.26],[.9,.135,.115,-.33,.26],[1.03,.13,.11,-.33,.26],[1.11,.07,.06,-.33,.26],[1.17,.1,.08,-.33,.26]],'e6d3ae',.05);O(visitors,[.26,-.33,1.165],[.085,.07,.03],cream)
