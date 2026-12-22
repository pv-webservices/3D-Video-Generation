import {chromium} from 'playwright-core'
import {existsSync,writeFileSync} from 'node:fs'
import {serve,dir} from './serve.mjs'
import assert from 'node:assert/strict'
process.chdir(dir)
const {server,url}=await serve()
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME||['C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','/usr/bin/chromium'].find(existsSync),args:['--enable-unsafe-swiftshader']})
try{
 const p=await browser.newPage(),errs=[]
 p.on('pageerror',e=>errs.push(e.message))
 p.on('console',m=>{if(m.type()==='error')errs.push(m.text())})
 await p.goto(url)
 await p.waitForFunction(()=>window.studio)
 const results=await p.evaluate(async()=>{
  const {GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js')
  const {Box3}=await import('three')
  const results=studio.test()
  for(const r of results){
   const data=await new GLTFLoader().loadAsync('models/'+r.id+'.glb')
   const box=new Box3().setFromObject(data.scene,true)
   if(Math.abs(box.min.y)>.001||box.max.y<1.55||box.max.y>1.9)throw Error(r.id+' dimensions')
   for(const key of ['Head','Pelvis','Torso','Hand_-1','Knee_1','Iris_1'])if(!data.scene.getObjectByName(key))throw Error(key+' missing')
   r.heightMeters=+box.max.y.toFixed(4)
  }
  return results
 })
 writeFileSync('checks.json',JSON.stringify(results,null,2))
 console.log('PASS',results.map(o=>[o.id,o.heightMeters]))
 for(const w of [1366,390]){
  await p.setViewportSize({width:w,height:844})
  for(let i=0;i<6;i++){
   await p.selectOption('#who',String(i))
   await p.selectOption('#pose',['grip','bend','carry','stand'][i%4])
   await p.selectOption('#emotion',['grief','relief','wary','left','blink','right'][i])
   await p.click('[data-angle="'+[0,40,90][i%3]+'"]')
   assert.equal(await p.locator('#view canvas').count(),1)
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  }
 }
 assert.deepEqual(errs,[])
 console.log('PASS desktop and mobile pose controls')
 const ids=results.map(r=>r.id)
 const sheets=['lineup',...ids,'movement','acting','palette']
 await p.setContent('<!doctype html><style>@page{size: 330mm 256mm;margin:0}body{margin:0}img{display:block;object-fit:contain;width:330mm;height:256mm;background:#faf5e9;break-after:page}img:last-child{break-after:auto}</style>'+sheets.map(s=>'<img src="'+url+'/sheets/'+s+'.png">').join(''))
 await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())))
 await p.pdf({path:'Stoneman-Cast.pdf',preferCSSPageSize:true,printBackground:true})
 console.log('PDF',sheets.length,'sheets')
}finally{await browser.close();server.close()}
