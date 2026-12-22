import * as T from 'three'
export const V=(...p)=>new T.Vector3(...p),{cos,sin,PI}=Math
export const ink='201925',black='14121d',gold='f6b746',cream='fff0ce'
const materials=new Map(),orb=new T.SphereGeometry(1,24,18)
export function group(parent,name,p=[0,0,0]){
 const g=new T.Group();g.name=name;g.position.set(...p);parent?.add(g);return g
}
export function mesh(parent,g,c,p=[0,0,0]){
 if(!materials.has(c))materials.set(c,new T.MeshBasicMaterial({color:'#'+c,side:T.DoubleSide}))
 const o=new T.Mesh(g,materials.get(c));parent.add(o);o.position.set(...p);return o
}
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

