import * as T from 'three'
import {grade} from './grade.js'
import {load} from '../cast/forms.js'
import {cast,figure} from '../cast/cast.js'
import {terrain,V,PI,sin,cos,views,anchor,direction,span,hazard} from './terrain.js'
const sat=x=>Math.min(1,Math.max(0,x)),ramp=(f,a,b)=>{let q=sat((f-a)/(b-a));return q*q*(3-2*q)}
const mix=T.MathUtils.lerp
export async function create(canvas,pilot=false){
 await load()
 const {root,loose}=await terrain(),scene=new T.Scene()
 scene.add(root)
 const actor=figure(cast[2],'carry','wary')
 actor.rotation.z=PI/2
 root.add(actor)
 const lips=actor.getObjectByName('Mouth').children
 const materials=new Map()
 actor.traverse(o=>{
  if(!o.isMesh)return
  if(pilot){o.castShadow=o.receiveShadow=true;return}
  const c=o.material.color,key=c.getHexString(),lum=.25*c.r+.63*c.g+.12*c.b
  const v=Math.round(17+212*lum**.423)
  if(!materials.has(key))materials.set(key,new T.MeshStandardMaterial({color:new T.Color('rgb('+v+','+v+','+(v+3)+')'),roughness:1,side:T.DoubleSide}))
  o.material=materials.get(key);o.castShadow=o.receiveShadow=true
 })
 const joint=n=>actor.getObjectByName(n),head=joint('Head'),hips=joint('Pelvis'),torso=joint('Torso')
 const skirt=[]
 for(const m of hips.children)if(m.isMesh){
  m.geometry=m.geometry.clone()
  const attr=m.geometry.attributes.position
  skirt.push([attr,attr.clone()])
 }
 function pose(f){
  const crouch=pilot?ramp(f,89,118)-.14*ramp(f,119,149):0
  const a=ramp(f,5,15),startle=ramp(f,11,29),settle=ramp(f,30,56)
  const land=pilot?ramp(f,164,183):0
  const slip=pilot?ramp(f,7,17)-.7*ramp(f,25,43):0
  const drop=mix(.108*startle-.038*settle+.19*crouch+.091*slip,.43,land)
  const back=mix(.086*startle-.032*settle+.101*crouch,.1,land)
  hips.position.set(0,back,.91-drop)
  torso.rotation.x=.017+.149*startle-.095*settle+.436*crouch-.24*land
  torso.rotation.y=-.201*slip-.107*land-.034-.11*startle+.03*settle+.065*crouch
  head.parent.rotation.x=.025+.398*land+.46*ramp(f,12,36)-.314*ramp(f,42,86)
  head.parent.rotation.z=-.08-.51*ramp(f,9,36)+.103*settle
  head.parent.rotation.y=-.052*startle
  // The mouth opens on the intake of breath and settles as she lowers her head.
  const close=.93-.87*ramp(f,13,38)+.32*ramp(f,48,67)-.23*ramp(f,70,86)+.74*ramp(f,95,148)
  for(const lip of lips)lip.morphTargetInfluences[0]=close
  for(const s of [-1,1]){
   const reach=mix(back+(s<0?.205*slip:0),s<0?.27:-.317,land)
   const lift=pilot&&s<0?.0117*(1-a)+.038*sin(PI*ramp(f,8,18)):0
   const h=.83-drop-lift,ky=-reach*.5-Math.sqrt(.417**2-(reach*reach+h*h)*.25)*h/Math.hypot(h,reach)
   const kz=-h*.5+(-ky-reach*.5)*reach/h
   const thigh=joint('Hip '+s),leg=joint('Knee '+s),foot=joint('Ankle '+s)
   thigh.rotation.x=Math.atan2(ky,-kz)
   leg.rotation.x=Math.atan2(-reach-ky,h+kz)-thigh.rotation.x
   foot.rotation.x=-leg.rotation.x-thigh.rotation.x-(s<0?.339*(1-a):0)
   const eye=joint('Lids '+s)
   eye.scale.z=(.89+.38*ramp(f,12,32)-.1*settle)*(1-.965*(1-ramp(Math.abs(f-48),0,3)))
   joint('Iris '+s).position.set(-.003-.004*ramp(f,13,30)+.0035*ramp(f,73,80),-.007,-.002-.003*ramp(f,11,32)+.0015*ramp(f,69,81))
  }
  for(const [attr,rest] of skirt){
   for(let i=0;i<attr.count;i++){
    const z=rest.getZ(i),u=sat(-z/.81)
    const oldY=rest.getY(i)-back*u-.091*slip*u**3-sin(PI*u)*(pilot?.153*Math.pow(drop/.108,.64)+.071*slip:.136*drop/.108)
    const x=rest.getX(i),y=rest.getY(i)
    const kneelY=y*(1.28+.91*u)+.17*u-.098-.207*sin(PI*u)
    attr.setXYZ(i,x*(1+.27*land*sin(PI*u)+.052*land),mix(oldY,kneelY,land),z+u*drop+.048*land*sin(PI*u)-.089*land*u**3)
   }
   attr.needsUpdate=true
  }
  const fall=Math.max(0,(f-15)/24)
  loose.scale.z=.69
  loose.rotation.set(-.04-.34*a-6*fall,-.18-.3*a-4*fall,.12+2*fall)
  loose.position.set(hazard.x+.052*a+.38*fall,hazard.y-.188*a-.99*fall,.024+.022*.5*sin(a*PI)-.032*a-4.905*fall*fall)
  loose.visible=f<51
  actor.updateMatrixWorld(true)
 }
 const renderer=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'})
 renderer.setSize(720,1280,false)
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap
 scene.background=new T.Color(0xe7e9e9)
 scene.fog=new T.FogExp2(0xd9dfe2,.048)
 const sun=new T.DirectionalLight(0xfff9ef,2.67)
 sun.position.set(8.5,-2,6.4)
 sun.castShadow=true
 Object.assign(sun.shadow.camera,{near:.1,far:42,left:-6,right:6,bottom:-6,top:6})
 sun.shadow.camera.updateProjectionMatrix()
 sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.00018;sun.shadow.normalBias=.008
 sun.shadow.radius=2
 scene.add(sun,new T.HemisphereLight(0xf1f6ff,0x9d9fa5,1.23))
 const ortho=new T.OrthographicCamera(-1.8,1.8,3.2,-3.2,.02,120)
 const cam=new T.PerspectiveCamera(42,9/16,.02,120)
 for(const c of [ortho,cam])c.up.set(0,0,1)
 const paint=grade(renderer,scene,pilot)
 function film(f){
  pose(f)
  if(f<(pilot?21:29)){
   const t=ramp(f,0,28),down=ramp(f,pilot?12:9,28)
   cam.position.set((pilot?.415:.58)+.17*t,-.86-.43*t,.312+.36*t)
   cam.fov=31+24*down
   cam.lookAt(.125+(pilot?.053*ramp(f,9,20):0),-.118-.145*down,.112-.52*down)
  }else{
   const t=ramp(f,pilot?27:35,89)
   const eye=head.localToWorld(V(.012,-.075,.127))
   const look=V(0,-.064,.516).lerp(eye,ramp(f,31,83))
   const a=mix(41,74,t),e=mix(30,4,t),dist=4.21*Math.pow(.99/4.21,t)
   cam.position.copy(look).addScaledVector(direction(a,e),dist)
   cam.fov=mix(52,26,t)
   cam.lookAt(look)
  }
  cam.updateProjectionMatrix();cam.updateMatrixWorld()
  paint(cam,cam.position.distanceTo(f<29?V(.13,-.135,.06):head.localToWorld(V(0,-.1,.115))),f<29?3:12*ramp(f,56,85))
  return getInfo(cam)
 }
 function coords(c,p){const q=p.clone().project(c);return [360*(1+q.x),640*(1-q.y)]}
 function getInfo(c){
  return {stone:coords(c,loose.position),eye:coords(c,head.localToWorld(V(0,-.108,.118))),foot:coords(c,joint('Ankle -1').localToWorld(V(0,-.135,-.078))),fov:c.fov}
 }
 function frame(i,yaw=views[i].yaw,pitch=views[i].pitch){
  pose(0)
  const target=anchor.clone()
  if(i===0)target.add(V(.42,-.3,-.245))
  if(i===2)target.add(V(.23,-.78,-.68))
  ortho.position.copy(target).addScaledVector(direction(yaw,pitch),5.8)
  ortho.lookAt(target);ortho.updateProjectionMatrix();ortho.updateMatrixWorld()
  paint(ortho)
  return {...getInfo(ortho),scale:1280/span}
 }
 function map(){
  pose(0)
  const m=new T.OrthographicCamera(-24,24,43,-43,.1,170)
  m.position.set(.01,-14,78);m.lookAt(0,0,-6)
  const fog=scene.fog;scene.fog=null;renderer.render(scene,m);scene.fog=fog
  return {stone:coords(m,hazard),village:coords(m,V(-10,-31,-13)),hospital:coords(m,V(6,29,-13)),fields:coords(m,V(3,-16,-13))}
 }
 return {film,frame,map,root,renderer,...(pilot?{scene,actor,joint,cam,pose,paint,sun,getInfo}: {})}
}
