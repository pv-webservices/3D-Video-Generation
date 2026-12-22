import {cast,draw} from './studio.js'
const swatches=await (await fetch('./swatches.json')).json()
const ink='#191e2b',paper='#faf5e9',rust='#aa4029',grey='#655e54',rule='#d8cdbb'
export function plate(key){
 const solo=Number.isInteger(key),d=cast[key]
 const c=document.createElement('canvas'),x=c.getContext('2d')
 const [W,H]=solo?[1800,1370]:({lineup:[2400,1240],acting:[2160,2060],movement:[2020,1460],palette:[1600,1370]})[key]
 c.width=W;c.height=H
 function rect(a,b,w,h,col){x.fillStyle=col;x.fillRect(a,b,w,h)}
 function type(str,a,b,size=22,col=ink,font='600',align='left'){
  x.fillStyle=col;x.textAlign=align;x.font=font+' '+size+'px '+(font==='italic'?'Georgia':'"Segoe UI", Arial');x.fillText(str,a,b)
 }
 function subject(id,a,b,w,h,angle=0,pose='stand',mood='steady',view='full'){
  x.drawImage(draw(id,angle,pose,mood,w,h,view),a,b)
 }
 function ground(cx,y,w){
  x.fillStyle='#e2d7c3';x.beginPath();x.ellipse(cx,y,w,11,0,0,Math.PI*2);x.fill()
 }
 rect(0,0,W,H,paper);rect(54,38,47,6,rust)
 type('STONEMAN     /     GEHLAUR, BIHAR',118,49,21,rust,700)
 type(solo?'CHARACTER     /     0'+(key+1):'CHARACTER DEVELOPMENT     /     '+key.toUpperCase(),W-54,49,20,grey,600,'right')
 const title=solo?d.name:({lineup:'The cast',movement:'Hands and knees',acting:'Gaze and expression',palette:'Color, light and line'})[key]
 type(title,50,129,66,ink,'italic')
 if(solo)type(d.label,54,172,25,grey,400)
 const chips=(arr,a,b,w)=>arr.forEach((v,i)=>{
  const hex=v.toUpperCase().replace('#','');rect(a+i*(w+8),b,w,36,'#'+hex)
  type('#'+hex,a+i*(w+8),b+61,17,grey,600)
 })
 rect(54,H-65,W-108,2,rule)
 type('3D CAST STUDY     /     SCULTA  +  THREE.JS',54,H-27,18,grey,600)
 type('ORIGINAL CHARACTER DESIGNS',W-54,H-27,18,grey,600,'right')
 if(solo){
  chips([d.skin,d.hair,d.top,d.cloth,d.accent],W-54-5*112+8,98,104)
  const h=1040,y=177,baseline=y+h*.968
  for(let j=0;j<=7;j++){
   const yy=baseline-j*127
   rect(48,yy,W-96,j===0?2:1,rule);rect(45,yy,11,2,grey);rect(W-56,yy,11,2,grey)
  }
  const views=[[0,'Front'],[90,'Profile'],[40,'Three-quarter']]
  for(const [j,[angle,text]] of views.entries()){
   const a=60+j*560
   ground(a+280,baseline,angle===90?111:145)
   subject(key,a,y,560,h,angle)
   type(text,a+280,H-113,27,ink,600,'center')
  }
 }else if(key==='lineup'){
  rect(55,171,W-110,2,rule)
  rect(55,1047,W-110,2,rule)
  for(let i=0;i<6;i++){
   const a=24+i*392
   ground(a+196,1047,113);subject(i,a,195,392,880,i%2===0?19:-22)
   type(cast[i].name,a+196,1110,29,ink,650,'center')
   type(['Early years','Later years','First crossing','Helper','Onlooker','Last crossing'][i],a+196,1147,22,grey,400,'center')
  }
 }else if(key==='movement'){
  const labels=['Open hand','Hammer grip','Chisel grip','Water pot']
  for(let i=0;i<4;i++){
   const a=50+i*480
   rect(a,175,466,467,'#ede5d6')
   subject(i===3?2:0,a,175,466,467,[-73,-59,65,-28][i],i===3?'carry':i?'grip':'stand','steady',['hand','grip','chisel','pot'][i])
   type(labels[i],a+233,685,26,ink,600,'center')
  }
  for(let i=0;i<5;i++){
   const a=50+i*384
   const bend=i!==0
   const angle=[90,90,12,55,90][i]
   ground(a+192,1290,92);subject([0,0,0,1,2][i],a,708,384,604,angle,bend?'bend':'stand',bend?'strain':'steady','pose')
   type(['Standing','Flexion','Front check','Older build','Draped fabric'][i],a+192,1345,24,ink,600,'center')
  }
 }else if(key==='acting'){
  const states=['left','right','blink','wary','strain','grief','relief']
  for(const [i,state] of states.entries()){
   const a=54+294*i
   type(['Look left','Look right','Blink','Alarm','Effort','Grief','Relief'][i],a+142,205,23,grey,600,'center')
   for(let j=0;j<6;j++){
    const b=236+j*290
    rect(a,b,284,277,(i+j)%2?'#ebe2d4':'#f1ebde')
    subject(j,a,b,284,277,0,'stand',state,'face')
   }
  }
 }else{
  const names=['He Broke Out To Fight Lions','He Planted Flowers For His Blind Wife','How He Escaped The Real-Life Dexter Killer','How He Won the Impossible Medal Twice','She Ate Toothpaste for 39 Days','Why Millions Cheer A Real Killer']
  for(const [i,r] of swatches.entries()){
   const b=188+i*140
   type('0'+(i+1),55,b+33,24,rust)
   type(names[i],106,b+33,23,ink)
   type(r.samples+' frames',106,b+70,20,grey,400)
   chips(r.colors,648,b,104)
   rect(54,b+111,W-108,1,rule)
  }
  type('Ink',55,1088,30,rust,'italic')
  type('Thin outer contour. Tapered creases at the eyes, joints and folds.',280,1088,26,ink,400)
  type('Shadow',55,1156,30,rust,'italic')
  type('Cool violet and blue shadow planes against warm cheek and fabric colors.',280,1156,26,ink,400)
  type('Depth',55,1224,30,rust,'italic')
  type('Keep the face sharp. Soften contrast and detail behind the action.',280,1224,26,ink,400)
 }
 return c.toDataURL()
}
