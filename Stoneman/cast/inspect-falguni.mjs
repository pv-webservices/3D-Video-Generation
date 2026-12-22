import {chromium} from 'playwright-core'
import {serve,dir} from './serve.mjs'
import {writeFileSync} from 'node:fs'
process.chdir(dir)
const {server,url}=await serve()
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader']})
try{
 const p=await browser.newPage(),errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
 await p.goto(url+'/?render')
 await p.waitForFunction(()=>window.studio)
 const sheet=await p.evaluate(()=>{
  const sheet=document.createElement('canvas');sheet.width=1600;sheet.height=950
  const c=sheet.getContext('2d')
  c.fillStyle='#f8f1e6';c.fillRect(0,0,1600,950)
  const test=[[0,'Rest','steady'],[42,'Reaction','wary'],[90,'Profile','steady'],[160,'Nape','steady'],
   [0,'Downward gaze','wary'],[55,'Jaw at full tilt','wary'],[90,'Side at full tilt','wary'],[150,'Rear at full tilt','wary']]
  test.forEach(([angle,label,mood],i)=>{
   const r=i<4?[0,0,0]:[.691,-.052,-.487]
   const x=i%4*400,y=Math.floor(i/4)*465
   const view=studio.draw(2,angle,'carry',mood,800,824,'neck',r)
   c.drawImage(view,x,y,400,412)
   c.font='bold 22px Arial';c.fillStyle='#312335';c.textAlign='center';c.fillText(label,x+200,y+444)
  })
  return sheet.toDataURL()
 })
 if(errors.length)throw Error(errors[0])
 writeFileSync('sheets/neck-and-lips.png',Buffer.from(sheet.split(',')[1],'base64'))
 const glb=await p.evaluate(()=>studio.glb(2))
 writeFileSync('models/falguni.glb',Buffer.from(glb.split(',')[1],'base64'))
 const stats=await p.evaluate(async()=>{
  const {GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js')
  const {Vector3}=await import('three')
  const model=(await new GLTFLoader().loadAsync('models/falguni.glb')).scene
  const skull=model.getObjectByName('Skull')
  let skin
  model.traverse(o=>{if(o.isSkinnedMesh)skin=o})
  if(!skin||!skull||!model.getObjectByName('Upper_lip')||!model.getObjectByName('Lower_lip'))throw Error('Incomplete model')
  const v=new Vector3(),pos=skin.geometry.attributes.position,weights=skin.geometry.attributes.skinWeight
  let maxErr=0,drift=0,base
  for(let i=0;i<=24;i++){
   skull.rotation.set(.691*i/24,-.052*i/24,-.487*i/24)
   model.updateMatrixWorld(true);skin.skeleton.update()
   for(let j=0;j<pos.count;j++){
    if(Math.abs(weights.getX(j)+weights.getY(j)-1)>1e-5)throw Error('Skin weight')
    skin.getVertexPosition(j,v);skin.localToWorld(v)
    if(!Number.isFinite(v.x+v.y+v.z))throw Error('Invalid vertex')
    if(!j){
     if(!i)base=v.clone()
     drift=Math.max(drift,v.distanceTo(base))
    }
    if(weights.getY(j)===1){
     const target=new Vector3().fromBufferAttribute(pos,j).sub(skull.position)
     maxErr=Math.max(maxErr,skull.worldToLocal(v).distanceTo(target))
    }
   }
  }
  return {poses:25,vertices:pos.count,skullErrorMM:maxErr*1000,baseDriftMM:drift*1000}
 })
 console.log(stats)
 if(stats.skullErrorMM>.01||stats.baseDriftMM>.01)throw Error('Skin does not follow the rig')
}finally{await browser.close();server.close()}
