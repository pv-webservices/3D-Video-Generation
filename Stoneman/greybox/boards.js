const medal='How He Won the Impossible Medal Twice',snow='She Ate Toothpaste for 39 Days'
export const pages=[
 ['Edge silhouette',57,medal,'The figure stands out against open sky. Here the far trail still runs behind her feet.',
  'Lower two distant slabs so a bright gap separates the ledge from the far wall.'],
 ['Walking line',37,snow,'The high view separates the figures and their shadows. Here the pot overlaps the path.',
  'Clear the two stones ahead of the pot and hold the dark value for the unstable shale.'],
 ['Fall line',61,medal,'Open water makes the drop clear. Here the cliff faces on the left close up that space.',
  'Recess the lower outcrop to expose pale ground below the lip and trace the fall.'],
 ['The reaction',39,snow,'Both faces fill the frame. The bright seam behind the left ear competes with her gaze.',
  'Move the seam away from her head and test the knee landing before locking the zoom.']
]
const ink='#182529',accent='#bc4219',paper='#f6f4ed',muted='#4f6062'
const time=t=>'0'+Math.floor(t/60)+':'+('0'+t%60).slice(-2)
export async function boards(){
 const {stills}=await (await fetch('review/framing.json',{cache:'no-store'})).json()
 const output=[]
 let ctx,canvas
 function page(w,h){
  canvas=document.createElement('canvas');canvas.width=w;canvas.height=h
  ctx=canvas.getContext('2d');ctx.fillStyle=paper;ctx.fillRect(0,0,w,h)
  ctx.imageSmoothingQuality='high'
 }
 function save(file){output.push([file+'.jpg',canvas.toDataURL('image/jpeg',.96)])}
 function label(t,x,y,size,color=ink,bold=false,max=1464){
  ctx.font=(bold?'bold ':'')+size+'px Arial'
  ctx.fillStyle=color;ctx.fillText(t,x,y,max)
 }
 function line(path,color,width){
  ctx.beginPath()
  for(const p of path)ctx.lineTo(...p)
  ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke()
 }
 function dot(x,y,r,c,w){ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.strokeStyle=c;ctx.lineWidth=w;ctx.stroke()}
 function callout([x,y],t,side=1,dy=100,r=43,c=accent){
  ctx.font='bold 23px Arial'
  const width=ctx.measureText(t).width+38
  const a=x+side*84,b=y+dy,left=side>0?a:a-width
  const d=Math.hypot(84,dy),s=[x+side*84*r/d,y+dy*r/d]
  for(const [col,w] of [['white',11],[c,6]]){
   dot(x,y,r,col,w);line([s,[a,b]],col,w)
  }
  ctx.fillStyle=c;ctx.fillRect(left,b-25,width,50);label(t,left+19,b+8,23,'white',true)
 }
 function meter(){
  ctx.fillStyle='rgba(14,28,30,.73)';ctx.fillRect(24,1181,306,70)
  line([[45,1205],[45,1217],[245,1217],[245,1205]],'white',4)
  label('1 m',264,1224,25,'white',true)
 }
 async function read(src){const im=new Image();im.src='review/'+src;await im.decode();return im}
 const views=await Promise.all([0,1,2,3].map(i=>read('view-'+i+'.png')))
 const refs=await Promise.all(pages.map(p=>read('ref-'+p[1]+'.jpg')))
 const film=await Promise.all([0,16,29,95].map(f=>read('f'+f+'.jpg')))
 function heading(k,title,context){
  label('STONEMAN     /     GEHLAUR                                      '+context,48,56,23,muted,true)
  label('0'+k,1414,111,72,accent,true)
  label(title,46,130,68,ink,true)
  line([[48,159],[1512,159]],ink,2)
 }
 function notes(one,two){
  line([[48,1528],[1512,1528]],ink,2)
  label('READ',48,1593,23,muted,true);label(one,222,1593,32,ink,false,1280)
  label('ADJUST',48,1656,23,accent,true);label(two,222,1656,32,ink,false,1280)
 }
 function stamp(i){
  ctx.drawImage(views[i],0,0)
  callout(stills[i].stone,'LOOSE STONE',i===0?1:-1,115)
  meter()
 }
 for(const [i,[title,sec,source,read,fix]] of pages.entries()){
  page(1560,1720)
  heading(i+1,title,i===3?'PERSPECTIVE     /     52° TO 26°':'ORTHOGRAPHIC     /     200 PX PER METRE')
  label(i===3?'REACTION    /    FRAME 95':'GREYBOX    /    3.6 × 6.4 m',48,201,24,muted,true)
  label('REF    /    '+source+'    '+time(sec),792,201,25,muted,true,720)
  ctx.save();ctx.translate(48,222)
  if(i<3)stamp(i);else ctx.drawImage(film[3],0,0)
  ctx.restore()
  ctx.drawImage(refs[i],792,222,720,1280)
  notes(read,fix)
  save('review/pair-'+(i+1))
 }
 page(1560,1720)
 heading(5,'Where the stone gives way','LAYOUT     /     ILLUSTRATIVE GEOGRAPHY')
 label('SITE OVERVIEW    /    SEPARATE SCALE',48,201,24,muted,true)
 label('CAMERA TEST    /    4 SECONDS AT 24 FPS',792,201,24,muted,true)
 ctx.save();ctx.translate(48,222);ctx.drawImage(views[3],0,0)
 const map=stills[3]
 callout(map.stone,'RIDGE LIP',1,115,27)
 callout(map.hospital,'HOSPITAL',-1,-90,20,ink)
 callout(map.village,'VILLAGE',1,-60,20,ink)
 callout(map.fields,'FIELDS',-1,-55,18,ink)
 ctx.restore()
 const tags=['00    Foot on shale','16    Stone clears lip','29    Cut to wide','95    Eyes follow']
 film.forEach((im,i)=>{
  const x=792+369*(i%2),y=222+648*Math.floor(i/2)
  ctx.drawImage(im,x,y,351,624)
  ctx.fillStyle=ink;ctx.fillRect(x,y+574,351,50);label(tags[i],x+17,y+608,24,'white',true)
 })
 notes('The loose stone sits under the front of her foot at the outer lip, above the fields.',
 'Check the pot tilt and water path against the opened drop before adding surface detail.')
 save('review/site')
 page(1536,1030)
 label('STONEMAN     /     RIDGE CROSSING',32,57,28,ink,true)
 label('200 PX / M AT 720 × 1280',1164,57,24,muted,true)
 for(let i=0;i<3;i++){
  const x=32+i*496
  ctx.save();ctx.translate(x,92);ctx.scale(2/3,2/3);stamp(i);ctx.restore()
  label('0'+(i+1),x,999,29,accent,true);label(pages[i][0],x+58,999,29,ink,true)
 }
 save('Three-views')
 page(1536,630)
 for(let i=0;i<3;i++){
  const x=24+500*i
  label('0'+(i+1)+'   '+pages[i][0],x,49,27,ink,true)
  ctx.save();ctx.translate(x,75);ctx.scale(1/3,1/3);stamp(i);ctx.restore()
  ctx.drawImage(refs[i],x+246,75,240,1280/3)
  label('GREYBOX',x,542,20,muted,true)
  label('REF   /   '+time(pages[i][1]),x+246,542,20,muted,true)
 }
 label('STONEMAN    /    SAME SCALE IN ALL THREE GREYBOX VIEWS',24,607,21,ink,true)
 label('ORANGE    /    LOOSE SHALE',1222,607,21,accent,true)
 save('Comparisons')
 return output
}
