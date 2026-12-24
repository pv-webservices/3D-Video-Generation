// Cel shading for this story. Based on Chhutki/light.js, with two controls that night on a rooftop needs:
// tone tints everything lit, and gloom sinks the frame into darkness towards the floor.
import * as T from 'three'
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js'
import {gold} from '/Chhutki/forms.js'
export const tone={value:new T.Color(1,1,1)}
/** x: height that is fully dark, y: height that is fully lit, z: how dark, 0 to 1. */
export const gloom={value:new T.Vector3(0,1,0)}
const UNLIT=['fffede','fff9b8','ff9419','edffff','f3f7ff','ffd98a'],METAL=[gold,'f2a52d','d9dee8','b9c0cf','f6bd65']
const LIGHT=`
 vec3 base=diffuseColor.rgb;
 float l=dot(normal,mat3(viewMatrix)*normalize(vec3(-3.,-4.,1.24)));
 float edge=1.-max(0.,dot(normal,normalize(vViewPosition)));
 vec3 lit=mix(base*vec3(.19,.24,.51)+vec3(.006,.004,.014),base*vec3(.98,.86,.8),smoothstep(-.026,.083,l));
 outgoingLight=.25*outgoingLight+.8*lit+vec3(.029,.056,.127)*smoothstep(.58,.975,edge);`
const NIGHT=`
 outgoingLight*=tone*(1.-gloom.z*(1.-smoothstep(gloom.x,gloom.y,vWorld.z)));
 #include <opaque_fragment>`
function patch(s,metal){
 s.uniforms.tone=tone;s.uniforms.gloom=gloom
 s.vertexShader='varying vec3 vWorld;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\n vWorld=(modelMatrix*vec4(transformed,1.)).xyz;')
 s.fragmentShader='varying vec3 vWorld;uniform vec3 tone,gloom;\n'+s.fragmentShader.replace('#include <opaque_fragment>',(metal?'':LIGHT)+NIGHT)
}
/** Join meshes that never move apart, one per material and group. */
function bake(g){
 const byMaterial=Map.groupBy(g.children.filter(o=>o.isMesh&&o.frustumCulled&&!o.children.length&&!o.userData.moves),o=>o.material)
 for(const [material,parts] of byMaterial){
  if(parts.length<3)continue
  const joined=new T.Mesh(mergeGeometries(parts.map(o=>{
   o.updateMatrix();const a=o.geometry.clone().applyMatrix4(o.matrix);a.deleteAttribute('uv');g.remove(o)
   if(!a.index)a.setIndex(Array.from({length:a.attributes.position.count},(_,j)=>j))
   return a
  })),material)
  joined.castShadow=joined.receiveShadow=!material.isMeshBasicMaterial;g.add(joined)
 }
}
export function shade(scene){
 const made=new Map()
 scene.traverse(o=>{
  if(!o.isMesh||o.material.isShaderMaterial||o.material.map)return
  const color=o.material.color,k=color.getHexString()
  if(UNLIT.includes(k)){o.material.fog=false;return}
  if(!made.has(k)){
   const metal=METAL.includes(k),m=metal?new T.MeshPhongMaterial({color,specular:0x8f7f6f,shininess:16,side:T.DoubleSide}):new T.MeshLambertMaterial({color,side:T.DoubleSide})
   m.onBeforeCompile=s=>patch(s,metal);m.customProgramCacheKey=()=>metal?'metal':'cel';made.set(k,m)
  }
  o.material=made.get(k);o.castShadow=o.receiveShadow=true
 })
 scene.traverse(o=>{if(o.isGroup)bake(o)})
}
