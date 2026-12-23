import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js'
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {actor,hand} from './cast.js'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold,cream} from './forms.js'
import {grade} from './grade.js'
const r=new T.WebGLRenderer({preserveDrawingBuffer:true})
r.setSize(720,1280);document.body.append(r.domElement)
r.domElement.style.height='100vh';r.domElement.style.width='auto'
const gl=r.getContext(),dbg=gl.getExtension('WEBGL_debug_renderer_info')
if(dbg)console.log(gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL))
const scene=new T.Scene(),cam=new T.PerspectiveCamera(36,9/16,.02,120)
cam.up.set(0,0,1);scene.background=new T.Color('#203967')
scene.fog=new T.FogExp2(0x2d365a,.058)
const post=grade(r,scene,true)
let seed=823,rand=()=>((seed=seed*16807%2147483647)/2147483647)
const props={}
let asset=await new GLTFLoader().loadAsync('objects.glb')
asset.scene.updateMatrixWorld()
asset.scene.traverse(o=>{if(o.isMesh)props[o.name]=o.geometry.clone().applyMatrix4(o.matrixWorld).rotateX(PI/2)})
const prop=(g,k,c,p)=>M(g,props[k],c,p)
const box=(g,x,y,z,a,b,d,c)=>M(g,new T.BoxGeometry(a,b,d),c,[x,y,z])
const ring=(g,x,y,z,r,w,c)=>M(g,new T.TorusGeometry(r,w,8,64),c,[x,y,z])
const pool=G(scene,'Cast'),A=['boy','ma','chief','priest','mob','mob','mob','mob','mob'].map((k,i)=>actor(k,i))
for(let a of A){pool.add(a.g);a.g.visible=false}
const [boy,ma,chief,priest]=A
const sky=new T.HemisphereLight(0xabbcff,0x825587,1.1)
const key=new T.DirectionalLight(0xffc283,2.75),rim=new T.DirectionalLight(0x87caff,3.2),fire=new T.PointLight(0xff812b,4,6,1.75)
key.position.set(-4,-3,1.7);rim.position.set(2,3,3);scene.add(sky,key,rim,fire)
const sets=G(scene,'Dressing')
const unit=G(sets,'Temple')
for(let i=-1;i<=1;i+=2){
 prop(unit,'column','685064',[i*1.61,1.6,0]);box(unit,2.53*i,2,2.2,1.5,.8,4.42,'463448')
 for(let j=0;j<18;j++)O(unit,[i*1.25,1.33,j*.23+.1],[.084,.074,.125],j%3?'ec7423':'ffe053')
}
for(let j=0;j<45;j++)O(unit,[(j-22)*.063,1.26,4.37-.354*Math.abs(sin(j/22*PI))],[.06,.055,.088],j%4?'d75813':'ffcd42')
box(unit,0,1.62,4.66,6,.96,.57,'916047')
for(let j=0;j<4;j++)box(unit,0,1.68,4.96+j*.39,5.7-j*.86,1.7,.44,'543548')
const night=G(sets,'Night'),inside=G(sets,'Interior')
for(let i=0;i<12;i++)for(let j=-5;j<6;j++){
 let x=j*1.71+(i%2)*.856
 box(inside,x,3.61+rand()*.07,i*.544+.27,1.685,.46,.525,['563142','46293a','583042','422438'][Math.floor(rand()*4)])
}
for(let i of [-1,1]){
 box(inside,1.68*i,2.28,2.106,.24,.32,4.29,'311e29')
 box(inside,2.47*i,2.315,2.22,1.58,.25,2.69,'170f22')
 for(let j=1;j<=5;j++)box(inside,(1.62+j*.312)*i,2.09,2.22,.083,.23,2.781,'38202c')
}
for(let i=0;i<370;i++)O(night,[(rand()-.5)*82,37,rand()*28],[.026,.024,.027],'d9e0ff')
O(night,[2.72,19,7.36],[1.24,1.24,1.24],'fff2c6')
for(let i=-5;i<=5;i++){
 const x=i*4.5,y=9+rand()*3
 box(night,x,y,1.7,4.42,3,3.41,'252139')
 M(night,new T.ConeGeometry(3.57,2.23,4), '28213d',[x,y,4.51]).rotation.set(PI/2,PI/4,0)
 for(let j of [-1,1])box(night,x+j,y-1.516,1.84,.468,.061,.86,'ba492c')
}
const road=G(sets,'Track')
for(let j=0;j<130;j++)O(road,[(rand()-.5)*13,rand()*18-9,.004],[.12+rand()*.56,.108,.016],j%2?'2b2234':'574457')
const floor=box(sets,0,1,-.15,75,70,.278,'514052')
for(let i=0;i<205;i++)O(sets,[(rand()-.5)*22,rand()*16-7,-.01],[.06+rand()*.45,.127,.017],rand()>.5?'38283b':'725363')
const things=G(scene,'Props'),bread=G(things,'Roti'),meat=G(things,'Meat')
for(let m of [bread,meat]){prop(m,'plate','cd792c',[0,0,0]);ring(m,0,0,.068,.478,.009,'ffe399')}
O(bread,[0,0,.047],[.409,.398,.032],'f5bf65')
for(let i=0;i<105;i++){let a=rand()*6.28,b=Math.sqrt(rand())*.375,d=.003+rand()**4*.023
 O(bread,[b*cos(a),b*sin(a),.048+.032*Math.sqrt(1-(b/.403)**2)],[d,d*.8,.004],i%3?'9b471d':'64311b')}
for(let j=0;j<5;j++){
 const leg=G(meat,'Roast');leg.rotation.z=j*1.256
 O(leg,[0,.157,.136],[.126,.173,.101],'a63023')
 O(leg,[0,.31,.118],[.025,.116,.022],cream)
 for(let s of [-1,1])O(leg,[.024*s,.416,.128],[.038,.034,.034],cream)
 for(let i=0;i<3;i++)S(leg,[[-.098,.085+i*.054,.195],[-.033,.1+i*.054,.236],[.08,.124+i*.054,.211]],.011,'5a201e')
}
const feast=Array.from({length:6},()=>{let m=meat.clone();things.add(m);return m})
const jew=G(things,'Bangle')
prop(jew,'kangan','e4edff',[0,0,0])
for(let i=0;i<24;i++)O(jew,[.154*cos(i*PI/12),.154*sin(i*PI/12),.012],[.014,.014,.016],i%4?'c3d9ea':'ffffff')
ring(jew,0,0,.015,.14,.005,'ffffff')
const lamp=G(things,'Diya'),flame=G(lamp,'Flame',[0,0,.11])
prop(lamp,'lamp','d06022',[0,0,0]);O(lamp,[0,0,.085],[.129,.129,.009],'ff9c32')
L(lamp,[[0,0,.079],[.006,0,.127],[0,0,.155]],.013,'312138')
F(flame,[[0,.006,.006],[.033,.048,.048],[.077,.043,.043],[.143,.019,.019,0,.017],[.216,.001,.001,0,.027]],'ff9419')
O(flame,[0,-.023,.067],[.032,.031,.061],'fff9b8')
const glyph=G(things,'Bell'),swing=G(glyph,'Swing')
prop(swing,'bell','c47a30',[0,0,-.68])
for(let [z,d] of [[-.648,.387],[-.592,.332],[-.224,.251],[-.169,.237]])ring(swing,0,0,z,d,.012,'ffd476')
L(glyph,[[0,0,0],[0,0,.45],[0,0,.99]],.042,'4c3539')
const rope=G(swing,'Rope',[0,0,-.293])
L(rope,[[0,0,0],[0,0,-.41],[0,0,-1.427]],.021,'bc5635')
O(rope,[0,0,-.39],[.069,.069,.114],'c07731')
const grab=G(rope,'Fist',[0,0,-.991])
O(grab,[.043,.053,0],[.117,.063,.132],boy.skin)
for(let i=0;i<4;i++){
 let z=i*.055-.091
 L(grab,[[.059,.064,z],[-.038,.044,z],[-.066,-.025,z],[.005,-.068,z],[.063,-.058,z]],.032,boy.skin)
}
L(grab,[[.123,.013,-.013],[.11,-.047,.081],[.051,-.094,.112],[-.017,-.091,.087]],.041,boy.skin)
L(grab,[[.093,.028,-.033],[.283,.028,-.126],[1.2,.08,-1.05]],.088,boy.skin)
const giving=G(things,'Offering')
O(giving,[0,.246,.159],[.142,.135,.071],ma.skin)
L(giving,[[.022,.313,.185],[.042,.649,.22],[.18,1.61,.47]],.108,ma.skin)
for(let i=-1;i<=2;i++)L(giving,[[.071*i,.209,.149],[.062*i,.102,.082],[.066*i,.126,.025]],.033,ma.skin)
L(giving,[[.105,.212,.159],[.116,.172,.057],[.036,.17,-.012]],.044,ma.skin)
for(let j=0;j<3;j++){
 ring(giving,.029,.41+j*.044,.193,.116,.014,j===1?'ffa62b':'158c78').rotation.x=PI/2
}
const hands=[hand(things,boy.skin),hand(things,ma.skin),hand(things,priest.skin),hand(things,chief.skin)]
for(let a of hands)L(a,[[0,0,-.077],[0,.02,-.387],[0,.08,-1.92]],.112,a.children[0].material.color.getHexString())
const pinch=G(things,'bangle grip')
O(pinch,[-.086,.044,-.262],[.124,.059,.124],priest.skin)
for(let j=0;j<4;j++){
 let x=.02-j*.055
 L(pinch,[[x,.042,-.264],[x,.015,-.177-.012*j],[x,-.012,-.112-.023*j],[x,-.063,-.116-.021*j]],.031,priest.skin,[1.12,1,.86,.77])
 O(pinch,[x,-.063,-.116-.021*j],[.025,.024,.022],priest.skin)
}
L(pinch,[[-.145,.006,-.269],[-.102,-.074,-.218],[-.039,-.107,-.151],[.002,-.098,-.154]],.045,priest.skin,[1.09,1,.88,.71])
O(pinch,[-.007,-.126,-.159],[.023,.012,.017],'f1ac85')
const camp=G(things,'Fire')
for(let i=0;i<10;i++){
 let a=i*PI/5
 O(camp,[.606*cos(a),.606*sin(a),.102],[.232,.22,.137],'392637')
 let f=flame.clone();camp.add(f);f.position.set(.232*cos(a),.232*sin(a),.025);f.scale.set(3,3,2.4+rand()*2)
}
const bars=G(things,'Shutters')
for(let i of [-1,1])box(bars,i*.62,0,2.83,.772,.16,2.019,'522633')
const halos=[]
function halo(g,p,c,d){
 const e=document.createElement('canvas');e.width=e.height=128;let ctx=e.getContext('2d'),grad=ctx.createRadialGradient(64,64,2,64,64,64)
 for(let [stop,v] of [[0,1],[.24,.43],[.55,.14],[1,0]])grad.addColorStop(stop,'rgba(255,255,255,'+v+')')
 ctx.fillStyle=grad;ctx.fillRect(0,0,128,128)
 let s=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(e),color:c,blending:T.AdditiveBlending,depthWrite:false,transparent:true,fog:false}));g.add(s);s.scale.setScalar(d);s.position.set(...p);return s
}
halo(flame,[0,-.056,.073],0xff8026,.89);halo(camp,[0,0,.28],0xff7624,3)
halo(night,[2.72,17.68,7.36],0x5375db,9)
for(let a of A)for(let e of a.eyes)halos.push(halo(e.pupil,[0,-.023,0],0xffaa12,.089))
// Additional depth on the village skyline and hanging lamps.
for(let d of [-1,1]){
 for(let i=0;i<4;i++){
  let x=d*(2.57+i*1.9),y=5.36+rand()*2.13
  function branch(p,a,len,n){
   let q=[p[0]+sin(a)*len,p[1]-.021,p[2]+cos(a)*len]
   L(night,[p,[(p[0]+q[0])*.5+.064,p[1],(p[2]+q[2])*.5],q],.072*len,'231b32',[1,.72,.285])
   if(n>0)for(let k of [-1,1])branch(q,a+k*(.24+rand()*.59),len*.72,n-1)
  }
  branch([x,y,0],-.182*d,2.65,4)
 }
 for(let j=0;j<3;j++){
  let x=d*(1.157+j*1.99),y=2.96,z=2.408+.44*j
  box(inside,x,y,z,.586,.581,.075,'602837')
  prop(inside,'lamp','c47a30',[x,y,z+.033])
  let f=flame.clone();inside.add(f);f.position.set(x,y-.036,z+.136)
  halo(f,[0,-.084,.105],0xff8828,1.4)
  L(inside,[[x-.26,y,z],[x,y,4.44],[x+.26,y,z]],.014,'442432')
 }
}
const windowFrame=G(inside,'courtyard window',[-1.917,2.016,2.775])
box(windowFrame,0,0,0,1.11,.078,1.89,'4a669e')
for(let d of [-1,1]){
 box(windowFrame,d*.6,-.064,0,.092,.089,2.01,'2d172c')
 box(windowFrame,0,-.064,d*.963,1.3,.079,.097,'2d172c')
}
for(let j=-2;j<=2;j++)box(windowFrame,.217*j,-.078,0,.033,.049,1.91,'301f36')
L(windowFrame,[[-.42,-.047,-.84],[.081,-.047,.006],[.316,-.047,.877]],.056,'261f3c',[1,.73,.15])
const dust=new T.BufferGeometry()
dust.setAttribute('position',new T.Float32BufferAttribute(Array.from({length:250},()=>[(rand()-.5)*11,rand()*8-3,rand()*5]).flat(),3))
const specks=new T.Points(dust,new T.PointsMaterial({size:.012,color:0xffbb7e,transparent:true,opacity:.55}))
scene.add(specks)
const keyDir={value:key.position.clone().normalize()}
const shadowmap=[]
for(let a of A){
 let s=O(sets,[0,0,.007],[.894,.65,.015],'130f1f');shadowmap.push(s)
}
const ash=G(things,'Ash')
for(let j=0;j<16;j++)O(ash,[(rand()-.5)*.32,0,.093*(rand()-.5)],[.026+rand()*.04,.008,.013],'716372')
const bglights=G(inside,'Oil lamps')
for(let i of [-1,1])for(let j=0;j<4;j++){
 let p=flame.clone();bglights.add(p);p.position.set(i*(1.01+j*.15),2.1,.12+j*.023);halo(p,[0,0,.061],0xff8c37,.54)
}
scene.traverse(o=>{
 if(!o.isMesh||o.material.map)return
 const color=o.material.color.clone(),k=color.getHexString();if(inside.getObjectById(o.id)&&!['fff9b8','ff9419'].includes(k))color.multiplyScalar(.64)
 if(k==='fff2c6'){o.material.fog=false;return}if(['fff9b8','fffede','fff590','fff2c6','d9e0ff','ff9419','ba492c'].includes(k))return
 let metal=['c47a30','ffd476','e4edff','c3d9ea','ffffff','cd792c','ffe399','86cce4'].includes(k)
 let m=metal?new T.MeshPhongMaterial({color,specular:0xffffff,shininess:29}):new T.MeshLambertMaterial({color,side:T.DoubleSide})
 if(!metal)m.onBeforeCompile=s=>{
 s.uniforms.keyDir=keyDir;s.fragmentShader='uniform vec3 keyDir;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`
 float l=dot(normal,mat3(viewMatrix)*keyDir);
 float edge=1.-max(0.,dot(normal,normalize(vViewPosition)));
 vec3 tint=diffuseColor.rgb;
 vec3 base=mix(tint*vec3(.21,.23,.49)+vec3(.007,.005,.018),tint*vec3(1.04,.94,.85),smoothstep(-.03,.17,l));
 base+=.18*tint*smoothstep(.63,.7,l);
 outgoingLight=.27*outgoingLight+.77*base+vec3(.029,.056,.12)*smoothstep(.64,.97,edge);
 #include <opaque_fragment>`)}
 o.material=m
})
// Batch only rigid geometry. Limbs, lights and mapped heads remain independently animated.
function batch(g){
 const groups=new Map()
 for(const o of [...g.children]){
  if(!o.isMesh||o.material.map||o.children.length||o===floor||shadowmap.includes(o))continue
  let key=o.material.color.getHexString()
  if(!groups.has(key))groups.set(key,[])
  groups.get(key).push(o)
 }
 for(let parts of groups.values()){
  if(parts.length<3)continue
  let bits=parts.map(o=>{o.updateMatrix();let b=o.geometry.clone().applyMatrix4(o.matrix);b.deleteAttribute('uv');g.remove(o);return b})
  g.add(new T.Mesh(mergeGeometries(bits),parts[0].material))
 }
}
for(let g of [sets,night,inside,road,unit,bread,meat,camp,ash,...feast,...A.flatMap(a=>[a.h.children[0],a.body.getObjectByName('Shawl')])])batch(g)
const ease=x=>(x=T.MathUtils.clamp(x,0,1),x*x*(3-2*x))
const at=(g,x=0,y=0,z=0)=>{g.visible=true;g.position.set(x,y,z);g.rotation.set(0,0,0);g.scale.setScalar(1);return g}
let focus
function view(x,y,z,w,az=0,el=0){
 const d=w/.3655
 cam.position.set(x+sin(az)*cos(el)*d,y-cos(az)*cos(el)*d,z+sin(el)*d);cam.lookAt(x,y,z);focus=d
}
function show(i,x,y,z,opt={},size=1){
 let a=A[i];at(a.g,x,y,z).scale.setScalar(size);a.pose(clock,opt);at(shadowmap[i],x,y,.004).scale.set(.836*size,.68*size,.016);return a
}
let clock
const read=async f=>(await fetch('work/'+f+'.json')).json()
const {starts,original}=window.cues=await read('cues'),main=await read('lips'),other=await read('castLips')
const filmTime=seconds=>{
 const j=starts.findIndex(x=>x>seconds)
 if(j<=0)return 100.999
 return original[j-1]+(original[j]-original[j-1])*(seconds-starts[j-1])/(starts[j]-starts[j-1])
}
window.different=t=>main[Math.round(t*24)]!==other[Math.round(t*24)]
window.draw=(seconds,alt=false)=>{
 let cover=seconds<0,t=cover?40.72:filmTime(seconds)

 clock=t;pool.children.forEach(a=>a.visible=false);things.children.forEach(a=>a.visible=false)
 shadowmap.forEach(a=>a.visible=false);inside.visible=true;night.visible=false;unit.visible=false;rope.rotation.y=0;swing.rotation.y=0;flame.visible=true
 fire.position.set(-1,-2,2);fire.intensity=4;key.intensity=2.5;sky.intensity=1.26;rim.intensity=2.51
 halos.forEach((o,j)=>o.visible=(j>=4&&j<6)||j>=8)
 specks.position.z=t*.039%1
 
 let e=(a,b)=>ease((t-a)/(b-a)),wave=sin(t*2.6),vib=sin(17*t),say=(alt?other:main)[Math.round(seconds*24)]??0,worry=.77+.17*wave
 road.visible=t>51.42&&t<56.96;road.position.y=4.63*(t-54)
 const outside=(t>=23.87&&t<30.08)||(t>=44&&t<60.63)||(t>=67.72&&t<71.64)||(t>=85.92&&t<94.62)
 night.visible=outside;inside.visible=!outside;floor.material.color.set(outside?'#34304a':'#513341')
 sky.intensity=outside?1.37:1;key.intensity=outside?.83:2.26;key.color.set(outside?0x8eaaff:0xffc58a)
 fire.color.set(outside?0xb9dcff:0xff8426);rim.intensity=outside?4.1:2.74
 fire.intensity=(outside?2.1:4.4)+.28*sin(t*23)+.137*sin(t*41)
 let zoom=0
 function single(i,w,opt={},az=0,el=0,z=2.92,x=0){
 let a=show(i,0,0,0,opt);view(x,-.388,z,w,az,el);return a
 }
 function dish(b,amt){
 let m=at(b,0,-.65,.026);m.rotation.z=amt*.21
 view(.038*sin(amt*3),-.651,.052,1.147-amt*.234,.114+amt*.15,1.15+.323*amt)
 fire.position.set(-.61,-1,1.23);fire.intensity=2.13
 }
 function hold(a,x,y,z,rz=0){
 let m=at(hands[a],x,y,z);m.rotation.set(1.44,0,rz,'ZXY');m.scale.setScalar(.81);return m
 }
 function diya(i,u){
 let z=2.326+u*.467,y=-.84-.084*u,x=.427-.148*u
 at(lamp,x,y,z);hold(i,x+.059,y-.006,z-.058,1.232).rotation.x=-1.287;flame.rotation.y=.125*sin(t*16);flame.scale.set(1,1,.9+.1*vib)
 fire.position.set(x,y,z+.191);fire.intensity=.17+u*1.53+.097*vib;fire.color.set(0xff9a34);key.intensity=.69
 }
 function mob(count,run=false,freeze=false){
 for(let j=0;j<count;j++){
 let i=j+4,s=j%2===0?1:-1;clock=(freeze?56.96:t)+i*.139
 let a=show(i,j===0?-.21:s*Math.ceil(j/2)*1.56,(t<53.88?4.75-(t-51.42)*.69:1)+Math.abs(j)*.92,0,{crawl:run,grin:1,tilt:.15*sin(i+t),yaw:.14*s},.92)
 a.g.rotation.z=-.122*s
 }
 clock=t
 }
 function glowing(idx){
 for(let k of [idx*2,idx*2+1]){halos[k].visible=true;halos[k].material.opacity=.85}
 }
 if(cover){
  inside.visible=false;night.visible=true
  show(2,.253,.383,.226,{grin:.94,tilt:.17,pitch:.089},1.07)
  show(0,-.301,-.378,-.12,{fear:1,gaze:.89,up:.84,tilt:-.113},.913)
  at(lamp,.284,-1.11,2.159)
  view(0,-.326,2.77,1.618,-.085,.021)
 }else if(t<2.13){
 let u=e(.12,2.3);show(4,0,0,0,{sit:true,grin:u,tilt:.192*u,pitch:-.208+.29*u})
 at(meat,0,-1.163,.041)
 show(0,1.257,0,0,{sit:true,fear:.73,gaze:-.83,pitch:.14})
 at(bread,1.257,-1.163,.041)
 view(.546*(1-u),-.978,1.131-.961*u,2.93-1.771*u,.121-.193*u,.354+.73*u)
 fire.position.set(.989,-1.36,.97);fire.intensity=2.55
 }else if(t<4.7){
 let u=e(2.15,4.52);dish(bread,u);show(0,0,.713,0,{sit:true,fear:.64,pitch:.143,gaze:-.34})
 at(meat,-1.257,-.65,.026)
 let q=e(3.61,4.66)
 view(-.442*(1-e(2.13,2.99)),-.65+1.13*q,.044+1.844*q,1.707-.684*e(2.13,3.28)+.698*q,.09,1.21-1.112*q)
 for(let i=0;i<2;i++)boy.arms[i](V((2*i-1)*.432,-1.198,1.38),V((2*i-1)*.62,-.48,1.53),.29)
 }else if(t<7.32){
 let u=e(4.74,6.59)
 show(0,-.438,0,0,{fear:.52+.45*u,gaze:e(5.41,5.73),pitch:.15-.177*u,yaw:.235*e(5.7,6.62)})
 show(1,.686-u*.137,.106,0,{yaw:-.31-u*.33,tilt:-.266*u,gaze:-1,talk:u*say,fear:.36+.52*u,blink:e(5.26,5.37)-e(5.44,5.52)})
 view(-.231+.423*u,-.282,2.91,2.167-.604*u,.05+.19*u,.017)
 }else if(t<8.55){
 let u=e(7.32,8.55);single(1,1.416-.247*u,{talk:say,yaw:-.31+.16*u,up:.089,gaze:-.52,fear:1},-.3,.032,2.943,-.075)
 }else if(t<10.04){
 let u=e(8.55,10);single(0,1.06-.261*u,{gaze:1-1.5*u,fear:worry,up:.3},.09-.21*u,0,2.995)
 }else if(t<11.55){
 single(2,1.58-.47*e(10,11.6),{grin:e(10,11.2),pitch:.111,tilt:.16},-.051,-.23)
 }else if(t<13.6){
 let u=e(11.37,14);at(camp,0,-.48,0)
 for(let j=0;j<6;j++){
 let a=(j-2.5)*.834,x=1.97*sin(a),y=-.48+1.975*cos(a)
 let q=show([1,4,0,5,7,6][j],x,y,0,{sit:true,pitch:-.19,fear:.6,grin:j>2?.77:0},.763)
 q.g.rotation.z=a;at(j===2?bread:feast[j],x*.598,-.48+1.241*cos(a),.027).scale.setScalar(.814)
 }
 view(0,.071,.744,5.296-.83*u,.515-u*.674,.582-.229*u)
 fire.position.set(0,-.48,.83);fire.intensity=36+2*vib;camp.scale.setScalar(1.22+.052*vib);key.intensity=3.72
 }else if(t<15.48){
 let u=e(13.58,15.6);single(0,2.176-.844*u,{fear:.46+.53*u,up:.31,gaze:.61*sin(3*t),pitch:.14*u},-.145,.154,2.65+u*.248)
 }else if(t<18.9){
 let u=e(15.45,18.97);show(1,-.211,0,0,{fear:.67,gaze:-.95+1.83*e(16.7,16.97),yaw:-.37+.74*e(16.92,17.81)})
 show(0,.507,.713,-.221,{fear:1,yaw:.31,gaze:.93,tilt:.117})
 view(.23-u*.239,-.346,2.841,1.995-.243*u,.51-.48*u,.056)
 ma.arms[1](V(.674,-.295,1.921),V(.712,-.34,1.535),.99)
 
 }else if(t<20.97){
 let u=e(19.12,20.65)
 single(0,1.236-.218*u,{fear:.52,up:.28,blink:.26*(e(19.37,19.569)-e(19.886,20.221))},-.087,.022,3.072)
 let m=at(hands[1],-.207+.915*u,-.545,3.147+.056*sin(u*PI));m.rotation.y=-1.067;m.scale.setScalar(.89)

 }else if(t<23.87){
 let u=e(20.95,23.94);show(6,0,.03,0,{grin:.43*u,yaw:-.35+.66*u,pitch:.119*wave,tilt:.16})
 at(bars,0,-.616,0);bars.children.forEach((b,j)=>b.position.x=(j*2-1)*(.479+u*.144))
 view(-.061+.121*u,-.55,3,1.73-.478*u,.108,.043);fire.intensity=.47;key.intensity=.51
 }else if(t<27.6){
 let u=e(23.81,26.75)
 let a=single(2,3.135-1.771*u,{grin:.07+.18*u,tilt:-.064-.107*u,yaw:.48-.5*u,pitch:.15},.286-.231*u,-.198,2.043+.774*u)
 if(t<25.142){
  a.g.position.y=1.58*(1-e(23.875,25.142))
  show(0,-.83,-1.2,-.13,{gaze:1,fear:.94},.86);boy.g.rotation.z=2.74
  view(-.143,.01,2.238,2.672-.38*u,.106,-.12)
 }
 a.g.position.z=.065*sin(10*t)*(1-u)
 }else if(t<30.08){
 let u=e(27.57,30.13);single(2,1.436-.348*u,{talk:say,grin:.386+.24*u,tilt:.22-.364*u,pitch:-.16},-.193+.211*u,-.143,2.925)
 fire.color.set(0xff6723)
 }else if(t<33.55){
 let u=e(30.12,33.29);single(0,1.668-.606*u,{fear:.46+.54*u,gaze:.62-.253*u,up:-.87+.79*u,pitch:.061+.078*u,yaw:.144*u},-.26+.221*u,.03,2.815+.176*u)
 diya(3,u)
 }else if(t<36.36){
 let j=t<34.54?0:t<35.47?1:2,u=e(33.47,36.39)
 if(j===1)single(2,1.019,{talk:say,grin:1,pitch:-.097,tilt:-.123},.139,-.079,2.98)
 else {single(0,.965-.258*u,{fear:1,gaze:.436-.45*u,up:.096,tilt:.034*vib},-.156+u*.317,0,3.021);fire.position.set(.233,-.994,2.91);fire.intensity=1.54+.14*vib}
 }else if(t<39.15){
 let u=e(36.36,39.15);single(0,.791+.094*u,{fear:1,drop:e(36.54,38.75)*.956,up:.15,gaze:.26},-.448+.213*u,-.017,2.99-.25*u,-.157);fire.position.set(.29,-.96,2.9);fire.intensity=1.16
 }else if(t<42.95){
 let u=e(39.16,42.97);single(2,1.576-.523*u,{grin:e(39.38,40.97),talk:t>40.83?.92*say:0,tilt:-.24+.38*u,pitch:.079-.113*u},.336-.4*u,-.131,2.908)
 fire.color.set(0xff5024);fire.intensity=5.7
 }else if(t<45.94){
 let u=e(43.25,44.2);single(1,1.494-.55*u,{fear:.86,up:-.38+.592*u,talk:t>44.68?say:.326*(1-u),pitch:.163-.193*u,yaw:-.188+.388*u},.145,.061,2.8+.123*u)
 if(t<44.21){diya(3,.467);flame.scale.multiplyScalar(1-u);flame.rotation.y=1.43*u;fire.intensity=2.38*(1-u)}
 else{fire.intensity=.24;key.intensity=1.18}
 }else if(t<49.39){
 let u=e(46.23,47.99),v=e(48,49.39)
 let a=hold(0,0,-.35,.633,0);a.rotation.x=-1.461;a.scale.setScalar(1.15)
 at(jew,.324*(1-u),-.31,.744+.218*(1-u));jew.rotation.y=.637*(1-u);jew.rotation.z=t*.606
 at(giving,jew.position.x+.231*v,jew.position.y+.646*v,jew.position.z+.352*v)
 giving.rotation.y=jew.rotation.y
 view(.11-.101*u,-.313,.831,.949-.336*u,.111+.758*u,1.04+.391*u)
 fire.position.set(-.475,-.178,1.68);fire.intensity=1.45
 }else if(t<51.42){
 let u=e(49.33,51.55);single(1,1.496-.264*u,{fear:1,talk:say,yaw:.439-.56*u,tilt:.128,gaze:-.714},.15-.22*u,-.064)
 ma.arms[1](V(.724,-.831,1.92+.686*e(49.47,50.09)),V(.71,-.26,1.748+.284*u),1.038)
 }else if(t<53.88){
 let u=e(51.38,54)
 mob(5,true);let a=show(0,-.49,0,0,{run:true,fear:1,talk:.336+.17*sin(t*12),yaw:.77*sin(PI*u),tilt:.099*wave})
 a.g.rotation.z=-.13;view(-.46+.36*u,-.544,2.197+.065*sin(12*t),2.593+1.142*u,.138+.212*u,.054)
 }else if(t<56.36){
 let u=e(53.88,56.97);mob(5,true);fire.position.set(-.83,-2.845,1.181);fire.intensity=4.11;view(.24*wave,-1.126,1.021+.041*sin(t*12),3.892-2.155*u,-.33+.566*u,-.026)
 }else if(t<57.31){
  unit.visible=true
  let u=e(56.36,57.31)
  const hero=show(0,0,-2.6+3.42*u,.04,{run:true},.841);hero.g.rotation.z=PI
  at(glyph,0,1.28,4.27);view(0,0,2.083,4.9-1.39*u,.07,.132)
  fire.position.set(0,-.447,2.146);fire.intensity=16
 }else if(t<59.59){
 let u=e(57.3,58.49);at(glyph,0,0,3.53);swing.rotation.y=.231*sin((t-58.5)*9)*e(58.28,58.69);rope.rotation.y=.432*u-.691*e(58.46,58.91)
 view(-.067,0,2.481+.497*u,1.021+.224*u,.136-.28*u,-.237);fire.position.set(-.866,-1.599,2.156);fire.intensity=3.04;unit.visible=true
 }else if(t<60.63){
 mob(5,true,true);fire.position.set(-.83,-2.845,1.181);fire.intensity=4.11;view(0,-1.18,.98,3.518+.94*e(59.5,60.7),0,.114)
 }else if(t<64.31){
 let u=e(60.84,62.9),v=e(62.69,64.43)
 single(3,1.966-.992*u+.621*v,{fear:.26+.71*u,up:-.91,yaw:-.048+.071*u,pitch:.207,blink:e(61.37,61.51)-e(61.51,61.637)},-.29+.451*u,.179,2.86-.616*u+.361*v)
 at(jew,.143-.15*u+.019*sin(t*33)*v,-.748,2.013+.301*u+.022*vib*v);jew.rotation.x=1.18+.053*wave
 at(pinch,...jew.position.toArray())
 priest.grips[0].palm.visible=false
 let wrist=priest.body.worldToLocal(jew.position.clone().add(V(-.094,.061,-.339)))
 priest.arms[0](wrist,V(-.568,-.41,1.186+.141*u),.23)
 }else if(t<67.72){
 let u=e(64.23,67.8);single(3,1.536-.367*u,{up:-.63+.856*u,gaze:-.08-.47*e(64.51,65.32),fear:.65+.33*u,talk:say*.954,yaw:-.061-.263*e(64.63,65.57),pitch:.131-.164*u},-.147,.021,2.94)
 }else if(t<70.22){
 let u=e(67.688,70.22);single(1,2.654-1.558*u,{grin:.591,turn:true,tilt:.317-.23*u,yaw:-.61+.617*u},-.339+.178*u,-.169,2.73+.16*u);glowing(1);fire.color.set(0xff1604);fire.intensity=8.01
 }else if(t<71.64){
 single(0,1.34-.303*e(70.2,71.68),{talk:say,fear:.889,up:.63},-.18,0,2.93)
 }else if(t<74.14){
 let u=e(71.69,74);single(0,1.737-.594*u,{fear:.83,up:-.74+.604*u,gaze:.202},-.24+.174*u,.034,2.831+.134*u);diya(2,u)
 }else if(t<79.32){
 let u=e(74.28,75.58),v=e(75.963,79.4);single(3,1.131+.877*u-.802*v,{fear:.478+.484*u,up:.041-.128*u,talk:t<75.96?.33*u:say*.94,yaw:.132-.36*v,gaze:-.63,tilt:.156*v,pitch:.134*u-.162*v},.037-.181*v,.041,2.896)
 priest.arms[1](V(.48,-.487,1.312+.782*u),V(.663,-.123,1.543),2.68*u)
 
 }else if(t<81.64){
 let u=e(79.31,81.66);single(0,1.279-.56*u,{fear:1,up:.16-.888*u,pitch:.166*u,gaze:-.718+.662*u},.279-.233*u,.043,2.942)
 }else if(t<84.71){
 let u=e(81.61,84.71);dish(bread,u);let a=hold(1,.566-u*.351,-.287,.227,.41);a.rotation.x=1.94
 }else if(t<85.92){
 single(1,1.391-.221*e(84.64,85.94),{grin:.316,pitch:-.193,gaze:.438},.317,.152)
 }else if(t<89.2){
 let u=e(85.92,89.4);show(1,0,0,0,{up:.817,pitch:-.088,tilt:.132})
 for(let j of [-1,1])show(j<0?5:6,j*1.554,1.084,0,{crawl:true,grin:.67},.79)
 at(bread,0,-1.092,2.029);bread.rotation.x=.376
 for(let j=0;j<2;j++)ma.arms[j](V((2*j-1)*.415,-1.034,1.969),V((2*j-1)*.64,-.137,1.682),1.68)
 view(0,-.29,2.088+.282*u,4.611-2.461*u,-.155+.171*u,.238-.186*u)
 }else if(t<91.9){
 let u=e(89.2,91.88);single(1,1.84-.675*u,{turn:true,talk:say*.94,grin:.27,pitch:.127,tilt:.106},.158-.159*u,.144,2.768+.18*u);glowing(1)
 at(bread,0,-1.099,2.165);bread.rotation.x=.38;for(let j=0;j<2;j++)ma.arms[j](V((2*j-1)*.413,-1.037,2.097),V((2*j-1)*.66,-.137,1.682),1.68)
 }else if(t<94.62){
 let u=e(91.84,94.7);single(0,1.498-.504*u,{fear:1,gaze:-.39+.71*u,up:-.32,talk:.098},.29-.271*u,.084,2.94)
 }else if(t<97.55){
 let u=e(94.6,97.61);unit.visible=true;inside.visible=false;night.visible=true;at(glyph,0,1.233,4.342);grab.visible=false
 show(0,0,1.748,.01,{fear:.79},.632)
 view(0,1+.515*u,2.096-.272*u,5.77-3.79*u,-.245+.319*u,.123-.109*u);fire.position.set(0,-.413,1.988);fire.intensity=19
 }else{
 let u=e(97.53,101),turn=t>=100.16
  inside.visible=false;night.visible=true;unit.visible=true
  show(0,0,1.748,.01,{fear:1,turn,tilt:.035*wave},.632)
  view(0,1.515,1.824+.085*u,1.98-1.461*e(97.53,100.47),.074-.108*u,.014)
  sky.intensity=1.37;key.color.set(0x8eaaff);rim.intensity=4.1
  fire.position.set(0,-.413,1.988);fire.color.set(0xff8426)
 if(turn){glowing(0);};fire.intensity=4.84-3.474*u
 }
 grab.visible=t>=57.31&&t<60
 post(cam,focus,focus>6?2.4:8.6)
 return r.domElement.toDataURL('image/jpeg',.948)
}
draw(0)


