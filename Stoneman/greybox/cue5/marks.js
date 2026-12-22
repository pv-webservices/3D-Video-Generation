// Cue 5 props on the hill wall: the scratching stone in his hand, the groove it leaves and the chips.
import * as T from 'three'
import {ConvexGeometry} from 'three/addons/geometries/ConvexGeometry.js'
import {V} from '../terrain.js'
import {shadeRock} from '../pilot/look.js'

const FRESH='#f6d9ae'
const OFFSET=.002

/**
 * The wall as a surface: a point and outward normal for each (x, z), found by casting along +y.
 * The normal comes from neighbouring hits, so it follows the faceted rock as rendered.
 */
export function wallSurface(root){
 const walls=[]
 root.updateMatrixWorld(true)
 root.traverse(o=>{if(o.isMesh&&o.visible&&o.name==='Rock mass')walls.push(o)})
 const ray=new T.Raycaster()
 function point(x,z){
  ray.set(V(x,-.5,z),V(0,1,0))
  const hit=ray.intersectObjects(walls,false)[0]
  if(!hit)throw Error(`No wall at x ${x}, z ${z}`)
  return hit.point
 }
 return function at(x,z,h=.006){
  const p=point(x,z)
  const up=point(x,z+h).sub(point(x,z-h)),side=point(x+h,z).sub(point(x-h,z))
  const n=V().crossVectors(up,side).normalize()
  if(n.y>0)n.negate()
  return {p,n}
 }
}

/** A pale strip scratched down the wall from (x, top) toward (x, bottom), offset 2 mm off the rock. */
export function groove(wall,x,top,bottom,samples=25){
 const at=Array.from({length:samples},(_,i)=>wall(x,top+(bottom-top)*i/(samples-1)))
 const geometry=new T.BufferGeometry()
 geometry.setAttribute('position',new T.BufferAttribute(new Float32Array(samples*2*3),3))
 geometry.setIndex(Array.from({length:samples-1},(_,i)=>[2*i,2*i+1,2*i+2,2*i+1,2*i+3,2*i+2]).flat())
 const mesh=new T.Mesh(geometry,new T.MeshBasicMaterial({color:FRESH,side:T.DoubleSide,transparent:true}))
 mesh.name='Scratched mark';mesh.frustumCulled=false;mesh.renderOrder=1
 const attribute=geometry.attributes.position
 /** Show the groove down to fraction reach of its length, at the given width in metres. */
 function cut(reach,width,opacity=1){
  mesh.visible=reach>0
  const end=reach*(samples-1)
  for(let i=0;i<samples;i++){
   const k=Math.min(i,end),j=Math.min(Math.floor(k),samples-2),u=k-j
   const p=at[j].p.clone().lerp(at[j+1].p,u),n=at[j].n.clone().lerp(at[j+1].n,u).normalize()
   const along=at[j+1].p.clone().sub(at[j].p).normalize()
   // The growing end narrows to a point where the stone is.
   const side=V().crossVectors(n,along).normalize().multiplyScalar(width/2*(i>=end?.3:1))
   p.addScaledVector(n,OFFSET)
   attribute.setXYZ(2*i,...p.clone().add(side).toArray())
   attribute.setXYZ(2*i+1,...p.clone().sub(side).toArray())
  }
  attribute.needsUpdate=true
  mesh.material.opacity=opacity
 }
 return {mesh,at,cut,length:at[0].p.distanceTo(at.at(-1).p)}
}

/**
 * A palm-sized stone pinched between thumb and fingers of hand side s. Its point sits at tip,
 * in the hand's frame, where fingers run along −z and the palm faces −s·x.
 */
export function scratchStone(hand,s,tip){
 const base=V(-s*.03,-.05,-.09),axis=tip.clone().sub(base),length=axis.length()
 axis.normalize()
 const a=V(1,0,0).cross(axis).normalize(),b=V().crossVectors(axis,a)
 const pts=[tip.clone()]
 let seed=55
 const r=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 for(const [t,radius] of [[-.25,.008],[0,.016],[.35,.018],[.7,.009]])
  for(let k=0;k<6;k++){
   const angle=k/6*2*Math.PI+r()*.5,m=radius*(.8+.4*r())
   pts.push(base.clone().addScaledVector(axis,t*length).addScaledVector(a,m*Math.cos(angle)).addScaledVector(b,m*Math.sin(angle)))
  }
 const material=new T.MeshStandardMaterial({color:'#8a6a63',roughness:1,flatShading:true})
 shadeRock(material)
 const mesh=new T.Mesh(new ConvexGeometry(pts),material)
 mesh.name='Scratching stone';mesh.castShadow=true
 hand.add(mesh)
 return mesh
}

/**
 * Rock chips knocked off at given frames. Each falls from the contact point under gravity and
 * rests on the path at z = 0.
 */
export function chips(parent,count){
 const geometry=new T.TetrahedronGeometry(.0065)
 const material=new T.MeshBasicMaterial({color:FRESH})
 const pieces=Array.from({length:count},(_,i)=>{
  const m=new T.Mesh(geometry,material)
  m.name='Rock chip';m.visible=false;m.rotation.set(i,i*1.7,i*.3)
  parent.add(m);return m
 })
 /** events: [{frame, at, normal}] for each chip; f is the current frame. */
 return function fall(f,events){
  pieces.forEach((m,i)=>{
   const e=events[i]
   m.visible=!!e&&f>=e.frame
   if(!m.visible)return
   const t=(f-e.frame)/24,v=e.normal.clone().multiplyScalar(.35+.1*(i%3)).add(V((i%2?1:-1)*.07*(1+i%3),0,.25))
   const p=e.at.clone().addScaledVector(v,t).add(V(0,0,-4.9*t*t))
   m.position.copy(p.setZ(Math.max(.004,p.z)))
   m.rotation.x=i+9*t
  })
 }
}
