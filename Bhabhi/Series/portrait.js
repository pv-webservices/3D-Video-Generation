import * as T from 'three'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold,cream} from './forms.js'
const sides=[-1,1],dark='131222',ruby='a31230',brass='ffbd54',pearl='fff5bf'
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i))
const ring=(g,p,r,w,c)=>M(g,new T.TorusGeometry(r,w,8,50),c,p)
/** b ghost, m Maa, w a living young woman, h Bhaiya. None of these is the narrator. */
export function face(head,{b,m,w:young,h:elder,veil},skin,prop){
 const skull=G(head,'sculpt'),male=!m&&!b&&!young,slim=b||young,locks=[],jewels=[]
 let drape=null
 // Face cut in horizontal sections. Map the ink with constant angular density through the turn.
 const sections=[[-164,13,36,-30],[-158,slim?36:m||elder?51:46,62,-27],[-139,slim?62:m?81:elder?84:71,87,-15],[-98,slim?94:m?111:elder?112:103,108,-3],[-72,slim?103:m||elder?116:108,117,2],[-30,b?118:young?115:m?129:elder?123:118,130,6],[2,117,m?128:125,9],[53,120,134,11],[104,116,129,13],[146,89,106,12],[169,51,76,12],[181,1,1,13]]
 const sq=x=>x*x,fall=(x,d)=>Math.exp(-sq(x/d))
 const uv=[],row=88,col=128
 const model=grid(skull,row,col,(i,j)=>{
  let z=-164+345*i/row,a=(2*j/col-1)*PI,k=sections.findIndex(q=>q[0]>=z);k=Math.max(1,k)
  const l=sections[k-1],r=sections[k],val=n=>l[n]+(r[n]-l[n])*(z-l[0])/(r[0]-l[0])
  let x=sin(a)*val(1),y=val(3)-cos(a)*val(2),d=Math.abs(x)
  if(cos(a)>0){
   const nose=fall(x,13)*(26*fall(z+23,40)+16*fall(z+45,11))+10*fall(d-14,7)*fall(z+47,8)
   y-=cos(a)*(nose+10*fall(x,49)*fall(z+89,22)+11*fall(x,41)*fall(z+139,21)+10*fall(d-62,41)*fall(z+35,28)-9*fall(d-47,35)*fall(z-1,18)+6*fall(d-47,39)*fall(z-34,14))
  }
  uv.push(j/col,i/row)
  return [x*.001,y*.001,z*.001]
 },skin)
 model.geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 const geo=model.geometry.attributes.position,original=geo.array.slice()
 const sheet=document.createElement('canvas');sheet.width=1600;sheet.height=768
 const c=sheet.getContext('2d',{alpha:false}),map=new T.CanvasTexture(sheet)
 map.colorSpace=T.SRGBColorSpace;map.generateMipmaps=false;map.minFilter=T.LinearFilter
 model.material=new T.MeshBasicMaterial({map});model.castShadow=true;model.frustumCulled=false
 c.setTransform(800/(PI*130),0,0,-768/345,800,768*181/345)
 function path(d,f,w=0,h='#241424'){
  let p=new Path2D('M'+d)
  if(f){c.fillStyle=f;c.fill(p)}
  if(w){c.strokeStyle=h;c.lineWidth=w;c.stroke(p)}
 }
 function oval(x,y,w,h,f){
  c.beginPath();c.ellipse(x,y,w,h,0,0,PI*2);c.fillStyle=f;c.fill()
 }
 function flush(x,y,w,h,f){
  c.save();c.translate(x,y);c.scale(w,h)
  let grad=c.createRadialGradient(0,0,.05,0,0,1);grad.addColorStop(0,f);grad.addColorStop(1,'transparent');oval(0,0,1,1,grad);c.restore()
 }
 const soot='#1b1120',red=b?'#741636':m?'#8f3836':'#6f2834'
 function paint(t,p){
  let {look=0,up=0,fear=0,blink=0,grin=.02,say=0,doubt=0,warm=0,anger=0}=p
  let panic=fear,shut=Math.min(1,blink),jaw=Math.min(1,say),smile=b?grin:0
  c.fillStyle='#'+skin;c.fillRect(-420,-180,840,380)
  c.lineCap=c.lineJoin='round'
  // Painted planes, asymmetrical bounce and rim.
  path('35 185 Q85 61 80 19 Q84 -26 60 -46 L75 -79 L19 -162 L212 -181 L226 190Z',b?'#54466e70':'#97264435')
  for(let d of sides){
   c.save();c.scale(d,1)
   flush(78,-39,51,36,b?'#41223cc9':'#e337485a')
   path('117 -67 Q151 -6 133 68 L197 64 L195 -92Z',d>0?'#7fb3f359':b?'#878be378':'#ffb97695')
   if(male)for(let j=0;j<98;j++){
    let x=5+(j*41.15)%133,y=-101-51*(.5+.5*sin(j*8.56))+x*x*.002
    if(x<57&&y>-110)continue
    path(x+' '+y+'l-1 -3',null,.94,'#4c1f30aa')
   }
   if(b){
    flush(56,0,77,58,'#211126')
    path('18 13 Q42 44 95 30 Q123 12 88 -23 L93 -33 L75 -27 L61 -48 L58 -33 L39 -33 L26 -18Z','#331931dc')
    for(let i=0;i<5;i++){
     let x=30+12*i
     path(x+' -19 l'+(4*i-7)+' -17 l-4 -7 l'+(7+i)+' '+(-10-9*sin(i*3.4+d)),null,1.3,'#672344')
    }
   }else flush(53,4,57,42,m?'#662239ad':'#882d3a64')
   let cx=m?54:53,y=m?-1:2,h=(b?20+4*grin:m?9+6*panic:young?12+7*panic-2*warm:elder?8+10*panic-2*anger:10+9*panic)*(1-shut)
   c.save();c.translate(cx,y);c.scale(b?1.13:m?.99:1,1)
   let eye='-29 -2 C-20 '+(1.36*h)+' 12 '+(1.32*h+4)+' 31 3 Q9 '+(-2*h-5)+' -29 -2Z'
   if(shut<.9){
    path(eye,b?'#ebffff':'#ffefe0',1.55)
    c.save();c.clip(new Path2D('M'+eye))
    let x=d*look*13-2,z=up*8+(m?1:0),r=b?2:m?10:panic>.75?7.6:10
    if(!b){
     oval(x,z,r+1,r+2,'#2b1620');oval(x,z-1,r-1,r,'#7f3523')
     path('-31 19 H33 V4 Q4 11 -31 3Z','#773e5b4f')
    }
    oval(x,z,r*.68,r*.84,soot)
    if(!b){oval(x-3*d,z+4,2.3,2.6,'#fffceb');oval(x+4*d,z-4,1.1,1.1,'#ffdc99')}
    c.restore()
   }
   path('-30 -2 C-19 '+(1.36*h+1)+' 12 '+(1.32*h+5)+' 32 3 L'+(male?'33 6':'41 11'),null,male?2.3:3.6,soot)
   if(!male)path('21 '+(h*.66)+' L39 14 L30 1Z',soot)
   path('-19 '+(-h-2)+' q12 -8 29 -4',null,1.35,b?'#1b1120':'#852a39')
   if(m||b)path('-27 -12 q6 -13 29 -15 M27 -9 l12 -3 M27 -6 l9 1',null,1.13,b?'#514763':'#85323b')
   c.restore()
   // Brow heads lead the outer corner.
   c.save();c.translate(52,34+(b?0:panic*9-anger*9)+d*doubt*6)
   c.rotate((b?.28-smile*.16:-.36*panic+.4*anger)+.09*d*doubt)
   path('-34 -2 Q-35 6 -32 6 Q1 12 15 11 Q31 10 44 -5 Q21 6 10 4 L-31 -3Z',m?'#45202a':soot)
   for(let i=0;i<6;i++)path((-33+i*5)+' 1l-3 8',null,1.36,soot)
   c.restore()
   for(let j=0;j<6;j++)path((54+j*6)+' '+(-38+sin(j*2)*3)+' l2 5',null,.9,b?'#523655':'#913742')
   if(m)path('21 -48 Q49 -72 46 -100 M44 -121 L34 -131 M20 66 Q43 61 60 66 M17 74 Q24 71 37 73',null,1.38,'#8b3838')
   c.restore()
  }
  if(!male){oval(0,51,b?9:6.7,b?10:7.7,'#a60d2c');oval(-1,53,2,2,'#ff8074')}
  if(b||young)path('-4 78 L-2 136 L6 136 L3 93Z','#aa1329')
  if(elder)path('0 -56 Q-18 -53 -42 -68 Q-56 -75 -66 -62 Q-58 -85 -33 -81 Q-12 -78 0 -71 Q12 -78 33 -81 Q58 -85 66 -62 Q56 -75 42 -68 Q18 -53 0 -56Z',soot,1.3)
  path('2 25 L-12 -42 L-7 -50 L6 -54 L19 -48 L13 -38Z',b?'#755776':'#b14742')
  path('1 28 Q2 2 -10 -38 L-5 -47 L0 -48 M-19 -48 Q-16 -45 -10 -49 M8 -50 Q13 -45 19 -48',null,1.62)
  path('-5 -39 L0 -42',null,2.6,b?'#fbf1ee':'#ffb284')
  if(male&&!elder)for(let d of sides){
   c.save();c.scale(d,1);for(let j=0;j<16;j++)path((4+j*2)+' '+(-61-j*.45)+'l5 -5',null,1.16,'#482836');c.restore()
  }
  let w=b?37+59*smile:29+6*jaw+4*panic,h=b?3+11*smile+16*jaw:.5+22*jaw,tip=b?27*smile:11*warm-8*panic-1
  c.save();c.translate(0,-83)
  const lips=(-w)+' '+tip+' Q0 '+(-tip+10+(b?5:0))+' '+w+' '+(tip+1)+' Q0 '+(-tip-2*h)+' '+(-w)+' '+tip+' Z'
  if(!b){
   const w0=w;w*=.92-.28*jaw
   let lip=(-w)+' '+tip+' Q'+(-w)+' '+(4+h*.39)+' 0 '+(4+h*.39)+' Q'+w+' '+(4+h*.39)+' '+w+' '+tip+' Q'+(w*.66)+' '+(-h-.6)+' 0 '+(-h)+' Q'+(-w*.69)+' '+(-h-.6)+' '+(-w)+' '+tip+'Z'
   if(jaw<.09)path((-w0)+' '+tip+' Q0 '+(7+doubt*2-22*warm)+' '+w0+' '+tip,null,male?2.1:3.6,red)
   else path(lip,'#2c0c1d',male?1.6:3.3,red)
   if(jaw>.31){
    c.save();c.clip(new Path2D('M'+lip))
    path('-38 25 V-2 Q0 3 38 -2 V25Z','#fff3d6')
    oval(1,-h,18,h*.35,'#bb5261');c.restore()
   }
  }else{
  path(lips,'#2c0c1d',male?1.9:4,red)
  if(h>1){
   c.save();c.clip(new Path2D('M'+lips))
   if(b||h>7)path('-109 46 L-109 '+(tip-3)+' Q0 '+(-tip-11)+' 109 '+(tip-3)+' L109 46Z','#fff2d3')
   if(b)for(let j=-9;j<=9;j++)path(j*9+' -21 l2 44',null,.95,'#481c25')
   else oval(3,-h,20,h*.35,'#bd5160')
   c.restore()
  }
  if(b)for(let d of sides){c.save();c.scale(d,1);path(w+' '+tip+' l12 8 l-2 -7 l17 16',null,1.45,red);c.restore()}
  }
  path('-15 '+(-h-6)+' q16 -4 28 0',null,2.1,red)
  c.restore()
  // The jaw is part of the silhouette, not a second mesh.
  for(let k=0;k<geo.count;k++){
   let z=original[3*k+2];geo.setZ(k,z-.014*jaw*T.MathUtils.smoothstep(-z,.09,.164))
  }
  geo.needsUpdate=true;map.needsUpdate=true
 }
 for(const d of sides){
  let ear=G(skull,'ear',[d*.119,-.01,-.022]);ear.scale.x=d
  O(ear,[.006,0,0],[.026,.017,.041],skin)
  S(ear,[[0,-.016,.008],[.014,-.017,.024],[.022,-.014,.009],[.009,-.017,-.014]],.0019)
  if(!male){
   let j=G(ear,'jhumka',[.01,-.014,-.029]);jewels.push(j)
   O(j,[0,0,0],[.008,.006,.008],gold);ring(j,[0,0,-.017],.015,.002,gold).rotation.x=PI/2
   F(j,[[-.048,.018,.018],[-.042,.016,.016],[-.032,.004,.004]],brass)
   for(let i=-2;i<=2;i++)O(j,[i*.007,-.009,-.051],[.003,.004,.004],pearl)
  }
 }
 if(b||young){
  ring(skull,[.033,-.148,-.065],.021,.0022,gold).rotation.x=PI/2
  O(skull,[.033,-.149,-.087],[.004,.004,.005],ruby)
  L(skull,[[.052,-.149,-.066],[.103,-.124,-.085],[.134,-.065,-.074],[.13,-.03,-.052]],.0014,gold)
 }
 if(m)O(skull,[.019,-.135,-.046],[.004,.004,.004],gold)
 if(male){
  O(skull,[0,.069,.052],[.127,.102,.145],dark)
  O(skull,[0,.016,.11],[.137,.144,.09],dark)
  for(const d of sides){
   L(skull,[[.074*d,.027,.148],[d*.116,-.019,.094],[d*.122,-.043,.05],[d*.111,-.052,-.014]],.031,dark,[1,1,.78,.15])
   for(let i=0;i<9;i++)S(skull,[[.097*d,-.094,.122],[d*.124,-.055,.068+.003*i],[d*.12,-.043,.009+.004*i]],.0013,'403450')
  }
  if(elder)for(let j=0;j<19;j++){
   let a=j/18,x=.212*a-.106,curl=[[x*.72+.012,-.112-.03*Math.cos(x*9),.118+.02*Math.cos(x*8)],[x*.98,-.05,.184-2.4*x*x],[x*1.02,.05,.188-2.6*x*x],[x*.96,.13,.1-.8*x*x]]
   L(skull,curl,.021,dark,[.7,1,1,.4]);S(skull,curl.map(([x,y,z])=>[x,y-.012,z+.018]),.0016,'3d3350')
  }
  else for(let j=0;j<23;j++){
   const a=(j*.618)%1,x=.147*a-.095,y=-.094+.026*sin(6*j),z=.132+.022*sin(j*3.1)+.022*a
   let curl=[[x+.057,y+.128,z-.027],[x+.027,y+.032,z+.034],[x-.029,y-.014,z],[x-.038,y-.029,z-.041],[x-.008,y-.04,z-.071+.02*sin(j)]]
   L(skull,curl,.025,dark,[.5,1.2,1,.55,.02])
   S(skull,curl.map(([x,y,z])=>[x,y-.021,z+.003]),.00185,j%2?'43314b':'353454')
  }
  if(!elder)S(skull,[[.038,-.133,.136],[-.007,-.15,.105],[-.036,-.147,.057],[-.021,-.145,.047]],.006,dark)
 }else{
  for(const d of sides){
   const path=(u,v)=>[d*(.002+.142*sin(u*1.52)),.02-.146*cos(u*1.38)+.084*v,.13+.047*v-.134*u*u+.015*sin(5*u)]
   grid(skull,28,20,(i,j)=>path(i/28,j/20),dark)
   for(let j=0;j<17;j++)L(skull,list(18,u=>path(u,j/16)),.007,m?j%3?'352736':'958589':j%3?dark:'352239')
  }
  // Two smooth wings from the centre parting give the young women a real hairline.
  if(young)for(const d of sides)for(let j=0;j<9;j++){
   const q=j/8,wing=u=>[d*(.003+.139*sin(u*1.5)),-(.131+.009*q)*cos(u*1.36)-.002,.137-.03*q*(1-.35*u)-.168*u*u]
   L(skull,list(18,u=>wing(u)),.0075,j%4===2?'352239':dark)
  }
  let sari=m?'a54a24':veil||'920c30'
  function hood(u,v){
   let a=u*PI*.52,drop=Math.max(0,v-.46)/.54
   return [sin(a)*(.164+.045*v+.057*drop),-.098+.12*(1-cos(a))+.36*v-.153*drop,.207*cos(a)-.012-.048*v-.516*drop]
  }
  grid(skull,24,56,(i,j)=>hood(j/28-1,i/24),sari)
  for(let j of [0,.045,.12])L(skull,list(41,u=>hood(2*u-1,j)),j===.045?.005:.0026,gold)
  for(let j=0;j<=40;j++)O(skull,hood(j/20-1,.081),[.003,.003,.004],pearl)
  if(b||young){
   L(skull,[[0,-.102,.192],[0,-.138,.145],[0,-.142,.095]],.0025,gold)
   O(skull,[0,-.144,.101],[.014,.005,.017],brass)
   O(skull,[0,-.15,.101],[.009,.005,.012],ruby)
   if(veil){
    // Bridal ghoonghat. It hangs clear of the nose and folds up onto the hood.
    drape=G(skull,'ghoonghat',[0,-.06,.2]);drape.scale.setScalar(1.03)
    const cloth=(u,v)=>{let a=(u-.5)*PI*1.04;return [.19*sin(a)*(1+.1*v),-.055-.112*cos(a)*Math.min(1,.45+v)-.012*v+.008*cos(u*PI*9)*v,-.43*v]}
    grid(drape,20,56,(i,j)=>cloth(j/56,i/20),sari)
    for(let v of [.93,.975,1])L(drape,list(33,u=>cloth(u,v)),v===.975?.005:.0032,gold)
    for(let i=0;i<5;i++)for(let j=0;j<9;j++){let [x,y,z]=cloth(.1+j*.1,.2+i*.145);O(drape,[x,y-.003,z],[.004,.003,.006],brass)}
   }
   if(b)for(let d of sides){
    let h=G(skull,'curtain',[d*.098,-.167,.136]);locks.push(h)
    for(let j=0;j<44;j++){
     let r=j/43,a=d*(r-.5),bump=.02*sin(j*13)
     L(h,[[-d*.048+a*.08,.071,.028],[a*.169,.014,.003],[a*.196+.003*sin(j),-.016+bump*.25,-.078],[a*.197+.012*sin(j),-.038+bump,-.169],[a*.189-.016*cos(j),-.031+bump,-.31],[a*.18+.011*sin(j),-.023+bump,-.481-.075*sin(j*23)]],.0055,j%6?'100e1e':'302134',[.9,1,1,1,.95,.025])
    }
   }
  }
 }
 return (t,p)=>{
  let {yaw=0,pitch=0,tilt=0,hairOpen=1}=p
  head.rotation.set(pitch+.013*sin(t*5.23)+.012*(p.say||0),tilt+.012*cos(t*3.6),yaw+.018*sin(t*2.99),'ZXY')
  paint(t,{...p,doubt:p.doubt??.33*sin(t*4),look:(p.look||0)+.032*sin(t*16)})
  locks.forEach((g,i)=>{let d=i?1:-1;g.position.x=d*(.071+.074*hairOpen);g.position.y=-.161+.124*hairOpen;g.rotation.y=-d*(.016+.07*hairOpen+.016*sin(t*4+i))-.39*tilt;g.scale.x=1-.87*hairOpen})
  if(drape){let f=p.veil??0;drape.visible=f>.02;drape.rotation.x=-1.9*(1-f);drape.scale.z=.35+.68*f}
  jewels.forEach(e=>e.rotation.y=.096*sin(t*6)-.82*tilt)
 }
}
