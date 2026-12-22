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
cam.up.set(0,0,1);scene.background=new T.Color('#10132b')
scene.fog=new T.FogExp2(0x15132d,.063)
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
const floor=box(sets,0,1,-.15,75,70,.278,'514052')
const markings=G(sets,'Ground marks')
for(let i=0;i<205;i++)O(markings,[(rand()-.5)*22,rand()*16-7,-.01],[.06+rand()*.45,.127,.017],rand()>.5?'38283b':'725363')
const things=G(scene,'Props')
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
O(rope,[0,0,-.39],[.069,.069,.114],'c07731')

const tail=G(rope,'Broken end',[0,0,-.83]),grab=G(tail,'Fist',[0,0,-.42])
const hands=[hand(things,boy.skin),hand(things,ma.skin),hand(things,priest.skin),hand(things,chief.skin)]
for(let a of hands)L(a,[[0,0,-.077],[0,.02,-.387],[0,.08,-1.92]],.112,a.children[0].material.color.getHexString())
const halos=[]
function halo(g,p,c,d){
 const e=document.createElement('canvas');e.width=e.height=128;let ctx=e.getContext('2d'),grad=ctx.createRadialGradient(64,64,2,64,64,64)
 for(let [stop,v] of [[0,1],[.24,.43],[.55,.14],[1,0]])grad.addColorStop(stop,'rgba(255,255,255,'+v+')')
 ctx.fillStyle=grad;ctx.fillRect(0,0,128,128)
 let s=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(e),color:c,blending:T.AdditiveBlending,depthWrite:false,transparent:true,fog:false}));g.add(s);s.scale.setScalar(d);s.position.set(...p);return s
}
halo(flame,[0,-.056,.073],0xff8026,.89)
halo(night,[2.72,17.68,7.36],0x5375db,9)
for(let a of A)for(let e of a.eyes)halos.push(halo(e.pupil,[0,-.127,0],0xffad18,.35))
const dust=new T.BufferGeometry()
dust.setAttribute('position',new T.Float32BufferAttribute(Array.from({length:250},()=>[(rand()-.5)*11,rand()*8-3,rand()*5]).flat(),3))
const specks=new T.Points(dust,new T.PointsMaterial({size:.012,color:0xffbb7e,transparent:true,opacity:.55}))
scene.add(specks)
const keyDir={value:key.position.clone().normalize()}
const shadowmap=[]
for(let a of A){
 let s=O(sets,[0,0,.007],[.894,.65,.015],'130f1f');shadowmap.push(s)
}

// Only the lower half of the cord and the child's grip fall when the fibres part.
const tufts=[]
for(const [root,length,offset] of [[rope,.83,0],[tail,.77,.83]]){
 for(let j=0;j<3;j++){
  let pts=Array.from({length:97},(_,i)=>{
   let z=i/96*length,a=2*PI*j/3+(z+offset)*39
   return [.015*cos(a),.015*sin(a),-z]
  })
  L(root,pts,.016,['96432b','df903d','ffc467'][j])
 }
 const ends=G(root,'Fray',[0,0,root===rope?-.83:0]);tufts.push(ends)
 for(let j=0;j<18;j++){
  let a=j*2.4,h=(.033+rand()*.082)*(root===rope?-1:1),d=.045+rand()*.056
  L(ends,[[.016*sin(a),.016*cos(a),0],[.034*sin(a),.034*cos(a),h*.67],[d*sin(a),d*cos(a),h]],.006,j%3?'e99a52':'ffe295',[1,.75,.13])
 }
}
for(let i=0;i<4;i++)ring(tail,0,0,-.63-.024*i,.044,.02,'bf6739')
const doorstep=G(things,'Steps')
for(let j=0;j<6;j++){
 box(doorstep,0,-.46*j,-.135-.214*j,6.1+.21*j,.51,.263,'69495c')
 box(doorstep,0,-.46*j-.24,-.034-.214*j,6.14+.21*j,.047,.044,'bb8057')
 for(let s of [-1,1]){
  let d=lamp.clone();doorstep.add(d)
  d.position.set(s*(1.29+.095*j),-.46*j,-.214*j);d.scale.setScalar(.73)
 }
}
box(doorstep,0,2,-.16,8,4,.32,'69495c')
const prayer=G(inside,'Shrine')
for(let s of [-1,1]){
 for(let j=0;j<9;j++)O(prayer,[s*.83,2.91,3.86-j*.15],[.055,.054,.093],j%3?'da4b12':'ffcc40')
 box(prayer,s*.975,2.89,1.661,.52,.655,.157,'b36430')
 let d=lamp.clone();prayer.add(d);d.position.set(s*.976,2.82,1.748)
}
const glint=halo(jew,[.118,-.111,.023],0xe0f5ff,.21)
const rosy=halo(night,[-1.8,6.38,2.66],0xff601c,9)

const bglights=G(inside,'Oil lamps')
for(let i of [-1,1])for(let j=0;j<4;j++){
 let p=flame.clone();bglights.add(p);p.position.set(i*(1.01+j*.15),2.1,.12+j*.023);halo(p,[0,0,.061],0xff8c37,.54)
}
// A closed hand grips the outside of the bangle. Its bare edge strikes the metal.
const band=G(things,'Grip')
band.add(jew);jew.rotation.x=PI/2
function grip(parent,skin){
 const palm=G(parent,'Curled fingers',[.203,.021,0])
 O(palm,[.028,.017,0],[.086,.068,.111],skin)
 for(let j=0;j<4;j++){
  let z=(j-1.5)*.046,x=.151-.01*(j-1.5)**2
  L(palm,[[.074,.022,z],[.045,-.044,z],[x-.203,-.048,z],[x-.225,.002,z],[x-.207,.033,z]],.026,skin,[1,1,1,.93,.66])
 }
 L(palm,[[.056,-.024,.061],[-.01,-.066,.085],[-.058,-.064,.06],[-.081,-.04,.034]],.032,skin,[1,1,.94,.6])
 return palm
}
const fist=grip(band,boy.skin),motherGrip=grip(band,ma.skin)
const dish=G(things,'Memory')
prop(dish,'plate','c99344',[0,0,0])
for(let d of [.18,.22,.39,.474])ring(dish,0,0,d>.46?.078:.024,d,.005,'ffe399')
for(let i=0;i<24;i++){
 let a=i*PI/12
 O(dish,[.301*cos(a),.301*sin(a),.024],[.047,.012,.004],'ffe399').rotation.z=a
}
const sleeve=G(things,'Cuff')
for(let j=0;j<4;j++)ring(sleeve,0,0,j*.035,.117,.016,j%2?'178474':gold)
const wax=[]
for(let j of [-1,1]){
 const plug=G(chief.h,'Wax',[j*.493,-.077,-.072])
 prop(plug,'wax','ffce67',[0,0,0]).rotation.x=PI/2
 for(let k=0;k<3;k++)O(plug,[.023*sin(k*2),-.034,.041*cos(k*2)],[.031,.028,.039],'ffda87')
 O(plug,[.021,-.039,-.078],[.015,.012,.044],'ffcf76')
 O(plug,[-.014,-.059,-.051],[.014,.012,.048],'ffe4a2')
 O(plug,[.023*j,-.042,-.065],[.016,.014,.046],'ffcf76')
 wax.push(plug)
}
const stop=G(things,'Stop')
O(stop,[0,0,0],[.125,.092,.121],ma.skin)
L(stop,[[-.079,0,.061],[-.08,0,.164],[-.086,-.024,.288],[-.094,-.04,.344]],.034,ma.skin,[1,1,.87,.36])
for(let j=0;j<3;j++){
 let x=j*.064-.021
 L(stop,[[x,.012,.065],[x,.004,.132],[x,-.076,.161],[x,-.103,.079]],.034,ma.skin)
}
L(stop,[[-.116,-.028,-.023],[-.062,-.098,.047],[.007,-.112,.049]],.048,ma.skin,[1,.86,.62])
for(let j=0;j<3;j++)ring(stop,0,0,-.081-j*.035,.109,.015,j===1?gold:'176454')
const hold=G(things,'Grip on shawl')
O(hold,[.045,.021,0],[.156,.092,.102],chief.skin)
for(let j=0;j<4;j++){
 let z=.054*(j-1.5)
 L(hold,[[.044,-.018,z],[-.063,-.064,z],[-.199+.011*j,-.047,z],[-.242+.014*j,.056,z-.028]],.033,chief.skin,[1,1,.91,.55])
}
L(hold,[[.137,-.024,.026],[.089,-.074,.106],[.02,-.064,.151],[-.021,-.026,.153]],.051,chief.skin,[1,1,.77,.48])
const support=[-1,1].map(d=>{
 let root=G(things,'Support')
 O(root,[0,-.092,-.014],[.147,.074,.119],priest.skin)
 for(let j=0;j<4;j++){
  let z=.051*(j-1.5)
  L(root,[[.09*d,-.086,z],[.014*d,-.153,z],[-.081*d,-.136,z],[-.137*d,-.069,z+.008],[-.151*d,-.003,z+.015]],.029,priest.skin,[1,1,1,.85,.46])
 }
 L(root,[[.101*d,-.121,0],[.141*d,-.052,.088],[.112*d,.014,.126]],.046,priest.skin,[1,.86,.47])
 return root
})
const pads=[-1,1].map(()=>O(things,[0,0,0],[.201,.197,.011],'2f2337'))
const wristEnd=O(things,[0,0,0],[.111,.108,.117],boy.skin)
const heart=halo(priest.body,[.16,-.44,1.995],0xff1d0d,1)
const flash=halo(things,[0,0,0],0xffdd8b,.88)
const peaks=await (await fetch('work/lips.json')).json()
scene.traverse(o=>{
 if(!o.isMesh)return
 const color=o.material.color.clone(),k=color.getHexString();if(inside.getObjectById(o.id)&&!['fff9b8','ff9419'].includes(k))color.multiplyScalar(.35)
 if(k==='fff2c6'){o.material.fog=false;return}if(['fff9b8','fffede','fff590','fff2c6','d9e0ff','ff9419','ba492c'].includes(k))return
 if(k==='c60924'||k==='a80a16'){o.material=new T.MeshPhongMaterial({color,specular:0x541018,shininess:48,emissive:0x510007});return}
 let metal=['c47a30','ffd476','e4edff','c3d9ea','ffffff','cd792c','ffe399','86cce4'].includes(k)
 let m=metal?new T.MeshPhongMaterial({color,specular:0xffffff,shininess:29}):new T.MeshLambertMaterial({color,side:T.DoubleSide})
 if(!metal)m.onBeforeCompile=s=>{
 s.uniforms.keyDir=keyDir;s.fragmentShader='uniform vec3 keyDir;\n'+s.fragmentShader.replace('#include <opaque_fragment>',`
 float l=dot(normal,mat3(viewMatrix)*keyDir);
 float edge=1.-max(0.,dot(normal,normalize(vViewPosition)));
 vec3 tint=diffuseColor.rgb;
 vec3 base=mix(tint*vec3(.21,.23,.49)+vec3(.007,.005,.018),tint*vec3(1.04,.94,.85),smoothstep(-.03,.17,l));
 base+=.18*tint*smoothstep(.63,.7,l);
 outgoingLight=.63*outgoingLight+.29*base+vec3(.065,.108,.23)*smoothstep(.64,.97,edge);
 #include <opaque_fragment>`)}
 o.material=m
})
const ease=x=>(x=T.MathUtils.clamp(x,0,1),x*x*(3-2*x))
const at=(g,x=0,y=0,z=0)=>{g.visible=true;g.position.set(x,y,z);g.rotation.set(0,0,0);g.scale.setScalar(1);return g}
let focus
function view(x,y,z,w,az=0,el=0){
 const d=w/.3655
 cam.position.set(x+sin(az)*cos(el)*d,y-cos(az)*cos(el)*d,z+sin(el)*d);cam.lookAt(x,y,z);focus=d
}
function show(i,x,y,z,opt={},size=1){
 let a=A[i];at(a.g,x,y,z).scale.setScalar(size);a.pose(clock,opt);at(shadowmap[i],x,y,z+.004).scale.set(.836*size,.68*size,.016);if(doorstep.visible&&i===0)shadowmap[i].visible=false;return a
}
let clock
const heartbeat=[.86,1.84,2.78,3.69,4.56,5.38,6.16,6.91,7.61,8.28,8.91,9.51,10.08,10.61]
const plateHits=[56.375,57.125,59.25],bellHits=[75.25,76,79.125]
window.draw=t=>{
 clock=t
 for(let o of [...pool.children,...things.children,...shadowmap])o.visible=false
 const e=(a,b)=>ease((t-a)/(b-a)),wave=sin(t*2.6),vib=sin(t*17),say=peaks[Math.round(t*24)]||0
 const outside=t>=26.01&&t<41.82||t>=44.14&&t<49.05||t>=65.23&&t<68.34||t>=79.62&&t<86.03||t>=87.52&&t<99
 const memory=t>=51.02&&t<59.8,dawn=e(25,99)
 inside.visible=!outside;night.visible=outside;unit.visible=false;floor.visible=markings.visible=true
 floor.material.color.set(outside?'#34304a':'#513341')
 sky.intensity=outside?1.59:1.04
 key.intensity=outside?1.27:2.26;key.color.set(outside?0xa4bbff:0xffc58a)
 rim.intensity=outside?4.94:2.74;rim.color.set(outside?0x97baff:0x87caff)
 fire.position.set(-1,-2,2);fire.color.set(outside?0xff9556:0xff8426)
 fire.intensity=(outside?3.25:4.4)+.23*sin(t*23)+.11*sin(t*41)
 scene.background.set(0x161732).lerp(new T.Color(0xa74554),outside?.26+.418*dawn:0)
 rosy.material.opacity=.43+.43*dawn;glint.material.opacity=.53+.42*sin(t*7)
 specks.position.z=sin(t*.5)*.26
 boy.eyes[0].pupil.visible=true;priest.h.position.y=0;heart.visible=false;wax.forEach(p=>p.visible=true)
 halos.forEach((o,j)=>{o.visible=j<6||j>=8;o.material.opacity=j<2?.72:j<4?.42:.57})
 for(let {iris} of boy.eyes)iris.material.emissive.set(memory?0:0xec9900)
 for(let i=0;i<4;i++)if(memory)halos[i].visible=false
 swing.rotation.y=rope.rotation.y=0;tail.visible=false;tufts[0].scale.setScalar(1)
 const shot=(i,w,opt={},az=0,el=0,z=2.94,x=0)=>{
  let a=show(i,0,0,0,{turn:(i===0||i===1)&&!memory,...opt})
  view(x,-.388,z,w,az,el);return a
 }
 function stairs(){
  at(doorstep);floor.visible=markings.visible=false;unit.visible=true
  at(glyph,-1.135,-.093,4.46)
  fire.position.set(-1.7,-1.68,2.47);fire.intensity=11
 }
 function mob(){
  let prev=clock
  for(let j=0;j<5;j++){
   clock=Math.min(t,79.13)+.54*j
   show(4+j,(j%2?1:-1)*(1.41+.78*Math.floor(j/2)),1.72+.52*j,0,{grin:.74,crawl:true,tilt:.07*j},.78)
  }
  clock=prev
 }
 function raised(a,j,u,z=2.2){
  let d=2*j-1
  a.arms[j](V(d*(.54+.36*u),-.24-.69*u,1.16+(z-1.16)*u),V(d*(.65+.203*u),-.13-.22*u,1.68+.22*u),1.62*u)
 }
 function bracelet(x,y,z,k=1,mom=false){
  at(band,x,y,z).scale.setScalar(k);motherGrip.visible=mom;fist.visible=!mom
 }
 function gripTo(a,j,q){
  let m=a.body.worldToLocal(band.localToWorld(V(.26,.036,0)))
  a.arms[j](m,q);a.palms[j].visible=false
 }
 function priestReach(v){
  priest.arms[0](V(-.5-.24*v,-.31-.62*v,1.25+1.164*v),V(-.69-.11*v,-.07-.25*v,1.65+.115*v),2.78*v)
 }
 const beat=heartbeat.reduce((m,a)=>m+(t>=a?Math.exp(-12*(t-a)):0)+(t>=a+.18?.55*Math.exp(-16*(t-a-.18)):0),0)
 if(t<0){
  clock=4
  show(1,-.641,.486,.476,{turn:true,fear:.98,yaw:.233,up:-.617,gaze:.801,tilt:-.091,drop:.693})
  show(3,.638,.502,.476,{fear:.9,yaw:-.279,gaze:-.832,up:-.58,tilt:.065})
  show(0,0,-.689,-.83,{turn:true,fear:1,pitch:-.044,up:.121},1.064)
  bracelet(-.211,-1.369,1.544,1.32)
  gripTo(boy,1,V(.554,-.317,1.54))
  at(glyph,0,.044,4.806);glyph.scale.setScalar(.94)
  fire.position.set(.261,-2.54,2.534);fire.intensity=5.7
  rim.color.set(0xffa85b);rim.intensity=4.87
  view(0,-.41,2.798,2.142,0,.067)
 }else if(t<.88){
  let v=e(.06,.46),q=Math.max(0,t-.07)
  at(glyph,0,0,4.15);swing.rotation.y=.108*cos(q*15)*Math.exp(-4*q);rope.rotation.y=-.18*sin(q*17)*Math.exp(-q*4)
  tail.visible=true;tail.position.set(.18*v,0,-.83-Math.min(1.37,6.7*q*q));tail.rotation.y=-.54*v
  tufts.forEach(p=>p.scale.setScalar(.19+.81*e(0,.14)))
  view(.01,0,2.94-.23*v,.48+.28*v,.074-.318*v,-.12);fire.position.set(-1,-1,3)
 }else if(t<3.25){
  let u=e(.88,3.25)
  shot(0,.724+.73*u,{fear:1,gaze:.95*e(1.69,1.96),yaw:.428*e(1.91,2.55),pitch:.067*u,up:-.42*u},.006+.247*u,.016,3.016-.281*u)
  key.intensity=.47+1.48*u;fire.intensity=.31+2.45*u+beat*2
 }else if(t<5.17){
  let u=e(3.25,4.27)
  shot(0,1.816-.609*u,{fear:1,up:-.89+.85*e(4.53,4.86),pitch:.32-.33*e(4.48,5.21),gaze:.85*e(4.58,4.79)},-.33+.21*u,.189,2.46-.16*u)
  boy.arms[1](V(.507-.504*u,-.494,1.48+.444*u),V(.794,-.174,1.55),1.14+1.87*u);boy.palms[1].rotation.y=-.52
 }else if(t<7.77){
  let u=e(5.17,7.81)
  shot(3,1.89-.95*u-.033*beat,{fear:.85,yaw:-.38+.09*u,up:-.51,pitch:.156,blink:e(5.41,5.57)-e(5.57,5.76)},-.247+.371*u,.061,2.657-.664*u,.121*u)
  heart.visible=true;heart.material.opacity=.17+beat*.8;heart.scale.setScalar(.86+.41*beat)
  fire.color.set(0xff401e);fire.intensity=3+beat*6
 }else if(t<10.72){
  let u=e(7.77,10.72)
  shot(0,1.267-.557*u,{fear:.59+.4*u,talk:.52*u,yaw:.356-.291*u,up:-.47+.39*u,gaze:.79-.81*u,pitch:.205-.192*u,tilt:.142*sin(u*PI)},.219-.28*u,.021,2.921-.109*u)
  fire.color.set(0xff5725);fire.intensity=2.69+beat*4
 }else if(t<13.1){
  let u=e(10.72,12.13)
  shot(0,1.096+.955*u,{talk:say,fear:1,yaw:.548*u+.084*sin(t*10),gaze:.91,up:.27,tilt:-.13*u},.278,.026,2.881-.287*u)
  boy.arms[1](V(.47+.22*u,-.47-.44*u,1.73+.79*u),V(.67,-.35,1.83),2.61+.36*u)
 }else if(t<15.85||t>=20.41&&t<22.45){
  let late=t>20,u=late?1:e(13.17,15.41),v=e(21.09,21.49),q=e(20.61,21.14)
  show(0,-.586,0,0,{turn:true,fear:1,yaw:.51+.23*u-.88*v,pitch:.123,up:-.66,gaze:.84-.88*v},.911)
  show(3,.69,.18,0,{fear:.84,yaw:-.466,up:-.57,pitch:.15})
  priestReach(u-.81*v)
  boy.arms[1](V(.54+.33*v,-.372-.496*q,1.237+1.24*q-.39*v),V(.641,-.28,1.722),.62+2.44*q)
  let wrist=boy.palms[1].localToWorld(V(0,0,-.095))
  bracelet(...wrist.toArray(),.881)
  fist.visible=false;band.quaternion.copy(boy.palms[1].getWorldQuaternion(new T.Quaternion()));band.rotateX(PI/2)
  view(.018,-.476,2.565-.152*u,2.635-.98*u+.964*v,.28-.52*u+.14*v,.073+.08*u)
 }else if(t<18.38){
  let u=e(15.85,18.38)
  shot(3,1.514-.45*u,{fear:.92,talk:say,pitch:.139-.084*u,yaw:-.398+.086*u,up:-.49,drop:.04+.52*u},-.347+.201*u,.022,2.721+.161*u)
  priestReach(1)
 }else if(t<20.41){
  let u=e(18.38,20.41)
  shot(3,1.105-.24*u,{fear:1,talk:say,yaw:-.34,up:-.89+.45*u,pitch:.12+.19*sin(u*PI)},-.36+.213*u,-.106)
  priestReach(1)
 }else if(t<26.01){
  stairs()
  let u=e(22.45,26.08),step=u*4,scale=.813
  show(3,.68,1.41,0,{fear:1,yaw:-.311,up:-.78,pitch:.19},.89);priestReach(1)
  show(0,-.15,.07-.46*step,-.214*step,{turn:true,fear:1,pitch:.241,yaw:.226*wave},scale)
  // Plant each foot for one tread before lifting it over the next edge.
  for(let j=0;j<2;j++){
   let i=Math.floor((step+j)/2)*2-j,f=ease(step-i)
   let contact=Math.max(0,Math.min(4,i-1+2*f)),dz=.214*(step-contact)/scale,dy=.46*(step-contact)/scale
   let lift=.21*sin(PI*f)
   let tread=Math.round(contact)
   at(pads[j],-.15+(2*j-1)*.24*scale,-.46*tread,-.214*tread).scale.set(.183,.174,.012)
   boy.legs[j](V((2*j-1)*.24,dy*.55-.17-lift,.63+.54*dz+lift),V((2*j-1)*.24,dy,.112+dz+lift))
  }
  bracelet(-.15+.421*scale,.07-.46*step-.44,1.18-.214*step,scale);gripTo(boy,1,V(.688,-.15,1.72))
  view(-.03,-.32-1.33*u,1.66-.974*u,4.53-1.66*u,-.32+.571*u,.106+.164*u)
 }else if(t<28.64){
  let u=e(26.01,28.64)
  mob();show(1,0,0,0,{turn:true,fear:.9,up:.64,pitch:-.16,tilt:.091})
  for(let j=0;j<2;j++)raised(ma,j,.43+.57*u)
  show(2,.857,1.247,0,{grin:.83,yaw:-.33})
  view(0,-.287,1.83+.59*u,4.238-1.66*u,-.279+.388*u,.37-.22*u)
 }else if(t<31.28){
  let u=e(28.64,31.29)
  show(1,-.448,-.29,0,{turn:true,up:.47,pitch:-.13,fear:.92,yaw:.06+.137*u})
  show(2,.64,.776-.476*u,0,{grin:.4+.6*u,yaw:-.373+.237*u,tilt:-.19+.11*u})
  view(.028+.574*u,-.15,2.672+.28*u,2.62-1.499*u,.474-.336*u,.038)
 }else if(t<36.77){
  let u=e(31.28,33.73),v=e(33.73,36.77)
  shot(2,t<33.73?1.81-.703*u:1.184-.481*v,{grin:.91-.327*say,talk:say,yaw:-.446+.481*u,tilt:.189-.339*v,up:.39-.48*v,pitch:-.098+.136*v},t<33.73?-.57+.29*u:.233-.29*v,-.076,2.74+.171*u-.124*v)
  fire.color.set(0xff5124);fire.intensity=2.1+2.69*v
 }else if(t<40.29){
  stairs()
  let u=e(36.77,39.12),v=e(39.61,40.29)
  show(0,0,-1.84,-.856,{turn:true,fear:1,pitch:.176})
  bracelet(.401,-2.231,.38);gripTo(boy,1,V(.678,-.106,1.77))
  boy.legs[0](V(-.24,-.18-.247*u,.66+.16*u),V(-.24,-.49*u,.106+.31*u-.197*v))
  view(-.11,-2.156,-.467+.13*u,1.82-.667*u+.174*v,-1.296+.247*u,.156-.18*u)
  fire.position.set(-1.53,-3.06,.15);fire.intensity=3.672
 }else if(t<41.82){
  let u=e(40.29,40.91)
  shot(1,2.281-1.039*u,{fear:1,talk:say,up:.64,pitch:-.175,tilt:.14-.176*u},.191-.13*u,.203,2.581+.247*u)
  ma.arms[0](V(-.356,-.537-.487*u,1.877+.616*u),V(-.756,-.431,1.926),2.854)
 }else if(t<44.14){
  let u=e(41.82,44.15)
  shot(0,1.704-.753*u,{fear:1,talk:say,yaw:.328-.274*u,gaze:.67-.711*u,up:-.54,pitch:.214,tilt:-.186*u},-.182+.212*u,-.181,2.776+.142*u)
 }else if(t<49.05){
  let u=e(44.14,46.17),v=e(47.14,49.05)
  shot(1,t<47.14?2.346-.663*u:1.351-.361*v,{fear:1,talk:t>47.14?say:0,up:.581-.521*u+.481*v,pitch:-.177+.21*u-.158*v,yaw:-.131+.25*u,tilt:.124*u},-.314+.455*u-.2*v,.16,2.443+.357*u+.111*v,.144*u-.139*v)
  at(stop,.372,-.57-.384*u,1.473+.821*u);stop.rotation.x=.12+.48*u
  stop.rotation.y=-.58*u
  ma.arms[1](ma.body.worldToLocal(stop.localToWorld(V(0,0,-.062))),V(.729,-.391,1.799))
  ma.palms[1].visible=false
 }else if(t<51.02){
  let u=e(49.05,51.03)
  bracelet(0,-.551,1.612+.129*u)
  band.rotation.set(-.19+.34*u,.15-.21*u,.55-.78*u)
  let wrist=band.localToWorld(V(.273,.061,0))
  at(wristEnd,...wrist.toArray()).scale.set(.099,.1,.102)
  at(hands[0],...wrist.toArray());hands[0].children.slice(0,-1).forEach(x=>x.visible=false)
  hands[0].rotation.y=-2.62;hands[0].position.z-=.079
  view(.076,-.55,1.649+.1*u,.919-.372*u,.132-.491*u,.173)
  fire.position.set(-.51,-1.63,2);fire.intensity=2.3
 }
 else if(t<53.2){
  let u=e(51.02,53.2)
  show(0,-.332,-.29,0,{fear:1-.23*u,blink:e(51.38,51.52)-e(51.66,51.87),yaw:.63*u,up:.87*u,pitch:-.27*u},.599)
  show(1,.29,.18,-.382,{fear:.45,yaw:-.36,up:-.81,pitch:.319,tilt:-.126})
  ma.arms[0](V(-1.041,-.367,1.791),V(-.982,-.118,1.64),1.49)
  view(-.175,-.387,1.996+.119*u,1.438+.476*u,.192-.374*u,.12)
  fire.color.set(0xffc473);fire.intensity=5.4
 }else if(t<59.8){
  const u=e(53.2,56.06),v=e(56.06,59.32)
  let tap=0,kick=0
  for(let a of plateHits){
   tap+=e(a-.266,a)-e(a,a+.36)
   if(t>=a)kick+=sin((t-a)*56)*Math.exp(-13*(t-a))*(a>58?1:.53)
  }
  const up=e(57.84,58.83)-e(58.83,59.25)
  const z=.503+.161*up-.302*tap
  at(dish,0,0,.009);dish.rotation.y=.023*kick
  bracelet(.038,0,z,1,true)
  let w=band.localToWorld(V(.249,.035,0))
  at(hands[1],...w.toArray());hands[1].children.slice(0,-1).forEach(x=>x.visible=false)
  hands[1].rotation.y=-2.08;hands[1].position.x-=.098;hands[1].position.z-=.064
  at(sleeve,...hands[1].localToWorld(V(0,.017,-.241)).toArray());sleeve.rotation.y=-2.08
  at(flash,.038,-.042,.042).scale.setScalar(.33);flash.material.opacity=tap**11
  fire.position.set(-.377,-.42,1.31);fire.color.set(0xffcc81);fire.intensity=1.8
  view(.019,0,.372-.112*u+.062*up,t<56.06?1.47-.786*u:1.159-.347*v,-.216+.49*u-.432*v,.973-.61*u+.192*v)
 }else if(t<61.04){
  let u=e(59.8,61.04)
  shot(0,1.072+.694*u,{fear:.91,yaw:-1.14*u,gaze:-.95*e(59.8,60.01),up:.87*u,pitch:.17-.505*u},-.18-.43*u,-.112,2.89)
  boy.g.rotation.z=-.63*u;halos[0].material.opacity*=1-e(60.06,60.47);boy.eyes[0].pupil.visible=t<60.53;halos[1].material.opacity*=1-e(60.64,60.99)
 }else if(t<62.33){
  stairs();let u=e(61.04,62.33)
  view(-1.135,-.093,3.567+.381*u,2.732-1.622*u,.331-.163*u,-.562+.281*u)
  fire.position.set(-1.6,-1.19,3.39);fire.intensity=6
 }else if(t<65.23){
  let u=e(62.33,65.23)
  shot(0,1.747-.697*u,{fear:.81+.19*u,talk:say,up:-.51,yaw:-.337+.356*u,pitch:.145,tilt:.16*sin(t*7)*(1-u)},-.285+.34*u,-.093,2.583+.315*u)
  bracelet(.086,-.68,2.147+.162*u,.864);gripTo(boy,1,V(.731,-.236,1.698))
 }else if(t<68.34){
  let u=e(65.23,66.69),v=e(66.69,68.34)
  show(2,.79,1.37-.39*u,0,{grin:.91-.591*u,yaw:-.51,up:.42-.78*u,tilt:.189*u})
  show(1,-.14,0,0,{turn:true,fear:1,talk:say,pitch:-.12-.082*u,up:.57,tilt:.132-.198*v,drop:.03+.75*v})
  raised(ma,0,u,2.86)
  view(.103-.275*u,-.266,2.48+.426*u,2.651-1.247*u-.431*v,.252-.434*u+.173*v,.132)
 }else if(t<70.74){
  stairs()
  let u=e(68.34,70.74)
  show(3,.289,1.432,0,{fear:.78,pitch:.263,yaw:-.22})
  raised(priest,0,.94,1.61);raised(priest,1,.92,1.63)
  show(0,-.092,-1.822+2.368*u,-.857+.857*u,{turn:true,run:true,fear:1},.738)
  boy.g.rotation.z=PI-.084
  bracelet(...boy.body.localToWorld(V(.654,-.485,1.868+.216*wave)).toArray(),.744)
  band.rotation.z=PI;gripTo(boy,1,V(.631,.025,1.616))
  view(.076,-.636+1.304*u,.893+1.075*u,3.725-1.572*u,.538-.37*u,.227-.167*u)
 }else if(t<79.62){
  stairs()
  let u=e(70.93,72.97),lift=e(71.28,72.65),weight=sin(PI*u),v=e(73.46,76.81)
  let contact=0,impulse=0,recoil=0
  for(let a of bellHits){
   let dt=t-a,heavy=a>77
   contact+=e(a-(heavy?.351:.207),a)-e(a,a+(heavy?.391:.254))
   if(dt>=0){
    impulse+=(heavy?.216:.051)*sin(dt*9.51)*Math.exp(-dt*3.11)
    recoil+=(heavy?1:.26)*sin(dt*62)*Math.exp(-dt*9)
   }
  }
  const load=e(77.33,78.71)-e(78.71,79.125),braced=e(72.38,73.316)
  let y=-.459+1.409*e(71.97,72.93),z=.016+1.686*lift+.799*e(71.21,72.07)*(1-e(72.31,72.99))
  show(3,.144,.539,0,{fear:.88,up:.72,pitch:-.279,yaw:-.21,tilt:-.088*weight})
  priest.body.position.z-=.306*weight+.094*lift
  priest.h.position.y=-.163*lift
  priest.h.rotation.x+=.316*lift
  show(0,.156,y,z,{turn:true,fear:.86,up:.24-.72*braced,yaw:-.536-.203*load,pitch:-.17+.373*braced,talk:.36*load},.777)
  boy.body.rotation.y=-.046*braced+.082*load-.047*contact
  for(let j=0;j<2;j++){
   const dir=2*j-1
   const knee=V(dir*(.26+.581*lift),-.082-.717*lift,.634+.243*lift),foot=V(dir*(.251+.55*lift),-.006-.883*lift,.103+.109*lift)
   boy.legs[j](knee,foot)
   const grip=priest.body.worldToLocal(boy.g.localToWorld(knee.clone().lerp(foot,.36)))
   grip.z+=.59*(1-lift);grip.x+=dir*.042*(1-lift)
   at(support[j],...priest.body.localToWorld(grip.clone()).toArray())
   grip.y-=.089;grip.x+=dir*.071;grip.z-=.05
   priest.arms[j](grip,V(dir*(.84+.23*lift),-.151,1.286+.616*lift),2.94);priest.palms[j].visible=false
  }
  shadowmap[0].visible=false
  swing.rotation.y=impulse;rope.rotation.y=-.43*impulse
  // Use the animated rim's world coordinates, including recoil from the previous hit.
  const rimPoint=swing.localToWorld(V(.398,-.015,-.647))
  const scale=.792
  let pos=rimPoint.clone().add(V(.166*scale+(.181+.079*load)*(1-contact),-.112*(1-contact),-.23*(1-contact)+.483*load))
  pos.lerp(V(-.624,y-.427,z+1.269),1-braced)
  bracelet(...pos.toArray(),scale)
  gripTo(boy,0,V(-.997+.084*load,-.74,1.898+.448*load+.19*contact))
  boy.arms[1](V(.91,-.47,1.677+.342*weight),V(.71,-.102,1.617),1.68)
  at(flash,...rimPoint.toArray());flash.material.opacity=contact**17*.77
  fire.position.set(-1.488,-1.411,3.873);fire.intensity=5+6*contact**14
  if(t<73.46)view(.125,.21,1.731+1.476*lift+.33*weight,3.44-.64*u,-.486+.653*u,.128-.292*u)
  else if(t<74.9)view(-.348,.151,3.559+.223*v,2.71-.33*v,-.048+.186*v,.081)
  else if(t<76.81)view(-.588,-.127,3.869,.968-.284*v,.33-.37*v,.173)
  else if(t<78.61)view(-.191,.429,3.934+.073*load,1.826-.372*load,.089+.09*load,.124)
  else view(-.564+.041*recoil,-.118,3.827+.023*recoil,1.42-.568*e(78.61,79.125)+1.96*e(79.125,79.684),.257-.18*e(78.61,79.61),-.039-.27*e(79.12,79.62))
 }else if(t<81.98){
  let u=e(79.62,81.98)
  mob();clock=79.125
  show(1,0,0,0,{turn:true,fear:1,pitch:-.152,up:.659,drop:.59,tilt:-.113})
  raised(ma,0,.91,2.86)
  show(2,.942,1.297,0,{grin:.82,yaw:-.513})
  view(-.03,0,2.193-.694*u,1.87+3.64*u,.375-.693*u,.113+.162*u)
  fire.intensity=7-4*u
 }else if(t<86.03){
  let u=e(81.98,84.9)
  clock=79.125
  shot(1,1.216-.69*u,{fear:1,pitch:-.152,up:.659,drop:.59,tilt:-.113},-.414+.214*u,.163,2.878-.112*u,-.08-.115*u)
  raised(ma,0,.91,2.86)
  fire.position.set(-1.31,-1.98,2.569)
 }else if(t<87.52){
  let u=e(86.04,87.31)
  shot(0,1.237-.414*u,{fear:1,gaze:-.84+1.72*e(86.09,86.38),yaw:-.316+.668*u,pitch:.189,up:-.55},-.183+.41*u,-.07)
 }else if(t<88.42){
  let u=e(87.52,88.42)
  shot(2,.814-.22*u,{grin:.82,talk:.42*(1+sin(t*26)),tilt:-.125},.207-.378*u,-.06,2.813-.124*u)
  fire.color.set(0xff5421)
 }else if(t<91.4){
  let u=e(88.42,90.83)
  show(2,0,0,0,{grin:.772,tilt:.061,yaw:-.088-.148*u})
  let pt=chief.h.localToWorld(V(.49,-.095,-.093))
  view(pt.x-.483*(1-u),pt.y-.241*(1-u),pt.z+.104*(1-u),1.47-1.087*u,.137+.68*u,.066)
  fire.position.set(1.28,-1.23,3.11);fire.intensity=2.76
 }else if(t<93.89){
  let u=e(91.4,93.89)
  shot(2,1.074+.454*u,{grin:.87,gaze:-.99*e(91.45,91.86),pitch:.239*u,yaw:-.657*u,up:-.71*u,tilt:.165*u},.238-.484*u,-.094,2.962-.245*u)
  fire.color.set(0xff6336)
 }else{
  const u=e(93.89,95.98),v=e(96.31,99)
  clock=79.125
  show(1,-.381,0,0,{turn:true,fear:1,pitch:-.152,up:.659,drop:.59,tilt:-.113})
  clock=t
  show(2,.632,.491-.21*u,0,{grin:.87-.31*say,talk:t>96.31?say:0,pitch:.166-.284*v,yaw:-.566+.48*v,up:-.71+1.13*v,gaze:-.54+.591*v,tilt:-.126+.252*v},1.056)
  at(hold,-.192+.457*(1-e(93.89,94.49)),-.487,2.396)
  chief.arms[0](chief.body.worldToLocal(hold.localToWorld(V(.135,.04,0))),V(-.417,-.681,1.845))
  chief.palms[0].visible=false
  if(t<96.31)view(-.085+.169*u,-.4+.201*u,2.404+.349*u,.891+1.671*u,.16+.141*u,.136-.066*u)
  else view(.181+.466*v,-.181,2.766+.281*v,2.373-1.55*v,.161-.31*v,.012-.101*v)
  fire.position.set(.422,-1.673,2.701);fire.color.set(0xff6a3b);fire.intensity=2.81+1.55*v
 }
 post(cam,focus,focus>6?2.4:8.2)
 return r.domElement.toDataURL('image/jpeg',.948)
}
draw(0)

