import {group,prop,oval,line,stroke,form,grid,cos,sin,PI,ink,black,cream,gold} from './forms.js'

import {connectedHead,sculptLips} from './falguni.js'
export const moods={
 steady:[0,0,.89,0,0,0], wary:[-.008,.002,1.18,.009,-.003,.007],
 strain:[.007,-.002,.55,-.014,-.006,.006], grief:[0,-.005,.53,.012,-.009,0],
 relief:[.005,.002,.84,.003,.012,.003], blink:[0,0,.025,0,0,0],
 left:[-.011,0,1,0,0,0],right:[.011,0,1,0,0,0]
}
export function face(parent,d,mood){
 const {skin,hair,shade,female,old,role}=d
 const head=role==='falguni'?connectedHead(parent,skin):group(parent,'Head',[0,-.018,.523])
 if(role==='youth')head.scale.set(.92,1,1.03)
 const [gx,gz,open,brow,smile,gap]=moods[mood]
 const jaw=female?.066:role==='helper'?.092:.079
 if(role!=='falguni')form(head,[[0,.022,.03,-.053],[.009,.047,.051,-.041],[.034,jaw,.081,-.019],[.066,.093,.097,-.005],[.102,.105,.107,.001],[.14,.105,.111,.005],[.182,.104,.105,.01],[.211,.094,.097,.018],[.237,.067,.074,.016],[.25,.014,.022,.02]],skin)
 const beard=old?'a6a1a1':hair
 const lips=female?'842838':'562735'
 if(role==='falguni')sculptLips(head,smile,gap,mood)
 else{
 const mouth=group(head,'Mouth',[0,-.0985,.046])
 if(gap)oval(mouth,[0,-.004,0],[.029,.004,gap],ink)
 if(mood==='strain')oval(mouth,[0,-.008,.001],[.025,.002,.0036],cream)
 stroke(mouth,[[-.036,.003,smile],[-.018,-.003,.001],[0,-.005,.0015],[.018,-.003,.001],[.036,.003,smile]],female?.0034:.0023,lips)
 if(!old)stroke(mouth,[[-.019,.003,-.008],[0,-.003,-.009-gap],[.019,.003,-.008]],.0017,lips)
 }
 if(old){
  form(head,[[-.021,.01,.016,-.061],[-.011,.055,.052,-.043],[.018,.079,.073,-.032],[.038,.087,.084,-.016],[.057,.092,.086,.001]],beard)
  for(let j=-9;j<=9;j++){
   const a=j*.109
   stroke(head,[[.082*sin(a),-.03-.077*cos(a),.025],[.073*sin(a),-.035-.071*cos(a),.008],[.066*sin(a),-.038-.061*cos(a),-.008+.006*cos(j*3)]],.0013,j%3?'474152':'e0d7ca')
  }
 }
 // A shaped bridge and tip give the nose a silhouette from either side.
 const nose=female?.015:role==='helper'?.03:.024
 form(head,[[.068,.007,.007,-.103],[.075,.018,.015,-.107],[.084,.019,nose,-.111],[.095,.014,nose*.79,-.11],[.134,.01,.009,-.103],[.149,.012,.004,-.1]],skin)
 for(let s of [-1,1]){
  oval(head,[s*.014,-.11,.079],[.011,.01,.008],skin)
  stroke(head,[[s*.009,-.124,.076],[s*.016,-.121,.074],[s*.021,-.115,.077]],.0018,lips)
  const ear=group(head,'Ear '+s,[s*.105,.002,.105])
  oval(ear,[0,0,0],[.021,.014,.036],skin)
  stroke(ear,[[s*.003,-.014,-.014],[s*.002,-.015,.011],[s*.012,-.012,.02],[s*.014,-.009,.002]],.0019,shade)
  if(female||role==='helper'&&s===1){
   prop(ear,'hoop',[s*.004,-.003,-.037],gold).rotation.x=PI/2
   oval(ear,[s*.004,-.013,-.026],[.005,.004,.006],gold)
  }
  const orbit=group(head,'Orbit '+s,[s*.044,-.096,.121])
  orbit.rotation.z=s*.405
  const eye=group(orbit,'Lids '+s)
  eye.scale.z=open
  oval(eye,[0,0,0],[.029,.009,.0137],cream)
  const gaze=group(eye,'Iris '+s,[gx,-.008+.0015*Math.abs(gx/.011),gz])
  oval(gaze,[0,0,0],[.0113,.004,.0122],'582d2c')
  oval(gaze,[0,-.002,0],[.008,.003,.009],black)
  oval(gaze,[-.0028,-.005,.004],[.0024,.001,.0025],'fff5db')
  stroke(eye,[[-s*.031,0,-.002],[-s*.014,-.008,.011],[s*.01,-.009,.013],[s*.026,-.005,.007],[s*.035,-.002,female?.009:.002]],female?.0031:.0023,black)
  stroke(eye,[[-s*.026,-.003,-.003],[0,-.009,-.013],[s*.025,-.002,-.006]],.0014,lips)
  if(mood==='blink')stroke(orbit,[[-.03,0,0],[0,-.012,-.003],[.03,0,0]],.0025)
  stroke(orbit,[[-s*.031,-.006,.022+brow],[-s*.01,-.008,.03+brow*.5],[s*.014,-.005,.031-brow*.25],[s*.039,.007,.019-brow*.55]],female?.004:.0068,old?'595162':black)
  for(let j=0;j<(old?6:3);j++){
   const x=.009+.004*j
   stroke(orbit,[[s*x,-.005,-.022],[s*(x+.004),-.004,-.028],[s*(x+.006),-.002,-.03]],.00085,shade)
  }
  if(old||role==='helper'){
   stroke(orbit,[[-s*.024,-.003,-.014],[0,-.005,-.019],[s*.026,0,-.013]],.0012,shade)
   stroke(head,[[s*.025,-.108,.078],[s*.039,-.098,.062],[s*.043,-.092,.039]],.0016,shade)
  }
  if(!female&&role!=='youth'){
   line(head,[[0,-.113,.064],[s*.016,-.111,.064],[s*.032,-.104,.057],[s*.048,-.092,.045+(role==='helper'?.019:0)]],role==='helper'?.014:.01,beard,[.33,1,.77,.04])
   if(!old)for(let j=0;j<11;j++){
    let a=(j+1)*.105
    stroke(head,[[s*.072*sin(a),-.023-.076*cos(a),.023],[s*.067*sin(a),-.028-.072*cos(a),.015+.003*cos(j)]],.0011,shade)
   }
  }
 }
 if(female){
  oval(head,[0,-.103,.159],[.005,.004,.005],'b51e29')
  oval(head,[-.02,-.121,.081],[.0035,.003,.0035],gold)
 }
 if(old)for(let j=0;j<3;j++)stroke(head,[[-.054,-.086,.159+j*.009],[.001,-.101+j*.002,.162+j*.009],[.058,-.084,.158+j*.009]],.00115,shade)
 // Hair shell with temples and a swept hairline.
 grid(head,16,56,(i,j)=>{
  const a=j*PI/28,front=Math.max(0,cos(a))
  const low=.052+.133*front**1.7+.01*cos(a*4)*front-.017*front**20+(old?.03:0)
  const t=(i/16)*1.57,z=low+(.266-low)*sin(t)
  const r=role==='falguni'&&i===16?0:Math.sqrt(Math.max(.0001,1-((z-.146)/.121)**2))
  return [.114*r*sin(a),.013-.131*r*cos(a),z]
 },hair,true)
 if(female){
  const bun=group(head,'Coiled hair',[0,.127,role==='carrier'?.173:.114])
  oval(bun,[0,0,0],[.084,.074,.073],hair)
  for(let i=-2;i<=2;i++)oval(bun,[i*.026,.025,.003],[.029,.053,.067],'241b2a').rotation.x=.4
  for(let s of [-1,1])for(let j=0;j<7;j++){
   const u=j*.009
   if(role==='falguni'){
    const curve=Array.from({length:16},(_,k)=>{
     const f=k/15,a=.055+.012*j+(1.31+.043*j)*f,z=.188+u+.009*sin(PI*f)-(.06+u*.5)*f
     const r=Math.sqrt(1-((z-.146)/.121)**2)
     return [s*.114*r*sin(a),.013-.131*r*cos(a),z]
    })
    stroke(head,curve,.00096,'493946')
    continue
   }
   stroke(head,[[s*.003,-.099+u,.186+u],[s*.056,-.09+u*.35,.196+u*.67],[s*.105,-.035+u,.153+u],[s*.086,.09,.132+u]],.0015,'53404a')
  }
 }else if(!old&&role!=='helper'){
  for(let j=-5;j<=5;j++){
   const x=j*.016
   line(head,[[x-.021,.018,.232],[x-.018,-.038,.254-.038*(j/5)**2],[x,-.085,.23-.024*(j/5)**2],[x+.011,-.105+.034*(j/5)**2,.18+.014*cos(j*1.5)]],.025,hair,[.6,1.05,.83,.04])
   stroke(head,[[x-.018,-.045,.275-.038*(j/5)**2],[x,-.099,.24-.017*(j/5)**2],[x+.012,-.107,.203]],.0014,'50404c')
  }
 }else if(old){
  for(let s of [-1,1])for(let j=0;j<8;j++){
   const a=.81+j*.27
   line(head,[[s*.065*sin(a),-.07*cos(a),.23],[s*.092*sin(a),-.103*cos(a),.207],[s*.107*sin(a),-.108*cos(a),.138]],.014,j%3?'a7a2a0':'d6cfc5',[.4,1,.16])
  }
 }
 if(role==='carrier'){
  for(let j=0;j<8;j++)oval(head,[.018*sin(j*2),.133,.114-j*.034],[.039,.038,.043],hair)
  oval(head,[0,.132,-.113],[.041,.034,.012],gold)
  for(let s of [-1,1])for(let k=0;k<3;k++)oval(head,[s*(.084+.009*k),.062,.134+k*.015],[.013,.014,.014],k===1?gold:cream)
 }
 if(role==='helper'){
  for(let j=0;j<3;j++)oval(head,[0,.004,.198+j*.024],[.128,.14,.037],j===1?'e4a645':'c56c2f').rotation.y=.15*(-1)**j
  line(head,[[.094,.065,.216],[.135,.09,.194],[.142,.091,.101]],.022,'d8802f',[1,1,.22])
 }
 return head
}
