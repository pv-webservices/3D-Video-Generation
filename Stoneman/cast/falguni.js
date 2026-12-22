import * as T from 'three'
import {group,grid,PI,sin,cos} from './forms.js'

// Jaw rings are shared by the skin and the lip surface sampler, in head space.
// On the back, the low chin rings rise into the nape instead of closing the head.
const profile=[
 [.003,.042,.069,-.016,.062],
 [.014,.054,.073,-.021,.061],
 [.030,.067,.083,-.017,.051],
 [.045,.078,.089,-.014,.041],
 [.065,.092,.097,-.005,.028],
 [.085,.101,.103,-.001,.014],
 [.102,.105,.107,.001,.006],
 [.140,.105,.111,.005,0],
 [.182,.104,.105,.01,0],
 [.211,.094,.097,.018,0],
 [.237,.067,.074,.016,0],
 [.25,.014,.022,.02,0],
 [.251,.0001,.0001,.02,0]
]
function section(row,a){
 const [z,x,y,mid,rise]=row
 const nape=(1-cos(a))*.5
 const rear=rise*Math.max(0,-cos(a))
 return [(x+rise*.18)*sin(a),mid-y*cos(a)+rear*.34,z+rise*nape]
}
export function connectedHead(body,skin){
 const base=new T.Bone(),skull=new T.Bone()
 base.name='Neck base';skull.name='Skull'
 body.add(base);base.add(skull)
 skull.position.set(0,-.04,.562)
 const head=group(skull,'Head',[0,.022,-.039])
 const columns=80
 const neck=[
  [.29,.109,.077,0,0],[.407,.147,.077,0,0],[.451,.119,.063,0,0],
  [.468,.075,.061,0,.025],[.483,.059,.059,0,.095],
  [.501,.052,.053,-.002,.23],[.521,.051,.054,-.003,.46],
  [.537,.051,.054,-.004,.7],[.547,.051,.055,-.005,.94]
 ]
 const weights=[],bones=[]
 const sheet=grid(new T.Group(),neck.length+profile.length-1,columns,(i,j)=>{
  const a=j*2*PI/columns
  const w=neck[i]?.[4]??1
  weights.push(1-w,w,0,0);bones.push(0,1,0,0)
  if(i<neck.length){
   const [z,x,y,mid]=neck[i],side=1-cos(a)
   const band=Math.max(0,i-5)/3
   // The throat tucks under the jaw, while the rear rises to the hairline.
   return [x*sin(a),mid-y*cos(a),z+band*(.015*side-.008)]
  }
  const [x,y,z]=section(profile[i-neck.length],a)
  return [x,y-.018,z+.523]
 },skin,true)
 const g=sheet.geometry
 g.setAttribute('skinIndex',new T.Uint16BufferAttribute(bones,4))
 g.setAttribute('skinWeight',new T.Float32BufferAttribute(weights,4))
 const mesh=new T.SkinnedMesh(g,sheet.material)
 mesh.name='Continuous head and neck'
 body.add(mesh);body.updateWorldMatrix(true,true)
 mesh.bind(new T.Skeleton([base,skull]))
 mesh.frustumCulled=false
 return head
}

// Find the cheek depth at a given lip coordinate in the lofted face.
function skinY(x,z){
 let last
 for(const row of profile){
  const q=section(row,Math.asin(x/(row[1]+row[4]*.18)))
  if(last&&z<=q[2])return T.MathUtils.lerp(last[1],q[1],(z-last[2])/(q[2]-last[2]))
  last=q
 }
 return -.101
}
export function sculptLips(head,smile,gap,mood){
 const mouth=group(head,'Mouth',[0,0,0])
 const width=mood==='strain'?.034:.0305
 const open=mood==='wary'?.0031:gap*.47
 function sample(u,t,band,aperture=open){
  const a=Math.abs(u),x=width*u
  const weight=Math.max(0,1-u*u)**.79
  const cupid=Math.exp(-((a-.29)**2)/.034)
  const line=.044+smile*u*u+.00036*cupid-.00044*Math.cos(u*PI*2)+.00038*u
  const half=(.00055+aperture*(1-.27*a))*weight
  const high=line+.8*half,low=line-1.2*half
  const arch=(.005+.0022*cupid-.001*a)*weight
  const fullness=(.007-.00054*a)*weight**.88
  let z,depth
  if(band===0){
   z=high+t*arch
   depth=(.0031*(1-t)+.0026*sin(PI*t))*weight
  }else if(band===1){
   z=low-t*fullness
   depth=(.0031*(1-t)+.0031*sin(PI*t))*weight
  }else{
   z=low+t*(high-low);depth=(.0031-.0021*sin(PI*t))*weight
  }
  return [x,skinY(x,z)-.00028-depth,z]
 }
 function patch(name,band,color,lo=0,hi=1,left=-1,right=1){
  const m=grid(mouth,8,64,(i,j)=>sample(left+(right-left)*j/64,lo+(hi-lo)*i/8,band),color)
  m.name=name
  if(mood==='steady'||mood==='wary'){
   const pos=m.geometry.attributes.position.clone()
   for(let i=0;i<=8;i++)for(let j=0;j<=64;j++){
    pos.setXYZ(i*65+j,...sample(j/32-1,i/8,band,mood==='steady'?.00365:0))
   }
   pos.name=mood==='steady'?'Part':'Close'
   m.geometry.morphAttributes.position=[pos]
   m.updateMorphTargets()
  }
  if(band===1){
   const ix=m.geometry.index.array
   for(let i=0;i<ix.length;i+=3)[ix[i],ix[i+1]]=[ix[i+1],ix[i]]
   m.geometry.computeVertexNormals()
  }
 }
 patch('Mouth opening',2,'49202a')
 patch('Upper lip',0,'96443f')
 patch('Lower lip',1,'b75a4f')
 if(mood==='strain')patch('Teeth',2,'ecd3b9',.36,.73,-.71,.71)
}
