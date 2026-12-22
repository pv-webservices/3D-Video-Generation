import * as T from 'three'
import {whitewater} from './palette.js'
import {group,box,ball,stick,tube,prop,bake,water,mesh,sin,cos,PI,rand,ease,clamp} from './stage.js'

const crown=new T.IcosahedronGeometry(1,1)
const roofs=['bf5539','d16c41','993c36','48637b','e48150']
function tree(pa,x,y,z=2.8){
 stick(pa,[x,y,-.1],[x,y,z],.13,'604035')
 for(let i=0;i<6;i++){
  const a=2*PI*i/5
  const X=x+.79*cos(a),Y=y+.72*sin(a),Z=z+rand()*1.2
  stick(pa,[x,y,z*.53],[X,Y,Z],.066,'503c42')
  const colors=['174951','1b5f58','43744d','759342','a3b451']
  mesh(pa,crown,[X,Y,Z],colors[i%3],[.88,.86,.95])
  for(let j=0;j<19;j++){
   const b=j*2.4+a,d=2*j/19-1,r=Math.sqrt(1-d*d)
   const t=.31+.114*cos(j*x+.36*y+i)
   mesh(pa,crown,[X+.925*r*cos(b),Y+.85*r*sin(b),Z+d*.901],colors[Math.min(4,Math.floor((d+1)*1.47)+i%2)],[1.27*t,t,t])
  }
 }
}
function house(pa,x,y,z,col){
 box(pa,[x,y,z-1.65],[5.1,4.1,3.3],['ffc389','f4b050','65b9aa','e3916d'][Math.floor(rand()*4)])
 for(const s of [-1,1]){
  box(pa,[x,y+s*1.11,z+.44],[5.6,2.48,.14],col).rotation.x=-s*.34
  for(let i=-9;i<=9;i++)stick(pa,[x+i*.295,y,z+.887],[x+i*.295,y+s*2.31,z+.08],.047,col)
  for(let k=-1;k<=1;k++){
   box(pa,[x+k*1.63,y+s*2.068,z-1.12],[1.05,.055,1.51],'fff0cc')
   box(pa,[x+k*1.63,y+s*2.102,z-1.12],[.89,.024,1.35],'284260')
   box(pa,[x+k*1.63,y+s*2.126,z-1.12],[.05,.024,1.35],'f6c98a')
  }
 }
 stick(pa,[x-2.87,y,z+.87],[x+2.87,y,z+.87],.11,col)
}
function skyline(pa,y){
 for(let i=-12;i<=12;i++){
  const h=3+rand()*9
  box(pa,[i*2,y,h/2],[2.2,3,h],['88aab5','bbc2bb','7896a8'][i%2?0:1])
  for(let j=2;j<h;j+=1.1)box(pa,[i*2,y-1.52,j],[1.57,.055,.48],'698794')
 }
}
export function neighborhood(){
 const city=group(),roof=group(city),foreground=group(city)
 water(city,[0,0,0],80,85)
 for(let j=1;j<4;j++)for(let i=-3;i<=3;i++){
  house(city,i*7.8+rand(),j*7+rand(),.4+rand(),roofs[(j+3+i)%5])
  if(rand()>.3)tree(city,i*7.8-3.3,j*7,1.7+rand())
 }
 for(let y of [0,-7,-14])for(let s of [-1,1])house(foreground,(y===0?7:4.5)*s,y,.6+rand()*.48,roofs[Math.floor(rand()*5)])
 for(let y of [3.65,11.6])for(let x=-13.5;x<18;x+=9){
  stick(city,[x,y,0],[x,y,4],.081,'685147')
  box(city,[x,y,3.69],[.099,1.14,.095],'503549')
  for(let a of [-.44,.44])tube(city,[[x,y+a,3.75],[x+4.5,y+a,3.28],[x+9,y+a,3.75]],.014,'2a263f')
 }
 skyline(city,29)
 for(let s of [-1,1]){
  box(roof,[0,1.25*s,.154],[5.48,2.13,.096],'477894').rotation.x=-s*.218
  for(let k=-22;k<=22;k++)stick(roof,[k*.121,.262*s,.414],[k*.121,2.31*s,-.031],.035,'7faabd')
 }
 prop(roof,'ridge',[0,0,.361])
 ball(roof,[.06,0,.423],[1.04,.22,.002],'634c48')
 for(let x of [-2.6,-1.61,-.12,1.38,2.58])for(let y of [-.19,.19])ball(roof,[x,y,.422],[.026,.025,.015],'4a4550')
 for(let j=0;j<98;j++){
  const x=2.45*cos(j*2.13),y=.218*sin(j*31.9)
  stick(roof,[x,y,.424],[x+.17*sin(j),y+.008*cos(j),.424],.0026,j%3?'b2825d':'fff0d1')
 }
 const drops=group(roof)
 for(let i=0;i<35;i++){
  let x=.121*((i%16)-7)+.06,y=-.32-.7*((i*.77)%1)
  stick(drops,[x,y,.456+y*.221],[x,y-.17,.418+y*.221],.007,'c1dde4')
 }
 const shore=group(city)
 box(shore,[-18,-6,.13],[10,43,.45],'d5a464')
 for(let j=-6;j<5;j++)tree(shore,-15.6,-6+j*3.6,1.35+rand())
 for(let g of [city,roof,foreground,drops,shore])bake(g)
 return f=>{
  city.visible=f<88||(f>=210&&f<760);roof.visible=f<592;foreground.visible=f<88
  drops.visible=f>=210&&f<239
  drops.position.set(0,-.036*(f-208),-.036*(f-208)*.221)
  shore.visible=f>=592
 }
}
export function breach(){
 const flood=group(undefined,[200,0,0]),levee=[],debris=[],spray=[]
 const river=water(flood,[0,12,2.42],54,24,true)
 box(flood,[0,-12,-.13],[45,30,.25],'514d59')
 for(let j=0;j<14;j++)box(flood,[0,-2*j-1,.005],[.13,1,.012],'edbc69')
 skyline(flood,18)
 for(let side of [-1,1]){
  for(let i=0;i<5;i++){
   let x=side*6.65,y=-5.8-5.25*i
   house(flood,x,y,3,roofs[i])
   for(let a of [-1,1]){
    box(flood,[x-side*2.57,y+a,1.5],[.06,1.28,1.87],'eff2cb')
    box(flood,[x-side*2.605,y+a,1.5],[.03,1.12,1.68],'284157')
   }
   if(i===0)continue
   stick(flood,[side*3.3,y,0],[side*3.3,y,4.4],.075,'644941')
   stick(flood,[side*3.3,y,4.1],[side*2.6,y,4.24],.064,'454554')
   ball(flood,[side*2.55,y,4.24],[.24,.12,.1],'ffefc5')
   tube(flood,[[3.3*side,y,4.31],[3.3*side,y-2.65,3.91],[3.3*side,y-5.25,4.31]],.014,'322838')
  }
  box(flood,[side*9,-12,.05],[12,24,.2],'be9f80')
 }
 for(let i=-18;i<=18;i++){
  let x=i*.76,g=group(flood,[x,0,0])
  box(g,[0,0,1.16],[.775,1.53,2.69],'965335')
  box(g,[0,-1.31,1],[.775,1.18,3.06],'a56442').rotation.x=-.53
  box(g,[0,0,2.53],[.775,1.68,.14],'90ae50')
  box(g,[0,-.98,2.22],[.775,.22,.81],'688540').rotation.x=-.54
  for(let j=0;j<5;j++)ball(g,[rand()*.7-.35,-.88-rand(),.7+rand()*1.2],[.34,.24,.31],'814e39',true)
  levee.push([bake(g),x])
  tree(flood,i*1.9,11,3.4+rand())
 }
 // Flow down the eroding bank, widening into the street. The crest follows the ground.
 const geo=new T.PlaneGeometry(1,1,58,44),surface=mesh(flood,geo,[0,0,0],'ae713e')
 surface.userData.tint=null
 surface.material=new T.ShaderMaterial({uniforms:surface.material.uniforms,side:T.DoubleSide,
  vertexShader:surface.material.vertexShader,fragmentShader:whitewater})
 const colors=new Float32Array(geo.attributes.position.count*3)
 geo.setAttribute('color',new T.BufferAttribute(colors,3))
 const shades=['674638','88583e','a77b52','d9ba84','fff4da'].map(h=>new T.Color('#'+h))
 for(let j=0;j<280;j++){
  let o=ball(flood,[0,0,0],[1,1,1],j%5?'ffdfaa':'a76439',true)
  const c=o.userData.tint,attr=o.geometry.attributes.position
  o.geometry=o.geometry.clone();let rgb=new Float32Array(attr.count*3)
  for(let k=0;k<attr.count;k++)c.toArray(rgb,k*3)
  o.geometry.setAttribute('color',new T.BufferAttribute(rgb,3));o.userData.tint=null
  spray.push([o,rand()*2-1,rand(),rand()])
 }
 for(let i=0;i<27;i++){
  let g=group(flood)
  ball(g,[0,0,0],[.17,.14,.21],i%4?'683921':'667042',true);bake(g)
  debris.push([g,rand()-.5,rand()])
 }
 bake(flood)
 return f=>{
  flood.visible=f>=88&&f<210
  if(!flood.visible)return
  const r=ease((f-90)/14),gap=ease((f-111)/21),h=2.33+.44*ease((f-88)/16)+.16*ease((f-104)/30)
  river.position.z=h-.05;river.position.y=12.36
  for(let [g,x] of levee){
   const v=ease((f-112-Math.abs(x)*4.2)/12)*clamp(3.55-Math.abs(x))
   g.position.z=-2.45*v;g.position.y=-v*1.3;g.rotation.x=v*(.64+.25*sin(x*22))
  }
  surface.visible=f>=97
  let reach=.7+2.46*ease((f-96)/15)+Math.max(0,f-112)*.285
  const width=.13+.78*r+2.94*gap,amp=.034+.089*gap
  const depth=y=>{
   const spill=Math.max(.054,Math.min(h,2.8-(y-1.02)*1.58))
   const surge=h*(1-ease((y-.93)/3.76))+.29+.73*ease((f-154)/55)
   return spill+(surge-spill)*gap
  }
  const p=geo.attributes.position
  for(let j=0;j<=44;j++)for(let i=0;i<=58;i++){
   const u=i/29-1,v=j/44,q=j*59+i
   const y=v*(reach+.3)-.3+(.066+.08*gap)*sin(u*8+v*7+f*.11)+v*v*gap*(.49*cos(9*u+f*.16)-.86*u*u)
   const x=u*(width+v*gap*2.1)+.065*sin(4*y+.25*f)+gap*u*.197*cos(y*2-f*.52)
   let wave=sin(2.3*y-1.2*x-.55*f+.54*cos(x*4+y))+.59*sin(4*x+2.2*y-.24*f)+.44*cos(5*y-.53*f+3*sin(x*2))+.19*sin(7*x-5*y+f*.11)
   const edge=clamp(1-(1-v)*14)
   p.setXYZ(q,x,-y,(depth(y)+wave*amp)*(1-.96*edge*gap)*(1-.94*gap*ease((Math.abs(u)-.78)/.22)))
   shades[wave>1.8||edge>.75?4:wave>1.28?3:wave>.62?2:wave>-.06?1:0].toArray(colors,3*q)
  }
  geo.attributes.color.needsUpdate=p.needsUpdate=true;geo.computeVertexNormals();surface.frustumCulled=false
  for(let [o,x,y,z] of spray){
   let t=(y+f*.049)%1,dist=z<.58?t*4.6:reach*(.72+.28*t)
   o.visible=f>=100&&dist<reach&&dist>1.6-gap
   o.position.set(x*(width+dist*.055),-dist,depth(dist)+(.29+z)*sin(t*PI)*(.35+.65*gap)+.045)
   o.scale.setScalar(.008+.038*z);o.scale.y*=2.4;o.rotation.x=(t-.5)*1.8
  }
  for(let [o,x,y] of debris){
   const t=clamp((f-113-y*16)/30)
   o.visible=f>113+y*16&&t<1
   o.position.set(x*(2+t*5),-.74-t*6,2.52+(.63+.63*y)*sin(t*PI)-2.42*t-.47*y);o.rotation.set(t*9,t*13+y,0)
  }
 }
}
function sign(parent,xyz,text,width,bg,ink){
 const canvas=document.createElement('canvas');canvas.width=1024;canvas.height=176
 const ctx=canvas.getContext('2d')
 ctx.fillStyle=bg;ctx.fillRect(0,0,1024,176)
 ctx.fillStyle=ink;ctx.font='bold 97px system-ui';ctx.textAlign='center';ctx.textBaseline='middle'
 ctx.fillText(text,512,84,945)
 const map=new T.CanvasTexture(canvas);map.colorSpace=T.NoColorSpace
 const panel=new T.Mesh(new T.PlaneGeometry(width,width*176/1024),new T.MeshBasicMaterial({map}))
 panel.rotation.x=PI/2;panel.position.set(...xyz);parent.add(panel)
}
export function recovery(){
 const stall=group(undefined,[52,0,0]),field=group(undefined,[102,0,0])
 for(let a of [stall,field]){
  box(a,[0,0,-.096],[65,55,.19],a===stall?'deb580':'91c549')
  ball(a,[.04,.28,.003],[1.47,.49,.008],a===stall?'835447':'436058')
  for(let x of [-.74,-.62,.54,.69])ball(a,[x,x===.54||x===-.74?-.17:.17,.006],[.147,.097,.009],'704333')
 }
 for(let i=0;i<130;i++){
  let x=rand()*6-3,y=rand()*4-2
  stick(stall,[x,y,.008],[x+.36*rand()-.18,y+.22*rand(),.01],.008,i%2?'fce197':'af7438')
 }
 box(stall,[0,2.2,2.3],[16,.12,5],'84b7b3')
 for(let i=-8;i<=8;i++){
  box(stall,[i,2.11,.71],[.99,.14,1.42],'467784')
  box(stall,[i,2.005,1.45],[1,.11,.085],'fff1cf')
 }
 for(let s of [-1,1]){
  box(stall,[s*2.3,2.08,2.6],[2.55,.11,2.2],'ffebba')
  for(let k=-1;k<=1;k++)box(stall,[s*2.3+k*.97,1.98,2.6],[.08,.12,2.27],'454e59')
  box(stall,[s*2.3,1.99,2.66],[2.64,.15,.073],'454e59')
 }
 sign(stall,[.04,1.942,2.91],'+  ULBRA  VET',1.96,'#255569','#f6ead6')
 const dateMarker=group(field)
 for(const x of [-1.38,.66])box(dateMarker,[x,3.84,1.41],[.086,.09,2.82],'724527')
 sign(dateMarker,[-.36,3.77,2.71],'DECEMBER 2024',2.36,'#774326','#fff1c9')
 const face=group(stall,[-1.82,1.461,1.849])
 prop(face,'clock',[0,0,0]).rotation.x=PI/2
 ball(face,[0,0,0],[.47,.036,.47],'fff2cf')
 for(let j=0;j<60;j++){
  let a=j*PI/30,d=j%5?.391:.33
  stick(face,[d*sin(a),-.06,d*cos(a)],[.425*sin(a),-.06,.425*cos(a)],j%5?.005:.015,'22314a')
 }
 const hands=[group(face),group(face)]
 hands.forEach((g,i)=>{stick(g,[0,-.08,-.044],[0,-.08,i?.36:.245],.019,i?'df4128':'202b42');bake(g)})
 ball(face,[0,-.1,0],[.032,.026,.032],'202b42')
 for(let j=-6;j<=6;j++){
  tree(field,j*2.98,7+rand()*3,1.48+rand()*1.51)
  box(field,[j*2.88,4,.69],[.16,.14,1.47],'f3d89f')
  for(let z of [.49,1.05])prop(field,'rail',[j*2.88+1.44,3.93,z])
  ball(field,[j*3.9,18,-1],[7,7,3.9+rand()*4],'799d62',true)
 }
 for(let i=0;i<1390;i++){
  const x=rand()*14-7,y=rand()*9-5
  if(x*x+y*y<1.3)continue
  for(let k=-1;k<=1;k++)stick(field,[x,y,0],[x+k*.057+rand()*.067,y+rand()*.061,.031+rand()*.105],.007,k?'61883f':'47763e')
  if(i%4===0){
   stick(field,[x,y,0],[x+.055,y,.167],.006,'586e3a')
   for(let j=0;j<5;j++){
    const a=j*1.257
    ball(field,[x+.055+.029*cos(a),y+.029*sin(a),.17],[.022,.017,.014],i%12?'fff3d8':'ed7594',true)
   }
   ball(field,[x+.055,y,.177],[.023,.021,.023],'ffac28',true)
  }
 }
 const motes=group(field)
 for(let i=0;i<260;i++)ball(motes,[rand()*10-5,rand()*6-.7,rand()*4],[.007,.007,.009],'fff4bb',true)
 bake(motes)
 bake(stall);bake(field);bake(face);bake(dateMarker)
 return f=>{
  stall.visible=f>=760&&f<912;field.visible=f>=912;dateMarker.visible=f<971
  motes.position.set((f-912)*.008,0,.071*sin(f*.083))
  let t=clamp((f-788)/27)
  hands[0].rotation.y=-PI/2+t*PI/4;hands[1].rotation.y=t*PI*3
 }
}
