// Painted faces for Dadi and Chhotu. The face mesh and ink come from Chhutki/portrait.js; the proportions, brows and marks are new.
import * as T from 'three'
import {group as G,oval as O,stroke as S,grid,PI,cos,sin} from '/Chhutki/forms.js'
const sides=[-1,1],soot='#1b1120'
// Height, half width, half depth, centre depth, in millimetres.
const SHAPE={
 dadi:[[-164,13,36,-30],[-158,49,62,-27],[-139,78,87,-15],[-98,106,108,-3],[-72,113,117,2],[-30,127,130,6],[2,128,125,9],[53,120,134,11],[104,116,129,13],[146,89,106,12],[169,51,76,12],[181,1,1,13]],
 chhotu:[[-164,3,10,-26],[-157,30,52,-26],[-138,68,86,-14],[-103,101,107,-3],[-72,117,117,2],[-30,127,129,6],[5,127,126,9],[53,127,134,11],[104,121,129,13],[146,93,106,12],[169,54,76,12],[181,1,1,13]]
}
// Young women: Dadi in the old photograph, and Kesar.
SHAPE.young=SHAPE.kesar=[[-164,3,12,-28],[-157,28,52,-26],[-138,60,84,-14],[-103,92,105,-3],[-72,110,115,2],[-30,121,127,6],[5,122,125,9],[53,121,133,11],[104,116,128,13],[146,89,105,12],[169,51,76,12],[181,1,1,13]]
// The last part: Chhotu grown up, and his daughter.
SHAPE.baba=[[-164,14,24,-28],[-157,46,60,-27],[-138,84,92,-15],[-103,107,108,-3],[-72,116,117,2],[-30,124,129,6],[5,124,126,9],[53,124,134,11],[104,118,129,13],[146,91,106,12],[169,53,76,12],[181,1,1,13]]
SHAPE.beti=SHAPE.chhotu
export const faces=[]
export function face(head,role,skin){
 const old=role==='dadi',lady=role==='young'||role==='kesar',man=role==='baba',girl=role==='beti',skull=G(head,'painted face'),shape=SHAPE[role]
 const near=(x,d)=>Math.exp(-((x/d)**2)),uv=[],row=88,col=128
 const model=grid(skull,row,col,(i,j)=>{
  const z=-164+345*i/row,a=(2*j/col-1)*PI,k=Math.max(1,shape.findIndex(q=>q[0]>=z)),l=shape[k-1],r=shape[k],at=n=>l[n]+(r[n]-l[n])*(z-l[0])/(r[0]-l[0])
  const x=sin(a)*at(1),d=Math.abs(x);let y=at(3)-cos(a)*at(2)
  if(cos(a)>0){
   const bridge=old?26:13,tip=old?17:15
   y-=cos(a)*(near(x,13)*(bridge*near(z+23,40)+tip*near(z+45,11))+10*near(d-14,7)*near(z+47,8)+10*near(x,49)*near(z+89,22)+(old?13:7)*near(x,41)*near(z+139,21)+(old?10:14)*near(d-62,41)*near(z+38,28)-9*near(d-47,35)*near(z-1,18)+6*near(d-47,39)*near(z-34,14))
  }
  uv.push(j/col,i/row);return [x*.001,y*.001,z*.001]
 },skin)
 model.geometry.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 const geo=model.geometry.attributes.position,rest=geo.array.slice(),sheet=document.createElement('canvas');sheet.width=1600;sheet.height=768
 const c=sheet.getContext('2d',{alpha:false}),map=new T.CanvasTexture(sheet)
 map.colorSpace=T.SRGBColorSpace;map.generateMipmaps=false;map.minFilter=T.LinearFilter
 model.material=new T.MeshBasicMaterial({map});model.castShadow=true;model.frustumCulled=false;faces.push(model.material)
 c.setTransform(800/(PI*130),0,0,-768/345,800,768*181/345)
 const path=(d,fill,w=0,ink='#241424')=>{const p=new Path2D('M'+d);if(fill){c.fillStyle=fill;c.fill(p)}if(w){c.strokeStyle=ink;c.lineWidth=w;c.stroke(p)}}
 const oval=(x,y,w,h,fill)=>{c.beginPath();c.ellipse(x,y,w,h,0,0,PI*2);c.fillStyle=fill;c.fill()}
 const flush=(x,y,w,h,color)=>{c.save();c.translate(x,y);c.scale(w,h);const g=c.createRadialGradient(0,0,.05,0,0,1);g.addColorStop(0,color);g.addColorStop(1,'transparent');oval(0,0,1,1,g);c.restore()}
 function eye(d,{look,up,fear,shut,warm}){
  const cx=old?54:52,h=(old?9+6*fear:15.5+6*fear-2*warm)*(1-shut),rim='-29 -2 C-20 '+1.36*h+' 12 '+(1.32*h+4)+' 31 3 Q9 '+(-2*h-5)+' -29 -2Z'
  c.save();c.translate(cx,old?-1:0);c.scale(old||man?.99:1.12,old?1:man?.94:1.1)
  if(shut<.9){
   path(rim,'#ffefe0',1.55);c.save();c.clip(new Path2D('M'+rim))
   const x=d*look*13-2,z=up*8+(old?1:0),r=old?10:fear>.7?9.6:12.4
   oval(x,z,r+1,r+2,'#2b1620');oval(x,z-1,r-1,r,old?'#6d4a3b':'#6d3420');path('-31 19 H33 V4 Q4 11 -31 3Z','#773e5b4f')
   oval(x,z,r*.66,r*.8,soot);oval(x-3.4*d,z+4.4,2.9,3.2,'#fffceb');oval(x+4*d,z-4,1.2,1.2,'#ffdc99');c.restore()
   path('-30 -2 C-19 '+(1.36*h+1)+' 12 '+(1.32*h+5)+' 32 3',null,old?3.4:3,soot)
  }else{
   path('-29 1 Q2 -15 31 3',null,old?3.4:3.3,soot)
   for(const [x,y] of old?[]:[[-17,-7],[-4,-10],[10,-9],[23,-4]])path(x+' '+y+' l'+(x*.12)+' -6',null,1.6,soot)
  }
  if(lady){path('-30 -3 C-19 '+(1.36*h+2)+' 12 '+(1.32*h+6)+' 40 9',null,3.6,soot);if(shut<.9)path('-29 -3 Q9 '+(-2*h-6)+' 31 3',null,2.6,soot)}
  if(girl)path('24 7 l10 5 M18 11 l8 8 M30 2 l10 1',null,2.2,soot)
  if(man)path('-24 -13 q14 -9 34 -4 M35 5 l9 4 M36 0 l9 -1',null,1.1,'#a3543f')
  if(old)path('-27 -12 q6 -13 29 -15 M27 -9 l12 -3 M27 -6 l9 1 M30 8 l12 5 M31 3 l13 0',null,1.13,'#85323b')
  c.restore()
 }
 function brow(d,{fear,anger,doubt}){
  c.save();c.translate(old?52:51,(old?35:41)+fear*9-anger*9+d*doubt*6);c.rotate(-.36*fear+.4*anger+.09*d*doubt-(man?.13:0))
  if(old){path('-32 -1 Q-33 5 -30 5 Q1 11 15 10 Q30 9 42 -4 Q21 5 10 3 L-29 -3Z','#c9c2c0');for(let i=0;i<9;i++)path((-28+i*7)+' '+(1+3*sin(i))+'l4 6',null,1.5,i%2?'#efe8e2':'#8d8587')}
  else if(lady)path('-31 -1 Q-6 14 14 12 Q30 8 41 -3 Q24 5 10 6 Q-8 6 -31 -1Z',soot)
  else path('-33 -3 Q-35 8 -29 8 Q0 15 16 13 Q31 10 41 -4 Q20 5 8 3 L-28 -5Z',soot)
  c.restore()
 }
 function mouth({say,fear,doubt,warm,flat}){
  const w0=(old?27:23)+6*say+4*fear,h=.5+22*say,tip=11*warm-8*fear-1,ink='#8f3836';c.save();c.translate(0,old?-83:-86)
  if(lady&&say<.09){const t=tip*1.1;path('-24 '+t+' Q-9 7 -4 6 Q0 3 4 6 Q9 7 24 '+t+' Q0 '+(-17-6*warm)+' -24 '+t+'Z','#a32f38');path('-24 '+t+' Q0 '+(3-14*warm)+' 24 '+t,null,2.2,'#5a1822')}
  else if(say<.09)path(-w0+' '+tip+' Q0 '+(7+doubt*2-22*warm+(flat?-4:0))+' '+w0+' '+tip,null,old?3:3.2,old?'#7c3134':'#6f2834')
  else{
   const w=w0*(.92-.28*say),lip=-w+' '+tip+' Q'+-w+' '+(4+h*.39)+' 0 '+(4+h*.39)+' Q'+w+' '+(4+h*.39)+' '+w+' '+tip+' Q'+w*.66+' '+(-h-.6)+' 0 '+-h+' Q'+-w*.69+' '+(-h-.6)+' '+-w+' '+tip+'Z'
   path(lip,'#2c0c1d',3.1,ink)
   if(say>.31){c.save();c.clip(new Path2D('M'+lip));path('-38 25 V-2 Q0 3 38 -2 V25Z','#fff3d6')
    if(old){oval(-15,1,6,11,'#2c0c1d');oval(17,1,5,11,'#2c0c1d');path('1 -4 V20',null,1.2,'#b99c7e')}
    oval(1,-h,18,h*.35,'#bb5261');c.restore()}
  }
  if(man)path('-39 0 Q-24 23 -3 17 L0 14 L3 17 Q24 23 39 0 Q20 8 0 7 Q-20 8 -39 0Z',soot)
  path('-13 '+(-h-7)+' q14 -4 25 0',null,1.9,'#a54a42');c.restore()
 }
 function paint(t,p){
  const q={look:0,up:0,fear:0,blink:0,say:0,doubt:0,warm:0,anger:0,sweat:0,tear:0,...p};q.shut=Math.min(1,q.blink);q.say=Math.min(1,q.say)
  c.fillStyle='#'+skin;c.fillRect(-420,-180,840,380);c.lineCap=c.lineJoin='round'
  path('35 185 Q85 61 80 19 Q84 -26 60 -46 L75 -79 L19 -162 L212 -181 L226 190Z',old?'#8a2f4a3a':'#97264430')
  for(const d of sides){
   c.save();c.scale(d,1);flush(old?78:74,-41,old?51:40,old?36:29,old?'#c93a4a48':'#ee3f4a78')
   path('117 -67 Q151 -6 133 68 L197 64 L195 -92Z',d>0?'#7fb3f359':'#ffb97695');flush(53,4,57,42,old?'#662239ad':'#882d3a4e')
   eye(d,q);brow(d,q)
   if(old)path('21 -48 Q49 -72 46 -100 M44 -121 L34 -131 M20 66 Q43 61 60 66 M17 74 Q24 71 37 73 M12 86 Q34 82 54 88 M66 -52 Q76 -66 74 -84 M58 -30 Q70 -33 80 -27',null,1.4,'#8b3838')
   else if(!lady)for(let j=0;j<4;j++)path((60+j*8)+' '+(-38+sin(j*2)*3)+' l3 7',null,1.3,'#b7473f')
   c.restore()
  }
  path('2 25 L-12 -42 L-7 -50 L6 -54 L19 -48 L13 -38Z',old?'#a2483f':'#c4604a')
  path((old?'1 28 Q2 2 -10 -38 ':'-3 -18 Q-6 -30 -10 -38 ')+'L-5 -47 L0 -48 M-19 -48 Q-16 -45 -10 -49 M8 -50 Q13 -45 19 -48',null,1.7);path('-5 -39 L0 -42',null,2.6,'#ffb284')
  mouth(q)
  if(old){for(const [x,y,r] of [[0,-124,3],[-9,-133,2.6],[9,-133,2.6],[0,-141,2.4]])oval(x,y,r,r,'#1f5b56')
   path('-7 44 L0 53 L7 44 M0 36 V60',null,2,'#1f5b56')}
  if(lady){oval(0,52,role==='kesar'?9:6,role==='kesar'?10:6.5,'#a81e2c');if(role==='kesar')for(let i=-5;i<6;i++)oval(i*13,66+Math.abs(i)*-3.2,2.1,2.1,'#fff3d6')}
  if(q.sweat>0)for(const [x,y,s,k] of [[78,58,1.1,.0],[-84,16,.9,.35],[63,92,.8,.6],[-62,84,.75,.8]]){
   const drop=(t*.16+k)%1,yy=y-26*drop*q.sweat;c.globalAlpha=Math.min(1,q.sweat)*Math.min(1,6*(1-drop));path(x+' '+(yy+13*s)+' Q'+(x+8*s)+' '+(yy-2*s)+' '+x+' '+(yy-6*s)+' Q'+(x-8*s)+' '+(yy-2*s)+' '+x+' '+(yy+13*s)+'Z','#c6ecff',1.3,'#3f6f96');oval(x-1.6*s,yy,1.3*s,2.2*s,'#ffffff');c.globalAlpha=1}
  if(q.tear>0){const y=-12-98*q.tear;path('62 -12 Q67 -30 63 '+y,null,2,'#e8f3ffa6');oval(63,y,3.5,5.4,'#cbf0ff')}
  // An old photograph keeps the light and loses the colour.
  if(q.sepia>0){c.globalCompositeOperation='color';c.globalAlpha=q.sepia;c.fillStyle='#a8713c';c.fillRect(-420,-180,840,380);c.globalCompositeOperation='source-over';c.globalAlpha=1}
  for(let k=0;k<geo.count;k++){const z=rest[3*k+2];geo.setZ(k,z-.014*q.say*T.MathUtils.smoothstep(-z,.09,.164))}
  geo.needsUpdate=true;map.needsUpdate=true
 }
 for(const d of sides){
  const ear=G(skull,'ear',[d*(old?.119:.124),-.01,-.022]);ear.scale.setScalar(old?1:1.16);ear.scale.x*=d
  O(ear,[.006,0,0],[.026,.017,.041],skin);S(ear,[[0,-.016,.008],[.014,-.017,.024],[.022,-.014,.009],[.009,-.017,-.014]],.0019)
 }
 return paint
}
