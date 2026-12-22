// Shared staging for the Stoneman cues after the pilot: the dressed ridge, the dusk light,
// Falguni's empty pot, cast placement, a two-bone limb solver and camera checks.
import * as T from 'three'
import {ConvexGeometry} from 'three/addons/geometries/ConvexGeometry.js'
import {create} from './shot.js'
import {direction,V,PI,sin,cos} from './terrain.js'
import {dress,celLight,shadeCast,shadeRock} from './pilot/look.js'
import {cast,figure} from './cast/cast.js'

export const clamp=t=>Math.max(0,Math.min(1,t))
export const ramp=(f,a,b)=>{const u=clamp((f-a)/(b-a));return u*u*(3-2*u)}
export const bump=(f,c,w)=>Math.max(0,1-Math.abs(f-c)/w)

// Positions on the footing slab (top at z = 0, outer lip near y = −0.2, hill wall near y = 1).
export const SEAT=V(.06,0,0),POT=V(.39,.17,.145)
// Height of the seat stone's flat top, fitted to Dashrath's seated hips in cue 4.
export const SEAT_TOP=.3453
// The overhead view the pilot ends on, as cue 4 leaves it.
export const MAP={target:V(-1,.5,-10),d:104.8,a:1.6,e:86,fov:54}
export const DUSK={background:0xe7a088,fog:0xe9a690,density:.043,sun:V(.86,-.22,.42),sunColor:0xffa868,sunPower:3.1,sky:0x8d92dc,ground:0x7b5a9c,skyPower:1.22}

/**
 * The dressed ridge without Falguni, with a light switch between the pilot's day and dusk.
 * @returns {Promise<object>} the pilot rig plus light(), pot, project(), blocker(), ground()
 */
export async function ridgeSet(){
 const b=await create(document.createElement('canvas'),true)
 const {cam,scene,root,sun,actor}=b
 dress(b)
 const sky=scene.children.find(m=>m.isHemisphereLight)
 const day={background:scene.background.clone(),fog:scene.fog,sun:sun.position.clone(),sunColor:sun.color.getHex(),sunPower:sun.intensity,sky:sky.color.getHex(),ground:sky.groundColor.getHex(),skyPower:sky.intensity,key:celLight.value.clone()}
 const dusk={...DUSK,fogObject:new T.FogExp2(DUSK.fog,DUSK.density)}
 actor.visible=false
 const dome=skyDome();scene.add(dome)
 root.getObjectByName('Loose shale').visible=false
 // dusk: cue 4 and 5 evening. day: the pilot's overhead map. noon: the pilot's day at ground level,
 // with the sun's shadow box centred on the action. Options: fog density, shadow box half-size and
 // a sun direction (toward the sun), which also turns the cel shading's key.
 const fogs=new Map()
 const fogOf=(base,density)=>{const k=base.color.getHex()+':'+density;if(!fogs.has(k))fogs.set(k,new T.FogExp2(base.color.getHex(),density));return fogs.get(k)}
 function light(mode,center=V(),{fog,shadow,sun:toward}={}){
  const base=mode==='dusk'?dusk:{...day,map:mode!=='noon'}
  const m=toward?{...base,sun:toward.clone().normalize(),key:toward.clone().normalize()}:base
  scene.background.set(m.background);scene.fog=m.map?null:m.fogObject??m.fog
  if(fog!==undefined&&scene.fog)scene.fog=fogOf(scene.fog,fog)
  const box=sun.shadow.camera,size=shadow??6
  if(box.right!==size){Object.assign(box,{left:-size,right:size,bottom:-size,top:size,far:Math.max(42,size*5)});box.updateProjectionMatrix()}
  sun.position.copy(m.sun).multiplyScalar(m.sun.length()<2?11:1)
  sun.color.set(m.sunColor);sun.intensity=m.sunPower;sun.castShadow=!m.map
  sky.color.set(m.sky);sky.groundColor.set(m.ground);sky.intensity=m.skyPower
  celLight.value.copy(m.key??m.sun).normalize()
  dome.visible=mode==='dusk'
  const at=mode==='noon'?center:V()
  sun.position.add(at);sun.target.position.copy(at);sun.target.updateMatrixWorld()
 }
 const project=p=>{const q=p.clone().project(cam);return [360*(1+q.x),640*(1-q.y)]}
 const props=[]
 return {...b,light,project,props,
  pot:()=>{const pot=emptyPot(b.joint('Water pot'));pot.position.copy(POT);root.add(pot);props.push(pot);return pot},
  person:(who,mood,name,pose)=>{const m=person(root,who,mood,name,pose);props.push(m);return m},
  aim:(shot)=>aim(cam,shot),
  seat:top=>{const s=seatStone(top);root.add(s);props.push(s);return s},
  inspect:(pos,target,fov=34)=>{b.paint(cam,aim(cam,{pos,target,fov}),0);return b.renderer.domElement.toDataURL('image/jpeg',.92)},
  blocker:sightline(root,props),
  ground:groundProbe(root,props)}
}
// A cast member, by index or as a descriptor, with the pilot's shading. Faces −y at rest.
function person(root,who,mood,name,pose='stand'){
 const man=figure(typeof who==='number'?cast[who]:who,pose,mood)
 man.name=name
 root.add(man)
 shadeCast(man)
 man.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true})
 return man
}
// Place the camera. A map shot orbits its target; any other shot looks from pos to target.
function aim(cam,s){
 if(s.map)cam.position.copy(s.target).addScaledVector(direction(s.a,s.e),s.d)
 else cam.position.copy(s.pos)
 cam.lookAt(s.target);cam.fov=s.fov;cam.updateMatrixWorld();cam.updateProjectionMatrix()
 return s.map?s.d:cam.position.distanceTo(s.target)
}

// Two-bone limb. Upper and lower bones point along local −z; the lower bends about local x.
// bend −1 for arms (elbow folds toward local −y), +1 for legs.
export function solve(upper,lower,L1,L2,target,pole,bend){
 const A=upper.getWorldPosition(V()),reach=target.clone().sub(A)
 const d=Math.min(reach.length(),(L1+L2)*.9995),u=reach.normalize()
 const a=(L1*L1-L2*L2+d*d)/(2*d),h=Math.sqrt(Math.max(0,L1*L1-a*a))
 const w=pole.clone().sub(A);w.addScaledVector(u,-w.dot(u)).normalize()
 const E=A.clone().addScaledVector(u,a).addScaledVector(w,h),end=A.clone().addScaledVector(u,d)
 const z=A.clone().sub(E).normalize(),side=end.clone().sub(E)
 side.addScaledVector(z,-side.dot(z)).normalize()
 const y=side.multiplyScalar(bend),x=V().crossVectors(y,z)
 const q=new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z))
 alignWorld(upper,q)
 const dir=end.sub(E).applyQuaternion(q.clone().invert())
 lower.rotation.set(Math.atan2(dir.y,-dir.z),0,0)
 lower.updateMatrixWorld(true)
}
export function alignWorld(o,q){
 o.quaternion.copy(o.parent.getWorldQuaternion(new T.Quaternion()).invert().multiply(q))
 o.updateMatrixWorld(true)
}
// World orientation of a hand: fingers along local −z, the palm facing −s·x as in the cast's grip.
export function handBasis(s,fingers,palm){
 const z=fingers.clone().normalize().negate()
 const x=palm.clone().normalize().multiplyScalar(-s)
 x.addScaledVector(z,-x.dot(z)).normalize()
 const y=V().crossVectors(z,x)
 return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z))
}
// Pole offsets are in the body's frame, where the figure faces −y and side s sits at +s·x.
// Bone lengths are the cast's at full size; figures built smaller (the elder, women) scale them.
const sizeOf=man=>man.getWorldScale(V()).x
const bodyOffset=(man,joint,local)=>joint.getWorldPosition(V()).add(local.applyQuaternion(man.getWorldQuaternion(new T.Quaternion())))
// Arm of side s to a wrist target. By default the elbow points back and out.
export function reach(man,s,wrist,fingers,palm,pole=V(s*.35,.9,-.2)){
 armTo(man,s,wrist,handBasis(s,fingers,palm),pole)
}
// The same with the hand's world orientation given as a quaternion, for blending.
export function armTo(man,s,wrist,q,pole=V(s*.35,.9,-.2)){
 const part=n=>man.getObjectByName(n),shoulder=part('Shoulder '+s)
 const k=sizeOf(man)
 solve(shoulder,part('Elbow '+s),.298*k,.278*k,wrist,bodyOffset(man,shoulder,pole.clone()),-1)
 alignWorld(part('Hand '+s),q)
}
// Plant a foot: the ankle at a world point, the sole level with the body's heading.
export function plant(man,s,ankle,pole=V(s*.25,-1,.6)){
 const part=n=>man.getObjectByName(n),hip=part('Hip '+s)
 const k=sizeOf(man)
 solve(hip,part('Knee '+s),.417*k,.417*k,ankle,bodyOffset(man,hip,pole.clone()),1)
 alignWorld(part('Ankle '+s),man.getWorldQuaternion(new T.Quaternion()).multiply(new T.Quaternion().setFromAxisAngle(V(0,0,1),s*.075)))
}
export const soleHeight=(man,s)=>new T.Box3().setFromObject(man.getObjectByName('Ankle '+s),true).min.z

// A squat stone at the seat with a flat top at the given height.
function seatStone(top){
 let seed=404
 const r=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 const pts=[]
 for(let j=0;j<11;j++){
  const a=2*PI*j/11
  for(const [z,k] of [[-.06,1.12],[top*.55,1.08],[top-.035,.98],[top,.82]]){
   const s=k*(.94+.12*r())
   pts.push(V(.27*s*cos(a),.21*s*sin(a)+.04,z))
  }
 }
 const mat=new T.MeshStandardMaterial({color:'#c07650',roughness:1,flatShading:true})
 shadeRock(mat)
 const mesh=new T.Mesh(new ConvexGeometry(pts),mat)
 mesh.name='Seat stone';mesh.position.set(SEAT.x,SEAT.y,0);mesh.castShadow=mesh.receiveShadow=true
 return mesh
}
function emptyPot(source){
 const pot=source.clone()
 pot.name='Empty water pot'
 pot.children.at(-1).visible=false
 const inside=new T.Mesh(new T.CircleGeometry(.05,28),new T.MeshBasicMaterial({color:0x2a1622}))
 inside.position.z=.118;pot.add(inside)
 pot.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true})
 return pot
}
// Hide small dressing the camera or a body would pass through. Never rock masses or kept objects.
export function clearPath(root,keep,path,margin=.09){
 const hidden=root.userData.hidden??=[]
 root.updateMatrixWorld(true)
 root.traverse(o=>{
  if(!o.isMesh||!o.visible||keep.some(k=>k===o||k.getObjectById(o.id)))return
  const box=new T.Box3().setFromObject(o)
  if(Math.max(...box.getSize(V()).toArray())>.9)return
  box.expandByScalar(margin)
  if(path.some(p=>box.containsPoint(p))){o.visible=false;hidden.push(o.name||'detail')}
 })
 return hidden
}
function groundProbe(root,skip){
 const ray=new T.Raycaster()
 return p=>{
  root.updateMatrixWorld()
  ray.set(V(p.x,p.y,3),V(0,0,-1))
  const hit=ray.intersectObject(root,true).find(h=>h.object.visible&&!skip.some(k=>k.getObjectById(h.object.id)))
  return hit?+hit.point.z.toFixed(4):null
 }
}
// Name of any set piece between the lens and the subject, including one the lens sits inside.
function sightline(root,keep){
 const ray=new T.Raycaster()
 return (from,to)=>{
  root.updateMatrixWorld()
  const gap=to.clone().sub(from),far=gap.length()-.12
  ray.set(from,gap.normalize());ray.near=.021;ray.far=far
  const hit=ray.intersectObject(root,true).find(h=>h.object.visible&&!h.object.isSkinnedMesh&&!keep.some(k=>k===h.object||k.getObjectById(h.object.id)))
  return hit?hit.object.name||'detail':null
 }
}
// Dusk gradient: warm at the horizon, lavender overhead. Rendered behind everything.
function skyDome(){
 const m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,
  vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 d;void main(){
   float h=d.z;
   vec3 c=mix(vec3(.95,.66,.55),vec3(.99,.76,.56),smoothstep(-.1,.05,h));
   c=mix(c,vec3(.71,.6,.78),smoothstep(.08,.55,h));
   c+=vec3(.12,.06,0.)*pow(max(0.,dot(d,normalize(vec3(.86,-.22,.12)))),6.);
   gl_FragColor=vec4(pow(c,vec3(2.2)),1.);}`})
 const dome=new T.Mesh(new T.SphereGeometry(95,32,16),m)
 dome.name='Dusk sky';dome.renderOrder=-1;dome.frustumCulled=false
 dome.onBeforeRender=(r,s,camera)=>dome.position.copy(camera.position)
 return dome
}
export {V,PI}
