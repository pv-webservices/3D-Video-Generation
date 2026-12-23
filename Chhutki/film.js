import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {woman,newborn,tooth,palette} from './cast.js'
import {palm} from './hands.js'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold,cream} from './forms.js'
import {light,shade,halo} from './light.js'
import {grade} from './grade.js'
const reel=!!location.search, clock=await (await fetch('work/'+(reel?'reel':'film')+'.json')).json()
window.duration=clock.total
const scene=new T.Scene(),cam=new T.PerspectiveCamera(36,9/16,.02,120)
cam.up.set(0,0,1);scene.background=new T.Color(0x162348)
scene.fog=new T.FogExp2(0x432443,.133)
const r=new T.WebGLRenderer({preserveDrawingBuffer:true})
r.setSize(720,1280);document.body.append(r.domElement);r.domElement.style.height='100vh';r.domElement.style.width='auto'
const post=grade(r,scene,true),{sky,key,rim,fire}=light(scene,r)
const mesh=await new GLTFLoader().loadAsync('work/objects.glb'),props={}
mesh.scene.updateMatrixWorld()
mesh.scene.traverse(o=>{if(o.isMesh)props[o.name]=o.geometry.clone().applyMatrix4(o.matrixWorld).rotateX(PI/2)})
const box=(g,x,y,z,a,b,d,c)=>M(g,new T.BoxGeometry(a,b,d),c,[x,y,z])
const room=G(scene,'birth room'),door=G(room,'door',[-.56,1.18,0]),outer=G(scene,'night'),flames=[]
function lamp(g,p){
 const l=G(g,'diya',p)
 M(l,props.lamp,'ca6427')
 O(l,[0,0,.055],[.07,.07,.012],'ff9419')
 const f=G(l,'light',[0,0,.062]);flames.push(f)
 F(f,[[0,.012,.012],[.04,.027,.027],[.12,.001,.001,0,.012]],'fff9b8')
 halo(f,[0,-.03,.055],0xff791f,.63)
}
for(let d of [-1,1]){
 box(room,d*1.54,1.4,1.4,1.86,.18,3.2,'693739')
 for(let i=0;i<16;i++)for(let j=0;j<5;j++)box(room,d*(.79+j*.365+.18*(i%2)),1.29,i*.183,.356,.08,.175,['994836','874134','763439','aa5836'][(19*i+7*j)%4])
 box(room,d*.609,1.19,1.35,.11,.162,2.7,'562437')
 box(room,d*.548,1.142,1.35,.024,.065,2.7,'c36c35')
 lamp(room,[d*.72,.94,1.44]);box(room,d*.72,1,1.397,.244,.33,.076,'48202e')
}
for(let k=0;k<9;k++)box(door,(k+.5)*.124,0,1.33,.121,.077,2.66,k%2?'135068':'183d57')
for(let z of [.15,.95,1.94,2.3]){
 box(door,.56,-.05,z,1.11,.035,.068,'632e26')
 for(let i=0;i<9;i++)O(door,[.062+.124*i,-.074,z],[.012,.009,.012],gold)
}
for(let i=0;i<11;i++){
 const x=(i-5)*.153,z=2.18+.43*x*x
 O(room,[x,1.047,z],[.047,.038,.044],i%2?'e15225':'ffb53d')
 L(room,[[x,1.043,z],[x-.021,1.04,z-.09],[x,1.05,z-.14]],.022,'a52d25',[1,.94,.1])
}
for(let k=0;k<15;k++){
 box(outer,(k-7)*.64,3,1,.62,.8,2.15+.53*sin(k*13.41),'192441')
 for(let z of [1.1,1.62])box(outer,(k-7)*.64,2.58,z,.143,.05,.225,'e18b48')
}
const people=Object.fromEntries(Object.keys(palette).map(id=>[id,woman(scene,id)])),baby=newborn(scene)
const sets=[]
const veilBack=G(people.dai.head,'back of dupatta')
F(veilBack,[[-.444,.198,.068,.119],[-.261,.176,.083,.123],[.04,.158,.099,.123],[.164,.134,.113,.074],[.208,.079,.079,.04],[.212,.001,.001,.029]],'602573',.022)
for(let h of [-.384,-.409])L(veilBack,[[-.169,.153,h+.024],[0,.201,h],[.169,.153,h+.024]],.004,gold)
function set(name){const g=G(scene,name);sets.push(g);return g}
const well=set('well')
for(let i=0;i<4;i++)for(let j=0;j<20;j++){
 const a=(j+i*.5)*PI/10,r=.73
 box(well,r*sin(a),-r*cos(a),i*.18+.09,.23,.21,.174,['536181','645c71','464968','343f5d'][(i+3*j)%4]).rotation.z=a
}
O(well,[0,0,.29],[.707,.707,.014],'0b091b')
box(well,0,0,-.1,13,13,.18,'242b45')
for(let d of [-1,1])box(well,d*.879,0,1,.109,.13,2,'653c37')
box(well,0,0,1.97,2.16,.154,.142,'754433')
L(well,[[0,0,1.97],[.03,.02,.85],[.03,0,.2]],.019,'d7984c')
const candle=set('wax')
F(candle,[[1.1,.042,.042],[1.44,.042,.042],[1.46,.04,.04],[1.45,.001,.001]],'f5c987')
for(let i=-1;i<2;i++)O(candle,[i*.023,-.042+.009*i*i,1.44],[.007,.006,.038-.017*Math.abs(i)],'fff1ba')
L(candle,[[0,0,1.44],[0,0,1.47],[.006,0,1.484]],.003,ink)
const flame=G(candle,'flame',[.005,0,1.474]);flames.push(flame)
F(flame,[[0,.005,.005],[.017,.013,.013],[.064,.001,.001,0,.009]],'fff9b8')
halo(flame,[0,-.018,.029],0xff8c25,.255)
const hands=['noori','dai'].map(id=>{
 const g=set(id+' palm')
 const a=palm(g,palette[id][0],true)
 if(id==="dai")for(let j=0;j<7;j++)if(j%3)a.children.at(-7+j).material=people.dai.g.children.find(o=>o.material).material.clone(),a.children.at(-7+j).material.color.set(0x642570)
 a.rotation.set(0,PI,PI);a.scale.x=-1
 const f=[tooth(g),tooth(g)]
 return {g,f}
})
// close inserts. Index tip at the origin.
function index(skin){
 const g=set('point')
 L(g,[[0,0,0],[.057,.003,0],[.119,.014,-.012],[.247,.04,-.052]],.011,skin,[.83,1.15,1.31,2.3])
 O(g,[0,0,0],[.009,.009,.009],skin)
 O(g,[.013,-.008,.004],[.009,.003,.005],'f7bb8e')
 for(let k=1;k<4;k++)L(g,[[.08,.017,-.026*k],[.064,.008,-.026*k],[.097,0,-.015*k],[.15,.014,-.01*k]],.012,skin)
 return g
}
const finger=index('bb6853'),waxTip=index('eca076'),fang=tooth(waxTip);fang.rotation.y=-.63;fang.position.set(-.009,-.008,.017)
const hold=set('arms')
L(hold,[[-.22,0,1.28],[-.252,-.114,1.131],[-.217,-.269,1.091],[-.144,-.301,1.178]],.053,'d88160')
O(hold,[-.252,-.114,1.131],[.055,.06,.057],'d88160')
L(hold,[[.201,0,1.255],[.26,-.168,1.04],[.162,-.343,1.006],[.08,-.395,1.043]],.054,'d88160')
O(hold,[.26,-.168,1.04],[.054,.056,.056],'d88160')
L(hold,[[.105,-.391,1.057],[.08,-.414,1.094],[.073,-.409,1.132]],.015,'d88160',[1.4,1,.72])
for(let i=0;i<4;i++)O(hold,[.005+i*.008,-.408,1.102-i*.019],[.009,.01,.009],'d88160')
for(let i=0;i<4;i++)L(hold,[[.114,-.383,1.059-i*.019],[.068,-.406,1.085-i*.018],[.005+i*.008,-.408,1.102-i*.019]],.012,'d88160',[1.52,1,.72])
O(hold,[.098,-.385,1.045],[.053,.027,.045],'d88160')
for(let j=0;j<4;j++)M(hold,new T.TorusGeometry(.061,.005,8,38),j%2?gold:'007578',[.157+.008*j,-.347+.007*j,1.008+.002*j]).quaternion.setFromUnitVectors(V(0,0,1),V(.83,.62,-.19).normalize())
const crowd=G(outer,'neighbours')
for(let i=0;i<5;i++){
 const g=G(crowd,'watcher',[(i-2)*.295,1.93+.14*cos(i*4),1.52+.07*sin(i*3.59)])
 const c=['581e42','22457a','264963','422e61','133d57'][i]
 F(g,[[-1.7,.256,.187],[-.53,.154,.135],[-.29,.222,.159],[-.17,.184,.123],[-.11,.123,.105]],c,.022)
 for(let side of [-1,1]){
  L(g,[[side*.099,-.083,.128],[side*.141,-.073,0],[side*.148,-.119,-.178],[side*.198,-.105,-.28],[side*.124,-.1,-.719]],.014,c)
  S(g,[[0,-.117,.156],[side*.125,-.086,.111],[side*.146,-.096,-.104],[side*.18,-.108,-.27]],.0028,'c08e52')
 }
 for(let j=0;j<3;j++)S(g,[[-.134,-.111,-.194-j*.019],[0,-.156,-.236-j*.024],[.141,-.116,-.189-j*.021]],.008,'534361')
 O(g,[0,0,0],[.155,.147,.211],c)
 O(g,[0,-.068,-.01],[.121,.107,.15],'392937')
 for(let d of [-1,1]){
  O(g,[.044*d,-.17,0],[.021,.01,.009],'fff9b8')
  O(g,[.044*d,-.179,0],[.006,.002,.008],ink)
  tooth(g).position.set(d*.02,-.163,-.074)
 }
}
shade(scene)
let time=0
const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x),e=(a,b)=>ease((time-a)/(b-a))
const bump=(t,w)=>Math.exp(-(((time-t)/w)**2))
function reset(t,night=false){
 crowd.position.z=0;crowd.position.y=0;crowd.children.forEach((o,i)=>{o.rotation.z=0;o.position.z=1.52+.07*sin(i*3.59)})
 time=t;crowd.visible=false;veilBack.visible=t>46.79&&t<48.53
 for(let a of Object.values(people))a.root.visible=false
 for(let g of sets)g.visible=false
 room.visible=!night;door.rotation.z=0;outer.visible=true;baby.root.visible=false
 for(let f of flames){f.scale.z=1+.11*sin(t*26);f.rotation.y=.11*sin(t*31)}
 key.color.set(night?0x9ec4ff:0xffc09a);key.intensity=night?1.2:2.2
 fire.position.set(-.67,-.47,1.4);fire.intensity=night?.45:2.32+.12*sin(t*26)
 scene.fog.color.set(night?0x243664:0x6a303a)
}
function act(id,p={},x=0,y=0){
 const a=people[id];a.root.visible=true;a.root.position.set(x,y,0)
 a.pose(time,{blink:Math.pow(Math.max(0,cos(2.04*time+.78*id.length)),145),...p})
}
function infant(x,y,z,tilt=0,open=0,fang=false,jaw=.38,nod=0){
 const b=baby.root;b.visible=true;b.position.set(x,y,z);b.rotation.set(-.03,tilt,0)
 baby.pose(open,fang,jaw,nod)
}
function view(w,x=0,y=-.112,z=1.51,az=0,el=0,roll=0){
 const d=w/.3655
 cam.position.set(x+sin(az)*cos(el)*d,y-cos(az)*cos(el)*d,z+sin(el)*d);cam.lookAt(x,y,z);cam.rotateZ(roll)
 post(cam,d,d>3?3:6.6);return r.domElement.toDataURL('image/jpeg',.956)
}
function demo(t){
 const c=clock.cues.find(q=>t<q.end)||clock.cues.at(-1),s=t-c.start,u=s/(c.end-c.start),id=c.id
 reset(t,['bi','aapa','shadow','girl'].includes(id))
 if(id==='baby'){
  infant(0,0,1.56,-.16+.09*sin(3*s),ease((s-.3)/.51),false,.5+.37*sin(s*6))
  return view(.42-.058*u,0,-.091,1.49,-.11)
 }
 const sign=['ammi','bi','shadow'].includes(id)?-1:1
 act(id,{yaw:sign*(.39-.29*ease(u*1.7)),tilt:.051*sin(s*2),pitch:.044*cos(4*s),
  look:sign*(.54-.54*ease(4*u)),up:-.3+.29*ease(4*u),
  fear:id==='noori'?.79:id==='girl'?.42:.07,warm:['dai','ammi','aapa'].includes(id)?.49:0,
  tear:id==='aapa'?ease((u-.33)*1.66):0,anger:id==='bi'?.82:0,grin:.35*u,
  say:c.lips[Math.round(24*s)]||0})
 return view(.583-.17*ease(u),0,-.116,1.46,-sign*.12*(1-u))
}
function movie(t){
 const night=t>=17.83&&t<21.83||t>=41.53&&t<42.50||t>=53.21&&t<55.23
 reset(t,night);crowd.visible=false
 const say=clock.lips[Math.round(t*24)]||0
 const vo=(a,b)=>t>=a&&t<b?say:0
 const n=(p={})=>act('noori',{fear:.68,look:-.37,yaw:-.17,...p})
 const d=(p={})=>act('dai',{yaw:.16,look:.35,...p})
 const cut=(a,b,w,k=.08,az=0,z=1.516)=>view(w-k*e(a,b),0,-.12,z,az+.066*e(a,b))
 function palmShot(reveal){
  const {g,f}=hands[+reveal]
  g.visible=true;g.position.set(0,0,1.41)
  g.rotation.set(-.2,.17*sin(4*t),-.074)
  for(let i=0;i<2;i++){
   const u=reveal?e(33.65+.135*i,34.17+.135*i):1
   f[i].position.set((i-.5)*.036,-.033, .054+.216*(1-u*u)+.008*bump(34.27+.135*i,.053))
   f[i].rotation.y=(i?-.57:.45)+5.52*(1-u)
  }
  return view(.202-.039*e(reveal?33.45:3.87,reveal?35.2:5.64),0,0,1.45,.046,.067)
 }
 if(t<2.23){
  infant(0,0,1.55,-.19+.09*sin(2*t),e(.82,1.51),false,.26+.7*e(1.15,2.1),-.03)
  return view(.395-.125*e(0,2.26),0,-.105,1.513,.06)
 }
 if(t<3.87){n({pitch:.19,up:-.81,look:.12,yaw:.1,tilt:.09,fear:.96});return cut(2.23,3.87,.489,.118)}
 if(t<5.67)return palmShot(false)
 if(t<7.8){
  act('ammi',{yaw:.09+.22*e(5.83,6.5),look:.64,fear:.47+.36*e(5.73,6.36),say:vo(5.84,7.73),up:.21})
  return cut(5.67,7.78,.503,.133,-.12)
 }
 if(t<9.17){n({say:vo(7.85,9.17),up:.47,fear:.98,yaw:-.33});return cut(7.8,9.17,.388,.055,.02)}
 if(t<10.03||t>=11.8&&t<16.3||t>=22.97&&t<24.6||t>=27.06&&t<29.2||t>=31.23&&t<32.98){
  const show=t>=11.8&&t<14.17||t>=23.58
  const hic=bump(32.28,.122)
  const lift=t>27&&t<30?e(27.07,28.23):0
  const jaw=show?1.14+.68*hic:.81
  infant(0,0,1.52+.017*hic,-.048,t<16?e(9.5,10.3):hic,show,jaw,-.139*hic)
  if(lift>0){finger.visible=true;finger.position.set(.173-.158*lift,-.121,1.47+.014*lift)}
  fang.visible=t<23.58
  if(t>=22.97&&t<23.91){waxTip.visible=true;waxTip.position.set(.167-.14*e(23,23.59)+ .137*e(23.6,23.91),-.124,1.47)}
  const w=t<10?.374:t<16?.292-.052*e(12,15.4):lift?.27-.079*lift:.322-.091*e(31.28,32.9)
  return view(w,0,-.103,1.485,.045)
 }
 if(t<11.8){crowd.visible=true;room.visible=false;return view(.97-.51*e(10.03,11.8),0,1.83,1.49,.14)}
 if(t<17.83){n({look:.08,up:-.43,tilt:-.12,fear:.95});return cut(16.3,17.83,.329,.052)}
 if(t<19.3){crowd.visible=true;return view(1.54-.38*e(17.83,19.3),.04,1.79,1.33,-.07,-.08)}
 if(t<21.83){well.visible=true;return view(2.44-1.09*e(19.3,21.83),0,0,.76,.28,.41+.47*e(19.3,21.83))}
 if(t<22.97){fang.visible=true;candle.visible=waxTip.visible=true;waxTip.position.set(.136-.088*e(21.83,22.65),-.025,1.452);return view(.237-.02*e(21.83,22.95),.034,0,1.461,.03,.07)}
 if(t<27.06){d({warm:.5,up:-.68,pitch:.14*e(25.28,26.7),say:vo(24.66,26.98)});return t<26.06?cut(24.6,26.06,.858,.181,.053,1.371):cut(26.06,27.06,.427,.042)}
 if(t<31.23){d({warm:.86,tilt:-.096,say:vo(29.26,31.11),up:-.37});return cut(29.2,31.23,.467,.095)}
 if(t<35.46)return palmShot(true)
 if(t<40.13){
  n({up:.47,say:vo(35.52,40.04),fear:.96,tilt:-.041+.032*sin(14*t),yaw:-.32+.14*e(38.16,39.63),tear:e(35.73,37.94)})
  return t<38.16?cut(35.46,38.16,.474,.167,.029):cut(38.16,40.13,.631,.113,.2,1.445)
 }
 if(t<41.53){d({say:vo(40.19,41.47),look:.85-.68*e(40.52,41.38),doubt:.92,tilt:-.079});return cut(40.13,41.53,.381,.039,-.19)}
 if(t<42.5){crowd.visible=true;return view(1.24,0,1.75,1.35,-.02)}
 if(t<45.77){d({yaw:.31,say:vo(42.87,45.57),anger:.32,tilt:.08,pitch:-.07*e(43,44)});return cut(42.5,45.76,.458,.166,-.083)}
 if(t<46.8){n({fear:1,blink:.99,say:.55+.25*sin(16*t),tilt:-.12,tear:.76});return cut(45.77,46.8,.379,.017)}
 if(t<48.53){
  door.rotation.z=1.46*e(46.81,48.46);crowd.visible=true
  act('dai',{yaw:2.99,pitch:-.09},-.265,.46)
  return view(1.251-.22*e(46.8,48.51),0,.71,1.371,.027)
 }
 if(t<53.21){
  door.rotation.z=1.48;d({say:vo(48.64,53.12),warm:.89,yaw:-.27+.61*e(49.53,52.63),look:.61*sin(t*3),pitch:-.1})
  return t<50.9?cut(48.53,50.89,.82,.214,0,1.396):cut(50.9,53.2,.498,.126)
 }
 if(t<55.23){crowd.visible=true;crowd.position.y=.59*e(53.21,55.23);crowd.children.forEach((o,i)=>{o.rotation.z=(i%2?1:-1)*3*e(53.26+.094*i,54.81);o.position.z=1.52+.07*sin(i*3.59)+.018*sin(14*t+i)});return view(1.02+.75*e(53.2,55.23),0,1.72,1.44,.11)}
 if(t<58.1){n({say:vo(55.28,58.06),fear:.21,doubt:.94,warm:.32,up:.41});return cut(55.23,58.1,.541,.163,.08)}
 if(t<62.17){
  d({gaps:true,warm:.56,say:.04+.88*e(58.86,59.84),up:-.27})
  finger.visible=true;finger.position.set(.27-.241*e(58.1,59.31),-.159,1.451+.029*e(58.8,59.79))
  return cut(58.1,60.48,.533,.335,-.103,1.473)
 }
 if(t<66.4||t>=68.37&&t<71.43){
  d({warm:.53,say:vo(62.22,66.28)||vo(68.4,71.43),tear:e(64.24,69.11),up:-.23,yaw:.19-.63*e(70.31,71.43),look:.34-1.1*e(70.03,71.13),tilt:.061})
  return t<64.17?cut(62.17,64.16,.54,.061,-.07):t<66.4?cut(64.17,66.39,.39,.039):cut(68.37,71.43,.353,-.143)
 }
 if(t<68.37){n({warm:.19,fear:.41,say:vo(66.55,68.22),up:.33});return cut(66.4,68.37,.379,.061)}
 act('ammi',{warm:.88,blink:e(71.88,72.56),look:-.46,up:-.81,tilt:-.18,pitch:.28,yaw:-.14},.045,0)
 infant(-.093,-.267,1.26+.006*sin(t*4),-.64,1-e(71.57,72.34),false,.19)
 hold.visible=true
 return view(.791-.099*e(71.43,73),0,-.234,1.336,.043,.081)
}
window.draw=reel?demo:t=>movie(t)
if(!location.search)window.draw(1)
else demo(1)
