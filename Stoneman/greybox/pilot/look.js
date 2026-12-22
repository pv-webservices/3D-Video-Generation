import * as T from 'three'
import {V,PI,cos,sin} from '../terrain.js'
// Key direction for the stepped shading, shared by every material. Later cues relight it.
export const celLight={value:V(.72,-.44,.58).normalize()}
function keyed(s,body){
 s.uniforms.celLight=celLight
 s.fragmentShader='uniform vec3 celLight;\n'+s.fragmentShader.replace('#include <opaque_fragment>',body+'\n #include <opaque_fragment>')
}
// Rock and set dressing: cool the faces turned away from the key.
export function shadeRock(material){
 material.onBeforeCompile=s=>keyed(s,`
    float l=dot(normal,mat3(viewMatrix)*celLight);
    vec3 cool=vec3(.035,.052,.166)+diffuseColor.rgb*vec3(.13,.17,.53);
    outgoingLight=mix(cool,outgoingLight,smoothstep(-.23,.51,l)*.83+.17);`)
}
// Characters: two flat bands, a narrow highlight and warm bounce under the chin and arms.
export function shadeCast(actor){
 const mats=new Map()
 actor.traverse(o=>{
  if(!o.isMesh)return
  const color=o.material.color,k=color.getHex()
  if(!mats.has(k)){
   const m=new T.MeshLambertMaterial({color,side:T.DoubleSide})
   m.onBeforeCompile=s=>keyed(s,`
     float cosine=dot(normal,mat3(viewMatrix)*celLight);
     float amount=smoothstep(-.12,-.04,cosine);
     vec3 base=diffuseColor.rgb;
     vec3 shade=base*vec3(.32,.34,.63)+vec3(.009,.007,.022);
     vec3 warm=base*vec3(1.2,1.04,.93);
     vec3 bands=mix(shade,warm,amount);
     bands+=base*vec3(.19,.13,.07)*smoothstep(.75,.8,cosine);
     bands+=vec3(.47,.18,.036)*(1.-smoothstep(.06,.26,normal.z))*smoothstep(.3,.6,cosine);
     outgoingLight=mix(bands,outgoingLight,.22);`)
   mats.set(k,m)
  }
  o.material=mats.get(k)
 })
}
export function dress({scene,actor,root,sun}){
 const tones=['#b0684c','#ce8861','#cc825e','#92484a','#e79961','#a75d4d']
 const fields=['#d89c49','#67894b','#a5ad55','#e9b84d','#d08043']
 const colors={'Ward':'#fff1c9','Porch':'#468393','Cross A':'#ba343c','Cross B':'#ba343c','Pier':'#fff2c5','House':'#f4bb7c','Roof':'#934b46','Door':'#352838','Canopy':'#567052','Loose shale':'#353054','Valley floor':'#bc824b','Footing':'#edab74','Trail slab':'#da9362','Shoulder':'#cb8059','Loose rubble':'#b96d49'}
 let index=0
 scene.fog=new T.FogExp2(0xffc59f,.049)
 scene.background=new T.Color(0xf9bf97)
 sun.position.set(7,-4,5.6);sun.color.set(0xffd5ad);sun.intensity=3.45
 const sky=scene.children.find(m=>m.isHemisphereLight)
 sky.color.set(0xa1bdff);sky.groundColor.set(0x9c79d1);sky.intensity=1.4
 root.children.slice(0,7).forEach(group=>group.traverse(o=>{
  if(!o.isMesh)return
  o.material=o.material.clone()
  shadeRock(o.material)
  const name=o.name
  o.material.color.set(colors[name]??(name==='Field'?fields[(index++*7)%5]:tones[(index++*7)%6]))
  if(name==='Loose rubble'&&o.position.y<.35)o.visible=false
  if(name==='Trail slab'&&o.position.x>1)o.position.z-=.15
  if(group===root.children[2]&&o.position.z< -2)o.position.y+=.53
 }))
 // The under-sari kneecap proxy is internal. Keep it for the rig, cull only the covered portion.
 for(const s of [-1,1]){
  const leg=actor.getObjectByName('Knee '+s)
  leg.children[0].visible=false
  const attr=leg.children[1].geometry.attributes.position
  for(let i=0;i<attr.count;i++)attr.setZ(i,Math.min(attr.getZ(i),-.092))
 }
 shadeCast(actor)
 // Shale seams on the near wall, broken tufts and loose grit inside the path.
 let seed=101
 const r=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 const detail=new T.Group();root.add(detail)
 const pebble=new T.IcosahedronGeometry(1),blade=new T.ConeGeometry(1,1,4)
 function piece(g,c,p,s){
  const m=new T.Mesh(g,new T.MeshStandardMaterial({color:c,flatShading:true}))
  m.position.copy(p);m.scale.set(...s);m.castShadow=m.receiveShadow=true;detail.add(m);return m
 }
 for(let i=0;i<108;i++){
  const x=r()*2.12-1.18,y=r()*1.22-.12
  if(y<.34&&x>-.37)continue
  const a=.004+.026*r()
  piece(pebble,i%2?0xa45c49:0xe6a973,V(x,y,.004),[a*1.8,a,.41*a]).rotation.z=r()*PI
 }
 for(let i=0;i<12;i++){
  const x=r()*2-1.14,y=.7+r()*.47
  for(let j=0;j<9;j++){
   const size=.06+r()*.19
   const m=piece(blade,[0xcf852e,0x758044,0xe2ba57][j%3],V(x+r()*.2,y+r()*.1,size*.41),[.013,size,.006])
   m.rotation.set(PI*.48,0,r()*1.91-.94)
  }
 }
 return detail
}
