import * as T from 'three'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold,cream} from './forms.js'
const sides=[-1,1],dark='131222',ruby='a31230',brass='ffbd54',pearl='fff5bf'
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i))
const ring=(g,p,r,w,c)=>M(g,new T.TorusGeometry(r,w,8,50),c,p)
/** Light on painted skin. The stage sets it for each scene. */
export const tone={value:'#ffe9db'}
/** A sculpted head with ink painted on it. Returns place(t,p), which turns the head, and paint(eyes,mouth), which inks it just before the frame is drawn. */
export function face(neck,kind,id,skin){
 const head=G(neck,'face')
 const boy=kind==='boy',chief=kind==='chief',old=kind==='priest',m=kind==='ma',papa=kind==='papa',b=chief||kind==='mob'
 const width=b?[1,1,1.02,1,.95,1.08,.96,1.06,.93][id]:old?.978:boy?1.012:papa?1.035:1
 head.scale.set(3*width,3.02,b?(chief?3.19:2.8+id*.055):3)
 const skull=G(head,'sculpt'),male=!m&&!b,locks=[],jewels=[]
 // Face cut in horizontal sections. Map the ink with constant angular density through the turn.
 const sections=[[-164,13,36,-30],[-158,b?36:m?51:46,62,-27],[-139,b?62:m?81:71,87,-15],[-98,b?94:m?111:103,108,-3],[-72,b?103:m?116:108,117,2],[-30,b?118:m?129:118,130,6],[2,117,m?128:125,9],[53,120,134,11],[104,116,129,13],[146,89,106,12],[169,51,76,12],[181,1,1,13]]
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
 const sheet=document.createElement('canvas');sheet.width=b&&id>3?1152:1600;sheet.height=b&&id>3?576:768
 const c=sheet.getContext('2d',{alpha:false}),map=new T.CanvasTexture(sheet)
 map.colorSpace=T.SRGBColorSpace;map.generateMipmaps=false;map.minFilter=T.LinearFilter
 model.material=new T.MeshBasicMaterial({map});model.castShadow=true;model.frustumCulled=false
 c.setTransform(sheet.width/(2*PI*130),0,0,-sheet.height/345,sheet.width*.5,sheet.height*181/345)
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
 /** eyes holds change, lid and gaze for the left and right eye. mouth holds smile. */
 function paint(t,p,eyes,mouth){
  let {look=0,up=0,fear=0,blink=0,grin=.02,say=0,doubt=0}=p
  const calm=Math.max(mouth.smile||0,Math.min(1,Math.max(0,-fear)*1.6)),turned=!b&&eyes[0].change+eyes[1].change>1.2
  let panic=Math.max(0,fear),jaw=Math.min(1,say),smile=b?grin:0
  c.fillStyle='#'+skin;c.fillRect(-420,-180,840,380)
  c.lineCap=c.lineJoin='round'
  // Painted planes, asymmetrical bounce and rim.
  path('35 185 Q85 61 80 19 Q84 -26 60 -46 L75 -79 L19 -162 L212 -181 L226 190Z',b?'#54466e70':'#97264435')
  for(let d of sides){
   const own=eyes[(d+1)/2],shut=Math.min(1,Math.max(blink,own.lid))
   c.save();c.scale(d,1)
   flush(78,-39,51,36,b?'#41223cc9':'#e337485a')
   // Rim light, strongest on the edge of the cheek and gone before the back of the head.
   const rim=c.createLinearGradient(124,0,190,0);rim.addColorStop(0,d>0?'#7fb3f34d':b?'#878be35c':'#ffb97680');rim.addColorStop(1,d>0?'#7fb3f300':b?'#878be300':'#ffb97600')
   path('117 -67 Q151 -6 133 68 Q166 58 192 6 Q168 -58 117 -67Z',rim)
   if(old)for(let j=0;j<120;j++){
    let x=5+(j*41.15)%133,y=-101-51*(.5+.5*sin(j*8.56))+x*x*.002
    if(x<57&&y>-110)continue
    path(x+' '+y+'l-1 -3',null,.94,'#f7cc9bce')
   }
   if(papa)for(let j=0;j<150;j++){const x=(j*37.3)%104,y=-86-62*(.5+.5*sin(j*5.31));if(x<40&&y>-104)continue;path(x+' '+y+'l1 -4',null,1.1,'#3a232c9c')}
   for(const [possessed,strength] of [[false,own.change<1?1:0],[true,own.change]]){
   if(strength<=0)continue
   c.globalAlpha=strength
   if(possessed){
    flush(56,0,77,58,'#211126')
    path('18 13 Q42 44 95 30 Q123 12 88 -23 L93 -33 L75 -27 L61 -48 L58 -33 L39 -33 L26 -18Z','#331931dc')
    for(let i=0;i<5;i++){
     let x=30+12*i
     path(x+' -19 l'+(4*i-7)+' -17 l-4 -7 l'+(7+i)+' '+(-10-9*sin(i*3.4+d)),null,1.3,'#672344')
    }
   }else flush(53,4,57,42,m?'#662239ad':'#882d3a64')
   let cx=m?54:53,y=m?-1:2,h=(b?14+6*grin:old?8+7*panic:m?9+6*panic:12+9*panic)*(1-shut)
   c.save();c.translate(cx,y);c.scale(b?1.13:m?.99:1,1)
   let eye='-29 -2 C-20 '+(1.36*h)+' 12 '+(1.32*h+4)+' 31 3 Q9 '+(-2*h-5)+' -29 -2Z'
   if(shut<.9){
    path(eye,possessed?'#1b1023':'#ffefe0',1.55)
    c.save();c.clip(new Path2D('M'+eye))
    let x=d*(own.gaze??look)*13-2,z=up*8+(m?1:0),r=b?2:m?10:panic>.75?7.6:10
    if(!possessed){
     oval(x,z,r+1,r+2,'#2b1620');oval(x,z-1,r-1,r,'#7f3523')
     path('-31 19 H33 V4 Q4 11 -31 3Z','#773e5b4f')
    }
    oval(x,z,r*.68,r*.84,soot)
    if(possessed){
     flush(x,z,26,26,'#f69217d0');oval(x,z,9,10,'#fec23a');oval(x,z,5,7,'#fffbb8')
     if(chief||!b)oval(x,z,1.7,6,'#66170a')
    }
    else{oval(x-3*d,z+4,2.3,2.6,'#fffceb');oval(x+4*d,z-4,1.1,1.1,'#ffdc99')}
    c.restore()
   }
   path('-30 -2 C-19 '+(1.36*h+1)+' 12 '+(1.32*h+5)+' 32 3 L'+(male?'33 6':'41 11'),null,male?2.3:3.6,soot)
   if(!male)path('21 '+(h*.66)+' L39 14 L30 1Z',soot)
   path('-19 '+(-h-2)+' q12 -8 29 -4',null,1.35,b?'#1b1120':'#852a39')
   if(m||b)path('-27 -12 q6 -13 29 -15 M27 -9 l12 -3 M27 -6 l9 1',null,1.13,b?'#514763':'#85323b')
   c.restore()
   }
   c.globalAlpha=1
   // Brow heads lead the outer corner.
   c.save();c.translate(52,34+(b?0:panic*9)+d*doubt*6)
   c.rotate((b?.28-smile*.16:-.36*panic)+.09*d*doubt)
   path('-34 -2 Q-35 6 -32 6 Q1 12 15 11 Q31 10 44 -5 Q21 6 10 4 L-31 -3Z',old?'#ffdebd':m?'#45202a':soot)
   for(let i=0;i<6;i++)path((-33+i*5)+' 1l-3 8',null,1.36,soot)
   c.restore()
   if(boy){
    for(let i=0;i<8;i++)oval(36+i*5.7,-31+4*cos(i*2.6),i%3?.91:1.45,1.3,'#9b4132')
   }
   if(d===(mouth.tear||-1)&&p.drop>=0&&p.drop<=1){
     const z=-13-109*p.drop**1.4,x=56+4*sin(PI*p.drop)
     if(p.drop>.01)path('55 -18 Q66 -43 '+x+' '+z,null,5.4,'#bde7f284')
     oval(x,z,4.1,4.3+7*p.drop,'#a5d5e9');oval(x+1,z+2,1.46,3,'#fffedd')
   }
   for(let j=0;j<6;j++)path((54+j*6)+' '+(-38+sin(j*2)*3)+' l2 5',null,.9,b?'#523655':'#913742')
   if(m||old||b)path('21 -48 Q49 -72 46 -100 M44 -121 L34 -131 M20 66 Q43 61 60 66 M17 74 Q24 71 37 73',null,1.38,'#8b3838')
   c.restore()
  }
  if(m){oval(0,56,8,9,'#a7102b');oval(-2,59,2,2,'#ee6962')}
  if(old){
   for(let j=0;j<3;j++)path('-65 '+(62+j*11)+' q65 -8 130 0',null,7,'#ffeab7')
   path('-5 107 L0 118 L5 102 V51 L0 45 L-5 50Z','#ad191f')
  }
  if(chief){
   path('-9 164 L-5 128 L-20 102 L-6 95 L-14 71 L11 87 L2 111 L24 136Z','#573447')
   path('-12 115 L-55 92 L-80 99 M-4 94 L25 65 L20 49',null,1.9,'#3e2336')
   for(let x of [-25,0,25])oval(x,55+Math.abs(x)*.14,3,3,'#561823')
  }
  if(p.ash>0){
   for(let j=0;j<3;j++)path('-91 '+(65+j*6)+' q'+(82*p.ash)+' -7 '+(165*p.ash)+' 0',null,6.7,'#a89e9bd4')
  }
  path('2 25 L-12 -42 L-7 -50 L6 -54 L19 -48 L13 -38Z',b?'#755776':'#b14742')
  path('1 28 Q2 2 -10 -38 L-5 -47 L0 -48 M-19 -48 Q-16 -45 -10 -49 M8 -50 Q13 -45 19 -48',null,1.62)
  path('-5 -39 L0 -42',null,2.6,b?'#fbf1ee':'#ffb284')
  if(old||papa)for(let d of sides){
   c.save();c.scale(d,1)
   path('0 -62 Q18 -54 38 -67 Q47 -74 62 -66 Q58 -84 32 -81 Q12 -75 0 -73Z',papa?'#231823':'#f7d9b7',1.7)
   for(let j=0;j<12;j++)path((3+j*3)+' '+(-61-j*.68)+' l9 -7',null,1,papa?'#4c3644':'#937475')
   c.restore()
  }
  let w=b?36+61*smile:29+6*jaw+4*panic,h=b?3+19*smile+18*jaw:.5+22*jaw,tip=b?23*smile:(m&&turned?13*(1-panic):-8*panic-1)+12*calm
  c.save();c.translate(0,-83)
  const lips=(-w)+' '+tip+' Q0 '+(-tip+10+(b?5:0))+' '+w+' '+(tip+1)+' Q0 '+(-tip-2*h)+' '+(-w)+' '+tip+' Z'
  if(!b){
   const w0=w;w*=.92-.28*jaw
   let lip=(-w)+' '+tip+' Q'+(-w)+' '+(4+h*.39)+' 0 '+(4+h*.39)+' Q'+w+' '+(4+h*.39)+' '+w+' '+tip+' Q'+(w*.66)+' '+(-h-.6)+' 0 '+(-h)+' Q'+(-w*.69)+' '+(-h-.6)+' '+(-w)+' '+tip+'Z'
   if(jaw<.09)path((-w0)+' '+tip+' Q0 '+(7+doubt*2-23*calm)+' '+w0+' '+tip,null,male?2.1:3.6,red)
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
   for(let j=-10;j<=10;j++){
    let x=j*9,y=-tip*.51+5+1.56*tip*(x/w)**2
    path((x-5)+' '+(y+14)+'v-14 l5 '+(-10-4*cos(j*2)-(Math.abs(j)===5?12:0))+' L'+(x+5)+' '+y+'v14Z','#fff0bf',1.05,'#5f392c')
    if(grin>.4)path(x+' '+(-h+1.48*tip*(x/w)**2)+'l4 6 l4 -7Z','#eac698')
   }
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
  if(m){
   let j=G(ear,'jhumka',[.01,-.014,-.029]);jewels.push(j)
   O(j,[0,0,0],[.008,.006,.008],gold);ring(j,[0,0,-.017],.015,.002,gold).rotation.x=PI/2
   F(j,[[-.048,.018,.018],[-.042,.016,.016],[-.032,.004,.004]],brass)
   for(let i=-2;i<=2;i++)O(j,[i*.007,-.009,-.051],[.003,.004,.004],pearl)
  }
 }
 if(b||old){
  for(let d of sides){
   if(chief||id%2===0&&d===1){
    const hoop=ring(skull,[d*.131,-.025,-.071],.023,.0032,gold);hoop.rotation.x=PI/2
    O(skull,[d*.131,-.025,-.096],[.005,.004,.007],'a1142b')
   }
   if(old||id===6||id===7){
    const hair=old?'e8d2b3':id===6?'292331':'5e5062'
    for(let j=0;j<12;j++)L(skull,[[d*.11,-.049+j*.005,.054],[d*.122,-.007+j*.005,.069+.004*j],[d*.086,.104,.037],[d*.051,.118,-.039]],.009,hair,[.13,1.07,1.26,.16])
   }
   if(b)for(let j=0;j<6;j++){
    const z=.11+.007*j
    S(skull,[[d*.011,-.105,z],[d*.052,-.103+j*.004,z+.004],[d*.079,-.068+j*.004,z]],.0014,'5b414d')
   }
  }
  if(old){
   O(skull,[0,.117,.149],[.046,.056,.045],'eddbbf')
   ring(skull,[0,.114,.129],.046,.004,'8f391d')
  }
  if(id===5||id===8){
   F(skull,[[.077,.127,.133,.01],[.105,.136,.14,.01],[.131,.117,.129,.01],[.168,.072,.083,.01],[.189,.005,.005]],id===5?'39304a':'745037',.02)
   ring(skull,[0,.01,.104],.135,.004,gold)
  }
 }
 if(m){
  ring(skull,[.031,-.144,-.061],.016,.0026,gold).rotation.x=PI/2
  O(skull,[.019,-.139,-.046],[.004,.004,.004],gold)
 }
 if(papa){
  O(skull,[0,.052,.066],[.13,.112,.137],dark);O(skull,[0,.012,.121],[.128,.128,.08],dark)
  for(const d of sides)L(skull,[[.082*d,.0,.15],[d*.122,-.026,.1],[d*.129,-.035,.05],[d*.122,-.03,.004]],.022,dark,[1,1,.8,.2])
  for(let j=0;j<11;j++){
   const x=-.088+j*.0176,z=.15-.9*x*x
   L(skull,[[x+.022,.06,z+.047],[x+.01,-.05,z+.036],[x-.004,-.104,z+.009],[x-.016,-.121,z-.014]],.0185,dark,[.7,1.1,1,.2])
   S(skull,[[x+.02,.0,z+.056],[x+.008,-.075,z+.036],[x-.006,-.122,z+.004]],.0016,j%2?'43314b':'353454')
  }
 }
 if(boy){
  O(skull,[0,.069,.052],[.127,.102,.145],dark)
  O(skull,[0,.016,.11],[.137,.144,.09],dark)
  for(const d of sides){
   L(skull,[[.074*d,.027,.148],[d*.116,-.019,.094],[d*.122,-.043,.05],[d*.111,-.052,-.014]],.031,dark,[1,1,.78,.15])
   for(let i=0;i<9;i++)S(skull,[[.097*d,-.094,.122],[d*.124,-.055,.068+.003*i],[d*.12,-.043,.009+.004*i]],.0013,'403450')
  }
  for(let j=0;j<17;j++){
   const a=(j*.618)%1,x=.151*a-.089,y=-.094+.026*sin(6*j),z=.13+.011*sin(j*3.1)+.024*a
   let curl=[[x+.057,y+.128,z-.027],[x+.027,y+.032,z+.034],[x-.029,y-.014,z],[x-.038,y-.029,z-.041],[x-.008,y-.04,z-.047+.01*sin(j)]]
   L(skull,curl,.025,dark,[.5,1.2,1,.55,.02])
   S(skull,curl.map(([x,y,z])=>[x,y-.021,z+.003]),.00185,j%2?'43314b':'353454')
  }
  S(skull,[[.038,-.133,.136],[-.007,-.15,.105],[-.036,-.147,.057],[-.021,-.145,.047]],.006,dark)
 }else if(m){
  for(const d of sides){
   const path=(u,v)=>[d*(.002+.142*sin(u*1.52)),.02-.146*cos(u*1.38)+.084*v,.13+.047*v-.134*u*u+.015*sin(5*u)]
   grid(skull,28,20,(i,j)=>path(i/28,j/20),dark)
   for(let j=0;j<17;j++)L(skull,list(18,u=>path(u,j/16)),.007,m?j%3?'352736':'958589':j%3?dark:'352239')
  }
  let sari='135754'
  // The cloth that covers the back of her hair.
  O(skull,[0,.082,-.03],[.158,.118,.205],sari)
  function hood(u,v){
   let a=u*PI*.52,drop=Math.max(0,v-.46)/.54
   return [sin(a)*(.164+.045*v+.057*drop),-.098+.12*(1-cos(a))+.36*v-.153*drop,.207*cos(a)-.012-.048*v-.516*drop]
  }
  grid(skull,24,56,(i,j)=>hood(j/28-1,i/24),sari)
  for(let j of [0,.045,.12])L(skull,list(41,u=>hood(2*u-1,j)),j===.045?.005:.0026,gold)
  for(let j=0;j<=40;j++)O(skull,hood(j/20-1,.081),[.003,.003,.004],pearl)
  for(let d of sides){
   const drop=(u,v)=>[d*(.154+.04*u+.049*v),.018-.053*u+.05*v,-.01-.276*u+.018*cos(v*6)]
   grid(skull,18,14,(i,j)=>drop(i/18,j/14),sari)
   for(let k of [.01,.18])L(skull,list(13,u=>drop(u,k)),.002,gold)
  }
 }
 let last=null
 const place=(t,p)=>{
  last=[t,{...p,doubt:p.doubt??.3*sin(t*4),look:(p.look||0)+.031*sin(t*16)}]
  neck.rotation.set(p.pitch+.011*sin(t*4.9)+.015*p.say,p.tilt+.012*cos(3*t),p.yaw+.014*sin(t*2.7),'ZXY')
  jewels.forEach(e=>e.rotation.y=.102*sin(t*6)-.78*p.tilt)
 }
 return {place,paint(eyes,mouth){if(last){paint(...last,eyes,mouth);model.material.color.set(tone.value)}}}
}
