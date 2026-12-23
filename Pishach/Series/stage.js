// Cast, sets, props, lights and shared staging helpers for Parts 2 to 8, in the look of Part 1's director's cut.
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js'
import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {actor,hand} from './cast.js'
import {tone} from './portrait.js'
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
for(const file of ['paraat','objects']){
const asset=await new GLTFLoader().loadAsync('/series/'+file+'.glb')
asset.scene.updateMatrixWorld()
asset.scene.traverse(o=>{if(o.isMesh)props[o.name]=o.geometry.clone().applyMatrix4(o.matrixWorld).rotateX(PI/2)})
}
const prop=(g,k,c,p)=>M(g,props[k],c,p)
const box=(g,x,y,z,a,b,d,c)=>M(g,new T.BoxGeometry(a,b,d),c,[x,y,z])
const ring=(g,x,y,z,r,w,c)=>M(g,new T.TorusGeometry(r,w,8,64),c,[x,y,z])
const pool=G(scene,'Cast'),A=['boy','ma','chief','priest','mob','mob','mob','mob','mob','papa'].map((k,i)=>actor(k,i))
for(let a of A){pool.add(a.g);a.g.visible=false}
const [boy,ma,chief,priest]=A,papa=A[9]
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
const things=G(scene,'Props'),bread=G(things,'Amma roti')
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
for(let a of A)for(let e of a.eyes)halos.push(halo(e.pupil,[0,-.07,0],0xffaa12,.27))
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
const fist=grip(band,boy.skin),motherGrip=grip(band,ma.skin),elderGrip=grip(band,priest.skin)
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
 const plug=G(chief.h,'Wax',[j*.405,-.06,-.085])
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
const heart=halo(priest.body,[.13,-.62,1.96],0xff1d0d,1)
const flash=halo(things,[0,0,0],0xffdd8b,.88)
// ---- New for Part 4 ----
const stool=G(things,'Stool')
box(stool,0,0,.38,1.02,.72,.09,'7a4630');box(stool,0,-.35,.385,1.04,.03,.06,'bb8057')
for(let i of [-1,1])for(let j of [-1,1])box(stool,i*.42,j*.27,.17,.1,.1,.35,'5b3327')
const drips=Array.from({length:7},(_,i)=>O(things,[0,0,0],[.02,.02,.034],i%2?'ffcf76':'ffda87'))
// ---- New for Part 5 ----
/** Soft lumps of the chief's second ear plug. */
const lumps=G(things,'Wax lumps')
for(const [x,y,k] of [[-.05,.01,1],[.055,-.02,.92]]){O(lumps,[x,y,0],[.05*k,.045*k,.036*k],'ffce67');O(lumps,[x+.012,y-.012,.02],[.026*k,.022*k,.022*k],'ffe4a2')}
const boyPlugs=[-1,1].map(j=>{const p=G(boy.h,'Boy wax',[j*.405,-.07,-.085]);O(p,[0,0,0],[.05,.05,.062],'ffce67');O(p,[.008*j,-.03,-.03],[.026,.022,.034],'ffda87');return p})
/** The village gate, bolted from the inside. */
const gate=G(things,'Gate'),leaves=[-1,1].map(d=>{
 const leaf=G(gate,'Leaf',[d*.92,0,0])
 for(let i=0;i<6;i++)box(leaf,(i-2.5)*.305,.02*(i%2),1.9,.29,.12,3.9,i%2?'4d2f27':'5a382b')
 box(leaf,0,.075,1.9,1.84,.03,3.86,'24161c')
 for(const z of [.75,2.75]){box(leaf,0,-.09,z,1.84,.05,.17,'39313f');for(let i=0;i<5;i++)O(leaf,[(i-2)*.36,-.125,z],[.035,.025,.035],'8d8795')}
 return leaf
})
const bolt=G(gate,'Bolt',[0,-.2,1.78])
const rod=new T.Mesh(new T.CylinderGeometry(.052,.052,1.7,20),bolt.parent.children[0].children[0].material);rod.rotation.z=PI/2;bolt.add(rod);rod.material=new T.MeshBasicMaterial({color:'#8d8795'})
const knob=O(bolt,[.42,-.1,0],[.036,.036,.15],'a49cab')
const brackets=[-.62,.62].map(x=>box(gate,x,-.17,1.78,.13,.17,.25,'39313f'))
const boltHand=G(bolt,'Hand on bolt',[.42,-.1,0]);grip(boltHand,ma.skin)
const wristDir=V(.62,-.1,-.62).normalize()
L(boltHand,[[.23,.03,0],[.4,-.02,-.17],[.95,-.12,-.72],[1.7,-.2,-1.5]],.088,ma.skin)
const wristBangle=jew.clone();boltHand.add(wristBangle);wristBangle.position.set(.43,-.025,-.2);wristBangle.quaternion.setFromUnitVectors(V(0,0,1),wristDir);wristBangle.scale.setScalar(.86)
const flakes=Array.from({length:150},(_,i)=>O(things,[0,0,0],[.02,.006,.016],i%4===0?'ff9419':i%3?'3a3038':'6b6068'))
// ---- New for Part 6 ----
/** Nana's hand on the same bolt, with a saffron cuff instead of a bangle. */
const elderBoltHand=G(bolt,'Elder hand on bolt',[.42,-.1,0]);grip(elderBoltHand,priest.skin)
L(elderBoltHand,[[.23,.03,0],[.4,-.02,-.17],[.95,-.12,-.72]],.09,priest.skin);L(elderBoltHand,[[.72,-.09,-.5],[1.1,-.14,-.88],[1.8,-.2,-1.6]],.15,'ab411e')
/** The cellar hatch, lying flat in the temple floor. The bolt is a copy of the village gate's. */
const hatch=G(things,'Hatch'),pit=box(hatch,0,.02,.004,1.62,1.42,.014,'ff00ff')
for(const s of [-1,1]){box(hatch,s*.87,.02,.02,.14,1.7,.1,'6d4a52');box(hatch,0,.02+s*.78,.02,1.86,.14,.1,'6d4a52')}
const lid=G(hatch,'Lid',[0,.72,.05])
for(let i=0;i<6;i++)box(lid,(i-2.5)*.265,-.7,.02+.012*(i%2),.252,1.38,.07,i%2?'6b4231':'7a4c37')
for(const y of [-.2,-1.2])box(lid,0,y,.075,1.56,.13,.03,'39313f')
for(const y of [-.2,-1.2])for(let i=0;i<5;i++)O(lid,[(i-2)*.32,y,.095],[.03,.03,.02],'8d8795')
const flat=G(lid,'Hatch bolt',[0,-.72,.1]);flat.rotation.x=-PI/2
for(const x of [-.5,.5])box(flat,x,-.02,0,.12,.17,.22,'39313f')
const hatchBolt=bolt.clone();flat.add(hatchBolt);hatchBolt.position.set(0,-.02,0);hatchBolt.scale.setScalar(.86)
const [hatchHand,hatchElder]=[hatchBolt.children[2],hatchBolt.children[3]],hatchBangle=hatchHand.children.at(-1)
/** Fingers that push up through the gap. */
const fingers=G(things,'Fingers')
for(let j=0;j<4;j++)L(fingers,[[j*.085,.1,-.1],[j*.085+.004,.02,.03+.012*(j%3)],[j*.085,-.09,.045],[j*.085,-.13,-.02]],.037,papa.skin,[1,1,.92,.55])
/** What looks back through the crack: one eye still his own, one not. */
const peep=G(things,'Eyes below')
O(peep,[-.13,0,0],[.075,.03,.062],'1c1125');O(peep,[-.13,-.03,0],[.036,.012,.038],'fff590')
O(peep,[.13,0,0],[.075,.03,.062],'fff1d3');O(peep,[.13,-.03,0],[.034,.012,.036],'914923');O(peep,[.13,-.04,0],[.018,.01,.02],'150e1c');O(peep,[.12,-.05,.014],[.008,.006,.008],'fffede')
halo(peep,[-.13,-.07,0],0xffad18,.42)
/** Nana's plate for whoever is under the floor. */
const roti=G(dish,'Roti',[0,0,.03])
for(let k=0;k<2;k++){O(roti,[.02*k,.015*k,.022*k],[.31-.01*k,.3,.018],k?'e0b070':'c99556');for(let i=0;i<13;i++){const a=i*2.4,q=.07*Math.sqrt(i);O(roti,[.02*k+q*cos(a),.015*k+q*sin(a),.022*k+.016],[.022+.012*(i%3),.018,.004],i%2?'9a5a30':'7b4226')}}
// ---- New for Part 7 ----
/** The old ones who made the chief: the mob's bodies, grown tall, with horns. */
const horns=A.slice(4,9).map((a,i)=>{
 const g=G(a.h,'Horns')
 for(const s of [-1,1]){
  L(g,[[s*.27,-.16,.42],[s*.55,-.2,.62],[s*(.78+.05*i),-.12,.95],[s*(.74-.06*i),-.05,1.38],[s*(.52-.05*i),-.1,1.66]],.095,'7d6a68',[1,.95,.8,.5,.08])
  for(let k=0;k<4;k++)O(g,[s*(.4+.11*k),-.2+.01*k,.52+.11*k],[.045,.105,.1],'98847c')
 }
 return g
})
/** A heartbeat only a pishach can see. */
const boyHeart=halo(things,[0,0,0],0xff1d0d,1)
/** A hundred pairs of eyes out in the dark. The first pair is the one the boy sees. */
const glowBase=halo(things,[0,0,0],0xffad18,1),coreBase=halo(things,[0,0,0],0xfff2a0,1);glowBase.visible=coreBase.visible=false
let dice=90217;const roll=()=>((dice=dice*16807%2147483647)/2147483647),taken=[]
const horde=Array.from({length:110},(_,i)=>{
 const g=G(things,'Eyes in the dark'),roof=i>9&&i%3===0,far=i===0?6.5:roof?7.1:3.9+3.2*((i*.5698403)%1)
 for(const s of [-1,1])for(const [base,k] of [[glowBase,.5],[coreBase,.2]]){const e=base.clone();e.visible=true;g.add(e);e.position.set(s*.13,0,0);e.scale.setScalar(k)}
 let x=.3,z=1.6
 for(let tries=0;i&&tries<60;tries++){x=(roll()-.5)*(i<10?4:7.4);z=roof?3.7+1.9*roll():.5+2.7*roll()**1.3;if(taken.every(([a,b])=>Math.hypot((a-x)*.8,(b-z)*1.5)>.62-.009*tries))break}
 taken.push([x,z]);g.userData={x,y:far,z,k:i===0?1.5:(i<10?.95:.42)+.4*roll()}
 return g
})
/** The wall above the temple's own door. */
const lintel=G(things,'Lintel');box(lintel,0,.04,5.05,9,.34,2.6,'33202c');box(lintel,0,-.16,3.86,9,.12,.2,'6d4a52')
// ---- New for Part 8 ----
/** The bell's broken rope, wound round two wrists. Each coil can fly off on its own. */
const bind=G(things,'Bound wrists'),coils=Array.from({length:6},(_,i)=>{
 const g=G(bind,'Coil'),r=.2+.012*(i%2);for(let k=0;k<3;k++)L(g,Array.from({length:49},(_,j)=>{const a=j*PI/24,w=.019;return [(r+w*cos(a*7+k*2.09))*1.2*cos(a),w*sin(a*7+k*2.09)+.012*sin(a),(r*.78+w*cos(a*7+k*2.09))*sin(a)]}),.017,['96432b','df903d','ffc467'][k]);return g
})
const tie=G(bind,'Loose end');for(let k=0;k<3;k++)L(tie,Array.from({length:40},(_,i)=>{const z=i/39*.62,a=2*PI*k/3+z*39;return [.12+.015*cos(a)+.05*sin(z*4),-.05+.015*sin(a),-.16-z]}),.016,['96432b','df903d','ffc467'][k])
scene.traverse(o=>{
 if(!o.isMesh||o.material.map)return
 const color=o.material.color.clone(),k=color.getHexString();if(inside.getObjectById(o.id)&&!['fff9b8','ff9419'].includes(k))color.multiplyScalar(.64)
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
for(let g of [sets,markings,night,inside,unit,bread,baby,pan,doorstep,...stains,...A.flatMap(a=>[a.h.children[0].children[0],a.body.getObjectByName('Shawl')])])batch(g)
/** A second bangle, free of the hand that grips the first. */
export const bangle=jew.clone();things.add(bangle)
// Unlit light shapes are added after the cel material pass so they keep their own blending.
function gradient(w,h,paint){
 const e=document.createElement('canvas');e.width=w;e.height=h;paint(e.getContext('2d'));return new T.CanvasTexture(e)
}
function glowPlane(w,h,color,paint){
 const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:gradient(128,128,paint),color,blending:T.AdditiveBlending,transparent:true,depthWrite:false,side:T.DoubleSide,fog:false}))
 things.add(m);return m
}
pit.material=new T.MeshBasicMaterial({color:0x020106,fog:false})
export const beams=[0,1,2].map(()=>glowPlane(1,1,0xffa04a,c=>{
 const g=c.createLinearGradient(0,0,128,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.5,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)')
 c.fillStyle=g;c.fillRect(0,0,128,128);c.globalCompositeOperation='destination-in'
 const v=c.createLinearGradient(0,0,0,128);v.addColorStop(0,'rgba(0,0,0,1)');v.addColorStop(1,'rgba(0,0,0,.05)');c.fillStyle=v;c.fillRect(0,0,128,128)
}))
export const patch=glowPlane(1,1,0xff9440,c=>{
 const g=c.createLinearGradient(0,0,0,128);g.addColorStop(0,'rgba(255,255,255,.85)');g.addColorStop(.8,'rgba(255,255,255,.7)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,128,128)
})
export const sun=G(night,'Sun')
const disc=new T.Mesh(new T.CircleGeometry(1.5,64),new T.MeshBasicMaterial({color:0xfff0b8,fog:false}));disc.rotation.x=PI/2;sun.add(disc)
halo(sun,[0,-.1,0],0xffa23c,9);halo(sun,[0,-.2,0],0xff6a24,22)
export const puffs=Array.from({length:12},()=>halo(things,[0,0,0],0xff9a5c,.4))
export const sparkle=halo(things,[0,0,0],0xffe2a0,.5)
export const moon=night.children.filter(o=>o.position.x===2.72)
export const ease=x=>(x=T.MathUtils.clamp(x,0,1),x*x*(3-2*x))
export const at=(g,x=0,y=0,z=0)=>{g.visible=true;g.position.set(x,y,z);g.rotation.set(0,0,0);g.scale.setScalar(1);return g}
/** red is how far the night has turned towards morning. */
export const film={red:.5,now:0,kick:0,clock:0,focus:3,tint:'#ffe9db',cool:0}
/** Rings of sound that stay in the air after the last strike. */
export const ripples=[0,1,2].map(()=>{
 const m=new T.Mesh(new T.TorusGeometry(1,.012,8,90),new T.MeshBasicMaterial({color:0xffc860,blending:T.AdditiveBlending,transparent:true,depthWrite:false,fog:false}));things.add(m);return m
})
// Each pishach owns its materials so one body can crumble without touching the others.
r.localClippingEnabled=true
const ashes=new Map()
for(const i of [2,4,5,6,7,8]){
 const plane=new T.Plane(V(0,0,1),50),mats=[]
 A[i].g.traverse(o=>{if(!o.isMesh)return;if(o.material.isMeshBasicMaterial)o.material=o.material.clone();o.material.clippingPlanes=[plane];if(o.material.isMeshLambertMaterial)mats.push(o.material)})
 ashes.set(i,{plane,mats})
}
/** Crumble actor i below the given height. heat glows through the skin first. */
export function burn(i,level,heat=0){
 const a=ashes.get(i);a.plane.constant=-level
 for(const m of a.mats)m.emissive.setRGB(.17*heat,.035*heat,.004*heat)
 if(level>.35)shadowmap[i].visible=false
}
export function ashfall(x,y,level,t,amount,spread=.62){
 flakes.forEach((o,i)=>{
  if(i/flakes.length>amount)return
  const life=(t*(.38+.13*sin(i*7.1))+i*.618)%1,a=i*2.399
  at(o,x+spread*sin(a)*(.6+.8*life)+.5*life*life,y-.2+.42*cos(a)-.2*life,level-.12+1.5*life).rotation.set(t*3+i,t*2+i*2,0)
  const k=(1.3-life)*(.8+.5*sin(i*3.3));o.scale.set(.034*k,.01*k,.028*k)
 })
}
export function view(x,y,z,w,az=0,el=0){
 // A held camera breathes a little, and every blow moves it.
 const d=w/.3655,n=film.now,k=film.kick
 az+=.007*sin(n*.83)+.003*sin(n*2.1);el+=.004*sin(n*1.07+1);x+=.006*w*k;z+=.011*w*k
 cam.position.set(x+sin(az)*cos(el)*d,y-cos(az)*cos(el)*d,z+sin(el)*d);cam.up.set(.012*k,0,1);cam.lookAt(x,y,z);film.focus=d
}
export function show(i,x,y,z,opt={},size=1){
 const a=A[i];at(a.g,x,y,z).scale.setScalar(size);a.pose(film.clock,opt)
 at(shadowmap[i],x,y,z+.004).scale.set(.836*size,.68*size,.016);if(doorstep.visible&&i===0)shadowmap[i].visible=false;return a
}
/** Hide everything, then light either the temple or the village. dawn runs from 0 at night to 1 at sunrise. */
const JEW_HOME=jew.position.toArray()
export function begin(t,outside,dawn=0){
 film.clock=t
 for(const o of [...pool.children,...things.children,...shadowmap])o.visible=false
 inside.visible=!outside;night.visible=outside;unit.visible=false;floor.visible=markings.visible=true;sun.visible=false
 moon.forEach(o=>o.visible=dawn<.3)
 floor.material.color.set(outside?'#34304a':'#513341').lerp(new T.Color('#8a5548'),outside?dawn*.7:0)
 film.tint=outside?0xcfddff:0xffe9db;film.dawn=outside?dawn:0
 sky.intensity=outside?1.59:1.04
 key.intensity=outside?1.27+1.1*dawn:2.26;key.color.set(outside?0xa4bbff:0xffc58a).lerp(new T.Color(0xffb070),outside?dawn:0)
 rim.intensity=outside?4.94:2.74;rim.color.set(outside?0x97baff:0x87caff).lerp(new T.Color(0xffa055),outside?dawn:0)
 fire.color.set(outside?0xff9556:0xff8426);fire.position.set(-1,-2,2)
 fire.intensity=(outside?3.25:4.4)+.23*sin(t*23)+.11*sin(t*41)
 scene.background.set(0x203967).lerp(new T.Color(0xa74554),outside?film.red:0).lerp(new T.Color(0xf0904e),outside?dawn*.8:0)
 scene.fog.color.set(0x2d365a).lerp(new T.Color(0x9a4a3c),outside?dawn*.7:0)
 scene.fog.density=.058*(1-(outside?.62*dawn:0))
 rosy.material.opacity=.86*(1-dawn*.5);glint.material.opacity=.53+.42*sin(t*7)
 specks.position.z=sin(t*.5)*.26
 boy.eyes[0].pupil.visible=true;priest.h.position.y=0;heart.visible=false
 for(const i of ashes.keys())burn(i,-50)
 horns.forEach(g=>g.visible=false);sparkle.material.color.set(0xffe2a0);flame.visible=true;
 boyPlugs.forEach(p=>{p.visible=false;p.position.z=-.085});boltHand.visible=wristBangle.visible=bolt.visible=true;elderBoltHand.visible=false;brackets.forEach(o=>o.visible=true);roti.visible=true;lid.rotation.set(0,0,0);lid.position.set(0,.72,.05);hatchBolt.position.x=0;hatchHand.visible=hatchElder.visible=false;hatchHand.position.set(.42,-.1,0);hatchBangle.visible=true;hatchBangle.position.copy(wristBangle.position);leaves.forEach((g,j)=>g.position.x=j?.92:-.92);bolt.position.x=0
 wax.forEach(p=>{p.visible=true;p.scale.setScalar(1);p.position.z=-.085})
 halos.forEach((o,j)=>{o.visible=j<6||j>=8;o.material.opacity=j<2?.72:j<4?.42:.57})
 jew.position.set(...JEW_HOME);jew.rotation.set(PI/2,0,0);fist.position.set(.203,.021,0)
 flame.scale.setScalar(1);flame.rotation.set(0,0,0);flame.visible=true;lamp.scale.setScalar(1)
 swing.rotation.y=rope.rotation.y=0;tail.visible=false;tufts[0].scale.setScalar(1)
}
export function stairs(){
 at(doorstep);floor.visible=markings.visible=false;unit.visible=true
 at(glyph,-1.135,-.093,4.46)
 fire.position.set(-1.7,-1.68,2.47);fire.intensity=11
}
/** The village stays exactly where the first bell stopped it. */
export function mob(){
 const prev=film.clock
 for(let j=0;j<5;j++){
  film.clock=79.13+.54*j
  show(4+j,(j%2?1:-1)*(1.41+.78*Math.floor(j/2)),1.72+.52*j,0,{grin:.74,crawl:true,tilt:.07*j},.78)
 }
 film.clock=prev
}
export function raised(a,j,u,z=2.2){
 const d=2*j-1
 a.arms[j](V(d*(.54+.36*u),-.24-.69*u,1.16+(z-1.16)*u),V(d*(.65+.203*u),-.13-.22*u,1.68+.22*u),1.62*u)
}
export function bracelet(x,y,z,k=1,who=fist){
 at(band,x,y,z).scale.setScalar(k);for(const g of [fist,motherGrip,elderGrip])g.visible=g===who
}
export function gripTo(a,j,q){
 a.arms[j](a.body.worldToLocal(band.localToWorld(V(.26,.036,0))),q);a.palms[j].visible=false
}
export const single=(i,w,opt={},az=0,el=0,z=2.94,x=0)=>{
 const a=show(i,0,0,0,{turn:i===0||i===1,...opt});view(x,-.388,z,w,az,el);return a
}
/** Amma, frozen by the bell with her tear still on her cheek. */
export const FROZEN={turn:true,fear:1,pitch:-.152,up:.659,drop:.59,tilt:-.113}
export function frozenMa(x,y=0,opt={}){
 const prev=film.clock;film.clock=79.125;const a=show(1,x,y,0,{...FROZEN,...opt});film.clock=prev;return a
}
/** The chief's hand closes on Amma's shawl in the staging that ended Part 3. */
export function throat(open=0){
 at(hold,-.192+.457*open,-.487,2.396)
 chief.arms[0](chief.body.worldToLocal(hold.localToWorld(V(.135,.04,0))),V(-.417,-.681,1.845));chief.palms[0].visible=false
}
const raisedArms=(a,u,z)=>{raised(a,0,u,z);raised(a,1,u,z)}
/** Eyes as they were before the change. */
export function human(a){
 const k=2*A.indexOf(a);halos[k].visible=halos[k+1].visible=false
 for(const q of a.eyes)q.change=0
}
const skin=new T.Color(),warm=new T.Color(0xffe0c4)
export function render(){
 const level=Math.min(1.03,.1+.3*Math.min(sky.intensity,1.6)+.17*Math.min(key.intensity,2.4)+.06*Math.min(fire.intensity,6))
 tone.value=skin.set(film.tint).lerp(warm,film.dawn||0).multiplyScalar(level)
 for(const a of A)if(a.g.visible)a.paint()
 post(cam,film.focus,film.focus>6?2.4:8.6);return r.domElement.toDataURL('image/jpeg',.948)
}
export {bind,coils,tie,horns,boyHeart,horde,lintel,peep,papa,elderBoltHand,brackets,hatch,lid,hatchBolt,hatchHand,hatchElder,hatchBangle,fingers,bread,bars,grab,baby,pan,stains,bead,clasp,probe,cuff,bglights,sleeve,wristEnd,stop,pads,dish,roti,T,V,PI,cos,sin,scene,cam,key,rim,sky,fire,A,boy,ma,chief,priest,things,night,inside,unit,jew,lamp,flame,glyph,swing,rope,tail,tufts,hands,halos,shadowmap,doorstep,band,fist,motherGrip,elderGrip,wax,hold,support,heart,flash,stool,drips,glint,rosy,floor,markings,lumps,boyPlugs,gate,leaves,bolt,boltHand,wristBangle,flakes,raisedArms}
// The chief's left hand, used when he catches the boy while the right one stays on Amma.
export const hold2=hold.clone();things.add(hold2);hold2.scale.x=-1
