import * as T from 'three'
// Illustration on the glass of the picture frame, drawn in the couple's wedding colours.
export function marriage(){
 const el=document.createElement('canvas');el.width=864;el.height=1080
 const c=el.getContext('2d');c.scale(1.5,1.5)
 const ink='#421c22',gold='#f8c562',milk='#ffe0ab',red='#a51f28',black='#251524'
 function path(d,f,w=2,h=ink){
  const p=new Path2D('M'+d);if(f){c.fillStyle=f;c.fill(p)}
  if(w){c.lineWidth=w;c.strokeStyle=h;c.stroke(p)}
 }
 function disk(x,y,w,h,f,o=0){
  c.fillStyle=f;c.beginPath();c.ellipse(x,y,w,h,0,0,6.283);c.fill()
  if(o){c.strokeStyle=ink;c.lineWidth=o;c.stroke()}
 }
 c.fillStyle='#854032';c.fillRect(0,0,576,720)
 for(let i=0;i<35;i++){
  let x=i*17
  path(x+' 0v720',null,7,i%3?'#984634':'#723132')
  for(let j=0;j<8;j++)disk(x,90*j+31*(i%2),2,5,'#d08145')
 }
 for(let d of [0,1])for(let i=0;i<28;i++){
  let x=d*288+11*i,y=12+78*Math.sin(i*.121)
  disk(x,y,12,12,i%3?'#ffb02e':'#e47923',.6)
  disk(x,y,6,6,'#e58822')
 }
 for(let bride of [false,true]){
  c.save();c.translate(bride?410:155,bride?301:255)
  if(bride) c.scale(.925,.94)
  const skin=bride?'#ed9d69':'#b46648'
  path('-176 510 L-174 217 Q-171 159 -110 147 L-53 114 H54 L128 143 Q177 162 182 242 L182 510Z',bride?red:'#f6c782',4)
  path('-54 65 L-54 114 Q-7 220 55 114 L55 67Z',skin)
  if(bride){
   path('-151 472 Q-170 138 -114 -84 Q-88 -163 0 -161 Q105 -156 124 -72 L185 478 L123 463 L84 119 L-76 109 L-113 471Z',red,4)
   path('-125 407 Q-138 82 -102 -70 Q-14 -216 99 -82 L144 404',null,13,gold)
   path('-138 167 L-81 119 L155 372 L146 458Z','#c93b34',5,gold)
   path('-79 145 L134 378 M-112 151 L142 429',null,3,gold)
  }else{
   path('-51 115 L-6 165 L54 115 L61 132 L0 193 L-61 131Z','#ffda9f')
   for(let z=196;z<465;z+=40)disk(0,z,6,7,gold,1)
   path('-137 164 L-94 132 L-63 170 L-79 460 H-142Z',red,4,gold)
  }
  for(let d of [-1,1]){
   disk(d*85,18,17,27,skin,2)
   path((146*d)+' 205l'+(-24*d)+' 109 l'+(20*d)+' -35 l'+(-18*d)+' 97',null,2,'#7b392c')
  }
  path('-83 -50 Q-72 -99 0 -103 Q81 -93 87 -55 L81 35 Q65 99 17 119 Q-21 127 -63 80 Q-88 44 -83 -50Z',skin,3)
  path('0 -80 Q-58 -19 -92 -7 Q-105 -117 0 -119 Q99 -113 91 -6 Q25 -27 0 -80',black,3)
  for(let d of [-1,1]){
   c.save();c.scale(d,1)
   path('12 -14 Q43 -33 64 -14 Q38 -19 12 -8Z',black,2)
   path('16 4 Q41 -14 59 3 Q35 19 16 4Z',milk,1.8);disk(36,3,7,7,black);disk(34,1,1.8,1.8,milk)
   if(bride){
    disk(85,47,9,10,gold,2);disk(85,63,10,8,gold,1);disk(85,71,4,5,milk)
   }
   for(let i=0;i<22;i++){
    let x=75*Math.cos(i*.074),y=136+213*Math.sin(i*.074)
    disk(x,y,16,15,i%5<3?'#f7982f':milk,1)
    disk(x+3,y-2,8,8,i%5<3?'#ffbf4b':'#f7c568')
   }
   c.restore()
  }
  path('-2 4 L-10 35 L4 39 L10 35',null,2.4)
  path('-32 62 Q0 58 32 62 Q0 86 -32 62Z',bride?red:ink)
  if(bride){
   path('0 -120V-59',null,5,gold);disk(0,-59,11,14,gold,2);disk(0,-59,6,9,red);disk(0,-26,7,7,red)
   path('55 49 Q110 99 90 48',null,2.5,gold)
   c.beginPath();c.arc(31,48,24,0,6.29);c.lineWidth=3.6;c.strokeStyle=gold;c.stroke()
   for(let i=-6;i<=6;i++)disk(10*i,115+32*Math.cos(i*.228),6,7,gold,1)
  }else{
   path('-5 46 Q-22 41 -57 68 Q-24 60 0 52 Q24 60 56 68 Q17 39 -5 46',black)
   path('-94 -33 Q-138 -165 0 -150 Q125 -153 95 -30 Q12 -84 -94 -33Z',red,3)
   for(let j=0;j<4;j++)path('-99 '+(-50-j*17)+' Q-55 '+(-36-j*19)+' 94 -107',null,3,'#f79a4c')
   disk(4,-69,14,16,gold,2);disk(4,-69,8,10,red)
   path('0 -38v22',null,7,red)
  }
  c.restore()
 }
 for(let i=0;i<4500;i++)disk(576*((i*.87934)%1),720*((i*.5379)%1),.64,.83,'#f9d08a60')
 path('0 220L177 0H298L0 373Z','#ffeebe1a',0)
 const map=new T.CanvasTexture(el);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4
 const q=new T.Mesh(new T.PlaneGeometry(.567,.706),new T.MeshBasicMaterial({map,color:0xfbd4b5}))
 q.rotation.x=Math.PI/2;q.position.y=-.054
 return q
}
