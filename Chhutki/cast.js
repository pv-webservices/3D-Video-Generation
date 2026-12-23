import * as T from 'three'
import {face} from './portrait.js'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,PI,cos,sin,ink,gold,cream} from './forms.js'
export const palette={
 noori:['eca076','ba1e2e','841635','25162a'],
 ammi:['d88160','087875','093c55','21172a'],
 dai:['bd7159','622570','381637','aea2a0'],
 bi:['a85c4a','1d304f','1a1a34','665463'],
 aapa:['cb886f','798d96','39435c','f2e5d5'],
 girl:['f4aa71','ee892a','9d3621','28142a'],
 shadow:['8884ab','271e37','100f20','110e20']
}
const ring=(g,p,r,w,c)=>M(g,new T.TorusGeometry(r,w,8,40),c,p)
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1)))
export function woman(scene,id,look=id){
 const [skin,cloth,hem,hair]=palette[look],old=['dai','bi','aapa'].includes(id),girl=id==='girl',witch=id==='shadow'
 const root=G(scene,id),g=G(root,'bodice'),head=G(g,'head',[0,0,1.55]),paint=face(head,id,skin)
 const trim=witch?'5d5273':id==='bi'||id==='aapa'?'dddae6':gold
 head.scale.set(id==='ammi'?1.045:girl?1.09:id==='aapa'?.93:1,1,girl?.925:id==='bi'?1.06:1)
 F(g,[[.06,.34,.222],[.42,.295,.185],[.82,.202,.161],[1,.182,.13],[1.2,.214,.146],[1.284,.205,.124],[1.35,.126,.085]],cloth,.028)
 F(g,[[1.29,.115,.096],[1.4,.073,.063],[1.52,.063,.064]],skin)
 for(let d of [-1,1]){
  O(g,[d*.204,0,1.124],[.069,.092,.214],hem).rotation.y=-d*.18
  const wing=(u,v)=>[d*(.125+.085*u+.096*v+.009*sin(v*16+u*5)),.047+.053*v+.016*cos(v*16)-.183*u,1.658-.832*u+.018*sin(v*11)]
  grid(g,35,24,(i,j)=>wing(i/35,j/24),cloth)
  for(let v of [0,.08,.99])L(g,list(23,u=>wing(u,v)),.003,trim)
  for(let i=0;i<8;i++)for(let v of [.31,.7]){
   let [x,y,z]=wing(.31+i*.09,v)
   O(g,[x,y-.003,z],[.0041,.004,.007],trim)
  }
 }
 // Wrapped dupatta. Offset the lower seam and follow the fall of its fabric.
 for(let j=0;j<4;j++){
  const seam=u=>[.192*sin(u),-.144*cos(u)-.006*j,1.357-.037*j-.05*cos(u)+.039*sin(u+.65*j)]
  L(g,list(41,r=>seam((r-.5)*PI*1.2)),.039,j%2?cloth:hem)
  if(j===3)L(g,list(41,r=>{let [x,y,z]=seam((r-.5)*PI*1.2);return [x,y-.037,z-.013]}),.003,trim)
 }
 O(g,[0,.092,1.413],[.201,.064,.315],hem)
 if(id==='bi'){
  for(let i=0;i<5;i++)L(head,[[-.153,.06,.036],[-.177,-.027,.125],[0,-.165,.151+.012*i],[.172,-.028,.085],[.155,.05,-.016]],.013,i===2?'c7beca':'173054')
 }
 O(head,[0,.047,.049],[.144,.136,.152],hair)
 for(let d of [-1,1]){
  for(let j=0;j<12;j++){
   let f=j/11
   const strand=u=>[d*(.002+.133*sin(1.53*u)),(-.133-.008*f)*cos(1.4*u)+.022*f,.112+.062*f+.015*sin(u*5)-.151*u*u]
   L(head,list(14,strand),.009,j%4===2?(old?'e6c8ae':'442742'):hair)
  }
  let fall=witch||id==='aapa'
  for(let i=0;i<(fall?14:3);i++){
   let x=d*(.11+.005*i),bow=fall?.032:0
   L(head,[[x*.65,-.061,.122],[x+d*(.009+bow),-.077,.018],[x+d*.019,-.104,-.139],[x+.011*sin(i)+d*bow,-.131,fall?-.41-.093*sin(i*13):-.19+.037*i]],.009,i%4?hair:old?'d7c9bd':'402534',[1,1,.82,.05])
  }
 }
 if(!witch&&id!=='aapa'){
  function hood(a,v){
   const drop=Math.max(0,Math.abs(a)-1.38)
   return [Math.sin(Math.min(1.38,Math.abs(a)))*Math.sign(a)*(.167+.042*v+.041*drop),-.145+.115*(1-cos(a))+.31*v-.16*drop,.239*cos(Math.min(1.38,Math.abs(a)))-.019-.093*v*v-.52*drop]
  }
  grid(head,24,64,(i,j)=>hood((j/32-1)*1.91,i/24),cloth)
  for(let v of [0,.042,.116])L(head,list(64,u=>hood((2*u-1)*1.91,v)),v===.042?.004:.0021,trim)
  for(let j=0;j<=48;j++)O(head,hood((j/24-1)*1.91,.078),[.0028,.0029,.0034],cream)
  if(id==='dai'||id==='bi'){
   L(head,[[0,-.127,.199],[0,-.144,.15],[0,-.15,.103]],.003,trim)
   O(head,[0,-.147,.099],[.017,.007,.022],trim)
   O(head,[0,-.154,.099],[.011,.005,.016],id==='bi'?'ad282e':'099b87')
  }
  if(id==='ammi'||id==='dai')ring(head,[.026,-.149,-.063],.015,.0024,trim).rotation.x=PI/2
  if(!girl)O(head,[.018,-.147,-.047],[.0055,.0045,.0055],trim)
 }
 if(girl)for(let d of [-1,1])for(let i=0;i<6;i++)O(head,[d*(.143+.008*sin(i*3)),-.091,-.117-.036*i],[.028-.002*i,.023,.038],hair)
 if(witch)for(let d of [-1,1])O(head,[d*.022,-.129,-.096],[.006,.006,.021],cream)
 return {root,head,g,pose(t,p){
  g.position.z=.006*sin(3.6*t)
  head.rotation.set((p.pitch||0)+.014*sin(4*t)+.02*(p.say||0),(p.tilt||0)+.014*sin(3*t),(p.yaw||0)+.016*cos(4.3*t),'ZXY')
  paint(t,{...p,look:(p.look||0)+.035*sin(19*t)})
 }}
}
export function tooth(parent){
 const g=G(parent,'fang')
 F(g,[[-.031,.0006,.0006,0,.003],[-.012,.006,.006],[.001,.009,.007],[.005,.006,.006]],'fff6d7')
 return g
}
export function newborn(scene){
 const root=G(scene,'Chhutki'),head=G(root,'curl'),eyes=[],teeth=[]
 O(root,[0,.018,-.123],[.126,.111,.246],'fbdbac')
 O(head,[0,-.014,0],[.108,.099,.113],'fbb48a')
 const cloth='fff0ce'
 L(head,list(53,r=>{let a=(r-.5)*4.98;return [.114*sin(a),-.034,.125*cos(a)]}),.016,cloth)
 for(let i=0;i<4;i++)S(head,[[.024+i*.006,-.061,.095],[-.018+i*.006,-.084,.083],[-.024+i*.006,-.092,.065],[-.011+i*.006,-.095,.061]],.003,'321925')
 for(let d of [-1,1]){
  const eye=G(head,'eyelid',[d*.042,-.103,.006]);eyes.push(eye)
  O(eye,[0,0,0],[.021,.0075,.018],ink)
  O(eye,[0,-.002,0],[.019,.007,.015],cream)
  O(eye,[-.001,-.008,0],[.012,.003,.014],'442127')
  O(eye,[-.004,-.011,.005],[.0036,.002,.004],cream)
  S(head,[[d*.021,-.102,.029],[d*.043,-.102,.036],[d*.064,-.087,.025]],.0028,'562534')
  O(head,[.067*d,-.088,-.022],[.018,.004,.009],'ec7765').rotation.z=d*.61
  const f=tooth(head);f.position.set(d*.012,-.113,-.041);teeth.push(f)
 }
 O(head,[0,-.11,-.021],[.011,.009,.009],'f79d73')
 const mouth=O(head,[0,-.106,-.05],[.021,.005,.013],'502035')
 for(let i=0;i<4;i++){
  let band=G(root,'swaddle',[0,0,-.164-i*.043]);band.rotation.y=i%2?.48:-.48
  O(band,[0,-.046,0],[.125-.009*i,.077,.073],i%2?'f7cf9c':cloth)
  L(band,[[-.081,-.095,.024],[0,-.119,.034],[.081,-.095,.024]],.004,'e68b46')
 }
 return {root,pose(open,f,jaw,nod){
  for(let e of eyes)e.scale.z=.08+open*.92
  for(let a of teeth)a.visible=f
  head.rotation.x=nod;mouth.scale.z=.013*jaw
 }}
}
