import {pigments,skyColor,ripples} from './palette.js'
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js'
export const V=(...v)=>new T.Vector3(...v), PI=Math.PI, {sin,cos}=Math
export const clamp=x=>Math.max(0,Math.min(1,x)), ease=x=>clamp(x)**2*(3-2*clamp(x))
export function key(f,seq){
 let i=seq.findIndex(s=>s[0]>=f)
 if(i<=0)return seq[i<0?seq.length-1:0].slice(1)
 let a=seq[i-1],b=seq[i],t=ease((f-a[0])/(b[0]-a[0]))
 return a.slice(1).map((v,k)=>v+(b[k+1]-v)*t)
}
let seed=1939
export const rand=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)
export const scene=new T.Scene(), camera=new T.PerspectiveCamera(55,9/16,.018,120)
camera.up.set(0,0,1)
const props={}, white=new T.Color(1,1,1)
export async function load(){
 const model=await new GLTFLoader().loadAsync('./assets/props.glb')
 model.scene.updateMatrixWorld()
 model.scene.traverse(o=>{if(o.isMesh){
   const geo=o.geometry.clone().applyMatrix4(o.matrixWorld).rotateX(PI/2)
   props[o.name]=[geo,o.material.color]
 }})
 if(Object.keys(props).length!==12)throw Error('Incomplete Sculta export')
}
export const uniforms={shadowMapInk:{value:null},sunPV:{value:new T.Matrix4()},keyLight:{value:V(-.94,-.42,.86).normalize()},time:{value:0},sun:{value:0}}
const sky=new T.Mesh(new T.SphereGeometry(100,40,18),new T.ShaderMaterial({
 side:T.BackSide,depthWrite:false,uniforms,
 vertexShader:'varying vec3 ray;void main(){ray=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:skyColor
}))
scene.add(sky)
export function light(f){
 uniforms.time.value=f/24
 uniforms.sun.value=ease((f-905)/8)
 sky.position.copy(camera.position)
 uniforms.keyLight.value.set(f>=912?.73:-.94,f>=912?-.72:-.44,f>=912?.54:.91).normalize()
}
const vertexShader='attribute vec3 color;varying vec3 tint,norm,pos;void main(){tint=color;norm=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);pos=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}'
const mat=new T.ShaderMaterial({uniforms,side:T.DoubleSide,vertexShader,
 fragmentShader:pigments})
export function group(parent=scene,p=[0,0,0]){
 const g=new T.Group();parent.add(g);g.position.set(...p);return g
}
const cube=new T.BoxGeometry(), orb=new T.SphereGeometry(1,16,12),low=new T.IcosahedronGeometry(1,0)
export function mesh(parent,g,p,color,size=[1,1,1]){
 let m=new T.Mesh(g,mat)
 m.userData.tint=color?.isColor?color:new T.Color('#'+color.replace('#','').split('/')[0])
 m.position.set(...p);m.scale.set(...size);parent.add(m);return m
}
export function prop(pa,name,p,color){
 const [g,c]=props[name];return mesh(pa,g,p,color||c)
}
export const box=(pa,p,s,c)=>mesh(pa,cube,p,c,s)
export const ball=(pa,p,s,c,faceted=false)=>mesh(pa,faceted?low:orb,p,c,s)
const zaxis=V(0,0,1)
export function along(o,a,b){
 const v=V(...b).sub(V(...a))
 o.position.copy(V(...a).lerp(V(...b),.5));o.scale.z=Math.max(.0001,v.length())
 o.quaternion.setFromUnitVectors(zaxis,v.normalize());return o
}
const cylinder=new T.CylinderGeometry(1,1,1,9).rotateX(PI/2)
export function stick(pa,a,b,r,c){return along(mesh(pa,cylinder,[0,0,0],c,[r,r,1]),a,b)}
export function tube(pa,pts,r,c,closed=false,widths=null){
 if(pts.length===2&&!widths)return stick(pa,...pts,r,c)
 const curve=new T.CatmullRomCurve3(pts.map(p=>V(...p)),closed)
 const n=pts.length*(pts.length>15?1:3),k=7
 const geo=new T.TubeGeometry(curve,n,r,k,closed)
 if(widths){
  const p=geo.attributes.position
  for(let i=0;i<=n;i++){
   const a=i/n*(widths.length-1),l=Math.floor(a),center=curve.getPointAt(i/n)
   const w=widths[l]+((widths[l+1]??widths[l])-widths[l])*(a-l)
   for(let j=0;j<=k;j++){let q=i*(k+1)+j;const v=V().fromBufferAttribute(p,q).sub(center).multiplyScalar(w).add(center);p.setXYZ(q,v.x,v.y,v.z)}
  }
 }
 return mesh(pa,geo,[0,0,0],c)
}
// Bake static transforms once. Movable joints stay separate.
export function bake(parent){
 const geos=[]
 for(let m of [...parent.children]){
  if(!m.isMesh||!m.userData.tint)continue
  m.updateMatrix()
  const g=m.geometry.clone().applyMatrix4(m.matrix)
  for(const k in g.attributes)if(!['normal','position'].includes(k))g.deleteAttribute(k)
  const n=g.attributes.position.count, data=new Float32Array(n*3)
  for(let i=0;i<n;i++)m.userData.tint.toArray(data,i*3)
  g.setAttribute('color',new T.BufferAttribute(data,3))
  if(!g.index)g.setIndex(Array.from({length:n},(_,i)=>i))
  geos.push(g);parent.remove(m)
 }
 if(geos.length)parent.add(new T.Mesh(mergeGeometries(geos),mat))
 return parent
}
export function water(pa,p,w,h,muddy=false){
 const m=new T.ShaderMaterial({uniforms:{...uniforms,mud:{value:muddy?1:0}},side:T.DoubleSide,
 vertexShader:'varying vec3 pos;uniform float time;void main(){vec4 q=modelMatrix*vec4(position,1.);q.z+=.018*sin(4.*q.x+2.*q.y+time*3.)+.015*cos(7.*q.y+time*4.);pos=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',
 fragmentShader:ripples})
 const o=new T.Mesh(new T.PlaneGeometry(w,h,80,100),m)
 pa.add(o);o.position.set(...p);return o
}
function surface(rows,axis,k){
 const points=[],idx=[]
 for(let [i,[z,x,y,a,b]] of rows.entries())for(let j=0;j<k;j++){
  let t=2*PI*j/k,u=x+a*cos(t),v=y+b*sin(t)
  points.push(...(axis?[z,v,u]:[u,v,z]))
  if(i){let q=(i-1)*k+j,r=(i-1)*k+(j+1)%k
   idx.push(q,r,r+k,q,r+k,q+k)}
 }
 const m=(rows.length-1)*k
 for(let j=1;j<k-1;j++)idx.push(0,j+1,j,m,m+j,m+j+1)
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(points,3));g.setIndex(axis?idx.reverse():idx);g.computeVertexNormals()
 return g
}
export async function horse(){
 const data=await (await fetch('./assets/horse.json')).json()
 const objects=[],joints={}
 for(let d of data){
  let pa=objects[d.parent]||scene
  const s=Math.sign(pa.position.y)
  if(d.name==='Iris')joints['Gaze '+s]=group(pa)
  if(['Iris','Pupil','Catchlight'].includes(d.name))pa=joints['Gaze '+s]
  if(d.name==='Forelock'){
   joints.fringe??=group(pa)
   pa=joints.fringe
  }
  let o
  if(d.egg)o=ball(pa,d.pos,d.name==='Catchlight'?[.006,.004,.0065]:d.egg,d.color)
  else if(d.line){o=tube(pa,d.line,d.r,d.color,d.closed,d.widths);o.position.add(V(...d.pos))}
  else if(d.profiles)o=mesh(pa,surface(d.profiles,d.axis,d.segments),d.pos,d.color)
  else {o=group(pa,d.pos);joints[d.name]=o;if(d.name==='Nostril wing')joints['Nose '+Math.sign(d.pos[1])]=o;if(d.name==='Front leg'&&d.pos[1]<0)joints.step=o}
  o.rotation.set(...d.rot,'ZYX');o.name=d.name;objects.push(o)
 }
 // Taper the marks into the coat, so the camera can travel around the drawing.
 for(const s of [-1,1]){
  const head=joints.Head,eye=joints['Eye '+s]
  const brow=joints['Lid '+s]=group(head,[.17,.14*s,.004])
  brow.rotation.z=-.49*s
  tube(brow,[[-.063,.01*s,.034],[-.03,.022*s,.057],[.009,.021*s,.056],[.045,.008*s,.042]],.004,'361828',false,[.1,1,.77,.04])
  for(let i=0;i<5;i++){
   const a=-.047+i*.011
   tube(eye,[[a,s*.019,-.029],[a+.008,s*.015,-.042],[a+.018,s*.005,-.051]],.0017,'451a24',false,[.1,1,.04])
  }
  for(let i=0;i<9;i++){
   let a=i*.152-.44,x=.063+.171*Math.sin(a),y=.171*s*Math.cos(a)
   tube(head,[[x-.006,y,-.071],[x+.006,y,-.087],[x+.019,y*.955,-.11-.013*cos(i*2)]],.002,'633032',false,[.04,1,.01])
  }
  for(let i=0;i<12;i++){
   const a=i*2.4,z=-.045+.013*sin(a),x=.084+.023*cos(a)+.011*sin(i)
   const y=.151*Math.sqrt(Math.max(0,1-((x-.02)/.125)**2-((z+.041)/.15)**2))
   ball(joints['Muzzle pivot'],[x,s*y,z],[.0028,.003,.0022],'361b26')
  }
  bake(brow);bake(joints['Gaze '+s])
 }
 for(let i=0;i<12;i++){
  const y=(i-6)*.014
  tube(joints.fringe,[[.008,y,.193],[.077,y,.217],[.152,y*1.23,.167],[.2+.022*sin(i),y*1.48,.059+.031*cos(3*i)]],.0025,i%4?'241322':'a25541',false,[.07,.84,1,.04])
 }
 bake(joints.fringe)
 for(let o of objects)if(o.isGroup)bake(o)
 // Bend the knee during a slip while the shoulder stays anchored to the torso.
 const geo=joints.step.children[0].geometry,p=geo.attributes.position,rest=p.clone()
 joints.placeHoof=(dx,dz,slip)=>{
  for(let i=0;i<p.count;i++){
   const z=rest.getZ(i),weight=1-ease((z-.16)/.79)
   p.setXYZ(i,rest.getX(i)+weight*dx+dz*1.36*sin(PI*clamp(z/.94)),rest.getY(i)+slip*weight,z+dz*weight)
  }
  p.needsUpdate=true
 }
 return joints
}
