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
for(let i=0;i<205;i++)O(sets,[(rand()-.5)*22,rand()*16-7,-.01],[.06+rand()*.45,.127,.017],rand()>.5?'38283b':'725363')
const things=G(scene,'Props'),bread=G(things,'Roti')
for(let m of [bread]){prop(m,'plate','cd792c',[0,0,0]);ring(m,0,0,.068,.478,.009,'ffe399')}
O(bread,[0,0,.047],[.409,.398,.032],'f5bf65')
for(let i=0;i<105;i++){let a=rand()*6.28,b=Math.sqrt(rand())*.375,d=.003+rand()**4*.023
 O(bread,[b*cos(a),b*sin(a),.048+.032*Math.sqrt(1-(b/.403)**2)],[d,d*.8,.004],i%3?'9b471d':'64311b')}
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
O(grab,[.043,.053,0],[.117,.063,.132],boy.skin)
for(let i=0;i<4;i++){
 let z=i*.055-.091
 L(grab,[[.059,.064,z],[-.038,.044,z],[-.066,-.025,z],[.005,-.068,z],[.063,-.058,z]],.032,boy.skin)
}
L(grab,[[.123,.013,-.013],[.11,-.047,.081],[.051,-.094,.112],[-.017,-.091,.087]],.041,boy.skin)
const hands=[hand(things,boy.skin),hand(things,ma.skin),hand(things,priest.skin),hand(things,chief.skin)]
for(let a of hands)L(a,[[0,0,-.077],[0,.02,-.387],[0,.08,-1.92]],.112,a.children[0].material.color.getHexString())
const bars=G(things,'Shutters')
for(let i of [-1,1])box(bars,i*.62,0,2.83,.772,.16,2.019,'522633')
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
const baby=G(things,'Bundle')
O(baby,[.025,0,0],[.49,.218,.232],'d89954')
O(baby,[-.29,-.045,.042],[.265,.232,.259],'ffd889')
O(baby,[-.295,-.137,.058],[.199,.189,.206],boy.skin)
O(baby,[-.331,-.132,.205],[.17,.14,.082],'2e1d26')
for(let s of [-1,1]){
 let x=-.298+s*.085
 S(baby,[[x-.049,-.289,.069],[x,-.313,.059],[x+.052,-.295,.078]],.012)
 O(baby,[x,-.297,.009],[.035,.009,.017],'c86544')
}
O(baby,[-.296,-.328,.022],[.029,.015,.021],boy.skin)
O(baby,[-.296,-.314,-.029],[.022,.01,.017],'5f2027')
for(let j=0;j<4;j++){
 let x=-.12+j*.127
 let fold=O(baby,[x,0,-.006],[.132,.237-.013*j,.249-.01*j],j%2?'ac1e37':'bd2738')
 fold.rotation.y=.32
 S(baby,[[x-.082,-.198,-.133],[x,-.241+.013*j,0],[x+.089,-.19,.154]],.012,gold)
}
const pan=G(things,'Paraat')
prop(pan,'paraat','cd792c',[0,0,0]);ring(pan,0,0,.188,.506,.009,'ffe399')
grid(pan,40,88,(i,j)=>{
 let a=j/88*2*PI,r=i/40*.451,x=r*sin(a),y=r*cos(a)
 let hills=Math.min(1,Math.max(0,(r-.12)*9))*(.019*sin(a*4+r*15)+.009*sin(a*7+r*36)+.005*sin(a*9))
 return [x,y,.175-.259*r*r+hills+.003*(rand()-.5)]
},'fff1cd',true)
for(let j=0;j<135;j++){
 const a=j*2.39,d=.264*Math.sqrt(rand()),w=.001+.006*rand()**2
 O(pan,[d*sin(a),d*cos(a),.177-.26*d*d],[w,w,w*.26],j%3?'ffe9bd':'fff3d9')
}
const stains=[]
for(let [x,y] of [[-.047,-.02],[.057,.038],[.04,-.078]]){
 let spot=G(pan,'Stain',[x,y,.178-(x*x+y*y)*.25]);stains.push(spot)
 O(spot,[0,0,0],[.039,.041,.004],'a80a16')
 for(let j=0;j<17;j++)O(spot,[(.028+rand()*.028)*sin(j*2.4),(.031+rand()*.021)*cos(j*2.4),0],[.005+rand()*.012,.009,.003],'a80a16')
}
const bead=G(things,'Drop')
F(bead,[[-.035,.002,.002],[-.029,.017,.017],[-.014,.025,.025],[0,.023,.023],[.044,.002,.002]],'c60924')
O(bead,[-.012,-.021,-.008],[.005,.003,.012],'fffede')
const clasp=G(things,'Priest grip')
O(clasp,[.12,.066,0],[.137,.105,.174],priest.skin)
L(clasp,[[.17,.071,0],[.47,.119,.009],[1.42,.414,.232]],.12,priest.skin)
for(let i=0;i<4;i++){
 let z=.069*i-.102+.006*sin(i*3)
 L(clasp,[[.103,.084,z],[-.032,.12,z],[-.112,.047,z],[-.125,-.041,z],[-.067-.018*sin(i*1.6),-.105,z+.014*cos(i*2)]],.036,priest.skin,[1,1,1,.96,.62])
}
L(clasp,[[.18,.042,.01],[.138,-.076,.091],[.073,-.122,.108],[-.013,-.12,.077]],.048,priest.skin)
for(let i=0;i<4;i++)ring(clasp,.28+i*.026,.083,.004,.123,.013,i%2?'8b3922':gold).rotation.y=PI/2
for(let s of [-1,1]){
 O(bread,[s*.447,-.038,-.04],[.106,.124,.076],ma.skin)
 const fingers=G(bread,'Fingertips',[s*.449,-.065,.062])
 L(fingers,[[.036*s,.045,-.076],[.04*s,.065,.004],[-.009*s,.1,.02],[-.044*s,.125,.021]],.041,ma.skin,[1,1,.86,.29])
}
const glint=halo(jew,[.118,-.111,.023],0xe0f5ff,.21)
const rosy=halo(night,[-1.8,6.38,2.66],0xff601c,9)

const probe=G(things,'Eye touch')
O(probe,[0,0,0],[.132,.086,.143],boy.skin)
for(let i=0;i<3;i++){
 let x=i*.064-.092
 L(probe,[[x,-.025,.042],[x-.012,-.012,.16+.009*i],[x,.081,.178+.009*i],[x,.123,.114]],.038,boy.skin,[1,1,.89,.64])
}
L(probe,[[.081,0,.034],[.105,.009,.167],[.132,.052,.266],[.153,.096,.304],[.158,.113,.312]],.038,boy.skin,[1,.958,.86,.72,.23])
L(probe,[[.073,.018,-.072],[.151,.071,.023],[.144,.126,.087]],.057,boy.skin,[1,.84,.54])
for(let j=0;j<3;j++)ring(hands[1],0,.018,-.116-j*.041,.116,.017,j===1?gold:'108278')
const cuff=jew.clone();things.add(cuff)
const bglights=G(inside,'Oil lamps')
for(let i of [-1,1])for(let j=0;j<4;j++){
 let p=flame.clone();bglights.add(p);p.position.set(i*(1.01+j*.15),2.1,.12+j*.023);halo(p,[0,0,.061],0xff8c37,.54)
}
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
 let a=A[i];at(a.g,x,y,z).scale.setScalar(size);a.pose(clock,opt);at(shadowmap[i],x,y,.004).scale.set(.836*size,.68*size,.016);return a
}
let clock
window.draw=t=>{
 clock=t;pool.children.forEach(a=>a.visible=false);things.children.forEach(a=>a.visible=false)
 shadowmap.forEach(a=>a.visible=false);inside.visible=true;night.visible=false;unit.visible=false;rope.rotation.y=0;swing.rotation.y=0;flame.visible=true
 fire.position.set(-1,-2,2);fire.intensity=4;key.intensity=2.5;sky.intensity=1.26;rim.intensity=2.51
 halos.forEach((o,j)=>o.visible=(j>=4&&j<6)||j>=8)
 specks.position.z=Math.sin(t*.39)*.25
 
 let e=(a,b)=>ease((t-a)/(b-a)),wave=sin(t*2.6),vib=sin(17*t),say=.36+.38*Math.abs(vib)+.23*sin(t*23),worry=.77+.17*wave

 floor.visible=grab.visible=true;

 const outside=t<1.49||t>=3.7&&t<6.9||t>=11.05&&t<12.65||t>=24.34&&t<37.18||t>=41.93&&t<43.89||t>=54.93&&t<57.86||t>=70.98&&t<78.27||t>=88.8&&t<89.79
 const dawn=e(64,93)
 night.visible=outside;inside.visible=!outside;floor.material.color.set(outside?'#34304a':'#513341')
 sky.intensity=outside?1.67:1.05;key.intensity=outside?1.15:2.26;key.color.set(outside?0x9cbaff:0xffc58a)
 fire.color.set(outside?0xb9dcff:0xff8426);rim.intensity=outside?4.1:2.74
 fire.intensity=(outside?2.38:4.4)+.28*sin(t*23)+.137*sin(t*41)
 rosy.material.opacity=outside&&t>64?dawn*.77:0
 scene.background.set(outside?0x101531:0x10132b)
 if(outside&&t>64){scene.background.lerp(new T.Color(0x87485c),dawn);rim.color.set(0xff8957)}
 else rim.color.set(0x87caff)
 glint.material.opacity=.36+.58*(.5+.5*sin(t*7))
 for(let i=0;i<4;i++)halos[i].material.opacity=.67
 for(let {iris} of boy.eyes)iris.material.emissive.set(0)
 function face(i,w,opt={},az=0,el=0,z=2.94,x=0){
  let a=show(i,0,0,0,opt);view(x,-.388,z,w,az,el);return a
 }
 function lit(i,v=1){
  for(let j=2*i;j<2*i+2;j++){halos[j].visible=v>0;halos[j].material.opacity=v}
 }
 function offer(opt={},z=2.13){
  show(1,0,0,0,{turn:true,up:.52,pitch:-.09,...opt});lit(1,.45)
  at(bread,0,-.893,z);bread.rotation.x=.39
  for(let j=0;j<2;j++)ma.arms[j](V((2*j-1)*.433,-.923,z-.051),V((2*j-1)*.64,-.137,1.682),1.97)
  for(let palm of ma.palms)palm.visible=false
 }
 function crowd(){
  for(let j=0;j<4;j++){
   clock=57+j*.85
   show(j+4,(j%2?1:-1)*(1.54+(j>1?.81:0)),1.45+1.4*(j>1),0,{crawl:true,grin:.66,tilt:.05*j},.77)
  }
  clock=t
 }
 function trinket(n,x,y,z,angle){
  let m=at(hands[n],x,y+.069,z-.088);m.rotation.x=-.946; m.rotation.y=.058; m.scale.setScalar(1.21)
  at(jew,x,y+.023,z+.018);jew.rotation.x=.626+.042*sin(3*t);jew.scale.setScalar(.905)
 }
 function bell(){
  const time=t-66.95,snap=84.18,q=Math.min(t,snap)-66.95,dt=Math.max(0,t-snap)
  let force=e(66.94,67.38),sway=sin(PI*q/.93)*force,fade=Math.exp(-dt*2.1)
  at(glyph,-.774,-.668,4.15)
  swing.rotation.y=.107*sin(PI*(time-.11)/.93)*force*fade
  rope.rotation.y=.066*sway*fade-.14*sin(dt*12)*fade
  let release=e(snap,snap+.37)
  tail.position.set(.17*release,0,-.83-Math.min(.91,5.62*dt*dt))
  tail.rotation.y=-.71*release
  for(let tuft of tufts)tuft.scale.setScalar(.005+.37*e(82.06,83.94)+.625*e(84.07,84.26))
  let hand=boy.body.worldToLocal(grab.localToWorld(V(.098,.026,-.034)))
  boy.arms[0](hand,V(-.921+.047*sway,-.397,2.021+.04*sway-.545*release))
  boy.palms[0].visible=false
 }
 function reach(u){
  boy.arms[1](V(.531-.129*u,-.34-.68*u,1.71+.542*u),V(.71,-.361-.16*u,1.549+.329*u),1.28+.77*u)
 }
 function remember(run,transform){
  show(1,0,0,0,transform||{fear:.97,pitch:.124,yaw:-.282+.24*wave,gaze:wave,run})
  at(baby,-.045,-.636,2.01+.037*wave);baby.rotation.y=.357+.044*wave
  ma.body.add(baby)
  let band=ma.body.localToWorld(V(-.424,-.542,1.855));at(cuff,...band.toArray());cuff.rotation.set(1.39,0,.53,'ZXY');cuff.scale.setScalar(.94)
  for(let j=0;j<2;j++)ma.arms[j](V((2*j-1)*.31,-.7,1.821-(2*j-1)*.116),V((2*j-1)*.624,-.204,1.63),2.58)
 }
 if(baby.parent!==things){things.add(baby);baby.visible=false}
 if(t<1.49){
  let u=e(0,1.57);offer({tilt:.072},2.04+.232*u)
  view(0,-.86,2.126+.28*u,.889+.647*u,.182-.146*u,.691-.42*u)
  fire.position.set(-.475,-1.66,2.47);fire.color.set(0xffbb6d);fire.intensity=1.47
 }else if(t<3.7){
  let u=e(1.49,3.7)
  face(0,1.43-.551*u,{fear:.44+.55*u,up:-.88+.977*e(2.55,2.9),pitch:.161-.156*u,gaze:.32-.38*u},-.29+.291*u,.023,2.818+.153*u)
 }else if(t<5.6){
  let u=e(3.7,5.62)
  offer({talk:t<5.32?say:0,tilt:.142-.13*u,fear:.62},2.083+.215*u)
  view(0,-.495,2.55+.275*u,1.799-.641*u,.193-.165*u,.189)
 }else if(t<6.9){
  let u=e(5.6,6.91)
  unit.visible=true;at(doorstep);floor.visible=false
  show(0,-.19,1.37-1.3*u,0,{fear:.85,pitch:.18,run:true},.764)
  show(3,.821,1.83-.733*u,0,{fear:.93,yaw:-.46},.856)
  priest.arms[0](V(-.81,-.76,1.846),V(-.746,-.38,1.63),1.64)
  at(glyph,0,1.188,4.403);grab.visible=false
  view(-.13,0,1.253,4.13-1.45*u,-.284+.15*u,.013);fire.color.set(0xffa067);fire.intensity=16
 }else if(t<9.45){
  let u=e(6.92,7.85),v=e(7.351,7.748),x=-.109+.109*u-.048*v,z=1.44+.14*u+.071*v
  let m=at(hands[0],x,-.49,z);m.rotation.x=.243;m.rotation.y=-.192*v
  at(clasp,x+.615*(1-v),-.447,z-.24)
  view(-.025,-.497,1.282+.169*u,.958-.342*e(6.92,9.46),.115-.34*u,.058)
  fire.position.set(.521,-1.85,2.01);fire.intensity=2.66
 }else if(t<11.05){
  let u=e(9.45,11.09)
  face(3,1.563-.56*u,{fear:.97,talk:say,yaw:-.167,up:-.39,tilt:-.124*u},-.07,-.136,2.84+.095*u)
 }else if(t<12.65){
  let u=e(11.05,12.72);offer({fear:.43},2.06);crowd()
  view(0,-.18,1.734+.391*u,4.339-1.652*u,-.17+.193*u,.31-.161*u)
 }else if(t<16.35){
  let u=e(12.65,16.35)
  face(0,1.71-.662*u,{fear:.81,up:.56-.99*e(15.79,16.23),gaze:.74-.74*e(15.78,16.11),talk:t>13.52?say:0,yaw:.31-.17*u,pitch:-.14+.164*u},.148+.061*u,.084,2.752+.16*u)
 }else if(t<18.02){
  let u=e(16.35,18.05)
  trinket(2,0,-.591,1.74,.97+.17*u)
  view(0,-.598,1.701,.725-.233*u,-.253+.455*u,.88)
  fire.position.set(-.628,-1.415,2.11);fire.intensity=1.431
 }else if(t<19.12){
  show(0,-.598,0,0,{talk:say,up:.6,fear:.83,yaw:.58,gaze:1},.911)
  show(3,.67,.161,0,{fear:.83,up:-.58,yaw:-.474,gaze:-1})
  view(.031,-.24,2.59,2.474-.228*e(18,19.13),.283,.043)
 }else if(t<21.2){
  let u=e(19.12,21.21)
  face(3,1.038-.271*u,{fear:1,yaw:-.146+.15*u,up:-.753,drop:.82*u,blink:.86*(e(19.31,19.58)-e(19.59,19.78)),pitch:.033+.068*u},-.191+.156*u,.068,2.996-.187*u,-.127)
 }else if(t<24.34){
  let u=e(21.2,23.4)
  face(3,1.809-.807*u,{fear:1,up:-.72+u,talk:say*.84,yaw:-.305*u,pitch:.203-.27*u},-.56+.339*u,.058,2.525+.409*u);priest.arms[0](V(-.281,-.673,1.961),V(-.741,-.268,1.602),PI-.995)
  at(jew,-.279,-.733,2.041);jew.rotation.x=PI/2-.995;jew.scale.setScalar(.89)
 }else if(t<27.37){
  let u=e(24.34,27.41)
  for(let j=0;j<5;j++){
   clock=t+.308*j
   show(4+j,(j%2?1:-1)*Math.ceil(j/2)*1.343,3.13-3.691*u+j*.879,0,{crawl:true,grin:1,tilt:.092*wave},.921)
  }
  view(0,-1.137,1.001+.203*u,4.432-2.19*u,.267-.47*u,.106-.121*u)
  fire.position.set(-1.37,-3.6,1.112);fire.color.set(0xff6124);fire.intensity=10
 }else if(t<30.12){
  let u=e(27.37,30.2);remember(true)
  for(let j=0;j<2;j++)show(4+j,(j?1:-1)*1.481,4.1-1.843*u,0,{crawl:true,grin:.87},.89)
  view(-.145,-.697,2.061+.295*u,3.062-1.419*u,.407-.672*u,.114)
  fire.color.set(0xff9d53);fire.intensity=6
 }else if(t<32.47){
  let u=e(30.12,32.5);remember(false)
  view(-.184,-.697,2.012+.473*u,.952+.634*u,-.198+.347*u,.237-.149*u)
  fire.position.set(-.241,-1.612,2.523);fire.color.set(0xffb158);fire.intensity=1.664
 }else if(t<35.27){
  let u=e(32.47,35.3),v=e(33.7,34.01)
  remember(false,{turn:v>.54,fear:1,tilt:-.161+.213*u,yaw:.32-.31*u,up:-.76+.96*u,talk:.71*sin(PI*u)});view(0,-.401,2.513+.471*u,1.876-1.062*u,-.21+.216*u,-.035)
  show(2,-.716,.945,0,{grin:1,tilt:-.27,yaw:.375})
  fire.color.set(0xff2515);fire.intensity=2+13*v;lit(1,v)
 }else if(t<37.18){
  let u=e(35.27,37.18);at(jew,0,0,.034+.158*(1-e(35.27,35.69)));jew.rotation.x=.25*(1-u)*sin(14*t)
  view(0,0,.09,.619+.924*u,.83-.71*u,.58+.77*u);fire.position.set(.61,-.38,1);fire.intensity=1.7
 }else if(t<38.28){
  face(3,1.227-.209*e(37.18,38.29),{fear:1,talk:say*.64,up:-.6,pitch:.11},-.244,.012)
 }else if(t<39.97){
  let u=e(38.28,40);trinket(0,.024*vib,-.601,1.7+.021*sin(23*t),1.14+.127*wave)
  view(0,-.59,1.64,.786-.254*u,.341-.478*u,.9)
 }else if(t<41.93){
  let u=e(39.96,41.94);face(0,1.399-.662*u,{fear:1,gaze:-.86+.83*e(40.16,40.49),up:-.91+.93*u,pitch:.22-.24*u,talk:.22*u},-.165+.19*u,.044,2.855+.134*u)

 }else if(t<43.89){
  let u=e(41.93,43.91)
  offer({fear:1,tilt:.16-.145*u},1.896)
  view(0,-.404,2.905,1.535-.456*u,-.224+.26*u,.122)
  fire.color.set(0xffaf72);fire.intensity=4
 }else if(t<45.66){
  let u=e(43.89,45.66)
  face(3,1.483-.322*u,{fear:.76,yaw:-.44+.277*u,up:-.24,pitch:.151*u,blink:e(44.58,44.75)-e(44.83,45.02)},-.159,.042,2.858)
 }else if(t<48.02){
  let u=e(45.67,48.03)
  show(1,.167,.33,0,{fear:.63,yaw:-.42*u,up:-.42,pitch:.18})
  show(0,-.549,-.47,0,{gaze:.89,yaw:.584,fear:.42,blink:e(46.19,46.31)-e(46.31,46.46)},.76)
  ma.arms[0](V(-.556,-.921,1.725),V(-.79,-.42,1.767),1.39)
  view(-.289,-.296,2.364,2.216-.421*u,-.22+.087*u,.13)
 }else if(t<50.42){
  let u=e(48.11,50.44)
  show(1,0,.088,0,{fear:.58,yaw:.371-.38*u,up:-.81,pitch:.213*u})
  at(bars,0,-.683,0);bars.children.forEach((b,j)=>b.position.x=(j*2-1)*(.94-.521*u))
  view(0,-.51,2.864,1.613-.497*u,.144-.141*u,.041)
  fire.intensity=3*(1-u)+.57
 }else if(t<54.93){
  let u=e(50.42,54.89)
  at(pan,0,0,.01)
  const land=[52.38,53.32,54.08]
  let j=t<52.72?0:t<53.61?1:2
  let d=t-land[j],fall=Math.max(0,Math.min(1,1+d/.439))
  let [x,y]=stains[j].position.toArray(),z=.185+.543*(1-fall*fall)
  let h=at(hands[1],x+.039,y-.008,1.029+.039*sin(4*t)*(1-fall));h.rotation.x=PI;h.position.x-=.765*e(54.04,54.46)
  at(bead,x,y,z);bead.scale.setScalar(e(land[j]-1.14,land[j]-.42)*(1-e(land[j],land[j]+.039)))
  stains.forEach((spot,k)=>spot.scale.setScalar(.001+e(land[k],land[k]+.24)))
  let tilt=e(50.52,52.81),look=e(53.33,54.94)
  view(-.033+.049*u,-.01,.534-.352*tilt,1.15-.51*tilt+.32*look,-.241+.422*u,.22+.35*tilt+.757*look)
  fire.position.set(-.577,-.663,1.328);fire.intensity=1.924
 }else if(t<57.86){
  let u=e(54.93,57.86)
  show(0,-.386,0,0,{fear:.91,gaze:-.86+1.68*e(55.99,56.37),pitch:.109},.872)
  show(2,.526,.248,0,{grin:.52-.44*u,yaw:-.79+.776*e(56,57.62),tilt:-.141,pitch:.31})
  show(5,-1.193,1.73,0,{grin:.73,yaw:.19})
  view(-.16,-.32,2.689,2.626-.984*u,.248-.483*u,.064)
  fire.color.set(0xf99e59);fire.intensity=3.981
 }else if(t<59.22){
  let u=e(57.85,59.23)
  at(bread,0,0,.041);view(0,0,.128,1.116-.58*u,-.1+.28*u,1.47)
  fire.position.set(-.613,-.926,1.179);fire.intensity=2.12
 }else if(t<63.96){
  let u=e(59.22,61.94),touch=e(60.68,61.74),release=e(62.82,63.84),v=touch-release
  face(0,1.458-.637*u+.081*release,{fear:1,up:-.91+.99*e(59.83,60.57),gaze:-.72+.762*e(60.64,61.2),pitch:.098*(1-u),talk:.271*v},.266-.479*u,.041,2.78+.209*u,-.102*u)
  let p=boy.body.worldToLocal(boy.h.localToWorld(V(-.58+.158*v,-.763+.182*v,-.861+.482*v)))
  boy.arms[0](p,V(-.77,-.416,1.733+.553*v),2.774+.536*v)
  boy.palms[0].visible=false
  at(probe,...boy.body.localToWorld(p).toArray());probe.quaternion.copy(boy.h.getWorldQuaternion(new T.Quaternion()));probe.rotation.y=.041*vib*v
  fire.position.set(.467,-1.69,2.929);fire.intensity=1.95+.463*vib
 }else if(t<66.58){
  let u=e(63.96,65.49)
  face(3,1.672-.68*u,{talk:t>64.94?say:0,fear:.79+.21*u,up:.84*e(64.08,64.61)-.929*e(65.22,65.56),yaw:-.36+.29*u,pitch:-.231+.277*u},-.293+.224*u,-.093,2.694+.215*u)
  priest.arms[0](V(-.69,-.54,2.44+.51*u),V(-.773,-.215,1.95+.42*u),2.926)
 }else if(t<69.11){
  let u=e(66.59,69.11)
  show(0,0,0,0,{fear:1,up:.61,yaw:-.23,pitch:-.114})
  bell()
  view(-.718,-.659,2.654+.84*u,1.834-.717*u,-.259+.059*u,-.247)
  fire.position.set(-1.661,-1.843,3.149);fire.intensity=4.91
 }else if(t<70.98){
  let u=e(69.11,70.99)
  face(3,1.301-.415*u,{talk:t<70.76?say:0,fear:1,yaw:-.12,tilt:.16-.255*u},-.15,-.021,2.916)
 }else if(t<73.12){
  let u=e(70.98,73.17)
  offer({fear:1,drop:.046+.909*u,tilt:-.096+.151*u},1.913)
  view(-.11,-.413,2.996-.319*u,.954+.121*u,-.24+.189*u,.101)
  fire.color.set(0xff8646);fire.intensity=3.02
 }else if(t<76.38){
  let u=e(73.12,76.39)
  offer({fear:1,talk:say,tilt:.144-.26*u},1.877+.274*u);crowd()
  view(0,-.503,2.153+.577*u,3.618-2.247*u,-.246+.421*u,.29-.168*u)
 }else if(t<78.27){
  let u=e(76.38,78.29)
  offer({fear:1,talk:t<77.96?say:0,tilt:.121*u,drop:.04+.721*u},2.118+.183*u)
  view(-.017,-.514,2.643+.219*u,1.46-.44*u,.04-.162*u,.174)
  fire.color.set(0xffac6d);fire.intensity=4.43
 }else if(t<81.95){
  let u=e(78.27,81.95),v=e(79.45,81.53)
  show(0,0,0,0,{fear:1,gaze:-.922+1.55*e(79.15,79.61),yaw:-.374+.648*v,up:.57-1.02*v,pitch:-.19+.407*v})
  bell();reach(v)
  view(-.452+.48*u,-.597,2.732-.155*u,1.671+1.02*sin(PI*u)-.112*u,.173-.271*u,.088+.265*u)
 }else if(t<83.22){
  let u=e(81.95,83.26)
  show(0,0,0,0,{fear:1,gaze:-1,up:.51,yaw:.15-.594*u,pitch:.073-.24*u});bell();reach(1)
  view(-.253,-.403,2.943,1.403-.201*u,-.185,.052)
 }else if(t<86.86){
  let u=e(83.22,84.08),v=e(84.36,86.67),shake=Math.max(0,t-84.18)
  show(0,0,0,0,{fear:1,up:.22-1.15*v,yaw:-.41+.32*v,gaze:-.53-.228*v,pitch:-.101+.414*v,talk:.37*v})
  boy.body.rotation.y=-.113*e(84.18,84.54)+.089*e(84.54,86.25);bell();reach(1-v)
  const anchor=rope.localToWorld(V(0,0,-.83))
  view(anchor.x+.19*v+.038*sin(shake*73)*Math.exp(-shake*8),-.65,anchor.z-.12-.524*v,.94-.481*u+1.223*v+.151*e(84.18,84.35),.094-.381*v,.014+.17*v)
  fire.position.set(-1.278,-1.897,3.18);fire.intensity=3.68
 }else if(t<88.8){
  let u=e(86.86,88.8)
  face(0,1.427-.455*u,{gaze:.91-1.73*e(87.73,88.06),yaw:.181-.317*u,fear:1,up:-.758+.837*u,pitch:.211-.28*u,talk:.176},-.141+.246*u,.042,2.84+.102*u)
 }else if(t<89.79){
  offer({fear:1,drop:e(88.8,89.81)*.68},2.15)
  view(0,-.452,2.801,1.43-.326*e(88.8,89.8),-.073,.168)
 }else if(t<90.65){
  face(3,1.389-.314*e(89.79,90.65),{up:-.29,fear:1,yaw:-.227},-.11,-.073)
 }else{
  let u=e(90.65,91.97),v=e(91.02,91.39)
  face(0,1.118-.394*u,{fear:1,yaw:.037*(1-u),turn:v>.48},.067-.065*u,.012,2.973+.042*u)
  lit(0,v*(.82+.18*wave))
  for(let {iris,sclera} of boy.eyes){
   sclera.material.color.set(0xfff1d3).lerp(new T.Color(0x100918),v)
   iris.material.emissive.set(0xffb400).multiplyScalar(v)
  }
  fire.intensity=4.3-3.984*v;key.intensity=2.22-1.81*v

 }
 post(cam,focus,focus>6?2.4:8.2)
 return r.domElement.toDataURL('image/jpeg',.948)
}
draw(0)
