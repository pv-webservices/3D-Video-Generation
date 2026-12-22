import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {ConvexGeometry} from 'three/addons/geometries/ConvexGeometry.js'
export const V=(...p)=>new T.Vector3(...p), {sin,cos,PI}=Math
export const hazard=V(.121,-.146,.052)
export const anchor=V(.04,-.08,.22)
export const span=6.4
export const views=[
 {name:'Edge silhouette',yaw:-69,pitch:10,ref:57},
 {name:'Walking line',yaw:2,pitch:66,ref:37},
 {name:'Fall line',yaw:65,pitch:54,ref:61}
]
export const direction=(yaw,pitch)=>V(sin(yaw*PI/180)*cos(pitch*PI/180),-cos(yaw*PI/180)*cos(pitch*PI/180),sin(pitch*PI/180))
export async function terrain(){
 let seed=1949
 const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 const props={}
 const glb=await new GLTFLoader().loadAsync('blocks.glb')
 glb.scene.updateMatrixWorld()
 glb.scene.traverse(m=>{if(m.isMesh)props[m.name]=m.geometry.clone().applyMatrix4(m.matrixWorld).rotateX(PI/2)})
 const root=new T.Group()
 root.name='Gehlaur | layout study'
 const mat=new Map()
 function piece(parent,name,g,tint,p=[0,0,0],s=[1,1,1]){
  if(!mat.has(tint))mat.set(tint,new T.MeshStandardMaterial({color:tint,roughness:1,flatShading:true,side:T.DoubleSide}))
  const m=new T.Mesh(g,mat.get(tint))
  m.position.set(...p);m.scale.set(...s);m.name=name;m.castShadow=m.receiveShadow=true
  parent.add(m);return m
 }
 function layer(n,p=[0,0,0]){
  const g=new T.Group();g.name=n;root.add(g);g.position.set(...p);return g
 }
 const cube=new T.BoxGeometry(),rock=new T.DodecahedronGeometry(1)
 function block(pa,n,p,s,c){return piece(pa,n,cube,c,p,s)}
 // A tilted convex mass with planar flanks and a broken upper arris.
 function crag(pa,p,s,tint,slope=0,lean=0){
  const pts=[]
  for(let j=0;j<8;j++){
   const a=PI*j/4+.13
   for(let k of [0,.86,1]){
    const r=(k===1?.84:1)*(.98+.16*rand())
    const x=r*cos(a)*.62,y=r*sin(a)*.62
    pts.push(V(x+lean*(1-k),y-.13*(1-k),k-1+slope*x+.06*(rand()-.5)))
   }
  }
  return piece(pa,'Rock mass',new ConvexGeometry(pts),tint,p,s)
 }
 const ledge=layer('01 | path and unsupported edge'),wall=layer('02 | uphill rock and approach'),scarp=layer('03 | drop to field'),valley=layer('04 | valley floor'),homes=layer('05 | village'),ridge=layer('06 | far ridge')
 const tones=[0x92969b,0xa6a7a6,0xb0b1b1,0x9c9c9c,0x898c91]
 const pick=()=>tones[Math.floor(rand()*tones.length)]
 piece(ledge,'Footing',props.step,0xcdccc5)
 // Recess the steep face below the lip so the loose block can fall freely.
 for(let i=-9;i<10;i++){
  const x=i*1.47,z=i<0?Math.min(2.8,-i*.24):-i*.27
  const bend=i>0?Math.min(3,.52*i):0
  if(i!==0){
   const a=piece(ledge,'Trail slab',props.step,0xbabbb9,[x,bend+.095+.095*sin(i),z],[.82,1.1,1.5])
   a.rotation.z=i>0?.31:.08*cos(i)
  }
  crag(scarp,[x,.62+bend,z-.37],[1.95,1.32,4.9+.7*cos(i)],pick(),-.032,.05)
  const front=.06+.14*sin(i*4)
  crag(scarp,[x+.06,front+bend,z-.56],[1.82,.66,1.55],0x989a9b,.068,-.09)
  crag(scarp,[x-.22,-.13+bend,z-1.97+.15*sin(i*2)],[1.6,.74,3.41],pick(),.11,.23)
  crag(scarp,[x,-.31+bend,z-4.36-rand()*1.17],[2.72,2.52,6.5],pick(),-.014,-.13)
  crag(scarp,[x,-1.9+bend,z-9.2],[3.8,4.6,10],pick(),.09)
  crag(wall,[x,2.37+bend,z+(i>0?.04+rand()*.52:1.45+rand()*1.4)],[2.29,2.1,6.8],pick(),-.11)
  crag(wall,[x,4.4+bend,z+(i>0?.51+rand()*.63:2.6+rand()*2.2)],[3,3.35,13],pick(),-.15)
  for(let k=0;k<3;k++){
   const r=.23+rand()*.18
   piece(wall,'Shoulder',rock,pick(),[x+rand(),1+bend+rand()*.32,z+.08],[r,r,.8*r])
  }
 }
 for(const sign of [-1,1])for(let j=0;j<3;j++){
  const i=j+1
  crag(scarp,[sign*(1.24+j*.38),.05-.16*j,-1.58-.78*i],[.91+.63*rand(),.58+.62*rand(),4.1],pick(),-.09)
 }
 const loose=piece(ledge,'Loose shale',props.shale,0x52565e,[hazard.x,hazard.y,.035])
 for(const [x,y,r] of [[-.56,.38,.094],[.67,.13,.068],[.47,.211,.036],[-.45,-.12,.046],[.68,.205,.039],[-.42,.35,.042],[-.86,.5,.13],[.25,.65,.085]]){
  piece(ledge,'Loose rubble',rock,pick(),[x,y,.023],[r*1.42,r,r*.65]).rotation.z=x*7
 }
 const base=-14.2
 block(valley,'Valley floor',[0,-15,base-1],[210,160,1.8],0xb1b1ac)
 for(let j=0;j<6;j++)for(let i=-6;i<=6;i++){
  const x=i*10.6+2*cos(j),y=-9.7-7.2*j
  const f=block(valley,'Field',[x,y,base],[10.11,6.84,.18+rand()*.23],[0xc2c1b7,0xaaaead,0x969999,0xbbbebb][Math.floor(rand()*4)])
  f.rotation.z=.023*sin(i)
 }
 const village=(x,y,a)=>{
  const g=new T.Group();g.position.set(x,y,base+.18);g.rotation.z=a;homes.add(g)
  piece(g,'House',props.room,0xc3c3be,[0,0,1.27])
  piece(g,'Roof',props.roof,0x7f8389,[0,0,2.55]).rotation.set(PI/2,0,PI/2,'ZYX')
  block(g,'Door',[0,-1.92,.93],[.94,.07,1.86],0x4e5358)
 }
 for(let x of [-26,-18,-10,9,18,28])for(let j=0;j<2;j++)village(x+rand()*3,-31-j*9,rand()*.5-.25)
 for(let j=0;j<64;j++){
  const x=rand()*90-45,y=-9-39*rand(),h=1+rand()*3.2
  if(Math.abs(x)<6&&y>-26)continue
  block(valley,'Trunk',[x,y,base+h/2],[.33,.33,h],0x6b7076)
  piece(valley,'Canopy',rock,0x858b8b,[x,y,base+h],[1.26,1.26,1.6])
 }
 for(let s of [-1,1])for(let j=0;j<11;j++){
  crag(ridge,[s*(19+rand()*7),j*5-16,rand()*4-8],[10,9,22],pick(),s*.4)
  crag(ridge,[s*(31+rand()*7),j*8-43,rand()*7-1],[19,13,23],pick(),s*.32)
  crag(ridge,[j*11-54,s*51,rand()*11-5],[23,15,24],pick(),-.18)
 }
 // Valley and clinic beyond the opposite flank for the route insert.
 for(let i=-4;i<=4;i++){
  crag(ridge,[i*4,9,3.7+2.1*cos(.86*i)-Math.max(i,0)*3],[6,10,23],pick(),-.07)
  crag(ridge,[i*4,15,.4+rand()],[6,9,17],pick(),-.11)
 }
 const clinic=layer('07 | hospital proxy',[6,29,base])
 piece(clinic,'Ward',props.clinic,0xe3e2df,[0,0,2])
 block(clinic,'Porch',[0,-3.85,3.45],[7.5,2.4,.26],0x919698)
 for(let x of [-3,3])piece(clinic,'Pier',props.pillar,0xb1b2b3,[x,-4.73,1.68])
 block(clinic,'Entry',[0,-2.9,1.44],[2.1,.31,2.87],0x444951)
 block(clinic,'Cross A',[0,0,4.76],[.44,.3,1.6],0x555961)
 block(clinic,'Cross B',[0,0,4.84],[1.4,.31,.43],0x555961)
 return {root,loose}
}
