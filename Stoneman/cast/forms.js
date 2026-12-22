import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
export const V=(...p)=>new T.Vector3(...p),{cos,sin,PI}=Math
export const ink='201925',black='14121d',gold='f6b746',cream='fff0ce'
const props={},materials=new Map(),orb=new T.SphereGeometry(1,24,18)
export async function load(){
 const m=await new GLTFLoader().loadAsync('tools.glb')
 m.scene.updateMatrixWorld()
 m.scene.traverse(o=>{if(o.isMesh)props[o.name]=o.geometry.clone().applyMatrix4(o.matrixWorld).rotateX(PI/2)})
 for(const k of ['hammerhead','handle','chisel','hoop','bangle'])if(!props[k])throw Error(k)
}
export function group(parent,name,p=[0,0,0]){
 const g=new T.Group();g.name=name;g.position.set(...p);parent?.add(g);return g
}
export function mesh(parent,g,c,p=[0,0,0]){
 if(!materials.has(c))materials.set(c,new T.MeshBasicMaterial({color:'#'+c,side:T.DoubleSide}))
 const o=new T.Mesh(g,materials.get(c));parent.add(o);o.position.set(...p);return o
}
export function prop(parent,k,p,c){const m=mesh(parent,props[k],c,p);m.name=k;return m}
export function oval(parent,p,scale,c){
 const o=mesh(parent,orb,c,p);o.scale.set(...scale);return o
}
export function line(parent,pts,w,c=ink,widths=null){
 return mesh(parent,tube(pts,w,widths),c)
}
/** The tube geometry behind line(): a smooth path through pts, w thick, tapered by widths. */
export function tube(pts,w,widths=null){
 const path=new T.CatmullRomCurve3(pts.map(p=>V(...p)))
 const n=pts.length*3,rad=7
 const geo=new T.TubeGeometry(path,n,w,rad,false)
 if(widths){
  const pos=geo.attributes.position
  for(let i=0;i<=n;i++){
   const a=i/n*(widths.length-1),j=Math.floor(a),mid=path.getPointAt(i/n)
   const r=T.MathUtils.lerp(widths[j],widths[j+1]??widths[j],a-j)
   for(let k=0;k<=rad;k++){
    const q=i*(rad+1)+k,v=V().fromBufferAttribute(pos,q).sub(mid).multiplyScalar(r).add(mid)
    pos.setXYZ(q,...v.toArray())
   }
  }
  geo.computeVertexNormals()
 }
 return geo
}
export const stroke=(pa,p,w=.0015,c=ink)=>line(pa,p,w,c,[.05,.94,1,.05])
export function grid(parent,rows,cols,fn,c,wrap=false){
 const points=[],index=[]
 for(let i=0;i<=rows;i++)for(let j=0;j<(wrap?cols:cols+1);j++){
  points.push(...fn(i,j))
  if(i>0&&(wrap||j<cols)){
   const m=wrap?cols:cols+1,a=i*m+j,b=i*m+(j+1)%m
   index.push(a-m,b-m,b,a-m,b,a)
  }
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(points,3));geo.setIndex(index);geo.computeVertexNormals()
 return mesh(parent,geo,c)
}
// Ring sections in metres. [height, half width, half depth, centre Y, centre X]
export function form(pa,rows,c,pleat=0,segments=40){
 return grid(pa,rows.length-1,segments,(i,j)=>{
  const [z,x,y,cy=0,cx=0]=rows[i],a=PI*2*j/segments
  const r=1+pleat*(sin(11*a+.43*z)+.42*cos(7*a-.35))
  return [cx+sin(a)*x*r,cy-cos(a)*y*r,z]
 },c,true)
}
export function band(pa,path,width,c,border){
 const spline=new T.CatmullRomCurve3(path.map(p=>V(...p)))
 const at=(i,u,dy)=>{
  const t=i/42,p=spline.getPoint(t),dir=spline.getTangent(t)
  const side=V(-dir.z,0,dir.x).normalize()
  if(side.x<0)side.negate()
  p.addScaledVector(side,u*width);p.y+=dy-.009*cos(u*PI)
  return p.toArray()
 }
 grid(pa,42,12,(i,j)=>at(i,j/12-.5,0),c)
 for(const s of [-1,1]){
  grid(pa,42,2,(i,j)=>at(i,s*(.39+j*.04),-.0012),border)
  for(const a of [.3,.49])line(pa,Array.from({length:43},(_,i)=>at(i,s*a,-.002)),.0013,a===.3?border:ink)
 }
}
