// Dressing for the passage: the dirt floor, broken stone along the wall feet, the open landing
// past the high rock and the fields in the valley beyond. Built on cut.js; every piece is seeded.
import * as T from 'three'
import {ConvexGeometry} from 'three/addons/geometries/ConvexGeometry.js'
import {shadeRock} from './pilot/look.js'
import {along,cutVolumes,carve,uncarve,AXIS,ACROSS,HALF,ENTRY,EXIT} from './cut.js'

const {PI,sin,cos,floor}=Math
// The high rock ends near t = 13.4: past it the passage opens onto a landing above the valley.
export const MOUTH=13.4,LANDING={from:MOUTH-.2,to:19.6,half:4.2}
const DIRT='#c08a5f',STONE=['#b0684c','#ce8861','#a75d4d','#92484a'],FIELD=['#d89c49','#67894b','#a5ad55','#e9b84d','#d08043']
const heading=Math.atan2(AXIS.y,AXIS.x)-PI/2

function seeded(seed){
 let s=seed
 return ()=>((s=Math.imul(s,1664525)+1013904223>>>0)/4294967296)
}
const materials=new Map()
function material(color){
 if(!materials.has(color)){
  const m=new T.MeshStandardMaterial({color,roughness:1,flatShading:true})
  shadeRock(m);m.color.set(color);materials.set(color,m)
 }
 return materials.get(color)
}
function mesh(parent,name,geometry,color){
 const m=new T.Mesh(geometry,material(color))
 m.name=name;m.castShadow=m.receiveShadow=true
 parent.add(m);return m
}
// A low lumpy stone: a squashed hull of jittered points.
function stoneGeometry(rand,r){
 const pts=[]
 for(let j=0;j<9;j++){
  const a=2*PI*j/9+rand()*.4
  for(const [z,k] of [[0,1],[.55,.8],[1,.35]])pts.push(new T.Vector3(cos(a)*k*(.8+.4*rand()),sin(a)*k*(.7+.4*rand()),z*(.75+.5*rand())).multiplyScalar(r))
 }
 return new ConvexGeometry(pts)
}
/** A stone of radius r at a world point, turned by angle a. */
export function stone(parent,p,r,rand,color=STONE[floor(rand()*STONE.length)]){
 const m=mesh(parent,'Broken stone',stoneGeometry(rand,r),color)
 m.position.copy(p);m.rotation.z=rand()*PI*2
 return m
}

/** Volumes for the open landing between the mouth of the passage and the drop to the valley. */
export function landingVolumes(){
 const up=new T.Vector3(0,0,1),plane=(n,p)=>new T.Plane().setFromNormalAndCoplanarPoint(n.clone().normalize(),p)
 return [[plane(ACROSS,along(0,LANDING.half)),plane(ACROSS.clone().negate(),along(0,-LANDING.half)),
  plane(AXIS.clone().negate(),along(LANDING.from)),plane(AXIS,along(LANDING.to+2)),plane(up.clone().negate(),along(0,0,0))]]
}

/**
 * The floor of the cut from t0 to t1 at a height: a dirt strip with stones along both wall feet.
 * @param {T.Object3D} parent
 * @param {{from:number,to:number,level?:number,seed?:number,stones?:number}} o
 */
export function floorDressing(parent,{from,to,level=0,seed=7,stones=3}){
 const rand=seeded(seed),g=new T.Group()
 g.name='Passage floor';parent.add(g)
 const width=2*(HALF-.12)
 for(let t=from;t<to-1e-6;t+=1.1){
  const t1=Math.min(to,t+1.1),strip=mesh(g,'Dirt floor',new T.BoxGeometry(width,t1-t+.02,.03),DIRT)
  strip.position.copy(along((t+t1)/2,.04*(rand()-.5),level+.015));strip.rotation.z=heading
  strip.receiveShadow=true;strip.castShadow=false
  for(const s of [-1,1])for(let k=0;k<stones;k++){
   const r=.06+.16*rand()**2
   stone(g,along(t+rand()*1.1,s*(HALF-.14-r*.7-.25*rand()),level),r,rand)
  }
 }
 return g
}

function tree(parent,x,y,z,h){
 const trunk=mesh(parent,'Trunk',new T.BoxGeometry(.33,.33,h),'#6b4a46');trunk.position.set(x,y,z+h/2)
 const crown=mesh(parent,'Canopy',new T.DodecahedronGeometry(1),'#567052');crown.position.set(x,y,z+h);crown.scale.set(1.26,1.26,1.6)
}
// Terraced fields climb the hills behind the valley's far ridge, high enough to show over it from
// the landing. The valley floor itself lies too far below the landing's edge to be seen from it.
const TERRACES={first:50,depth:3.4,rise:1.5,count:8,low:-1}
/**
 * The country north of the ridge: fields on the valley floor, and terraced fields with trees on the
 * hills beyond, which is what the landing looks out on.
 * @param {T.Object3D} root the terrain root
 */
export function farValley(root){
 const rand=seeded(1982),g=new T.Group(),base=-14.2
 g.name='Far valley';root.add(g)
 const color=k=>FIELD[((k%5)+5)%5]
 for(let j=0;j<2;j++)for(let i=-5;i<=5;i++){
  const f=mesh(g,'Field',new T.BoxGeometry(9.4,6.3,.2+.2*rand()),color(i*7+j*3))
  f.position.set(i*10+3*sin(j),22.5+7*j,base);f.rotation.z=.04*sin(i+j)
 }
 const {first,depth,rise,count,low}=TERRACES
 for(let j=0;j<count;j++){
  const top=low+j*rise,y=first+j*depth
  for(let i=-4;i<=4;i++){
   const w=8.6+1.4*rand(),x=i*9.6+2*sin(j*1.7)+.6*j,h=top-base+.2
   const bank=mesh(g,'Terrace bank',new T.BoxGeometry(w+.2,depth+.1,h),'#b0684c');bank.position.set(x,y,base+h/2-.2)
   const f=mesh(g,'Field',new T.BoxGeometry(w,depth-.25,.14),color(i*3+j*2));f.position.set(x,y+.1,top+.07)
   if(rand()<.45)tree(g,x+(rand()-.5)*w*.8,y+depth*.3,top+.1,1+rand()*2.2)
  }
 }
 for(let k=0;k<18;k++){
  const x=rand()*80-40,y=21+rand()*13
  if(Math.abs(x-6)>7||y>34)tree(g,x,y,base,1+rand()*2.6)
 }
 return g
}

// East of the cut line the greybox hill is only 2–3 m high, so the passage would have one tall
// wall. These masses raise the east side to the height of the west for the cues of the cut.
const SHOULDER=[[1.4,6.1],[4.6,6.6],[7.9,6.2],[11.1,5.7]]
function eastShoulder(root){
 const rand=seeded(1960),g=new T.Group()
 g.name='East shoulder';root.add(g)
 for(const [t,top] of SHOULDER){
  const pts=[]
  for(let j=0;j<8;j++){
   const a=PI*j/4+.2
   for(const [z,k] of [[-2.5,1],[top*.7,.97],[top-.3,.86],[top,.62]]){
    const r=k*(.93+.14*rand())
    pts.push(along(t+1.85*r*cos(a),3.3+2.15*r*sin(a),z+.35*(rand()-.5)))
   }
  }
  mesh(g,'Rock mass',new ConvexGeometry(pts),STONE[floor(rand()*STONE.length)])
 }
 return g
}

/**
 * The cut as it stands at a moment of the story, carved into the ridge and dressed.
 * @param {object} set the stage from ridgeSet()
 * @param {{volumes:T.Plane[][],floors?:object[],landing?:boolean,valley?:boolean}} state
 * @returns {{undo:()=>void,pieces:number}} undo restores the uncut ridge
 */
export function shapeRidge(set,{volumes,floors=[],landing=false,valley=false}){
 const shoulder=eastShoulder(set.root)
 const carved=carve(set.root,landing?[...volumes,...landingVolumes()]:volumes)
 const added=[shoulder,...floors.map(o=>floorDressing(set.root,o)),...(valley?[farValley(set.root)]:[])]
 set.root.updateMatrixWorld(true)
 return {pieces:carved.pieces.length,undo(){
  uncarve(carved)
  for(const g of added){g.removeFromParent();g.traverse(o=>{if(o.isMesh)o.geometry.dispose()})}
 }}
}
// The late sun of the last cues: low, from the far side, straight down the passage.
export const SUN=AXIS.clone().multiplyScalar(.86).addScaledVector(ACROSS,.1).setZ(.52).normalize()
/** The finished passage of 1982: cut to path level from the wall to the landing. */
export const finished=()=>({volumes:cutVolumes({level:0,end:MOUTH+.4}),landing:true,valley:true,
 floors:[{from:ENTRY+.3,to:MOUTH,level:0},{from:MOUTH,to:LANDING.to-1,level:0,seed:11,stones:1}]})
export {along,cutVolumes,AXIS,ACROSS,HALF,ENTRY,EXIT}
