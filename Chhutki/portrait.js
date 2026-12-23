import * as T from 'three'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold,cream} from './forms.js'
const sides=[-1,1],dark='131222',ruby='a31230',brass='ffbd54',pearl='fff5bf'
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i))
const ring=(g,p,r,w,c)=>M(g,new T.TorusGeometry(r,w,8,50),c,p)
// Adapted from the Bhabhi Director face rig. Angles are measured about the vertical axis.
export function face(head,role,skin){
 const b=role==='shadow', m=['bi','dai','aapa'].includes(role), young=['noori','girl'].includes(role)
 const male=false, elder=false, slim=b||young, skull=G(head,'painted face')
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
  path('2 25 L-12 -42 L-7 -50 L6 -54 L19 -48 L13 -38Z',b?'#755776':'#b14742')
  path('1 28 Q2 2 -10 -38 L-5 -47 L0 -48 M-19 -48 Q-16 -45 -10 -49 M8 -50 Q13 -45 19 -48',null,1.62)
  path('-5 -39 L0 -42',null,2.6,b?'#fbf1ee':'#ffb284')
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
    if(p.gaps)for(let side of sides)oval(side*16,1,5.3,11,'#2c0c1d')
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
  if(p.tear>0){
   const y=-12-98*p.tear
   path('62 -12 Q67 -30 63 '+y,null,2,'#e8f3ffa6')
   oval(63,y,3.5,5.4,'#cbf0ff');oval(62,y+2,1.8,2.5,'#fff')
  }
  if(role==='noori'||role==='ammi')for(let j=0;j<6;j++)oval(55+8*j,-28-10*sin(4*j),1.6,1.6,'#883835')
  if(role==='bi')path('61 63 L49 19 M46 -16 L40 -44',null,2.6,'#a15147')
  if(role==='girl'&&!p.plain)oval(-36,-67,3,3,soot)
  // The jaw is part of the silhouette, not a second mesh.
  for(let k=0;k<geo.count;k++){
   let z=original[3*k+2];geo.setZ(k,z-.014*jaw*T.MathUtils.smoothstep(-z,.09,.164))
  }
  geo.needsUpdate=true;map.needsUpdate=true
 }
 return paint
}
