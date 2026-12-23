import {marriage} from './wedding.js'
import {sets} from './sets.js'
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js'
import {actor,palm} from './cast.js'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold,cream} from './forms.js'
import {grade} from './grade.js'
export const scene=new T.Scene(),cam=new T.PerspectiveCamera(36,9/16,.02,120)
cam.up.set(0,0,1);scene.background=new T.Color('#203869')
scene.fog=new T.FogExp2(0x344878,.113)
const r=new T.WebGLRenderer({preserveDrawingBuffer:true})
r.setSize(720,1280);document.body.append(r.domElement)
r.domElement.style.height='100vh';r.domElement.style.width='auto'
const gl=r.getContext(),dbg=gl.getExtension('WEBGL_debug_renderer_info')
if(dbg)console.log(gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL))
const post=grade(r,scene,true)
let seed=4711,rand=()=>((seed=seed*16807%2147483647)/2147483647)
const props={}
let asset=await new GLTFLoader().loadAsync('/series/objects.glb')
asset.scene.updateMatrixWorld()
asset.scene.traverse(o=>{if(o.isMesh)props[o.name]=o.geometry.clone().applyMatrix4(o.matrixWorld).rotateX(PI/2)})
const prop=(g,k,c,p)=>M(g,props[k],c,p)
const box=(g,x,y,z,a,b,d,c)=>M(g,new T.BoxGeometry(a,b,d),c,[x,y,z])
const ring=(g,p,r,w,c,arc=PI*2)=>M(g,new T.TorusGeometry(r,w,8,42,arc),c,p)
export const boy=actor(scene,'devar',prop),ma=actor(scene,'maa',prop),ghost=actor(scene,'bride',prop)
export const bhaiya=actor(scene,'bhaiya',prop),meera=actor(scene,'dulhan',prop),living=actor(scene,'living',prop)
const troupe=[boy,ma,ghost,bhaiya,meera,living]
export const gag=palm(boy.head,ma.skin,true),shh=palm(ma.head,ma.skin,true)
shh.children.slice(1,17).forEach(o=>o.visible=false)
const halos=new Map(),gleams=[]
for(const d of [-1,1]){
 let orb=O(ghost.head,[d*.057,-.239,.002],[.016,.006,.022],'edffff')
 let shine=halo(ghost.head,[d*.057,-.25,.002],0x6ecfff,.146);gleams.push(orb,shine)
}
export function glint(value){gleams.forEach(o=>{o.visible=value>.02;o.scale.setScalar(o.isSprite?.164*value:.011*value);if(o.isMesh)o.scale.z*=1.25})}
L(shh,[[-.037,0,-.041],[-.037,0,-.106],[-.039,0,-.165]],.012,ma.skin,[1,1,.8])
O(shh,[-.039,0,-.165],[.009,.01,.011],ma.skin)
for(let j=0;j<3;j++){
 let x=-.013+j*.021
 L(shh,[[x,0,-.042],[x,-.013,-.076],[x,-.032,-.068],[x,-.032,-.042]],.012,ma.skin,[1,1,.92,.72])
 S(shh,[[x-.007,-.025,-.072],[x,-.026,-.074],[x+.007,-.025,-.073]],.001,'813137')
}
const reach=G(scene,'reaching sleeve')
const segments=['914228',ma.skin,ma.skin].map((k,i)=>{
 let a=i===0?.079:i===1?.058:.045
 return F(reach,[[0,a,a],[.34,a*1.04,a*1.04],[1,a*.9,a*.9]],k)
})
const joint=O(reach,[0,0,0],[.056,.056,.058],ma.skin)
const seam=O(reach,[0,0,0],[.072,.071,.083],'914228')
const rings=[0,1,2].map(i=>ring(reach,[0,0,0],.071,.004,gold))
const Z=V(0,0,1)
const wrist=Array.from({length:7},(_,i)=>ring(reach,[0,0,0],.047,.0049,i%3?'b80f2e':gold))
export function attach(hand){
 hand.children.slice(19,27).forEach(o=>o.visible=false)
 let limb=ma.limbs[0];limb.arm.visible=false;reach.visible=true
 let a=limb.arm.getWorldPosition(V()),c=hand.getWorldPosition(V())
 let elbow=a.clone().lerp(c,.52)
 elbow.y=Math.min(-.255,c.y-.035)
 elbow.z-=hand===shh?.244:.143
 elbow.x+=hand===shh?-.027:.047
 let mid=a.clone().lerp(elbow,.71)
 joint.position.copy(elbow);seam.position.copy(a);seam.position.z-=.022
 ;[[a,mid],[mid,elbow],[elbow,c]].forEach(([l,r],i)=>{
  let dir=r.clone().sub(l),o=segments[i];o.scale.z=dir.length()+.009
  o.position.copy(l);o.quaternion.setFromUnitVectors(Z,dir.normalize())
 })
 wrist.forEach((o,i)=>{o.position.copy(c).addScaledVector(elbow.clone().sub(c).normalize(),.02+i*.01);o.quaternion.copy(segments[2].quaternion)})
 rings.forEach((o,i)=>{o.position.copy(mid).lerp(a,.05*i);o.quaternion.copy(segments[0].quaternion)})
}
const sky=new T.HemisphereLight(0xbacbff,0x965576,1.22)
const key=new T.DirectionalLight(0xffd29b,2.7),rim=new T.DirectionalLight(0x81cfff,3.8),fire=new T.PointLight(0xff873c,3,5,1.75)
key.position.set(-3,-4,2.3);rim.position.set(2,3,3.5);scene.add(sky,key,rim,fire)
r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap
key.castShadow=true;key.shadow.mapSize.set(1536,1536);key.shadow.normalBias=.004;key.shadow.bias=-.00042
key.target.position.set(0,0,1.06);scene.add(key.target);Object.assign(key.shadow.camera,{left:-1.8,right:1.8,top:1.85,bottom:-1.85,near:.5,far:12});key.shadow.camera.updateProjectionMatrix()
const all=[],sides=[-1,1]
function set(name){let x=G(scene,name);all.push(x);return x}
export const kitchen=set('kitchen'),room=set('room'),yard=set('courtyard'),doors=set('doors'),night=set('village'),spill=set('shards'),vessel=set('water'),photo=set('portrait'),hands=set('hands')

function halo(g,p,c,d){
 let map=halos.get(c)
 if(!map){
  const e=document.createElement('canvas');e.width=e.height=128;let ctx=e.getContext('2d'),grad=ctx.createRadialGradient(64,64,1,64,64,64)
  for(let [stop,v] of [[0,1],[.24,.4],[.6,.09],[1,0]])grad.addColorStop(stop,'rgba(255,255,255,'+v+')')
  ctx.fillStyle=grad;ctx.fillRect(0,0,128,128)
  map=new T.CanvasTexture(e);halos.set(c,map)
 }
 let s=new T.Sprite(new T.SpriteMaterial({map,color:c,blending:T.AdditiveBlending,depthWrite:false,transparent:true,fog:false}));g.add(s);s.scale.setScalar(d);s.position.set(...p);return s
}
const flames=[]
function diya(g,p){
 const base=G(g,'brass diya',p)
 prop(base,'lamp','ca6427',[0,0,0]);O(base,[0,0,.049],[.073,.073,.014],'f4962a')
 const f=G(base,'flame',[0,0,.057]);flames.push(f)
 F(f,[[0,.011,.011],[.032,.027,.025],[.105,.001,.001,0,.014]],'ff9419')
 O(f,[0,-.017,.031],[.017,.017,.032],'fff9b8')
 halo(f,[0,-.045,.039],0xff7918,.58)
 return base
}
export const worktop=G(kitchen,'niche',[-.614,-.352,.714])
box(worktop,0,0,-.363,.47,.42,.704,'643533')
box(worktop,0,0,0,.51,.45,.04,'3f2435')
prop(worktop,'lota','d78748',[0,0,.021])
diya(worktop,[-.126,-.147,.023]).scale.setScalar(.66)
const floor=box(scene,0,0,-.059,19,19,.114,'765053')
const tiles=G(scene,'tiles')
for(let i=-4;i<5;i++)for(let j=-4;j<5;j++){
 box(tiles,j*.53+.265*(i%2),i*.53,-.016,.525,.525,.032,['715251','77565b','785553'][Math.floor(rand()*3)])
 for(let k=0;k<4;k++)O(tiles,j===0&&i===0?[rand()*.32-.16,rand()*.32-.16,0]:[j*.53+rand()*.49,i*.53+rand()*.49,0],[.005+rand()*.025,.006,.001],k%2?'946d61':'442f3c')
}
function window(g,x,y,z,w,h){
 for(let d of sides){
  box(g,x+d*w/2,y,z,.074,.15,h,'472334')
  box(g,x,y,z+d*h/2,w+.18,.162,.092,'4e2937')
 }
 for(let j=-2;j<=2;j++)box(g,x+j*w/6,y,z,.018,.031,h,'291c2e')
}
for(let d of sides){
 box(kitchen,d*1.94,1.52,1.5,2.64,.21,3.14,'4e506e')
 box(room,d*2.15,1.82,1.52,.201,3.12,3.2,'773933')
 box(yard,d*1.58,1.52,1.29,1.13,2,2.6,'383452')
 box(yard,d*1.04,.51,1.25,.128,.16,2.58,'4f3031')
 for(let j=0;j<3;j++)box(yard,d*1.04,.51,2.25+j*.086,.18+.055*j,.23,.071,'64353c')
 for(let j=0;j<4;j++)O(yard,[d*(1.99-.22*j),1.66,2.58],[.165,1.33,.156],'391f33').rotation.x=-.106
}
box(kitchen,0,1.53,.34,1.4,.24,.68,'464065');box(kitchen,0,1.53,2.78,1.4,.24,.74,'464065')
window(kitchen,0,1.37,1.55,1.28,1.76)
box(kitchen,-1.18,.92,.36,.98,.71,.73,'81332a');box(kitchen,-1.18,.91,.746,1.049,.749,.051,'512628')
diya(kitchen,[-.81,.69,.772]);prop(kitchen,'lota','dc7736',[-1.14,.98,.77])
for(let j=0;j<3;j++){
 let z=.94+j*.49
 box(kitchen,1.34,1.139,z,1.19,.44,.058,'3a2132')
 for(let i=0;i<3;i++)prop(kitchen,'lota',i%2?'984429':'d27a40',[.949+.378*i,1.116,z+.029]).scale.setScalar(.74+rand()*.44)
}
diya(kitchen,[.59,.48,0]);diya(yard,[-.82,.39,.52])
box(yard,-.82,.44,.26,.36,.32,.52,'433042')
box(yard,0,.54,2.6,3,.24,.23,'482436')
for(let j=-3;j<=3;j++){
 let x=j*2.12+.29,y=4.99+rand()*1.95
 box(night,x,y,.966,2.09,1.7,1.95,'302942')
 M(night,new T.ConeGeometry(1.81,1,4),'271c3b',[x,y,2.39]).rotation.set(PI/2,PI/4,0)
 box(night,x,y-.871,1.1,.37,.052,.65,'b74d27')
 for(let k=0;k<5;k++)box(night,x+(k-2)*.084,y-.90,1.1,.03,.026,.66,'361829')
}
O(night,[1.03,7.7,3.19],[.65,.65,.65],'fffede');halo(night,[1.03,6.99,3.19],0x6a9aff,3.8)
function branch(p,a,n,len){
 let q=[p[0]+sin(a)*len,p[1]-.079,p[2]+cos(a)*len]
 L(night,[p,[(q[0]+p[0])/2+.058,p[1],(q[2]+p[2])/2],q],len*.102,'1b1426',[1,.76,.41])
 if(n)for(let d of sides)branch(q,a+d*(.2+rand()*.66),n-1,len*.68)
}
branch([-.895,3.24,0],.14,5,1.26);branch([1.34,3.65,0],-.12,4,1.15)
for(let i=0;i<140;i++)O(night,[(rand()-.5)*15,9,rand()*6+2],[.008,.008,.008],'fffede')
const well=G(night,'well',[.996,2.24,0])
for(let j=0;j<5;j++)ring(well,[0,0,.065+j*.11],.425,.079,'605062')
for(let d of sides)box(well,d*.42,0,.851,.065,.066,1.66,'332639')
box(well,0,0,1.64,1.2,.071,.065,'241926')
L(well,[[0,0,1.66],[0,0,1.1],[0,.02,.44]],.012,'2d172b')
box(room,0,1.09,1.4,5,.19,3,'895044')
for(let i=0;i<110;i++){
 let x=rand()*4-2,z=rand()*2.7
 O(room,[x,.987,z],[.008+.039*rand(),.004,.007+rand()*.011],i%3?'82452e':'b76a4c')
}
box(room,0,.135,.47,2.16,.774,.16,'582734')
box(room,0,.426,.846,1.92,.073,.6,'44212b')
for(let d of sides){
 box(room,d*.949,.346,.62,.11,.11,1.25,'482130');O(room,[d*.949,.346,1.29],[.091,.092,.098],gold)
}
grid(room,34,48,(i,j)=>{let u=i/34,v=j/48,x=2*v-1;return [x,-.204-u*.32,.342+.24*Math.sin(.36+u*2.1)+.014*sin(v*17+.31*i)+.018*cos(v*21)]},'673455')
diya(room,[-.968,.635,1.13]);box(room,-.968,.687,.575,.336,.444,1.13,'68362a')
function portrait(g,x,y,z,scale){
 let f=G(g,'wedding',[x,y,z]);f.scale.setScalar(scale)
 box(f,0,0,0,.652,.052,.792,'623025');box(f,0,-.031,0,.572,.019,.712,'d9854b')
 for(let d of sides){
  box(f,d*.29,-.045,0,.014,.009,.74,gold);box(f,0,-.045,d*.36,.596,.009,.013,gold)
 }
 f.add(marriage())
}
portrait(room,0,.948,1.87,.927);box(photo,0,.126,1.51,4,.08,3.4,"784035");portrait(photo,0,0,.85,1.82)
export const gate=[]
for(let d of sides){
 let leaf=G(doors,'hinge',[.58*d,0,0]);gate.push(leaf)
 for(let i=0;i<5;i++)box(leaf,-d*(.057+i*.116),0,1.13,.114,.088,2.26,i%2?'7a3924':'5f2f27')
 for(let j=0;j<4;j++){
  let z=.214+.602*j
  box(leaf,-.29*d,-.058,z,.568,.05,.087,'382533')
  for(let k=0;k<4;k++)prop(leaf,'stud','b4804e',[-d*(.074+k*.141),-.096,z])
 }
 prop(leaf,'stud',gold,[-d*.456,-.11,1.225])
 ring(leaf,[-d*.456,-.12,1.165],.062,.011,'c48743').rotation.x=PI/2
 box(doors,1.52*d,0,1.15,1.879,.197,2.38,'804436')
 box(doors,.609*d,-.128,1.15,.092,.126,2.35,'3c2332')
}
box(doors,0,0,2.475,4,.178,.45,'422332')
export const band=prop(spill,'bracelet','e51d22',[0,0,0]),pieces=[]
for(let j=0;j<13;j++){
 let a=rand()*6.28,len=.36+rand()*.86
 let h=ring(spill,[0,0,0],.051,.0048,j%5?'e51d22':'f7972b',len)
 pieces.push({h,a,x:rand()*.41-.213,y:rand()*.44-.2,s:rand()})
}
prop(vessel,'lota','d78748',[0,0,1.03])
O(vessel,[0,0,1.277],[.111,.111,.007],'527ea1')
O(vessel,[-.062,-.02,1.283],[.016,.041,.001],'bef3ff').rotation.z=-.421
ring(vessel,[0,0,1.287],.115,.005,gold)
export const ripples=[0,1,2].map(()=>ring(vessel,[0,0,1.284],.093,.002,'fffede'))
for(let d of sides){
 let h=G(vessel,'cupped grip')
 L(h,[[d*.157,.03,1.145],[d*.194,.122,1.18],[d*.21,.53,1.375],[d*.16,.84,1.31]],.057,boy.skin,[.74,.89,1,1.2])
 L(h,[[d*.21,.254,1.245],[d*.21,.472,1.371],[d*.157,.88,1.31]],.078,'edd4aa')
 O(h,[d*.147,.018,1.143],[.034,.054,.072],boy.skin)
 L(h,[[d*.143,.016,1.158],[d*.128,-.026,1.202],[d*.097,-.067,1.23]],.018,boy.skin,[1.42,1,.76])
 for(let i=0;i<4;i++){
  let z=1.166-.024*i
  L(h,[[d*.15,0,z],[d*.151,-.056,z-.009],[d*.118,-.098,z-.021],[d*(.078+.004*i),-.131,z-.026]],.014,boy.skin,[1.14,1,.94,.65])
  O(h,[d*(.078+.004*i),-.131,z-.026],[.01,.01,.01],boy.skin)
 }
 let p=palm(hands,ma.skin,true);p.scale.x=d;p.position.set(.068*d,.026*d,1.081+.013*d);p.rotation.set(.01,d*1.58,.07)
}
export const bail=G(boy.limbs[0].grip,'swing',[0,0,-.067])
export const lantern=G(bail,'handle',[0,0,-.207])
L(lantern,[[-.072,0,.099],[0,0,.209],[.072,0,.099]],.006,'734538')
diya(lantern,[0,0,-.104])
for(let j of [-1,1])L(lantern,[[.075*j,0,-.079],[.086*j,0,.023],[.072*j,0,.099]],.008,'552636')
F(lantern,[[.093,.097,.097],[.111,.065,.065],[.143,.044,.044]],'843d2b')
F(vessel,[[.64,.286,.191,.497],[1.146,.272,.185,.497],[1.36,.27,.131,.497],[1.48,.27,.133,.497]],'e2be95')
for(const d of [-1,1])L(vessel,[[d*.139,.345,.725],[d*.145,.294,1.024],[d*.144,.322,1.413]],.043,'345764')
export const extra=sets({set,box,ring,halo,diya,prop,rand,boy,living,ghost,gate})
export const bowl=G(scene,'spill')
prop(bowl,'lota','d78748',[0,0,-.123])
export const drops=[]
for(let j=0;j<27;j++)drops.push(O(bowl,[0,0,.13],[.006,.006,.017],'8bbccd'))
const shadows=troupe.map(()=>{
 let q=new T.Mesh(new T.PlaneGeometry(.93,.71), new T.ShaderMaterial({transparent:true,depthWrite:false,
 vertexShader:'varying vec2 v; void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:'varying vec2 v; void main(){gl_FragColor=vec4(.009,.005,.021,.72*(1.-smoothstep(.12,.50,length(v-.5))));}'}))
 scene.add(q);return q
})
const dust=new T.BufferGeometry()
dust.setAttribute('position',new T.Float32BufferAttribute(Array.from({length:245},()=>[(rand()-.5)*6,rand()*4-.75,rand()*3.1]).flat(),3))
const specks=new T.Points(dust,new T.PointsMaterial({size:.005,color:0xffd49b,transparent:true,opacity:.53}));scene.add(specks)
const unlit=['fffede','fff9b8','ff9419','edffff','b74d27']
const alloys=[gold,'f2a52d','d78748','ca6427','dc7736','f6bd65','ffd476','e51d22']
const mats=new Map(),tint={value:new T.Color(1,1,1)}
scene.traverse(o=>{
 if(!o.isMesh||o.material.isShaderMaterial||o.material.map)return
 let color=o.material.color,k=color.getHexString()
 if(unlit.includes(k)){o.material.fog=false;return}
 if(!mats.has(k)){
  let metal=alloys.includes(k),a=metal?new T.MeshPhongMaterial({color,specular:0x8f6237,shininess:14,side:T.DoubleSide}):new T.MeshLambertMaterial({color,side:T.DoubleSide})
  if(metal)a.onBeforeCompile=s=>{s.uniforms.tint=tint;s.fragmentShader='uniform vec3 tint;\n'+s.fragmentShader.replace('#include <opaque_fragment>','outgoingLight*=tint;\n#include <opaque_fragment>')}
  else a.onBeforeCompile=s=>{s.uniforms.tint=tint;s.fragmentShader='uniform vec3 tint;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 base=diffuseColor.rgb;
   float l=dot(normal,mat3(viewMatrix)*normalize(vec3(-3.,-4.,1.24)));
   float edge=1.-max(0.,dot(normal,normalize(vViewPosition)));
   vec3 lit=mix(base*vec3(.19,.24,.51)+vec3(.006,.004,.014),base*vec3(.98,.86,.8),smoothstep(-.026,.083,l));
   outgoingLight=.25*outgoingLight+.8*lit+vec3(.029,.056,.127)*smoothstep(.58,.975,edge);
   outgoingLight*=tint;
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
for(let x of [tiles,kitchen,night,yard,room,...gate,doors,photo,...['kuan','lane','jail','trunk','sill','cot'].map(k=>extra[k]),extra.car,...troupe.flatMap(a=>[a.body,...a.limbs.map(l=>l.leg),a.head.children[0],...a.head.children[0].children.filter(o=>o.name==='curtain')])])bake(x)
const hot=new T.MeshBasicMaterial({color:0xff5a36,fog:false}),cold=ghost.marks.map(o=>o.children[0].material)
/** Light the finger marks. k(i) from 0 to 1 for the ten marks: left fingers, left thumb, right fingers, right thumb. */
export function brand(k=()=>0){ghost.marks.forEach((o,i)=>{const q=k(i);o.children[0].material=q>.02?hot:cold[i];o.scale.setScalar(1+.5*q)})}
const papers=[];scene.traverse(o=>{if(o.isMesh&&o.material.map)papers.push(o.material,o.material.color.clone())})
/** Colour of the whole picture. The flat face paint and the cel materials share it. */
const MOOD={dark:[.44,.5,.82],out:[.1,.13,.3],gold:[1.12,1.0,.84],dawn:[1.1,.98,.93],sad:[.76,.82,1.02],cell:[.74,.86,1.06]}
const haze={dark:[0x141a38,0x10152e],out:[0x05060f,0x04050d],gold:[0xb46a3c,0x9c5a38],dawn:[0xf0a878,0xc58a78],cell:[0x18223a,0x141c30],police:[0xc99a9c,0x8a7488]}
export function start(t,place,flash=0,mood=''){
 let shade=MOOD[mood]||[1,1,1]
 if(mood==='police'){const a=Math.max(0,sin(t*7.4)),b=Math.max(0,-sin(t*7.4));shade=[.8+.42*a,.76,.84+.46*b]}
 tint.value.setRGB(...shade);for(let i=0;i<papers.length;i+=2)papers[i].color.copy(papers[i+1]).multiply(tint.value)
 scene.background.set(haze[mood]?.[0]??'#203869');floor.visible=tiles.visible=place!==extra.shaft;specks.visible=place!==extra.shaft
 flames.forEach(f=>f.visible=mood!=='out');brand()
 for(let g of all)g.visible=false
 for(let x of troupe){x.g.visible=false;x.g.scale.setScalar(1)}
 worktop.visible=false;bowl.visible=false;reach.visible=false;night.visible=place!==extra.shaft&&!['dawn','police'].includes(mood);place.visible=true;gag.visible=shh.visible=lantern.visible=false
 const warm=mood==='gold'||!['dark','out'].includes(mood)&&[room,photo,hands,spill,extra.trunk,extra.hand,extra.cot].includes(place)
 const cool=[yard,doors,extra.kuan,extra.shaft,extra.lane,extra.jail,extra.sill].includes(place)
 key.intensity=(cool?1.62:2.33)+flash;key.color.set(cool?0xabc5ff:0xffd6b1)
 rim.intensity=cool?4.35:2.73;sky.intensity=cool?1.41:1.2
 fire.position.set(-.83,-.886,1.33);fire.intensity=(warm?2.51:cool?1.21:2.14)+.13*sin(t*12)+.08*cos(t*36)
 scene.fog.color.set(haze[mood]?.[1]??(warm?0x492332:0x294572));if(mood==='out'){fire.intensity=0;key.intensity=.4+flash}
 for(let f of flames){f.scale.z=.93+.17*sin(t*27);f.rotation.y=.11*sin(t*23)}
 specks.position.set(.2*sin(.46*t),.024*t,.13*cos(t))
}
export function render(x,y,z,w,az=0,el=0,roll=0){
 const d=w/.3655
 cam.position.set(x+sin(az)*cos(el)*d,y-cos(az)*cos(el)*d,z+sin(el)*d);cam.lookAt(x,y,z);cam.rotateZ(roll)
 ;troupe.forEach((a,i)=>{shadows[i].visible=a.g.visible&&floor.visible&&!a.g.rotation.x&&!a.g.rotation.y;shadows[i].position.set(a.g.position.x,a.g.position.y,.009)})
 post(cam,d,d>3?3:7.6)
 return r.domElement.toDataURL('image/jpeg',.953)
}


