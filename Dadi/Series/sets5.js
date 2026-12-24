// Part 5: the night of the new moon, the clear pond, and the same roof years later.
import {T,G,M,O,L,S,F,V,PI,cos,sin,grid,halo,set,sets,box,flames,now,people,scene} from './stage.js'
import {heavens,roof,village,charpai,pillow,sheet,TOP} from './sets.js'
import {COLORS,ring,leg,sandal,sleeper,arm} from './cast.js'
import {stool,alive} from './sets4.js'
import {footprint} from './sets2.js'
const rnd=i=>{const v=sin(i*73.3+4.1)*43758.5453;return v-Math.floor(v)},list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i))
/** Give a copy of something new colours. Runs before the cel materials are made. */
const spare=G(null,'swatches'),dye=(g,colors)=>{g.traverse(o=>{const c=o.isMesh&&colors[o.material.color.getHexString()];if(c)o.material=O(spare,[0,0,0],[1,1,1],c).material});return g}
// --- No moon tonight ---
heavens.children.slice(-2).forEach(m=>heavens.remove(m)) // the crescent of Part 4
export const moon=set('moon');O(moon,[1.35,10,4.35],[.5,.02,.5],'fffede');halo(moon,[1.35,9.8,4.35],0x9fc0ff,3.6)
/** Light in the neighbours' windows, and the lantern on our wall. */
export const windows=set('windows'),wick=flames[0];roof.children.filter(m=>m.isMesh&&m.geometry.parameters?.width===.13).forEach(m=>windows.add(m))
// --- The village from the sky, with lamps that can go out ---
village.children.filter(m=>m.isMesh&&Math.abs(m.position.x-1.53)<.01).forEach(m=>village.remove(m))
const homes=village.children.filter(g=>g.name==='home'),ours=homes.find(h=>Math.abs(h.position.x+.42)<.001&&h.position.y===0)
export const lamps=homes.map(h=>{h.children.filter(o=>o.isSprite).forEach(o=>h.remove(o));const g=G(h,'lamp',[-.2,-.13,.17]);O(g,[0,0,0],[.022,.022,.03],'fff9b8');halo(g,[0,0,.03],0xffa348,.95);halo(g,[0,0,.03],0xffc879,.4);return {g,far:h===ours?-1:Math.hypot(h.position.x+.42,h.position.y)+.35*sin(h.position.x*9+h.position.y*5)}}).sort((a,b)=>b.far-a.far)
// --- The last flame turns blue ---
export const blue=G(stool,'blue flame',[0,0,.611]);F(blue,[[0,.016,.016],[.03,.026,.026],[.085,.001,.001]],'6fa8ff');F(blue,[[.004,.008,.008,-.022],[.022,.012,.012,-.022],[.05,.001,.001,-.02]],'edffff');halo(blue,[0,-.06,.04],0x3f7dff,1.0);halo(blue,[0,-.07,.04],0x9fc0ff,.3)
export const smoke=G(stool,'smoke',[0,0,.66]);for(let i=0;i<3;i++)L(smoke,list(9,u=>[.012*(i-1)+.03*sin(u*7+i*1.4)*u,-.01,.03+.34*u]),.0045,'8f9cc4',[.3,1,.9,.6,.05])
// --- Slippers ---
const HERS={'2c6fb8':'7d2a38','2f7fd0':'b5404c','f6f4ee':'efe0c4'},BETI={'2c6fb8':'c84672','2f7fd0':'ef7fa3'}
/** Beside the pillow, in the bed set that stands upright. */
const bedside=(name,colors,size)=>{const s=set(name);for(const d of [-1,1]){const g=G(s,'one');g.rotation.x=PI/2;const q=dye(sandal(g,'chhotu'),colors);q.rotation.z=PI/2+.09*d+.16;q.position.set(d*.052*size/.86,0,0);q.scale.setScalar(size)}return s}
export const herPair=bedside('her pair',HERS,.94),betiPair=bedside('small pair',BETI,.74)
/** On the floor. Each is [x, y, turn, lying upside down]. */
const kicked=(name,colors,size,at)=>{const s=set(name);for(const [x,y,turn,over] of at){const q=dye(sandal(G(s,'one',[x,y,(over?.049:.014)*size]),'chhotu'),colors);q.rotation.set(over?PI-.2:0,0,turn,'ZYX');q.scale.setScalar(size)}return s}
export const left=kicked('her slippers on the floor',HERS,1.08,[[-.055,0,PI/2+.04],[.055,.01,PI/2-.04]]),messy=kicked('small slippers, kicked off',BETI,.86,[[-.13,-.02,.6],[.14,.09,2.5,true]]),neat=kicked('small slippers, straight',BETI,.86,[[-.05,0,PI/2],[.05,0,PI/2]])
/** The second of Kesar's sandals, the right way round. */
export const ready=set('second sandal');sandal(ready,'kesar')
// --- Dadi's leg over the edge, and the black thread ---
export const herLeg=leg(scene,{skin:COLORS.dadi.skin,shade:'8b4a3a',thread:false});sets.push(herLeg);{const {cloth,trim}=COLORS.dadi;F(herLeg,[[-.215,.083,.09],[-.17,.08,.086],[-.08,.074,.08],[.02,.078,.082],[.07,.05,.055]],cloth,.05);F(herLeg,[[-.222,.086,.093],[-.188,.084,.091]],trim,.05);for(const x of [-.03,.02])S(herLeg,[[x,-.088,-.18],[x*1.3,-.085,-.09],[x,-.08,.0]],.002,'cbb99c')}
export const shod=G(herLeg.foot,'her sandal');{const s=sandal(shod,'kesar');s.scale.setScalar(1.04);s.position.set(.058,0,-.0015)}
export const lap=set('lap');L(lap,[[-.7,-.1,.62],[-.42,-.11,.628],[-.16,-.12,.622],[.015,-.12,.588]],.1,COLORS.dadi.cloth,[1.25,1.15,1.02,.8]);L(lap,[[-.7,.12,.6],[-.42,.12,.61],[-.16,.12,.6],[-.02,.1,.575]],.1,COLORS.dadi.cloth,[1.25,1.15,1,.7]);for(let i=0;i<4;i++)S(lap,[[-.55+.13*i,-.19,.68],[-.5+.13*i,-.215,.61],[-.46+.13*i,-.2,.55]],.0025,'cbb99c')
export const thread=set('black thread');{const c='120d18';ring(thread,[0,0,0],.0365,.0044,c);O(thread,[.012,-.036,0],[.0078,.0072,.0078],c);L(thread,[[.012,-.038,-.002],[.018,-.046,-.012],[.014,-.05,-.022]],.0028,c);L(thread,[[.012,-.036,0],[.03,-.046,.0],[.044,-.05,-.008]],.0028,c)}
// --- His fist in the sheet ---
export const fist=set('his fist');{const skin=COLORS.chhotu.skin,line='a8613c';grid(fist,60,80,(i,j)=>{const x=(j/80-.5)*1.5,y=(i/60-.42)*1.25,r=Math.hypot(x,y),a=Math.atan2(y,x);return [x,y,.1*Math.exp(-r*r/.011)+.034*sin(9*a+1.2*sin(r*11))*Math.exp(-((r/.34)**2))*Math.min(1,r/.07)+.012*sin(x*9+y*5)]},'9e2f45')
 O(fist,[0,.004,.125],[.05,.042,.038],skin);for(let i=0;i<4;i++){const x=-.036+.0245*i,q=i===3?.9:1;L(fist,[[x,.018,.16*q+.008],[x,-.032,.157*q],[x,-.052,.122],[x,-.03,.094]],.0148*q,skin,[1.1,1.1,1,.8]);S(fist,[[x-.007,-.041,.153*q+.006],[x,-.045,.153*q+.006],[x+.007,-.041,.153*q+.006]],.0012,line)}
 L(fist,[[.052,.01,.142],[.052,-.04,.132],[.022,-.066,.123],[-.004,-.068,.12]],.0142,skin,[1.1,1.1,1,.75]);L(fist,[[0,.03,.135],[.02,.12,.165],[.06,.3,.235],[.15,.62,.36],[.3,1.1,.5]],.034,skin,[.92,1.0,1.25,1.4,1.4])}
// --- Kesar as herself: wet hair over a tired young face ---
export const wet=G(alive.head,'wet hair');for(const d of [-1,1])for(let i=0;i<5;i++)L(wet,[[d*(.03+.016*i),-.126+.006*i,.13-.012*i],[d*(.075+.012*i),-.137+.012*i,.05],[d*(.092+.009*i+.006*sin(i*3)),-.128+.014*i,-.06],[d*(.08+.012*i),-.11+.012*i,-.2-.03*sin(i*2)]],.0055,i%2?'16222c':'07060d',[.5,1,1,.1])
// --- Two women on the stairs, seen from behind, hand in hand ---
export const joined=set('joined hands');{const d=COLORS.dadi;arm(joined,d.skin,[[-.085,.04,1.25],[-.06,.0,1.03],[-.01,-.05,.86],[.012,-.05,.8]],{sleeve:d.blouse,trim:d.trim,bangles:['f4ead6',d.trim,'f4ead6'],size:.95});arm(joined,'b8926c',[[.1,.04,1.22],[.09,.0,1.02],[.035,-.055,.85],[.008,-.066,.8]],{sleeve:'6a2029',trim:'c39a52',bangles:['98303a','c39a52','98303a'],size:.86})}
export const beyond=set('light below');halo(beyond,[0,3.3,-1.25],0x9fc0ff,3.4);halo(beyond,[0,3.2,-1.35],0xdfeaff,1.5)
// --- The pond at sunrise ---
export const dawnPond=set('clear pond');box(dawnPond,0,6,-.04,18,15,.04,'8fbccb')
for(let i=0;i<20;i++){const y=.8+8*(i/19)**1.25;O(dawnPond,[-.72+.1*sin(i*2.3)-.02*y,y,-.012],[(.09+.17*rnd(i))*(1.15-.03*y),.028+.012*y,.003],i%3?'fff9b8':'ffd98a')}
for(let i=0;i<26;i++){const x=(rnd(i)-.5)*7,y=.4+7*rnd(i+40);L(dawnPond,[[x-.3,y,-.014],[x,y+.02,-.013],[x+.3,y,-.014]],.008,'cfe6ea',[.1,1,.1])}
for(let i=0;i<19;i++)O(dawnPond,[-4.6+.52*i,9+.4*(i%3),.22+.18*rnd(i)],[.55,.3,.42+.5*rnd(i+4)],['8d6a93','a5748f','7a6390'][i%3])
box(dawnPond,0,-.62,.0,9,.9,.12,'c09a92');box(dawnPond,0,-.17,-.005,9,.03,.11,'8f6b70');for(let i=-9;i<10;i++)box(dawnPond,i*.48,-.62,.062,.012,.9,.004,'9a7478')
const lotus=(x,y,q)=>{const g=G(dawnPond,'lotus',[x,y,-.01]);g.scale.setScalar(q);for(let k=0;k<2;k++)for(let i=0;i<8;i++){const a=i*PI/4+k*.39,r=k?.055:.095,h=k?.13:.085;L(g,[[.012*cos(a),.012*sin(a),.01],[r*.8*cos(a),r*.8*sin(a),h*.55],[r*cos(a),r*sin(a),h]],.026,k?'f7b5c6':'e987a6',[.5,1.1,.12])}O(g,[0,0,.05],[.026,.026,.026],'e9a93f')}
for(const [x,y,r] of [[.75,1.0,.24],[1.15,1.75,.27],[-1.25,1.5,.25],[.35,2.5,.24],[-.95,.62,.17],[1.5,.7,.2],[-1.7,2.7,.3]]){O(dawnPond,[x,y,-.012],[r,r*.82,.006],'3f7f66');L(dawnPond,[[x,y,-.004],[x+r*.5,y-r*.35,-.004],[x+r*.92,y-r*.4,-.004]],.006,'2c5f52')}lotus(.72,1.0,1.3);lotus(-1.2,1.55,1.4);lotus(.4,2.55,1.35)
/** The end of Dadi's sari, on the water beside the veil. */
export const pallu=set('white pallu');{const at=(u,v)=>{const w=1+.13*sin(v*8+2);return [v*1.12,u*.52*w+.05*sin(v*5),.006+.011*sin(v*15+u*7)+.008*sin(u*19)]};grid(pallu,30,46,(i,j)=>at(i/30-.5,j/46-.5),'f1e7d3');for(const k of [-.5,.5])L(pallu,list(34,q=>{const [x,y,z]=at(k,q-.5);return [x,y,z+.006]}),.014,'a8212f');for(const v of [-.5,-.44])L(pallu,list(16,q=>{const [x,y,z]=at(q-.5,v);return [x,y,z+.006]}),v===-.5?.014:.006,'a8212f');for(const u of [-.2,.1])S(pallu,list(12,q=>{const [x,y,z]=at(u,(q-.5)*.8);return [x,y,z+.008]}),.004,'cbb99c')}
// --- The same roof, years later ---
export const bulbs=set('string of bulbs');{const y=2.36,at=u=>[-2.1+3.72*u,y,2.12-.2*sin(PI*u*2%PI)];L(bulbs,list(40,at),.006,'2a2438');for(let i=0;i<13;i++){const [x,,z]=at((i+.5)/13);O(bulbs,[x,y,z-.035],[.02,.02,.028],'fff9b8');halo(bulbs,[x,y-.03,z-.035],0xffb45a,.34)}}
export const betiCot=set('her cot now');charpai(betiCot,[0,0,0]);pillow(betiCot,-1.62,TOP+.03);export const dreaming=G(betiCot,'asleep');{const s=sleeper(dreaming,'3f4f8e',{hair:COLORS.chhotu.hair,skin:'e6a272',long:1.08,seed:.9,feet:false});s.position.set(-1.6,0,TOP+.02);for(let i=0;i<7;i++)O(s,[-.03+.035*i,-.1-.012*i,.055-.004*i],[.023,.019,.019],i%2?'33283f':COLORS.chhotu.hair);O(s,[.23,-.185,.035],[.028,.018,.022],'c8455a')}
export const betiSheet=sheet('her old sheet','3f4f8e','5b6cb0',.95)
export const betiLeg=leg(scene,{skin:'e6a272',shade:'c67a4c'});sets.push(betiLeg);betiLeg.scale.setScalar(.84)
export const betiThigh=set('small thigh');L(betiThigh,[[-.5,-.12,.6],[-.2,-.12,.607],[.0,-.12,.585],[.035,-.12,.565]],.05,'e6a272',[1.25,1.15,1,.9]);L(betiThigh,[[-.55,-.12,.6],[-.3,-.12,.61],[-.14,-.12,.605]],.078,'e9a93f',[1.1,1.1,1.05]);L(betiThigh,[[-.15,-.12,.605],[-.135,-.12,.604],[-.12,-.12,.603]],.083,'c8455a')
/** The sheet that comes down over her foot. Its top edge is at the origin and it hangs one unit. */
export const cover=set('sheet over the foot');grid(cover,26,60,(i,j)=>{const u=i/26,a=PI*2*j/60,w=(.09+.035*u)*(1+.07*sin(a*7+u*3)*u);return [sin(a)*w*1.12+.085*u,-cos(a)*w,-u]},'3f4f8e');L(cover,list(61,q=>{const a=PI*2*q,w=.125*(1+.07*sin(a*7+3));return [sin(a)*w*1.12+.085,-cos(a)*w,-1]}),.008,'5b6cb0')
export const spread=set('sheet on the cot');grid(spread,18,26,(i,j)=>{const u=i/18,a=PI*j/26;return [-1.55+1.52*u,-.345*cos(a),TOP+.02+(.17+.018*sin(u*13))*sin(a)*(1-.22*u**5)]},'3f4f8e')
/** Dadi's fan, with nobody holding it. */
export const fan=set('her fan');fan.add(people.dadi.poses.fan.fan.clone(true));fan.children[0].position.set(0,0,0);fan.children[0].rotation.set(0,0,0)
export const print=set('one wet print');footprint(print,[0,0,.006],{c:'6f93c9',size:1.05});footprint(print,[.003,.002,.0085],{c:'9cc0ea',size:.86})
