// Dadi's village: the roof with its cots, the bed seen from above, the dark under it and the whole village from the sky.
import {T,G,M,O,L,S,F,V,PI,cos,sin,grid,halo,set,box,flames,now,scene} from './stage.js'
import {sandal,sleeper,ring,COLORS} from './cast.js'
const rnd=i=>{const v=sin(i*127.1+3.7)*43758.5453;return v-Math.floor(v)},WOOD='7d4a2c',DARKWOOD='5a3220',ROPE='c9a467',ROPE2='a37f49'
// --- Sky ---
export const heavens=set('sky')
O(heavens,[1.35,10,4.35],[.5,.02,.5],'fffede');halo(heavens,[1.35,9.8,4.35],0x9fc0ff,3.6);for(const [x,z,q] of [[1.2,4.5,.09],[1.5,4.2,.13],[1.42,4.6,.06]])O(heavens,[x,9.97,z],[q,.01,q*.8],'f3f7ff')
for(let i=0;i<64;i++){const x=(rnd(i)-.5)*9,z=1.8+5.2*rnd(i+70),q=.008+.013*rnd(i+31);if(Math.hypot(x-1.35,z-4.35)>.75)O(heavens,[x,10,z],[q,.004,q],'edffff')}
for(let i=0;i<4;i++)L(heavens,[[-4+1.9*i,9.6,2.9+.5*sin(i*4)],[-3.2+1.9*i,9.6,2.97+.5*sin(i*4)],[-2.1+1.9*i,9.6,2.9+.5*sin(i*4)]],.05,'33437c',[.1,1,.1])
export function lantern(parent,p,size=1){
 const g=G(parent,'lantern',p);g.scale.setScalar(size)
 F(g,[[0,.07,.07],[.018,.075,.075],[.05,.052,.052],[.062,.045,.045]],'3d4152');F(g,[[.205,.044,.044],[.225,.05,.05],[.25,.03,.03],[.275,.022,.022],[.28,.001,.001]],'3d4152')
 for(const a of [.4,1.6,2.75,3.9,5.1]){L(g,[[.045*cos(a),.045*sin(a),.06],[.062*cos(a),.062*sin(a),.13],[.044*cos(a),.044*sin(a),.208]],.0042,'59607a')}
 L(g,[[-.055,0,.22],[-.075,0,.3],[0,0,.36],[.075,0,.3],[.055,0,.22]],.0042,'59607a')
 const f=G(g,'flame',[0,0,.075]);flames.push(f);F(f,[[0,.014,.014],[.035,.026,.026],[.105,.001,.001]],'fff9b8');halo(f,[0,-.05,.05],0xff9a3f,1.15);halo(f,[0,-.06,.05],0xffc879,.36);return g
}
// --- The roof, standing height ---
export const roof=set('roof')
box(roof,0,4,-.05,12,12,.1,'565a80');for(let i=0;i<13;i++)box(roof,(i-6)*.62,4,.003,.012,12,.004,'3d4167');for(let j=0;j<16;j++)box(roof,0,-1.7+j*.62,.003,12,.012,.004,'3d4167')
for(let i=0;i<21;i++)for(let j=0;j<4;j++)box(roof,(i-10)*.42+(j%2)*.21,2.62,.1+.185*j,.405,.17,.172,['8d5a4f','9a6455','7f5149','a26b58'][(i*3+j*5)%4])
box(roof,0,2.6,.815,9,.26,.07,'b08070')
lantern(roof,[-.62,2.52,.85],1.25);F(roof,[[.85,.075,.075,2.55,.93],[.9,.13,.13,2.55,.93],[1.0,.14,.14,2.55,.93],[1.08,.09,.09,2.55,.93],[1.11,.055,.055,2.55,.93],[1.14,.075,.075,2.55,.93]],'b4532f')
for(const x of [-2.1,1.62])L(roof,[[x,2.42,0],[x,2.42,1.95]],.024,DARKWOOD);L(roof,Array.from({length:13},(_,i)=>[-2.1+.31*i,2.42,1.9-.13*sin(PI*i/12)]),.006,ROPE)
for(const [i,[x,w,h,c]] of [[-1.52,.36,.5,'c8455a'],[-1.05,.3,.42,'e9dcc3'],[.1,.34,.55,'2f8c84'],[.55,.26,.38,'e0953a'],[1.02,.36,.5,'6a5bb0']].entries())
 grid(roof,14,12,(a,b)=>[x+w*(b/12-.5),2.41+.028*sin(b*1.3+i)*(a/14),1.84-.05*(i%2)-h*a/14+.012*sin(b*.9)],c)
// Neighbours' houses, the neem tree and the temple on the far side of the pond.
for(let i=0;i<12;i++){const x=(i-5.5)*.92,h=.65+.75*rnd(i+4);box(roof,x,6.4+.5*(i%2),h/2,.86,.8,h,['1f2a57','243062','1b2550'][i%3]);if(rnd(i+9)>.4)box(roof,x+.12,5.95+.5*(i%2),h*.62,.13,.03,.17,'ffd98a')}
F(roof,[[0,.5,.5,7.6,-1.55],[1.2,.46,.46,7.6,-1.55],[1.9,.28,.28,7.6,-1.55],[2.3,.08,.08,7.6,-1.55],[2.42,.1,.1,7.6,-1.55],[2.62,.01,.01,7.6,-1.55]],'1c2653');L(roof,[[-1.55,7.6,2.6],[-1.55,7.6,2.98]],.014,'1c2653');grid(roof,6,6,(a,b)=>[-1.55+.3*b/6,7.6,2.97-.2*a/6*(1-b/6)-.03*sin(b)],'d0632c')
{const c='131b3f';L(roof,[[2.5,5.4,0],[2.42,5.4,1.1],[2.15,5.4,2.1],[1.75,5.4,2.9]],.12,c,[1.3,1,.75,.3]);for(const [x,z,q] of [[2.45,2.1,.62],[1.95,2.65,.6],[2.6,2.9,.72],[1.6,3.05,.36],[2.1,3.35,.5]])O(roof,[x,5.5,z],[q,.4,q*.72],c);for(let i=0;i<26;i++){const a=rnd(i)*6.28,q=.55+.4*rnd(i+40);O(roof,[2.2+q*cos(a)*1.05,5.25,2.75+q*sin(a)*.9],[.13,.05,.05],i%3?'1a2450':c).rotation.y=a}}
// --- A cot, along x with its foot at the origin ---
export const LONG=1.86,WIDE=.8,TOP=.52
export function charpai(parent,p,{simple=false}={}){
 const g=G(parent,'charpai',p),post=[[0,.03,.03],[.03,.036,.036],[.09,.026,.026],[.13,.036,.036],[.18,.028,.028],[.34,.03,.03],[.41,.043,.043],[.54,.043,.043],[.575,.032,.032],[.6,.036,.036],[.625,.012,.012]]
 for(const x of [0,-LONG])for(const y of [-WIDE/2,WIDE/2])F(g,post.map(([z,a,b])=>[z,a,b,y,x]),WOOD,0,20)
 for(const y of [-WIDE/2,WIDE/2])L(g,[[0,y,TOP-.045],[-LONG/2,y,TOP-.05],[-LONG,y,TOP-.045]],.029,'925a36');for(const x of [0,-LONG])L(g,[[x,-WIDE/2,TOP-.03],[x,0,TOP-.036],[x,WIDE/2,TOP-.03]],.028,'925a36')
 const a=simple?16:44,b=simple?8:19;for(let i=0;i<a;i++)box(g,-LONG*(i+.5)/a,0,TOP-.034-.007*(i%2),LONG/a*.86,WIDE-.03,.011,i%2?ROPE:ROPE2);for(let j=0;j<b;j++)box(g,-LONG/2,-WIDE/2+WIDE*(j+.5)/b,TOP-.03-.007*(j%2),LONG-.04,WIDE/b*.6,.01,j%2?ROPE2:ROPE)
 return g
}
export function pillow(g,x,z){grid(g,18,30,(i,j)=>{const u=i/18*2-1,a=PI*2*j/30,q=Math.pow(Math.max(0,1-u**6),.35);return [x+.13*cos(a)*Math.abs(cos(a))**-.35*q||x,u*.24,z+.045*sin(a)*q]},'f0e4d2');for(let i=0;i<5;i++)L(g,[[x-.12,-.19+.095*i,z+.022],[x,-.19+.095*i,z+.05],[x+.12,-.19+.095*i,z+.022]],.0105,'b9354a')}
export const cots=set('cots'),mine=G(cots,'Chhotu’s cot',[0,0,0]);
charpai(mine,[0,0,0]);pillow(mine,-1.62,TOP+.03);{const s=sleeper(mine,'9e2f45',{hair:COLORS.chhotu.hair,skin:COLORS.chhotu.skin,long:1.17,seed:.6,feet:false});s.position.set(-1.6,0,TOP+.02);L(s,[[-.09,-.02,.17],[-.13,-.03,.2],[-.12,-.05,.235]],.013,COLORS.chhotu.hair,[1,.8,.1])}
for(const [i,[x,y,c]] of [[.2,1.12,'d8cbb4'],[-.35,2.0,'5d5aa6']].entries()){const g=G(cots,'cot '+i,[x,y,0]);charpai(g,[0,0,0],{simple:true});pillow(g,-1.62,TOP+.03);sleeper(g,c,{seed:2+i*1.7,skin:i?'d08a5e':COLORS.dadi.skin,hair:i?'241a2b':COLORS.dadi.cloth,long:1.6}).position.set(-1.6,0,TOP+.02)}
/** The end of his cot on its own, for the shots of the foot. */
export const cotEnd=set('cot end');charpai(cotEnd,[0,0,0]);export const blanket=grid(cotEnd,16,20,(i,j)=>{const u=i/16,a=PI*j/20;return [-1.5+1.33*u,-.3*cos(a),TOP+.02+(.15+.02*sin(u*14))*sin(a)*(1-.25*u**6)]},'9e2f45')
/** What covers his knee: blue shorts, from under the sheet to the edge. */
export const thigh=set('thigh');L(thigh,[[-.36,-.12,.6],[-.16,-.12,.607],[-.035,-.12,.592]],.069,COLORS.chhotu.shorts,[1.1,1.06,1]);L(thigh,[[-.05,-.12,.594],[-.032,-.12,.591],[-.016,-.12,.588]],.0705,'e8edf5');L(thigh,[[-.06,-.12,.592],[0,-.12,.586],[.035,-.12,.568]],.054,COLORS.chhotu.skin,[1,1,.95]);O(thigh,[.034,-.12,.572],[.05,.051,.052],COLORS.chhotu.skin)
// --- Under the cot ---
export const under=set('under');box(under,-.95,.62,.24,1.84,.02,.52,'070a18');box(under,-1.95,0,.24,.02,1.3,.52,'070a18')
export const puddle=set('puddle');O(puddle,[0,0,.004],[.19,.12,.004],'7ea2e6');O(puddle,[.02,-.01,.0065],[.165,.1,.004],'2c4486');O(puddle,[.15,.05,.004],[.075,.05,.004],'7ea2e6');O(puddle,[.153,.048,.0065],[.06,.038,.004],'2c4486')
export const ripples=[0,1,2].map(i=>{const m=M(puddle,new T.TorusGeometry(.1,.0028,6,44),'b9ccff',[0,0,.0115]);m.userData.moves=true;return m})
export function ripple(rate=1.1){ripples.forEach((m,i)=>{const u=(now()*rate+i/3)%1;m.scale.set(.15+1.35*u,(.15+1.35*u)*.62,1-.8*u)})}
export const drops=set('drops');const beads=Array.from({length:7},(_,i)=>{const g=G(drops,'drop');F(g,[[-.011,.001,.001],[-.007,.0062,.0062],[0,.0074,.0074],[.008,.0045,.0045],[.02,.0006,.0006]],'cfe4ff');return g})
/** Water that swells on an edge and falls. at lists the places it comes from. */
export function drip(at,floor,{speed=1,size=1}={}){
 drops.visible=true;drops.position.set(0,0,0)
 beads.forEach((g,i)=>{const p=at[i];g.visible=!!p;if(!p)return;const u=(now()*speed*(.62+.13*(i%3))+rnd(i+5))%1,hang=.42,fall=Math.max(0,u-hang)/(1-hang);g.position.set(p[0],p[1],p[2]-.012*Math.min(1,u/hang)-2.4*fall*fall);g.scale.setScalar(size*(.35+.65*Math.min(1,u/hang)));if(g.position.z<floor)g.visible=false})
}
// --- His bed from above. The mat stands upright behind the actor, so lying down is filmed like standing. ---
export const bed=set('bed'),mat=G(bed,'mat',[0,.235,1.3]);mat.rotation.y=PI/4
for(let i=-19;i<19;i++)for(let j=-19;j<19;j++){const x=(i+.5)*.079,z=(j+.5)*.079;if(Math.abs((x+z)*.7071)>.72||Math.abs((z-x)*.7071)>1.12)continue;const up=(i+j)%2;box(mat,x,.004*up,z,up?.0765:.05,.012,up?.05:.0765,up?ROPE:ROPE2)}
for(const d of [-1,1])L(bed,[[d*.71,.2,2.45],[d*.715,.19,1.3],[d*.71,.2,.1]],.036,'925a36');box(bed,0,.32,1.3,3,.05,3.4,'4a2f22')
{const N=11;for(let k=0;k<N;k++)grid(bed,16,5,(i,j)=>{const u=i/16*2-1,x=((k+j/5)/N*2-1),q=Math.pow(Math.max(0,1-Math.abs(u)**5),.4)*Math.pow(Math.max(0,1-Math.abs(x)**7),.4);return [x*.345*(1+.03*u*u),.2-.1*q,1.585+u*.232*(1+.04*x*x)]},k%2?'c23a4c':'f3e8d8')}
/** Sheets, folded back at the chest. */
export const sheet=(name,c,fold,top,deep=.2)=>{const g=set(name);grid(g,30,44,(i,j)=>{const u=i/30,x=j/44*2-1,y=-deep*Math.sqrt(Math.max(0,1-(x*.95)**2))-.018*sin(x*9+u*4)*u-.012*cos(x*17);return [x*(.41+.14*u),y+.02+.16*Math.max(0,Math.abs(x)-.86)*7*.14,top-1.0*u-.02*cos(x*5)]},c)
 L(g,Array.from({length:23},(_,i)=>{const x=i/11-1;return [x*.415,-deep*Math.sqrt(Math.max(0,1-(x*.95)**2))-.004-.012*cos(x*17),top-.02*cos(x*5)]}),.024,fold,[.5,1,1.1,1,.5]);for(let k=0;k<6;k++){const x=-.62+.25*k;S(g,Array.from({length:7},(_,i)=>{const u=.06+.13*i;return [x*(.41+.14*u)+.012*sin(i+k),-deep*Math.sqrt(1-(x*.95)**2)-.018*sin(x*9+u*4)*u-.012*cos(x*17)+.013,top-u]}),.0035,'201925')};return g}
export const hisSheet=sheet('his sheet','9e2f45','c04b5c',.94),herSheet=sheet('her sheet','3f4f8e','5b6cb0',.86,.262)
/** His own chappals beside the pillow, soles to the mat. */
export const ownPair=set('own pair');for(const d of [-1,1]){const g=G(ownPair,'one');g.rotation.x=PI/2;const s=sandal(g,'chhotu');s.rotation.z=PI/2+.09*d+.16;s.position.set(d*.052,0,0);s.scale.setScalar(.86)}
/** The arm that lays them there. */
export const placing=set('placing hand');{const {skin,trim,blouse}=COLORS.dadi;L(placing,[[.03,-.06,.06],[.17,-.12,.2],[.42,-.17,.44]],.044,skin,[.78,1,1.2]);O(placing,[.015,-.055,.045],[.046,.036,.046],skin);for(let i=0;i<4;i++)L(placing,[[-.012+.02*i,-.062,.05-.012*i],[-.035+.019*i,-.066,.005-.01*i],[-.04+.018*i,-.03,-.034-.008*i]],.0122,skin,[1.2,1,.78]);for(let j=0;j<3;j++)ring(placing,[.095+.017*j,-.088-.006*j,.125+.016*j],.047,.0055,j===1?trim:'f4ead6').quaternion.setFromUnitVectors(V(0,0,1),V(.7,-.25,.7).normalize());L(placing,[[.3,-.15,.33],[.42,-.17,.44],[.6,-.18,.6]],.066,blouse)}
// --- The village from the sky, one fifth of life size ---
export const village=set('village'),homes=[]
box(village,0,0,-.12,14,14,.1,'1d3a4c')
for(let i=0;i<4;i++)for(let j=0;j<5;j++){
 if(i===3&&j===4||i===0&&j===0)continue
 const x=(i-1.5)*.92+.06*sin(j*3),y=(j-2)*.84+.05*cos(i*4),own=i===1&&j===2,g=G(village,'home',[own?-.42:x,own?0:y,0]);g.rotation.z=own?0:.07*sin(i*5+j*3);homes.push(g)
 const W=.72,H=.6,c=['7b7fa6','8a7f9e','6f7ba0'][(i+j)%3];box(g,0,0,-.04,W,H,.2,c);for(const [a,b,w,h] of [[0,-H/2,W,.03],[0,H/2,W,.03],[-W/2,0,.03,H],[W/2,0,.03,H]])box(g,a,b,.08,w+.03,h+.03,.07,'a9808a')
 box(g,-W*.34,H*.3,.12,.15,.15,.12,'59608d');O(g,[W*.36,H*.33,.09],[.034,.034,.045],'b4532f')
 const beds=own?3:1+Math.floor(rnd(i*7+j)*3)
 for(let k=0;k<beds;k++){const b=G(g,'bed',[own?[-.15,.05,.24][k]:-.13+.18*k,-.07+.03*sin(k*3+i),.075]);b.rotation.z=.12*sin(k*4+j);box(b,0,0,0,.13,.3,.018,'b98c52');box(b,0,.115,.014,.1,.05,.018,'f0e4d2');O(b,[0,.105,.034],[.024,.026,.022],own&&k===1?'efe6d3':'241a2b');O(b,[0,-.03,.02],[.052,.115,.028],own?['9e2f45','f1e7d3','5d5aa6'][k]:['c8455a','2f8c84','e0953a','6a5bb0','d8cbb4'][Math.floor(rnd(i+j*5+k)*5)])}
 if(own||rnd(i*3+j*11)>.45)halo(g,[-W*.4,-H*.36,.17],0xffa348,own?.5:.36)
}
for(let i=0;i<150;i++){const a=rnd(i)*6.28,q=2.15+2.9*rnd(i+200);O(village,[q*cos(a),q*sin(a)*1.12,-.02+.05*rnd(i+3)],[.16+.14*rnd(i+8),.15+.12*rnd(i+5),.13],['17503f','1b5b46','123f38','206349'][i%4])}
for(let i=0;i<22;i++){const x=(rnd(i+500)-.5)*3.6,y=(rnd(i+600)-.5)*4;if(homes.every(h=>Math.abs(h.position.x-x)>.44||Math.abs(h.position.y-y)>.38))O(village,[x,y,0],[.1,.1,.11],i%2?'1b5b46':'17503f')}
// The pond is in the first picture of the village.
O(village,[1.42,1.72,-.05],[.56,.42,.03],'3d5f8c');O(village,[1.42,1.72,-.045],[.52,.385,.03],'14264f');O(village,[1.53,1.66,-.017],[.075,.06,.004],'fffede');for(let i=0;i<9;i++){const a=i*.7;O(village,[1.42+.54*cos(a),1.72+.4*sin(a),-.01],[.045,.04,.04],'8d93a8')}
export const mist=set('mist');for(let i=0;i<9;i++){const m=halo(mist,[(rnd(i)-.5)*4,(rnd(i+20)-.5)*4,.55+.3*rnd(i+4)],0x7f9be0,1.5+rnd(i));m.scale.set(2.1+rnd(i),.8,1);m.material=m.material.clone();m.material.opacity=.34;m.userData.x=m.position.x}
