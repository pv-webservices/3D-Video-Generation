import {face} from './portrait.js'
import * as T from 'three'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold,cream} from './forms.js'
const dark='181323',hair='211827',brass='f2a52d',ruby='bf1033',pearl='fff3cc',kajal='240e20'
const ring=(g,p,r,w,c)=>M(g,new T.TorusGeometry(r,w,7,42),c,p)
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i))
const sides=[-1,1]
export function palm(g,c,bangles=false){
 const hand=G(g,'hand')
 O(hand,[0,0,-.032],[.046,.024,.058],c)
 for(let j=0;j<4;j++){
  let x=(j-1.5)*.021,h=[.074,.084,.077,.059][j],z=-.062-h
  L(hand,[[x,0,-.052],[x*1.08,.002,-.082],[x*1.14,-.005,z+.023],[x*1.1,-.017,z]],.0112,c,[1.1,1,.88,.7])
  O(hand,[x*1.1,-.017,z],[.008,.008,.009],c)
  O(hand,[x*1.11,-.022,z+.006],[.0055,.003,.008],bangles?'9c1f2b':'d58765')
  S(hand,[[x-.006,-.011,-.091],[x,-.012,-.093],[x+.006,-.011,-.092]],.0007,'853e38')
 }
 L(hand,[[-.026,0,-.014],[-.052,-.001,-.044],[-.061,-.014,-.073]],.015,c,[1.3,1,.68])
 O(hand,[-.061,-.014,-.073],[.01,.01,.011],c)
 L(hand,[[0,0,-.014],[0,0,.045],[0,.006,.157],[0,.014,.29]],.041,c,[.98,.9,1.18,1.35])
 if(bangles)for(let j=0;j<7;j++)ring(hand,[0,0,.023+.009*j],.046,j%3?.0045:.005,j%3?ruby:brass)
 return hand
}
export function closed(g,c){
 const o=G(g,'grip')
 O(o,[0,0,-.041],[.048,.032,.05],c)
 L(o,[[0,0,-.024],[0,0,.06],[0,0,.173],[0,0,.297]],.04,c,[.91,.92,1.17,1.31])
 for(let j=0;j<4;j++){
  let x=(j-1.5)*.021
  L(o,[[x,-.018,-.037],[x,-.026,-.069],[x,-.012,-.087],[x,.016,-.085],[x,.024,-.065]],.012,c,[1.07,1,1,.89,.71])
  S(o,[[x-.006,-.037,-.064],[x,-.038,-.061],[x+.007,-.037,-.062]],.00085,'853e38')
 }
 L(o,[[-.036,.002,-.02],[-.048,-.018,-.047],[-.039,-.029,-.069],[-.024,-.034,-.081]],.016,c,[1.17,1,.83,.67])
 return o
}
export function actor(scene,role,prop){
 const ghost=role==='bride',young=role==='living'||role==='dulhan',b=ghost||young,m=role==='maa',male=!m&&!b,elder=role==='bhaiya'
 const meera=role==='dulhan',skin=ghost?'b0b8cd':m?'cc795b':elder?'bf7150':young?meera?'dc9468':'e29a6d':'e68a65',sari=meera?'d8304f':b?'b10e2f':'c15c23'
 let g=G(scene,role),back,body=G(g,'breathe'),head=G(body,'neck',[0,0,1.604])
 const express=face(head,{b:ghost,m,w:young,h:elder,veil:meera?'d8304f':null},skin,prop)
 F(body,[[1.265,.156,.094],[1.345,.135,.114],[1.402,.086,.079],[1.518,.068,.071],[1.59,.061,.066]],skin)
 // Nested neckline, turned sleeve and tapering embroidered marks.
 if(b){
  for(let z of [1.413,1.422,1.432])ring(body,[0,0,z],.094,.004,z===1.422?ruby:gold)
  for(let j=-7;j<=7;j++)O(body,[.094*sin(j*.17),-.095*cos(j*.17),1.394+.008*Math.abs(j)/7],[.005,.005,.009],pearl)
  O(body,[0,-.106,1.388],[.012,.007,.014],ruby)
 }
 let fabric=elder?'7c2438':male?'f5d5a5':meera?'1f6f4f':b?'93102e':'914228'
 F(body,[[.714,.237,.158],[.78,.234,.147],[.96,.182,.123],[1.055,.166,.111],[1.216,.209,.151],[1.292,.219,.139],[1.344,.196,.107],[1.374,.097,.087]],fabric,.012,60)
 if(!male){
  for(const d of sides){
   let wrap=(u,v)=>[d*(.122+.119*u+.056*v+.008*sin(v*13+u*8)),.031+.04*v+.016*cos(v*13)-.156*u,1.708-.953*u+.01*sin(17*v)]
   grid(body,27,24,(i,j)=>wrap(i/27,j/24),sari)
   for(let v of [.03,.11,.91])L(body,list(19,u=>wrap(u,v)),.0028,gold)
  }
  let edge=b?.305:.115
  F(body,[[edge,.24,.206],[edge+.09,.239,.194],[.675,.229,.17],[.876,.245,.17],[1.024,.18,.137]],sari,.044,96)
  for(let z of [edge+.005,edge+.026,edge+.059,edge+.064])
   F(body,[[z,.245,.21],[z+.012,.245,.21]],z===edge+.026?'ed882a':gold,.044,96)
  for(let i=0;i<9;i++){
   let z=.78+i*.027
   L(body,[[-.202,-.102,z+.062],[-.081,-.173,z+.004],[.081,-.16,z-.009],[.219,-.08,z-.014]],.007,i%4?'81152e':gold)
  }
  // A pleated sari panel, metallic selvedge and hand-embroidered lozenges.
  const sash=(u,v)=>[-.178+.295*u+.16*(v-.5),-.142-.039*sin(u*PI)+.005*cos(v*PI*8),1.365-.487*u+.038*v]
  grid(body,26,28,(i,j)=>sash(i/26,j/28),sari)
  for(let v of [0,.08,.91,1])L(body,list(14,u=>sash(u,v)),.0055,gold)
  for(let i=0;i<10;i++)for(let j of [0,1]){
   let [x,y,z]=sash(.06+i*.097,.33+j*.33)
   O(body,[x,y-.006,z],[.007,.005,.012],brass).rotation.y=.55
  }
  // The dupatta seen from behind, from the crown to the waist. Shown only when she turns away.
  if(young){
   back=G(body,'veil back')
   const width=v=>[0,.1,.15,.162,.158,.15,.19,.232,.24,.245,.25][Math.floor(v*10)]*(1-v*10%1)+[.1,.15,.162,.158,.15,.19,.232,.24,.245,.25,.25][Math.floor(v*10)]*(v*10%1)
   const cloth=(u,v)=>{const a=(u-.5)*PI*1.02,q=Math.min(v,.999);return [width(q)*sin(a),.03+width(q)*(.95-.2*q)*cos(a)+.008*cos(u*40)*q,1.815-(v<.12?1.1*v*v/.12*.8:1.06*v-.0216)]}
   grid(back,40,44,(i,j)=>cloth(1-j/44,i/40),sari)
   for(let v of [.93,.96,1])L(back,list(40,u=>{const [x,y,z]=cloth(u,v);return [x*1.01,y+.004,z]}),v===.96?.007:.004,gold)
   for(let i=0;i<8;i++)for(let j=0;j<8;j++){const [x,y,z]=cloth(.1+(j+i%2*.5)*.107,.16+i*.095);O(back,[x*1.01,y+.003,z],[.006,.004,.009],brass)}
   back.visible=false
  }
  let veil=G(body,'veil fall')
  for(let d of sides){
   let pos=(u,v)=>[d*(.182+u*.073+v*.064),.061-u*.165-.027*sin(v*PI),1.68-u*.93+.024*cos(PI*v)]
   grid(veil,18,12,(i,j)=>pos(i/18,j/12),sari)
   L(veil,list(15,u=>pos(u,0)),.008,gold)
  }
  if(!b)L(body,[[-.113,-.049,1.394],[-.089,-.115,1.325],[0,-.169,1.246],[.104,-.115,1.31],[.131,-.052,1.36]],.006,gold)
 }else{
  for(let d of sides){
   for(let j=0;j<33;j++){
    let u=(j*.618)%1,z=.814+u*.497,x=d*(.022+.076*(.5+.5*cos(32*j)))
    let depth=.12+.033*Math.max(0,cos((z-1.22)*10))+.026*Math.max(0,cos((z-.77)*11))
    let y=-depth*Math.sqrt(1-(x/.197)**2)-.004
    S(body,[[x,y,z],[x+.003*d,y-.001,z-.007],[x+.005*d,y,z-.009]],.00093,'80523e')
   }
   for(let j=0;j<4;j++)S(body,[[.032*d,-.113,1.072-j*.034],[.091*d,-.12,.99-j*.031],[.164*d,-.087,.96-j*.022]],.0023,'945342')
  }
  F(body,[[1.343,.116,.107],[1.395,.102,.099]],'fff0cf')
  L(body,[[0,-.106,1.39],[0,-.155,1.23],[0,-.119,1.04]],.012,elder?'d9a24c':'b58557')
  for(let i=0;i<4;i++)O(body,[0,-.152+.007*cos(i*1.9),1.319-i*.056],[.009,.008,.009],brass)
  for(let d of sides){
   let scarf=(u,v)=>[d*(.106+.091*v+.026*sin(u*PI*2+.1*v)),.006-.181*Math.min(1,u*8.7)+.006*cos(19*v),1.405-.655*u+.012*d]
   grid(body,28,24,(i,j)=>scarf(i/28,j/24),elder?'2b2440':'13515c')
   for(let i=1;i<20;i++){
    let z=i/20
    L(body,[scarf(z-.009,.25),scarf(z,.49),scarf(z-.009,.77)],.0013,elder?'4b3f66':i%4?'0c313e':'c29150')
   }
   for(let v of [.08,.13,.88])L(body,list(27,u=>scarf(u,v)),.0028,'f6bd65')
   for(let j=0;j<8;j++){let [x,y,z]=scarf(1,j/7);L(body,[[x,y,z],[x+.005,y,z-.032]],.003,'ddb674')}
  }
 }
 const marks=[]
 const limbs=sides.map(d=>{
  let leg=G(g,'ankle',[d*.099,0,0]),arm=G(body,'arm',[d*.227,0,1.288])
  let shoe=G(leg,'heel');if(ghost)shoe.rotation.z=PI
  O(shoe,[0,-.062,.043],[.056,.136,.037],skin)
  O(shoe,[0,-.143,.036],[.062,.074,.031],skin)
  O(shoe,[0,-.059,.071],[.049,.085,.036],skin)
  O(shoe,[0,.034,.047],[.05,.049,.046],skin)
  S(shoe,[[-.046,.046,.038],[0,.083,.031],[.046,.049,.038]],.0018,ghost?'80536c':'98513a')
  O(shoe,[0,.016,.063],[.05,.054,.06],skin)
  for(let j=0;j<5;j++)O(shoe,[d*(j-2)*.021,-.193+.005*j,.024],[.013,.025,.021],skin)
  const calf=F(leg,[[.057,.039,.041],[.14,.046,.041],[.21,.046,.05],[.34,.074,.075],[.47,.076,.075],[.57,.071,.074],[.86,.096,.094]],elder?'d9c7a8':male?'553545':skin)
  if(b){
   for(let i=0;i<3;i++)ring(leg,[0,0,.145+i*.012],.056,.006,brass)
   for(let i=0;i<16;i++)O(leg,[.057*sin(PI*i/8),.057*cos(PI*i/8),.135],[.011,.011,.013],gold)
   // Fingers across the shin and one thumb at the side. One mark on the right leg kept the shape of a ring.
   if(ghost){
    for(let j=0;j<4;j++){let o=G(leg,'mark',[(j-1.5)*.018,-.052+(j-1.5)**2*.002,.254-.009*Math.abs(j-1.5)]);O(o,[0,0,0],[.007,.005,.035],'664055').rotation.y=.09*d;marks.push(o)}
    let o=G(leg,'mark',[-d*.043,-.026,.262]);O(o,[0,0,0],[.009,.007,.03],'664055').rotation.y=-.4*d;marks.push(o)
    if(d>0){let r=G(leg,'ring mark',[.009,-.0555,.262]);M(r,new T.TorusGeometry(.0092,.0024,7,24),'2a1428').rotation.x=PI/2-.5}
   }
  }
  O(arm,[0,0,-.048],[.074,.082,.104],fabric)
  F(arm,[[-.318,.054,.055],[-.193,.061,.059],[-.111,.069,.063],[-.021,.069,.069]],skin)
  F(arm,[[-.222,.07,.069],[-.141,.073,.076],[-.06,.078,.081],[-.014,.066,.065]],fabric,.016)
  for(let j=0;j<3;j++)ring(arm,[0,0,-.216+.011*j],.069,.005,male?'b18355':brass)
  let elbow=G(arm,'elbow',[0,0,-.302])
  let h=palm(elbow,skin,!male);h.position.z=-.267;h.scale.x=-d
  for(let i=0;i<9;i++){
   let x=(i-4)*.011,z=-.085+.04*sin(i*3.7)
   S(arm,[[x,-.08,z],[x+.002,-.084,z-.009],[x+.003,-.08,z-.014]],.001,'542538')
  }
  let grip=male?closed(elbow,skin):null;if(grip){grip.position.z=-.267;grip.scale.x=-d}
  calf.name='deforming calf';calf.frustumCulled=false
  return {d,leg,arm,elbow,h,grip,calf,rest:calf.geometry.attributes.position.array.slice()}
 })
 let shawl=null
 if(m){
  shawl=G(body,'shawl')
  F(shawl,[[1.27,.232,.156],[1.33,.226,.15],[1.4,.152,.134],[1.46,.127,.122],[1.5,.119,.116],[1.51,.1,.1]],'5d6b84',.035,72)
  F(shawl,[[1.36,.171,.148],[1.41,.158,.146],[1.45,.139,.131]],'6d7c97',.05,72)
  for(let i=0;i<7;i++)L(shawl,[[.03+.012*i,-.142,1.35],[.034+.016*i,-.19,1.2],[.03+.017*i,-.178,1.02]],.011,i%3?'5d6b84':'8b97ad')
  shawl.visible=false
 }
 const pose=(t,p={})=>{
  g.rotation.set(0,p.lie||0,p.heading||0)
  if(shawl)shawl.visible=!!p.shawl
  if(back)back.visible=Math.abs(p.heading||0)>1
  let {run=0,step=0,bend=0,breath=.006,freeze=false}=p
  body.position.z=breath*sin(t*(male?4.8:2.6))+run*.043*Math.cos(2*(t-43.73)*11.53)
  body.rotation.set(bend,.013*sin(t*3.3)+run*.06*sin((t-43.73)*11.53)+(p.lean||0),run*.235*cos((t-43.73)*11.53)+(p.turn||0)+.026*sin(3*t)+.053*sin(step))
  body.position.x=(p.sway||0)+.028*sin(step)
  body.position.z+=.009*Math.sin(step*2)+.005*(p.say||0)
  head.position.y=-.015-.018*(p.fear||0)-.03*(p.reach||0)
  express(t,p)
  for(let {d,leg,arm,elbow,h,grip,calf,rest} of limbs){
   let stride=sin(step+(d===1?0:PI)),swing=d*run*sin((t-43.73)*11.53)
   leg.position.y=.143*stride+.23*swing
   leg.position.z=.095*Math.max(0,cos(step+PI*(d===1?0:1)))**2*(step?1:0)+run*.154*Math.max(0,swing)
   leg.rotation.x=.137*stride+.32*swing
   if(ghost&&step){
    let p=((step/(2*PI)+(d>0?.5:0))%1+1)%1,k=Math.max(0,2*p-1)
    leg.position.y=.455*1.293*(p-k*k*(3-2*k)-.25)
    leg.position.z=.074*sin(PI*k)**2
    leg.rotation.x=.18*sin(PI*k)
    leg.rotation.z=-d*.084
    body.position.z+=.016*sin(PI*k)**2
   }
   if(b){
    if(!step){leg.position.set(d*.099,0,0);leg.rotation.set(0,0,0)}
    leg.updateMatrix()
    const inv=leg.matrix.clone().invert(),a=calf.geometry.attributes.position
    for(let j=0;j<a.count;j++){
     const v=V().fromArray(rest,3*j),joint=V(v.x+d*.099,v.y,v.z).applyMatrix4(inv)
     let f=T.MathUtils.smoothstep(v.z,.264,.38)
     v.lerp(joint,f);a.setXYZ(j,v.x,v.y,v.z)
    }
    a.needsUpdate=true;calf.geometry.computeVertexNormals()
   }
   arm.rotation.set(.023*sin(t*2+d)+swing*.89+.13*stride,-d*(.083+.023*sin(t*4)+.19*run),0)
   elbow.rotation.set(-.103-run*1.42,0,0)
   let hold=(p.raise||0)*(d===(p.side||1)?1:0)
   if(ghost&&step)arm.rotation.x+=-.22*stride
   arm.rotation.x-=.92*hold
   arm.rotation.y+=.14*d*hold
   elbow.rotation.x-=1.69*hold
   elbow.rotation.y+=.48*hold*d
   h.rotation.x=-.21*hold
   if(p.carry&&d<0){arm.rotation.set(-.127,.135,0);elbow.rotation.x=-.271}
   h.rotation.z=ghost?PI:0
   // offer: a forearm held towards the lens, palm up.
   let give=(p.offer||0)*(d===(p.side||1)?1:0)
   if(give){arm.rotation.x-=.62*give;elbow.rotation.x-=.86*give;h.rotation.x=-.12*give}
   // point: a straight arm out to the side.
   const aim=(p.point||0)*(d===(p.side||1)?1:0)
   if(aim){arm.rotation.set(-.35*aim,-d*(.083+1.36*aim),0);elbow.rotation.set(-.1,0,0)}
   arm.visible=true
   if(grip){
    grip.visible=!!(run||(p.carry&&d<0));h.visible=!grip.visible
    if(run){arm.rotation.x=-.18+swing*1.15;elbow.rotation.x=-1.53-.25*swing;grip.rotation.z=d*1.18}
    else grip.rotation.z=0
   }
  }
 }
 return {g,body,head,limbs,pose,skin,marks,shawl}
}
