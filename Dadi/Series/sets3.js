// Part 3: the pond by day, Dadi's room, her trunk, the wet veil and the photograph.
import * as T from 'three'
import {G,M,O,L,S,F,V,PI,cos,sin,grid,halo,set,box,now,people} from './stage.js'
import {lantern} from './sets.js'
import {COLORS,arm,ring} from './cast.js'
import {onHisFeet,youngDadi,kesarBride} from './cast3.js'
const rnd=i=>{const v=sin(i*57.3+9.1)*43758.5453;return v-Math.floor(v)},list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i))
onHisFeet(people.chhotu)
// --- The pond from the roof, by day ---
export const lake=set('green pond');O(lake,[.15,4.5,.9],[2.3,1.25,.012],'2f6d5c');O(lake,[.15,4.5,.905],[2.2,1.17,.012],'4b9a7d');for(let i=0;i<8;i++)L(lake,[[-1.5+.45*i,3.9+.17*(i%5),.92],[-1.3+.45*i,3.9+.17*(i%5),.92],[-1.1+.45*i,3.9+.17*(i%5),.92]],.012,'8cc9a6',[.1,1,.1])
for(let i=0;i<13;i++)O(lake,[-1.2+2.7*rnd(i),3.7+1.6*rnd(i+20),.922],[.1,.055,.006],i%3?'2c6a3f':'357a49');for(const [x,y] of [[-.55,4],[.8,4.4],[.2,5]])for(let i=0;i<5;i++)O(lake,[x+.035*(i-2),y,.95+.012*(2-Math.abs(i-2))],[.016,.02,.04],'e58fb0')
export const sunny=set('sunny sky');for(let i=0;i<9;i++)O(sunny,[-3.6+.9*i,10,3.1+.9*rnd(i)],[.55+.3*rnd(i+4),.05,.1],'9cc6da')
// --- Her room ---
export const room=set('room');const WALL='6b5a78',BRICK='7b6484'
box(room,0,1,-.05,6,6,.1,'4d4666');for(let i=0;i<9;i++)box(room,(i-4)*.6,1,.002,.012,6,.004,'393352');for(let j=0;j<9;j++)box(room,0,-1.5+.6*j,.002,6,.012,.004,'393352')
box(room,-1.35,1.95,1.4,1.7,.12,2.8,WALL);box(room,1.75,1.95,1.4,1.9,.12,2.8,WALL);box(room,.15,1.95,2.45,1.35,.12,.7,WALL);box(room,-2.2,.4,1.4,.12,3.4,2.8,'5a4c69');box(room,2.4,.4,1.4,.12,3.4,2.8,'5a4c69')
for(let i=0;i<22;i++){const x=-2+4*rnd(i);if(Math.abs(x-.15)>.72)box(room,x,1.885,.3+2*rnd(i+30),.2,.012,.07,BRICK)}
// The doorway, with the night behind it.
for(const d of [-1,1])box(room,.15+d*.5,1.87,1.05,.1,.14,2.1,'5b3524');box(room,.15,1.87,2.13,1.18,.16,.11,'5b3524');box(room,.15,1.86,.02,1.1,.2,.05,'4a2b1d');for(const [x,z,q] of [[-.05,1.75,.011],[.3,1.9,.014],[.22,1.55,.009],[.42,1.7,.01]])O(room,[x,4,z],[q,.004,q],'edffff')
const leaf=G(room,'door',[.62,1.82,0]);leaf.rotation.z=-1.9;box(leaf,-.25,0,1.03,.5,.045,2,'6d4029');for(const z of [.25,1.0,1.8])box(leaf,-.25,-.03,z,.5,.02,.09,'4f2c1c')
// A shelf of brass, a niche with its lamp, a hanging sari.
box(room,-1.4,1.78,1.75,1.1,.24,.04,'5b3524');for(const [x,q,c] of [[-1.8,.09,'d99a3c'],[-1.55,.075,'b9c0cf'],[-1.3,.1,'d99a3c'],[-1.03,.07,'b4532f']])F(room,[[1.77,q*.6,q*.6,1.78,x],[1.8,q,q,1.78,x],[1.88,q*.95,q*.95,1.78,x],[1.92,q*.5,q*.5,1.78,x],[1.95,q*.65,q*.65,1.78,x]],c)
export const lamp=G(room,'lamp',[-.92,1.62,1.12]);box(room,-.92,1.76,1.1,.34,.26,.04,'5b3524');lantern(lamp,[0,0,0],1.1)
L(room,[[1.0,1.8,2.15],[1.6,1.76,2.1],[2.25,1.8,2.15]],.008,'c9a467');grid(room,18,16,(i,j)=>[1.25+.6*j/16,1.76+.03*sin(j*1.4),2.1-1.15*i/18+.012*sin(j)],COLORS.dadi.cloth);grid(room,1,16,(i,j)=>[1.25+.6*j/16,1.752+.03*sin(j*1.4),.98-.05*i+.012*sin(j)],COLORS.dadi.trim)
// --- The trunk. Hinged at the back, front to -y ---
export const trunk=set('trunk'),WT=.86,DT=.5,HT=.36;const IRON='2f4d52',EDGE='1f3438',RUST='7d4a30'
const shell=G(trunk,'shell');for(const d of [-1,1]){box(shell,d*WT/2,0,HT/2+.03,.02,DT,HT,IRON);box(shell,0,d*DT/2,HT/2+.03,WT,.02,HT,IRON)}box(shell,0,0,.035,WT,DT,.02,'121a22')
for(const x of [-1,1])for(const y of [-1,1]){box(shell,x*(WT/2-.02),y*(DT/2+.004),HT/2+.03,.06,.022,HT+.01,EDGE);box(shell,x*WT/2,y*(DT/2-.03),HT/2+.03,.03,.06,HT+.01,EDGE);O(shell,[x*(WT/2-.05),y*(DT/2-.05),.018],[.03,.03,.02],EDGE)}
for(const z of [.05,HT+.02])box(shell,0,-DT/2-.006,z,WT+.02,.016,.022,EDGE);for(let i=0;i<14;i++)O(shell,[-WT/2+.06+.057*i,-DT/2-.016,HT+.02],[.006,.004,.006],'d99a3c')
// Faded painted flowers and patches of rust.
for(const x of [-.25,.25]){for(let i=0;i<7;i++){const a=i*PI*2/7;O(shell,[x+.05*cos(a),-DT/2-.011,.2+.05*sin(a)],[.024,.003,.024],i%2?'b05b52':'c77a5e')}O(shell,[x,-DT/2-.013,.2],[.02,.004,.02],'d99a3c');for(const d of [-1,1])L(shell,[[x+d*.075,-DT/2-.012,.17],[x+d*.11,-DT/2-.012,.2],[x+d*.13,-DT/2-.012,.25]],.007,'5d8a5a',[.4,1,.1])}
for(let i=0;i<9;i++)O(shell,[-.38+.76*rnd(i),-DT/2-.0105,.06+.28*rnd(i+9)],[.02+.02*rnd(i+3),.002,.012+.012*rnd(i+6)],RUST)
const lid=G(trunk,'lid',[0,DT/2,HT+.03]);box(lid,0,-DT/2,.035,WT+.025,DT+.025,.07,'35575c');box(lid,0,-DT/2,.0,WT+.035,DT+.035,.018,EDGE);box(lid,0,-DT/2,-.004,WT-.03,DT-.03,.012,'1b2a30');for(const x of [-1,0,1])box(lid,x*(WT/2-.05),-DT/2,.072,.05,DT+.03,.01,EDGE);for(let i=0;i<5;i++)O(lid,[-.3+.6*rnd(i+50),-DT/2-.2+.4*rnd(i+60),.071],[.04,.025,.003],RUST)
const hasp=G(lid,'hasp',[0,-DT-.016,.01]);box(hasp,0,0,-.03,.045,.01,.1,'8d95a8')
const lock=G(trunk,'lock',[0,-DT/2-.03,HT-.03]);box(lock,0,0,-.045,.075,.03,.075,'a07a3c');O(lock,[0,-.017,-.05],[.009,.004,.012],'14121d');box(lock,0,-.0165,-.045,.055,.003,.006,'6d4f24');const shackle=G(lock,'shackle',[-.022,0,-.01]);L(shackle,[[0,0,0],[0,0,.035],[.022,0,.055],[.044,0,.035],[.044,0,.004]],.0055,'b9c0cf')
export const heap=G(trunk,'veil in the trunk',[0,0,.14]);grid(heap,30,44,(i,j)=>{const x=(j/44-.5)*.8,y=(i/30-.5)*.45;return [x,y,.1+.03*sin(x*17+y*9)+.025*sin(y*25-x*6)+.012*sin(x*43)-1.4*Math.max(0,Math.abs(y)-.17)**1.5*2]},'9c1c2e');for(const k of [0,1])L(heap,list(30,u=>{const x=(u-.5)*.76,y=(k?.12:-.1)+.05*sin(x*9);return [x,y,.112+.03*sin(x*17+y*9)+.025*sin(y*25-x*6)+.012*sin(x*43)]}),.008,'f6b746');for(let i=0;i<22;i++){const x=(rnd(i)-.5)*.7,y=(rnd(i+40)-.5)*.32;O(heap,[x,y,.112+.03*sin(x*17+y*9)+.025*sin(y*25-x*6)+.012*sin(x*43)],[.009,.009,.004],'ffd98a')}
/** open 0 to 1 raises the lid, rattle shakes the box, loose lets the lock hang. */
export function chest({open=0,rattle=0,loose=0,full=true}={}){trunk.visible=true;lid.rotation.x=-1.75*open;const t=now();shell.rotation.y=.012*rattle*sin(t*71);lid.position.z=HT+.03+.016*rattle*(.5+.5*sin(t*53));shackle.rotation.z=1.1*loose;lock.rotation.y=.16*loose*sin(t*4.2)+.3*rattle*sin(t*47);lock.position.z=HT-.03-.02*loose;lock.visible=open<.02;heap.visible=full}
// --- The veil, lifted out ---
export const cloth=set('wet veil');{const at=(u,v)=>[(v-.5)*(.5-.06*u)+.012*sin(u*9+v*5),-.02*sin(v*21)*(.3+u)-.02*sin(u*6),-.72*u-.05*sin(v*PI)*(1-u)+.016*sin(v*19)*u];grid(cloth,40,60,(i,j)=>at(i/40,j/60),'b0203a');for(const v of [0,1])L(cloth,list(30,u=>at(u,v)),.0085,'f6b746');for(const u of [.94,.985])L(cloth,list(50,v=>at(u,v)),.0085,'f6b746');for(let i=0;i<60;i++){const u=.08+.8*rnd(i),v=.06+.88*rnd(i+80),[x,y,z]=at(u,v);O(cloth,[x,y-.004,z],[.0075,.004,.0075],'ffd98a')}for(let i=0;i<9;i++){const [x,y,z]=at(.35+.6*rnd(i+7),.1+.8*rnd(i+33));O(cloth,[x,y-.003,z],[.03,.003,.045],'7a1228')}}
const skin=COLORS.chhotu.skin
/** His own two hands, seen from behind his eyes: they hold what is at the origin by its sides. */
export const grips=set('his hands');for(const d of [-1,1]){L(grips,[[d*.74,-.42,-1.25],[d*.5,-.3,-.78],[d*.3,-.17,-.4],[d*.19,-.09,-.21],[d*.115,-.03,-.09]],.034,skin,[1.7,1.55,1.3,1.05,.8]);O(grips,[d*.106,-.018,-.066],[.034,.026,.036],skin);L(grips,[[d*.1,-.035,-.07],[d*.082,-.04,-.045],[d*.068,-.03,-.025]],.0115,skin,[1.15,1,.85]);for(let i=0;i<3;i++)L(grips,[[d*.112,.0,-.06+.016*i],[d*.096,.022,-.05+.018*i],[d*.07,.016,-.046+.018*i]],.0095,skin)}
// --- The photograph ---
export const photo=set('photo'),album=set('photo, life size'),paper=G(photo,'paper'),slot=G(photo,'slot'),world=G(album,'the picture');const HIGH=2.12,WIDE=1.6
box(paper,0,.004,0,.195,.004,.25,'e9dcbd');for(let i=0;i<20;i++)O(paper,[(i%2?1:-1)*.0975,.004,-.12+.0125*i],[.0022,.002,.006],'d3c196')
box(world,0,1.02,1.0,WIDE,.02,HIGH,'a78a62');grid(world,20,24,(i,j)=>{const x=(j/24-.5)*WIDE,z=.62+1.44*i/20;return [x,1.0+.004*sin(x*8),z]},'b89a70');box(world,0,.55,-.03,WIDE,.95,.06,'7c6345')
// A painted studio: a pillar, a curtain, a balustrade.
F(world,[[.02,.13,.06,.95,.62],[.1,.13,.06,.95,.62],[.13,.09,.05,.95,.62],[1.7,.08,.05,.95,.62],[1.74,.13,.06,.95,.62],[1.82,.13,.06,.95,.62]],'cdb48a',.03);grid(world,12,22,(i,j)=>[-.8+.42*(j/22)*(1-.55*sin(i/12*PI*.62)),.93+.03*cos(j*1.5),2.06-1.95*i/12],'6b4c38');for(let i=0;i<7;i++)F(world,[[.3,.03,.03,.96,-.3+.13*i],[.42,.045,.04,.96,-.3+.13*i],[.62,.022,.02,.96,-.3+.13*i],[.74,.035,.03,.96,-.3+.13*i]],'c4a97d');box(world,.1,.96,.77,1.02,.05,.05,'cdb48a')
export const young=youngDadi(world),bride=kesarBride(world);young.g.position.set(-.3,.55,0);bride.g.position.set(.3,.55,0)
// Where she stood, once she has left: a wet mark in her shape.
export const stain=G(world,'stain');{const edge=[[0,1.76],[.09,1.735],[.145,1.65],[.165,1.52],[.2,1.35],[.255,1.12],[.27,.98],[.225,.93],[.25,.7],[.29,.45],[.335,.2],[.33,.1],[.24,.06],[0,.05]],soft=[...edge,...edge.slice(1,-1).reverse().map(([x,z])=>[-x,z])].map(([x,z],i)=>[x,z])
 const blot=(k,y,c)=>{const q=new T.Shape();q.setFromPoints(new T.CatmullRomCurve3(soft.map(([x,z])=>V(x*k,.9+(z-.9)*(.5+.5*k),0)),true).getPoints(120).map(p=>new T.Vector2(p.x,p.y)));const m=M(stain,new T.ShapeGeometry(q),c,[.3,y,0]);m.rotation.x=PI/2;return m}
 blot(1.06,.565,'8a6b47');blot(1,.56,'6d5237');blot(.86,.555,'7b5f42');for(let i=0;i<8;i++){const x=.08+.063*i,l=.1+.16*rnd(i+2);L(stain,[[x,.54,.16],[x+.006,.54,.16-l*.6],[x,.54,.16-l]],.0075,'a9bfd0',[.2,.8,1.4])}}
// The white border, only in the life-size view.
box(album,0,1.06,1.3,4,.02,4,'9c8058');box(album,0,.98,2.09,WIDE,.03,.07,'6b4c38');const border=G(album,'border');for(const [x,z,w,h] of [[-.86,1,.13,2.4],[.86,1,.13,2.4],[0,2.12,1.85,.13],[0,-.12,1.85,.13]])box(border,x,.02,z,w,.02,h,'e9dcbd')
/** big fills the screen with the picture; otherwise it is a print 25 cm high. who is 'both', 'looking' or 'alone'. */
export function picture(big,who='both',{look=0,up=0,smile=0,tilt=0,blink=0}={}){
 const t=now(),home=big?album:slot;if(world.parent!==home)home.add(world);home===album?album.visible=true:photo.visible=true
 if(big){world.scale.set(1,1,1);world.position.set(0,0,0)}else{world.scale.set(.1065,.0032,.1065);world.position.set(0,-.0045,-.1065)}
 young.paint(t,{sepia:.88,look:0,up:.1,warm:.1,blink});young.head.rotation.set(.02,0,0);bride.g.visible=who!=='alone';stain.visible=who==='alone'
 bride.show(who==='looking');bride.paint(t,{sepia:.6,look,up,warm:smile,fear:.3*(1-smile)});bride.head.rotation.set(who==='looking'?.02:.3,tilt,0)
}
/** The dark inside of the trunk, round the edges of the frame, when we look out of it at him. */
export const inside=set('inside the trunk');for(const [x,z,w,h,r] of [[-.47,0,.3,2,.05],[.47,0,.3,2,-.05],[0,-.86,1.6,.5,.02]]){const b=box(inside,x,0,z,w,.03,h,'10181f');b.rotation.y=r}grid(inside,14,60,(i,j)=>[-1+j/30,-.06-.03*sin(j*.8),-.52+.03*sin(j*.8)+.015*sin(j*1.9)-1.1*i/14],'8e1a2c');L(inside,list(60,u=>[-1+2*u,-.075-.03*sin(u*48),-.512+.03*sin(u*48)+.015*sin(u*114)]),.012,'f6b746')
/** Dark water round whatever comes up out of the pond. */
export const surface=set('surface');O(surface,[0,0,-.006],[2.2,1.5,.004],'10204a');export const waves=[0,1,2,3,4].map(()=>{const m=M(surface,new T.TorusGeometry(1,.008,6,70),'8fb0f0');m.userData.moves=true;return m})
export function stir(rate=.5,k=1){surface.visible=true;waves.forEach((m,i)=>{const u=(now()*rate+i/5)%1;m.scale.set(.1+1.7*u*k,.07+1.15*u*k,1-.7*u)})}
