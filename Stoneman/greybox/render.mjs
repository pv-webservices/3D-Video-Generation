import {chromium} from 'playwright-core'
import {serve,dir} from './serve.mjs'
import {existsSync,writeFileSync} from 'node:fs'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import assert from 'node:assert/strict'
process.chdir(dir)
const {server,url}=await serve()
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME||['C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','/usr/bin/chromium'].find(existsSync),args:['--enable-unsafe-swiftshader']})
const full=process.argv.includes('--full'),log=[]
try{
 const page=await browser.newPage()
 page.on('console',m=>{if(m.type()==='error'){console.error(m.text());log.push(m.text())}})
 page.on('pageerror',e=>{console.error(e);log.push(e.message)})
 await page.goto(url+'/?render')
 await page.waitForFunction(()=>window.box)
 const bytes=u=>Buffer.from(u.split(',')[1],'base64')
 let motion=[],stills=[]
 for(let i=0;i<4;i++){
  const [data,png]=await page.evaluate(i=>[i===3?box.map():box.frame(i),document.querySelector('#image').toDataURL()],i)
  stills.push(data)
  writeFileSync('review/view-'+i+'.png',bytes(png))
 }
 assert.deepEqual(stills.slice(0,3).map(p=>p.scale),[200,200,200])
 for(const {stone:[x,y]} of stills)assert(x>40&&x<680&&y>40&&y<1240)
 if(full){
  const glb=await page.evaluate(async()=>{
   const {GLTFExporter}=await import('three/addons/exporters/GLTFExporter.js')
   const {Group}=await import('three')
   box.frame(0)
   const yUp=new Group()
   yUp.rotation.x=-Math.PI/2
   const {clone}=await import('three/addons/utils/SkeletonUtils.js')
   yUp.add(clone(box.root))
   const data=await new GLTFExporter().parseAsync(yUp,{binary:true})
   const reader=new FileReader()
   return new Promise((r,e)=>{reader.onload=()=>r(reader.result);reader.onerror=e;reader.readAsDataURL(new Blob([data]))})
  })
  writeFileSync('Ridge-greybox.glb',bytes(glb))
 }
 let pipe
 if(full)pipe=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-an','-c:v','libx264','-threads','3','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart','Reaction.mp4'],{stdio:['pipe','inherit','inherit']})
 const samples=[0,9,16,26,29,44,58,70,82,95]
 for(const f of (full?Array.from({length:96},(_,i)=>i):samples)){
  const [data,jpg]=await page.evaluate(f=>[box.film(f),document.querySelector('#image').toDataURL('image/jpeg',.98)],f)
  motion.push(data)
  if(samples.includes(f))writeFileSync('review/f'+f+'.jpg',bytes(jpg))
  if(pipe&&!pipe.stdin.write(bytes(jpg)))await once(pipe.stdin,'drain')
 }
 if(pipe){const exit=once(pipe,'exit');pipe.stdin.end();assert.equal((await exit)[0],0)}
 if(full){
  for(const {eye:[x,y]} of motion.slice(29))assert(x>25&&x<695&&y>35&&y<1245)
  assert.equal(motion[29].fov,52);assert.equal(motion[95].fov,26)
 }
 assert.deepEqual(log,[])
 writeFileSync('review/framing.json',JSON.stringify({stills,motion},null,2))
 console.log('PASS',motion.length,'film samples')
}finally{await browser.close();server.close()}
