import * as T from 'three'
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js'
import {gold} from './forms.js'
export function light(scene,r){
const sky=new T.HemisphereLight(0xbacbff,0x965576,1.22)
const key=new T.DirectionalLight(0xffd29b,2.7),rim=new T.DirectionalLight(0x81cfff,3.8),fire=new T.PointLight(0xff873c,3,5,1.75)
key.position.set(-3,-4,2.3);rim.position.set(2,3,3.5);scene.add(sky,key,rim,fire)
r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap
key.castShadow=true;key.shadow.mapSize.set(1536,1536);key.shadow.normalBias=.004;key.shadow.bias=-.00042
key.target.position.set(0,0,1.06);scene.add(key.target);Object.assign(key.shadow.camera,{left:-1.8,right:1.8,top:1.85,bottom:-1.85,near:.5,far:12});key.shadow.camera.updateProjectionMatrix()
return {sky,key,rim,fire}
}
const halos=new Map()
export function halo(g,p,c,d){
 let map=halos.get(c)
 if(!map){
  const e=document.createElement('canvas');e.width=e.height=128;let ctx=e.getContext('2d'),grad=ctx.createRadialGradient(64,64,1,64,64,64)
  for(let [stop,v] of [[0,1],[.24,.4],[.6,.09],[1,0]])grad.addColorStop(stop,'rgba(255,255,255,'+v+')')
  ctx.fillStyle=grad;ctx.fillRect(0,0,128,128)
  map=new T.CanvasTexture(e);halos.set(c,map)
 }
 let s=new T.Sprite(new T.SpriteMaterial({map,color:c,blending:T.AdditiveBlending,depthWrite:false,transparent:true,fog:false}));g.add(s);s.scale.setScalar(d);s.position.set(...p);return s
}

export function shade(scene){
const unlit=['fffede','fff9b8','ff9419','edffff','b74d27']
const alloys=[gold,'f2a52d','d78748','ca6427','dc7736','f6bd65','ffd476','e51d22']
const mats=new Map()
scene.traverse(o=>{
 if(!o.isMesh||o.material.isShaderMaterial||o.material.map)return
 let color=o.material.color,k=color.getHexString()
 if(unlit.includes(k)){o.material.fog=false;return}
 if(!mats.has(k)){
  let metal=alloys.includes(k),a=metal?new T.MeshPhongMaterial({color,specular:0x8f6237,shininess:14,side:T.DoubleSide}):new T.MeshLambertMaterial({color,side:T.DoubleSide})
  if(!metal)a.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 base=diffuseColor.rgb;
   float l=dot(normal,mat3(viewMatrix)*normalize(vec3(-3.,-4.,1.24)));
   float edge=1.-max(0.,dot(normal,normalize(vViewPosition)));
   vec3 lit=mix(base*vec3(.19,.24,.51)+vec3(.006,.004,.014),base*vec3(.98,.86,.8),smoothstep(-.026,.083,l));
   outgoingLight=.25*outgoingLight+.8*lit+vec3(.029,.056,.127)*smoothstep(.58,.975,edge);
   #include <opaque_fragment>`)}
  mats.set(k,a)
 }
 o.material=mats.get(k);o.castShadow=o.receiveShadow=true
})
// Batch only immobile meshes under the same transform. Keep animated nodes independent.
function bake(g){
 let colors=new Map()
 for(let o of [...g.children]){
  if(!o.isMesh||o.frustumCulled===false||o.children.length)continue
  if(!colors.has(o.material))colors.set(o.material,[])
  colors.get(o.material).push(o)
 }
 for(let [mat,parts] of colors){
  if(parts.length<3)continue
  let bits=parts.map(o=>{
   o.updateMatrix();let a=o.geometry.clone().applyMatrix4(o.matrix);a.deleteAttribute('uv');g.remove(o)
   if(!a.index)a.setIndex(Array.from({length:a.attributes.position.count},(_,j)=>j))
   return a
  })
  const geo=mergeGeometries(bits);let z=new T.Mesh(geo,mat);g.add(z);z.castShadow=z.receiveShadow=!mat.isMeshBasicMaterial
 }
}

scene.traverse(o=>{if(o.isGroup)bake(o)})
}
