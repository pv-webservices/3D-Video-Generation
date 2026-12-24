// The stage shared by Parts 2 to 7. Faces, costumes, hands, light and grade come from Part 1.
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {woman,newborn,tooth,palette} from '../cast.js'
import {palm} from '../hands.js'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,V,PI,cos,sin,ink,gold,cream} from '../forms.js'
import {light,shade,halo} from '../light.js'
import {grade} from '../grade.js'
export {T,G,M,O,L,S,F,V,PI,cos,sin,ink,gold,cream,palette,palm,tooth,halo}
export const cues=await (await fetch('/Part'+new URLSearchParams(location.search).get('part')+'/work/cues.json')).json()
window.cues=cues
// Girls of the well. Only the first has the beauty spot.
Object.assign(palette,{
 g1:['c98256','d9607c','8c2147','25162a'],g2:['e8a578','7d9c33','41561f','2a1a22'],g3:['b06a48','3f86bd','1f4377','1d1426'],
 g4:['f0b086','e6bd3c','a5641f','33201f'],g5:['d58c62','c8642e','6f2a1c','25162a'],g6:['9f5d44','e08d9f','96405f','1b1220'],
 // Badi Bi and her sister sixty years ago.
 ya:['cb886f','8fa6b0','39435c','2a1724'],yb:['a85c4a','2c4c78','1a1a34','1d1426']
})
export const scene=new T.Scene(),cam=new T.PerspectiveCamera(36,9/16,.02,120)
cam.up.set(0,0,1);scene.fog=new T.FogExp2(0x432443,.133)
const r=new T.WebGLRenderer({preserveDrawingBuffer:true})
r.setSize(720,1280);document.body.append(r.domElement);r.domElement.style.height='100vh';r.domElement.style.width='auto'
const post=grade(r,scene,true)
export const {sky,key,rim,fire}=light(scene,r)
const mesh=await new GLTFLoader().loadAsync('/work/objects.glb'),props={}
mesh.scene.updateMatrixWorld()
mesh.scene.traverse(o=>{if(o.isMesh)props[o.name]=o.geometry.clone().applyMatrix4(o.matrixWorld).rotateX(PI/2)})
export const box=(g,x,y,z,a,b,d,c)=>M(g,new T.BoxGeometry(a,b,d),c,[x,y,z])
export const flames=[],sets=[]
export function set(name,parent=scene){const g=G(parent,name);sets.push(g);return g}
export function lamp(g,p,size=1,glow=.63){
 const l=G(g,'diya',p);l.scale.setScalar(size)
 M(l,props.lamp,'ca6427');O(l,[0,0,.055],[.07,.07,.012],'ff9419')
 const f=G(l,'light',[0,0,.062]);flames.push(f)
 F(f,[[0,.012,.012],[.04,.027,.027],[.12,.001,.001,0,.012]],'fff9b8')
 halo(f,[0,-.03,.055],0xff791f,glow);l.flame=f;return l
}
// --- People ---
export const people=Object.fromEntries(['noori','ammi','dai','bi','aapa','shadow','girl'].map(id=>[id,woman(scene,id)]))
export const GIRLS=['g1','g2','g3','g4','g5','g6'];for(const id of [...GIRLS,'ya','yb'])people[id]=woman(scene,'girl',id)
// The false sister seen from behind: no folded shawl at the neck, and her hair falls down her back.
people.back=woman(scene,'aapa')
{const {g,head}=people.back,hump=g.children.find(o=>o.isMesh&&Math.abs(o.position.z-1.413)<1e-6&&Math.abs(o.position.y-.092)<1e-6);g.remove(hump);palette.back=palette.aapa
 for(let j=0;j<3;j++)L(g,Array.from({length:21},(_,i)=>{const a=(i/20-.5)*3.6;return [.2*sin(a),.135*cos(a)+.012*j,1.335-.04*j+.02*cos(a*2+j)]}),.036,j%2?palette.aapa[1]:palette.aapa[2])
 F(head,[[-.47,.13,.03,.128],[-.3,.165,.05,.12],[-.08,.172,.075,.1],[.06,.163,.1,.075],[.15,.118,.1,.05],[.195,.05,.05,.04],[.2,.001,.001,.04]],palette.aapa[3],.03)
 for(let i=0;i<9;i++){const x=(i-4)*.034;L(head,[[x*.35,.12,.185],[x*.9,.178-.5*x*x,.06],[x*1.05,.182-.5*x*x,-.12],[x*1.02+.008*sin(i*3),.17-.6*x*x,-.34],[x*.95,.15,-.52-.03*sin(i*5)]],.0075,i%2?'d7c9bd':'fff6e8',[.4,1,1,.9,.1])}}
const SIZE={girl:.95,g1:.88,g2:1,g3:.84,g4:.8,g5:.97,g6:.91,yb:.72}
const arms={}
/** A sleeve, a forearm and a closed hand along one path: shoulder, elbow, wrist, fingers. */
function arm(g,id,[a,b,c,d],bangles=true){
 const [skin,cloth,hem]=palette[id],mid=(p,q,k)=>p.map((v,i)=>v+(q[i]-v)*k),low=mid(b,c,.22)
 L(g,[a,mid(a,b,.5),b,low],.066,cloth,[1.05,1.08,1,.92]);L(g,[mid(b,low,.75),low,mid(b,c,.3)],.0655,hem)
 L(g,[b,low,mid(b,c,.6),c],.047,skin,[1,1,.88,.72]);O(g,c,[.043,.04,.043],skin)
 const e=V(...d).sub(V(...c)),l=e.length(),u=e.clone().normalize(),s=V().crossVectors(u,V(0,-1,0)).normalize()
 for(let i=0;i<4;i++){const o=s.clone().multiplyScalar((i-1.5)*.02),p=V(...c).add(o),q=V(...d).add(o.multiplyScalar(.85));L(g,[p.toArray(),p.clone().lerp(q,.55).add(V(0,-.008,0)).toArray(),q.toArray()],.0125,skin,[1.4,1,.75]);O(g,q.toArray(),[.0095,.0095,.0095],skin)}
 const t=V(...c).addScaledVector(s,.045);L(g,[V(...c).toArray(),t.toArray(),t.clone().addScaledVector(u,l*.55).toArray()],.014,skin,[1.4,1,.7])
 if(bangles)for(let j=0;j<4;j++){const p=V(...mid(b,c,.7+.06*j));M(g,new T.TorusGeometry(.046,.005,8,34),j%2?gold:hem,p.toArray()).quaternion.setFromUnitVectors(V(0,0,1),V(...c).sub(V(...b)).normalize())}
}
/** Glass bangles in the wearer's own colour, as Dai Maa's are in Part 1. */
export function bangles(hand,c){for(let j=0;j<7;j++)if(j%3){const o=hand.children.at(-7+j);o.material=M(new T.Group(),o.geometry,c).material}}
const pose=(id,name,build)=>{const g=G(people[id].g,name);g.visible=false;(arms[id]??={})[name]=g;build(g);return g}
const [sl,sr]=[[-.2,0,1.27],[.2,0,1.27]]
for(const id of Object.keys(people)){
 // Both hands around a lamp.
 pose(id,'lamp',g=>{arm(g,id,[sl,[-.3,-.1,1.03],[-.1,-.31,1.06],[-.02,-.36,1.075]]);arm(g,id,[sr,[.3,-.1,1.03],[.1,-.31,1.06],[.02,-.36,1.075]]);lamp(g,[0,-.33,1.09],.82,.5)})
 pose(id,'pull',g=>{arm(g,id,[sl,[-.29,-.16,1.02],[-.06,-.44,1.1],[.03,-.49,1.1]]);arm(g,id,[sr,[.29,-.13,.98],[.05,-.36,1],[-.03,-.41,1]])})
 pose(id,'raise',g=>{
  const [skin,cloth,hem]=palette[id],h=palm(g,skin,id==='bi');h.rotation.set(0,PI,PI);h.scale.set(-1.12,1.12,1.12);h.position.set(.33,-.11,1.74);if(id==='bi')bangles(h,'8f93b5')
  L(g,[sr,[.31,-.03,1.2],[.345,-.09,1.31],[.335,-.115,1.45]],.07,cloth,[1,1.05,1.05,.95]);L(g,[[.34,-.108,1.41],[.336,-.113,1.44],[.333,-.115,1.47]],.069,hem)
 })
 pose(id,'offer',g=>{arm(g,id,[sr,[.3,-.12,1.02],[.12,-.36,1.1],[.03,-.43,1.13]]);arm(g,id,[sl,[-.3,-.08,1.0],[-.17,-.27,.95],[-.08,-.33,.97]])})
}
// Arms for holding Chhutki, as Ammi holds her at the end of Part 1.
for(const id of ['noori','ammi','girl'])pose(id,'cradle',hold=>{
 const skin=palette[id][0],hem=palette[id][2]
 L(hold,[[-.22,0,1.28],[-.252,-.114,1.131],[-.217,-.269,1.091],[-.144,-.301,1.178]],.053,skin);O(hold,[-.252,-.114,1.131],[.055,.06,.057],skin)
 L(hold,[[.201,0,1.255],[.26,-.168,1.04],[.162,-.343,1.006],[.08,-.395,1.043]],.054,skin);O(hold,[.26,-.168,1.04],[.054,.056,.056],skin)
 L(hold,[[.105,-.391,1.057],[.08,-.414,1.094],[.073,-.409,1.132]],.015,skin,[1.4,1,.72])
 for(let i=0;i<4;i++){O(hold,[.005+i*.008,-.408,1.102-i*.019],[.009,.01,.009],skin);L(hold,[[.114,-.383,1.059-i*.019],[.068,-.406,1.085-i*.018],[.005+i*.008,-.408,1.102-i*.019]],.012,skin,[1.52,1,.72])}
 O(hold,[.098,-.385,1.045],[.053,.027,.045],skin)
 for(let j=0;j<4;j++)M(hold,new T.TorusGeometry(.061,.005,8,38),j%2?gold:hem,[.157+.008*j,-.347+.007*j,1.008+.002*j]).quaternion.setFromUnitVectors(V(0,0,1),V(.83,.62,-.19).normalize())
})
export const baby=newborn(scene)
/** Simple hooded people for the back rows, in the drawing of Part 1's neighbours. */
const HOODS=['b8436a','c9782b','4d7f86','7a9238','a9552f','4a5f9c','9a4f83','c99a35','3f7a5a','b56a5c']
export function mini(parent,i,p,{fangs=false,seated=true,withLamp=true,cloth=HOODS[i%10]}={}){
 const g=G(parent,'girl '+i,p),skin=['c98256','e8a578','b06a48','f0b086','9f5d44'][i%5]
 F(g,seated?[[-.62,.3,.26],[-.5,.33,.3],[-.36,.23,.19],[-.24,.2,.15],[-.15,.12,.1]]:[[-1.5,.27,.2],[-.6,.2,.16],[-.29,.21,.155],[-.17,.18,.12],[-.11,.12,.1]],cloth,.024)
 O(g,[0,.012,.012],[.15,.135,.185],cloth);O(g,[0,-.05,.02],[.116,.097,.14],'2a1724');O(g,[0,-.073,-.012],[.099,.083,.12],skin)
 for(const d of [-1,1]){O(g,[d*.037,-.147,.004],[.019,.009,.0125],'ffefe0');O(g,[d*.036,-.1545,.003],[.0085,.004,.0095],'2b1620');S(g,[[d*.015,-.149,.03],[d*.038,-.151,.037],[d*.064,-.139,.027]],.0032,'241424');if(fangs)tooth(g).position.set(d*.018,-.15,-.071)}
 S(g,[[-.022,-.147,-.062],[0,-.153,-.067],[.022,-.147,-.062]],.003,'7a2a36');O(g,[0,-.158,-.026],[.0085,.01,.014],'a8553f')
 g.hand=G(g,'hand up');{const h=palm(g.hand,skin);h.rotation.set(0,PI,PI);h.scale.set(-1,1,1);h.position.set(.24,-.08,.24);L(g.hand,[[.17,0,-.3],[.25,-.05,-.26],[.243,-.075,.0]],.05,cloth,[1,1.1,.95])}g.hand.visible=false
 if(withLamp){for(const d of [-1,1])L(g,[[d*.19,-.02,-.3],[d*.2,-.17,-.41],[d*.05,-.27,-.37]],.034,skin,[1.1,1,.8]);g.lamp=lamp(g,[0,-.29,-.37],.72,.48)}
 return g
}
let time=0,held=[]
export const now=()=>time
export const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x),lerp=(a,b,k)=>a+(b-a)*k
const NIGHT=0x162348
/** Clear the stage. mood: 'room' lamp-lit interior, 'night' outdoors, 'well' inside, 'dawn'. */
export function reset(t){
 time=t
 for(const p of Object.values(people)){p.root.visible=false;p.root.rotation.set(0,0,0);p.root.scale.setScalar(1)}
 for(const g of held)g.visible=false;held=[]
 for(const g of sets){g.visible=false}
 baby.root.visible=false;baby.root.scale.setScalar(1)
 for(const f of flames){f.visible=true;f.scale.set(1,1,1+.11*sin(t*26+f.id));f.rotation.y=.11*sin(t*31+f.id)}
}
const MOODS={room:[0xffc09a,2.2,2.32,[-.67,-.47,1.4],0x6a303a,.133,NIGHT,1.22],night:[0x9ec4ff,1.2,.45,[-.67,-.47,1.4],0x243664,.133,NIGHT,1.22],
 well:[0xffb98c,1.75,2.6,[.1,-.95,.55],0x2c1d3f,.09,0x0d0b1f,1.05],deep:[0x8fb6ff,1.15,.7,[0,-.6,.6],0x120f2a,.2,0x070614,.95],water:[0x9fe0ff,1.7,.3,[0,-.8,2],0x0f4866,.085,0x0c3550,1.7],dawn:[0xffd9a6,2.7,1.3,[-1.2,-1,1.8],0xf0a27a,.075,0xf4b184,1.75]}
/** First light: violet overhead, so the handle stays readable, down to peach at the rooftops. */
const morningSky=(()=>{const c=document.createElement('canvas');c.width=4;c.height=512;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,512);for(const [at,color] of [[0,'#4a3f78'],[.16,'#6d4f86'],[.34,'#c4748a'],[.52,'#f4b184'],[1,'#f4b184']])g.addColorStop(at,color);x.fillStyle=g;x.fillRect(0,0,4,512);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t})()
export function mood(name,flare=1){
 const [k,i,f,p,fog,dens,bg,amb]=MOODS[name];key.color.set(k);key.intensity=i;fire.intensity=(f+.12*sin(time*26))*flare;fire.position.set(...p)
 scene.fog.color.set(fog);scene.fog.density=dens;scene.background=name==='dawn'?morningSky:new T.Color(bg);sky.intensity=amb
}
/** Put someone on stage. arm picks a pose; turn rotates the whole body; lean tips it. */
export function act(id,p={},x=0,y=0,{arm:kind,turn=0,lean=0,size=SIZE[id]??1,z=0,flip=0}={}){
 const a=people[id];a.root.visible=true;a.root.position.set(x,y,z);a.root.scale.setScalar(size);a.root.rotation.set(lean,flip,turn,'ZXY')
 if(kind){const g=arms[id][kind];g.visible=true;held.push(g)}
 a.pose(time,{blink:Math.pow(Math.max(0,cos(2.04*time+.78*id.length+id.charCodeAt(1))),145),plain:id!=='girl',...p});return a
}
export function infant(x,y,z,{tilt=0,open=0,fang=false,jaw=.38,nod=0,size=1,back=-.03,spin=0}={}){
 const b=baby.root;b.visible=true;b.position.set(x,y,z);b.rotation.set(back,tilt,spin);b.scale.setScalar(size);baby.pose(open,fang,jaw,nod)
}
/** Chhutki in the arms of whoever has the cradle pose. */
export const cradled=(p={},x=0,y=0,k=1)=>infant(x-.093*k,y-.267*k,(1.26+.006*sin(time*4))*k,{tilt:-.64,jaw:.19,size:k,...p})
const blows=cues.sounds.filter(([k])=>({boom:1,sting:1,tug:1,knock:1,thud:1,snap:1,crack:1})[k]).map(([k,t,g])=>[t,g])
const kick=t=>blows.reduce((v,[a,g])=>v+(t<a||t>a+.8?0:g*Math.exp(-7*(t-a))*cos(41*(t-a))),0)
/** Frame width in metres, then what to look at. Same lens as Part 1. */
export function view(w,x=0,y=-.112,z=1.51,az=0,el=0,roll=0,blur=null){
 const d=w/.3655;cam.position.set(x+sin(az)*cos(el)*d,y-cos(az)*cos(el)*d,z+sin(el)*d);cam.lookAt(x,y,z);cam.rotateZ(roll)
 const j=kick(time)*.0042;cam.translateX(j*d*.7);cam.translateY(j*d)
 post(cam,d,blur??(d>3?3:6.6));return r.domElement.toDataURL('image/jpeg',.956)
}
/** Times of a sound inside the current cue, so the picture lands on it. */
export const hits=(kind,a,b)=>cues.sounds.filter(([k,t])=>k===kind&&t>=a-.01&&t<b).map(q=>q[1])
export const pulse=(ts,w=.12)=>ts.reduce((v,a)=>v+(time<a?0:Math.exp(-(time-a)/w)),0)
export function play(shots,ready=()=>{}){
 shade(scene);ready()
 window.draw=t=>{
  t=Math.min(Math.max(0,t),cues.total-1e-3);const n=Math.max(1,cues.starts.findIndex(a=>a>t+1e-6)),a=cues.starts[n-1],b=cues.starts[n],s=t-a,d=b-a
  if(!shots[n])throw Error('No shot for cue '+n)
  reset(t);const [p,q]=cues.speech[n-1]
  return shots[n]({n,t,s,d,u:ease(s/d),raw:s/d,say:cues.lips[Math.round(t*24)]||0,who:cues.who[n-1],e:(x,y)=>ease((s-x)/(y-x)),v0:p-a,v1:q-a,at:k=>hits(k,a,b).map(x=>x-a),hit:(k,w)=>pulse(hits(k,a,b),w)})
 }
 draw(0)
}
