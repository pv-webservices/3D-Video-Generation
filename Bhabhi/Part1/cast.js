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
function face(head,b,m,skin,prop){
 const skull=G(head,'face'),smile=b?'8a1233':m?'953835':'8c4335'
 const eyes=[],locks=[],jewels=[]
 const rows=[[-.207,.028,.035,-.058],[-.198,.064,.077,-.039],[-.17,.099,.116,-.021],[-.13,.14,.145,-.006],[-.072,.166,.168],[-.035,.178,.179],[.019,.183,.182],[.067,.186,.184],[.119,.182,.177],[.167,.158,.158],[.202,.107,.123],[.219,.056,.073],[.222,.001,.001]]
 F(skull,rows,skin,0,64)
 const cheek=b?'716181':m?'ae5b4d':'bf654a'
 const nose=F(skull,[[-.074,.006,.006,-.176],[-.067,.027,.017,-.179],[-.053,.026,.026,-.185],[-.035,.021,.025,-.179],[.02,.013,.013,-.173],[.043,.004,.005,-.175]],skin)
 for(const d of sides){
  O(skull,[d*.017,-.195,-.063],[.007,.004,.003],kajal)
  O(skull,[d*.177,.005,-.023],[.032,.026,.057],skin)
  O(skull,[d*.187,-.014,-.021],[.014,.008,.032],cheek)
  if(m||b){
   O(skull,[d*.181,-.015,-.066],[.014,.012,.017],brass)
   let e=G(skull,'jhumka',[d*.18,-.016,-.072]);jewels.push(e)
   L(e,[[0,0,0],[0,0,-.027]],.002,brass)
   F(e,[[-.047,.025,.025],[-.042,.023,.023],[-.031,.017,.017],[-.026,.004,.004]],gold)
   for(let i=0;i<9;i++)O(e,[.021*sin(i*.698),.021*cos(i*.698),-.05],[.004,.004,.006],pearl)
  }
  let pivot=G(skull,'eye',[d*.077,-.161,.008])
  pivot.rotation.z=d*.39
  const eye=G(pivot,'blink'),iris=G(eye,'gaze',[0,-.037,0])
  if(b||m)O(pivot,[0,.006,-.009],[.082,.02,.077],b?'45314f':'ac5348')
  if(b)O(pivot,[0,-.002,0],[.072,.026,.069],'21142e')
  O(eye,[0,-.004,0],[.066,.034,b?.056:.049],kajal)
  O(eye,[0,-.007,-.002],[.062,.034,b?.052:.044],b?'edffff':'fff1da')
  if(!b){
   O(iris,[0,0,0],[.032,.009,.036],'311420')
   O(iris,[0,-.004,-.001],[.028,.007,.032],m?'74352a':'975028')
   O(iris,[0,-.009,.003],[.020,.005,.024],'180f1a')
   O(iris,[-.009,-.014,.015],[.007,.002,.007],'fffede')
   O(iris,[.01,-.013,-.013],[.003,.002,.003],pearl)
  }else{
   O(iris,[0,-.004,0],[.007,.005,.009],'14091e')
   O(iris,[-.002,-.009,.004],[.0016,.001,.0016],pearl)
   for(let i=0;i<6;i++){
    let a=PI*.31*i+.3
    S(pivot,list(6,(u,k)=>[d*(.06+.016*u)*cos(a)+.002*sin(3*k),-.019+.014*u,(-.055-.043*u)*sin(a)]),.0013,'382034')
   }
  }
  S(eye,[[-d*.062,-.01,0],[-d*.028,-.027,b?.047:.04],[d*.019,-.027,b?.052:.044],[d*.056,-.019,.022],[d*.076,-.005,.032]],b?.005:.004,kajal)
  S(pivot,[[-d*.039,-.016,-.044],[.004,-.018,-.056],[d*.046,-.009,-.042],[d*.061,-.002,-.023]],m?.003:.0019,b?'1f122b':cheek)
  if(m||b)for(let i=0;i<4;i++)S(eye,[[d*(.032+.007*i),-.021,.034-.004*i],[d*(.046+.007*i),-.022,.045-.004*i],[d*(.048+.009*i),-.018,.053-.005*i]],.0019,kajal)
  let brow=G(pivot,'brow',[0,-.021,.067])
  L(brow,[[-d*.06,.004,.001],[-d*.03,-.005,.012],[d*.008,-.004,.016],[d*.042,.001,.011],[d*.074,.015,-.009]],m?.007:b?.006:.011,m?'4e3032':dark,[.27,1,.97,.63,.02])
  eyes.push({eye,iris,d,brow})
  if(m){
   S(skull,[[d*.034,-.186,.055],[d*.077,-.179,.072],[d*.127,-.131,.047]],.0019,'764034')
   S(skull,[[d*.033,-.18,-.037],[d*.095,-.165,-.069],[d*.149,-.096,-.041]],.002,'884434')
   for(let i=0;i<3;i++)S(skull,[[d*.108,-.137,-.058-.01*i],[d*.13,-.122,-.044-.012*i],[d*.152,-.095,-.055-.013*i]],.0014,cheek)
   S(skull,[[d*.039,-.171,-.061],[d*.059,-.149,-.086],[d*.072,-.126,-.14]],.002,cheek)
  }
 }
 const mouth=G(skull,'lips',[0,-.156,-.113])
 const path=(u,v)=>[.11*u,.037*u*u,v]
 for(const c of ['3c0a20',smile,b?'b52e48':smile,'fff4dc']){
  let lip=grid(mouth,2,36,(i,j)=>path((j-18)/18,0),c)
  lip.frustumCulled=false
 }
 const teeth=[]
 if(b)for(let i=-6;i<=6;i++){
  let tooth=O(mouth,[0,0,0],[.008,.004,.012],'e6cfad')
  teeth.push({tooth,u:i/7})
 }
 function talk(o,grin){
  let w=b?.073+.048*grin:m?.052:.056
  for(const {tooth,u} of teeth){
   let x=w*u,q=1-u*u,z=.048*grin*u*u+q*(.003+o*.033+.009*grin)
   let size=q*(.003+.011*o+.007*grin)*(Math.abs(u)>.53?1.45:1)
   tooth.visible=o+grin>.32;tooth.scale.set(w*.066,.0036,size)
   tooth.position.set(x,.144-Math.sqrt(.16**2-x*x)-.47*z,z-size*.84)
   tooth.rotation.x=.28
  }
  mouth.children.slice(0,4).forEach((lip,k)=>{
   const a=lip.geometry.attributes.position
   for(let i=0;i<=2;i++)for(let j=0;j<=36;j++){
    const u=(j-18)/18,q=1-u*u,r=i/2
    const mid=(b?.048*grin:-.012)*u*u
    const open=q*(.0025+o*.033+(b?.009*grin:0))
    const h=[open*(r*2-1),open+q*(.009+.004*cos(u*11))*r,-open-.013*q*r,open-q*(.003+.005*o)*r][k]
    const z=mid+h, x=w*u
    a.setXYZ(i*37+j,x,.148-Math.sqrt(Math.max(.001,.16**2-x*x))-.47*z-(k===0?0:k===3?.001:.002+.003*sin(PI*r))*q,z)
   }
   a.needsUpdate=true;lip.geometry.computeVertexNormals()
  })
 }
 if(b||m){
  O(skull,[0,-.187,.083],[m?.016:.012,.005,m?.016:.016],ruby)
  O(skull,[.022,-.204,-.055],[.006,.005,.006],brass)
  if(b){
   prop(skull,'hoop',gold,[.054,-.205,-.078]).rotation.x=PI/2
   let p=list(25,u=>[.084+.102*u,-.204+.171*u**1.7,-.094-.019*sin(PI*u)+.029*u])
   L(skull,p,.0016,gold);p.forEach((x,j)=>{if(j%2===0)O(skull,x,[.003,.003,.003],gold)})
   for(let i=0;i<3;i++)O(skull,[.053+.009*i,-.206,-.115+.002*i],[.005,.004,.006],i===1?ruby:pearl)
   for(const d of sides)for(let j=0;j<3;j++){
    let x=d*(.095+.012*j)
    S(skull,[[x,-.144,-.056],[x-.014*d,-.139,-.086],[x+.002*d,-.12,-.102],[x-.021*d,-.12,-.137]],.0015,'55334e')
   }
  }
  O(skull,[0,.011,.153],[.183,.178,.085],m?'463137':dark)
  for(let d of sides){
   L(skull,[[d*.095,-.118,.136],[d*.169,-.094,.074],[d*.187,-.046,.01],[d*.17,-.037,-.196],[d*.174,.027,-.332]],.025,m?'493336':hair,[1,1,.79,.62,.03])
   for(let k=0;k<6;k++)S(skull,[[d*.096,-.144,.125],[d*(.16+.003*k),-.112,.088],[d*(.178+.002*k),-.069,-.043],[d*(.152+.008*k),-.067,-.247]],.0023,k%2?'473146':dark)
  }
  // Parted hair under the double gold edging of the veil.
  for(const d of sides)for(let i=0;i<12;i++){
   let h=i/12
   L(skull,[[d*.004,-.139+.09*h,.159+.046*h],[d*.085,-.154+.078*h,.134+.055*h],[d*.154,-.109+.075*h,.092+.056*h],[d*.189,-.053+.074*h,.027],[d*.184,-.014+.05*h,-.073]],.019,m?(i%3?'493238':'99817a'):(i%4?dark:'41334b'),[.7,1,1,.64,.1])
  }
  const sari=m?'bd691d':'9f0d2e'
  function hood(u,v){
   let a=u*PI*.55,drop=Math.max(0,v-.45)/.55
   return [sin(a)*(.219+.019*v+.063*drop),-.133+.15*(1-cos(a))+.40*v-.22*drop,.267*cos(a)-.024-.087*v-.45*drop]
  }
  grid(skull,21,50,(i,j)=>hood(j/25-1,i/21),sari)
  for(let j of [0,.045,.12])L(skull,list(41,u=>hood(2*u-1,j)),j===.045?.008:.004,j===.045?'e7a13f':gold)
  for(let j=0;j<=32;j++)O(skull,hood(j/16-1,.081),[.005,.006,.005],pearl)
  if(b){
   L(skull,[[0,-.146,.219],[0,-.175,.165],[0,-.187,.127]],.0038,gold)
   O(skull,[0,-.188,.133],[.021,.007,.024],brass)
   O(skull,[0,-.195,.133],[.013,.005,.016],ruby)
   for(const d of sides){
    let h=G(skull,'curtain',[d*.113,-.167,.156]);locks.push(h)
    for(let j=0;j<38;j++){
     let r=j/37,l=.399+.072*sin(j*23)+.056*r
     let a=d*(r-.5),bump=.023*sin(j*13)
     L(h,[[-d*.058+a*.047,.078,.064],[a*.128,.008,.001],[a*.176,-.044+bump*.25,-.078],[a*.181+.008*sin(j),-.064+bump,-.169],[a*.184-.008*cos(j),-.055+bump,-.29],[a*.18+.007*sin(j),-.037+bump,-l]],.006,j%5?'171424':'36263c',[.75,1,1,1,.76,.025])
    }
   }
  }
 }else{
  O(skull,[0,.035,.115],[.205,.191,.143],dark)
  for(const d of sides){
   O(skull,[d*.165,.012,.078],[.039,.11,.106],hair)
   for(let i=0;i<6;i++)S(skull,[[d*.181,-.07,.12],[d*.2,-.031,.07+i*.006],[d*.194,-.032,-.021+.01*i]],.006,'34232b')
   for(let i=0;i<24;i++){
    let x=.034+(i%8)*.012,z=-.158+.016*Math.floor(i/8)+.003*sin(i*15)
    let y=-Math.sqrt(Math.max(.001,(.142+(z+.15)*.54)**2-x*x))
    S(skull,[[d*x,y,z],[d*x+.003,y+.002,z-.006],[d*x+.004,y+.006,z-.009]],.0014,'63352e')
   }
   L(skull,[[d*.003,-.18,-.083],[d*.026,-.178,-.085],[d*.048,-.159,-.094],[d*.075,-.135,-.107]],.007,'44252a',[.12,1,.78,.03])
  }
  for(let j=0;j<15;j++){
   let h=j/14
   L(skull,[[.149-.012*h,-.073+.05*h,.13],[.08,-.155+.085*h,.166+.048*h],[-.057,-.16+.106*h,.199+.049*h],[-.141,-.137+.064*h,.161+.021*h],[-.191+.043*h,-.083-.06*h,.063+.091*h]],.028,j%4?'251823':'422631',[.26,1,1.15,.9,.03])
  }
  L(skull,[[.046,-.163,.193],[-.018,-.19,.159],[-.072,-.18,.131],[-.097,-.175,.09]],.015,hair,[1,1,.65,.02])
 }
 return (t,p)=>{
  const {yaw=0,pitch=0,tilt=0,look=0,up=0,fear=0,say=0,grin=.3,blink=0,hairOpen=1}=p
  head.rotation.set(pitch,tilt,yaw,'ZXY')
  for(const {eye,iris,d,brow} of eyes){
   eye.scale.z=(1-.94*blink)*(.9+.16*fear)
   iris.position.set(.023*look,-.037+.003*Math.abs(look),.013*up)
   brow.position.z=.062+fear*.017+(b?.001:sin(t*3)*.002)
   brow.rotation.y=d*(b?-.22+grin*.12:.04+.48*fear)
  }
  locks.forEach((g,i)=>{let d=i?1:-1;g.position.x=d*(.088+.092*hairOpen);g.position.y=-.171+.134*hairOpen;g.rotation.y=-d*(.013+.126*hairOpen+.024*sin(t*4+i));g.scale.x=1-.74*hairOpen})
  jewels.forEach(e=>e.rotation.y=.13*sin(t*6)-.7*tilt)
  talk(say,grin)
 }
}
export function actor(scene,role,prop){
 const b=role==='bride',m=role==='maa',male=!m&&!b
 const skin=b?'bcc1dc':m?'cc8055':'e79764',sari=b?'b10e2f':'da8326'
 let g=G(scene,role),body=G(g,'breathe'),head=G(body,'neck',[0,0,1.64])
 const express=face(head,b,m,skin,prop)
 F(body,[[1.265,.156,.094],[1.345,.135,.114],[1.402,.086,.079],[1.518,.08,.082],[1.61,.108,.105]],skin)
 let fabric=male?'edd4aa':b?'93102e':'914228'
 F(body,[[.714,.237,.158],[.78,.234,.147],[.96,.182,.123],[1.055,.166,.111],[1.216,.209,.151],[1.292,.219,.139],[1.344,.196,.107],[1.374,.097,.087]],fabric,.012,60)
 if(!male){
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
  let veil=G(body,'veil fall')
  for(let d of sides){
   let pos=(u,v)=>[d*(.182+u*.073+v*.064),.061-u*.165-.027*sin(v*PI),1.68-u*.93+.024*cos(PI*v)]
   grid(veil,18,12,(i,j)=>pos(i/18,j/12),sari)
   L(veil,list(15,u=>pos(u,0)),.008,gold)
  }
  if(!b)L(body,[[-.113,-.049,1.394],[-.089,-.115,1.325],[0,-.169,1.246],[.104,-.115,1.31],[.131,-.052,1.36]],.006,gold)
 }else{
  F(body,[[1.343,.116,.107],[1.395,.102,.099]],'fff0cf')
  L(body,[[0,-.106,1.39],[0,-.155,1.23],[0,-.119,1.04]],.012,'b58557')
  for(let i=0;i<4;i++)O(body,[0,-.152+.007*cos(i*1.9),1.319-i*.056],[.009,.008,.009],brass)
  for(let d of sides){
   let scarf=(u,v)=>[d*(.106+.091*v+.026*sin(u*PI*2+.1*v)),.006-.181*Math.min(1,u*8.7)+.006*cos(19*v),1.405-.655*u+.012*d]
   grid(body,28,24,(i,j)=>scarf(i/28,j/24),'28525c')
   for(let v of [.08,.13,.88])L(body,list(27,u=>scarf(u,v)),.0028,'f6bd65')
   for(let j=0;j<8;j++){let [x,y,z]=scarf(1,j/7);L(body,[[x,y,z],[x+.005,y,z-.032]],.003,'ddb674')}
  }
 }
 const limbs=sides.map(d=>{
  let leg=G(g,'ankle',[d*.099,0,0]),arm=G(body,'arm',[d*.227,0,1.288])
  let shoe=G(leg,'heel');if(b)shoe.rotation.z=PI
  O(shoe,[0,-.062,.043],[.056,.136,.037],skin)
  O(shoe,[0,-.143,.036],[.062,.074,.031],skin)
  O(shoe,[0,-.059,.071],[.049,.085,.036],skin)
  O(shoe,[0,.034,.047],[.05,.049,.046],skin)
  S(shoe,[[-.046,.046,.038],[0,.083,.031],[.046,.049,.038]],.0018,b?'80536c':'98513a')
  O(shoe,[0,.016,.063],[.05,.054,.06],skin)
  for(let j=0;j<5;j++)O(shoe,[d*(j-2)*.021,-.193+.005*j,.024],[.013,.025,.021],skin)
  const calf=F(leg,[[.057,.039,.041],[.14,.046,.041],[.21,.046,.05],[.34,.074,.075],[.47,.076,.075],[.57,.071,.074],[.86,.096,.094]],male?'553545':skin)
  if(b){
   for(let i=0;i<3;i++)ring(leg,[0,0,.145+i*.012],.056,.006,brass)
   for(let i=0;i<16;i++)O(leg,[.057*sin(PI*i/8),.057*cos(PI*i/8),.135],[.011,.011,.013],gold)
   for(let j=0;j<4;j++)O(leg,[(j-1.5)*.018,-.052+(j-1.5)**2*.002,.254-.009*Math.abs(j-1.5)],[.007,.005,.035],'664055').rotation.y=.09*d
  }
  O(arm,[0,0,-.048],[.074,.082,.104],fabric)
  F(arm,[[-.318,.054,.055],[-.193,.061,.059],[-.111,.069,.063],[-.021,.069,.069]],skin)
  F(arm,[[-.222,.07,.069],[-.141,.073,.076],[-.06,.078,.081],[-.014,.066,.065]],fabric,.016)
  for(let j=0;j<3;j++)ring(arm,[0,0,-.216+.011*j],.069,.005,male?'b18355':brass)
  let elbow=G(arm,'elbow',[0,0,-.302])
  let h=palm(elbow,skin,!male);h.position.z=-.267;h.scale.x=-d
  calf.name='deforming calf';calf.frustumCulled=false
  return {d,leg,arm,elbow,calf,rest:calf.geometry.attributes.position.array.slice()}
 })
 const pose=(t,p={})=>{
  let {run=0,step=0,bend=0,breath=.006,freeze=false}=p
  body.position.z=breath*sin(t*(male?4.8:2.6))+run*.035*Math.cos(2*t*19)
  body.rotation.set(bend,.013*sin(t*3.3)+run*.076*sin(t*19),run*.18*cos(t*19))
  express(t,p)
  for(let {d,leg,arm,elbow,calf,rest} of limbs){
   let stride=sin(step+(d===1?0:PI)),swing=d*run*sin(t*19)
   leg.position.y=.143*stride+.23*swing
   leg.position.z=.095*Math.max(0,cos(step+PI*(d===1?0:1)))**2*(step?1:0)+run*.1*Math.max(0,swing)
   leg.rotation.x=.137*stride+.32*swing
   if(b&&step){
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
   elbow.rotation.x=-.103-run*1.42
  }
 }
 return {g,body,head,limbs,pose,skin}
}
