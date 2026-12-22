import {chromium} from 'playwright-core'
import {serve} from './serve.mjs'
import {writeFileSync,readFileSync,mkdirSync,existsSync} from 'node:fs'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import assert from 'node:assert/strict'
const film=process.argv.includes('--film'),width=Number(process.env.WIDTH|| 720)
const {server,url}=await serve()
const dir=process.env.PREVIEW||'caramelo/preview'
mkdirSync(dir,{recursive:true})
let browser,pipe
try{
 const executablePath=process.env.CHROME||['C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','/usr/bin/google-chrome','/usr/bin/chromium'].find(existsSync)
 browser=await chromium.launch({executablePath,headless:true,args:['--enable-unsafe-swiftshader','--disable-background-timer-throttling']})
 const page=await browser.newPage(),errors=[]
 page.on('pageerror',e=>{console.error(e);errors.push(String(e))})
 page.on('console',m=>{if(m.type()==='error'){console.error(m.text());errors.push(m.text())}})
 await page.goto(url+'/check.html?width='+width,{timeout:90000})
 await page.waitForFunction(()=>window.film!==undefined,null,{timeout:30000})
 const shots=await page.evaluate(()=>window.film.shots)
 assert.equal(shots.length,26)
 assert.equal(shots[0].start,0)
 assert.equal(shots.at(-1).end,1040)
 for(let [i,s] of shots.entries())if(i)assert.equal(s.start,shots[i-1].end)
 if(process.env.SHOTS){
  const custom=JSON.parse(readFileSync(process.env.SHOTS,'utf8'))
  assert.equal(custom.length,26)
  custom.forEach((s,i)=>{assert.equal(s.start,shots[i].start);assert.equal(s.end,shots[i].end)})
  await page.evaluate(x=>window.film.shots.splice(0,26,...x),custom)
 }
 const images=shots.map(s=>Math.floor((s.start+s.end)/2))
 const frames=film?Array.from({length:1040},(_,i)=>i).slice(Number(process.env.START||0),Number(process.env.END||1040)):[...new Set([...images,0,120,369,1039])]
 if(film){
  if(frames.length!==1040&&!process.env.OUTPUT)throw Error('Choose a separate OUTPUT for a partial render')
  pipe=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',process.env.OUTPUT||dir+(process.env.SHOTS?'/Caramelo-edited.mp4':'/Caramelo.mp4')],{stdio:['pipe','inherit','inherit']})
 }
 const start=Date.now()
 for(const f of frames){
  const {index,uri,png}=await page.evaluate(({f,proof})=>{
   const index=window.film.draw(f),canvas=document.querySelector('canvas')
   return {index,uri:canvas.toDataURL('image/jpeg',.97),png:proof?canvas.toDataURL():null}
  },{f,proof:[0,120,369,1039].includes(f)})
  if(errors.length)throw Error(errors[0])
  assert(index>=0&&f>=shots[index].start&&f<shots[index].end)
  const buf=Buffer.from(uri.split(',')[1],'base64')
  if(images.includes(f)&&!process.env.SHOTS)writeFileSync(dir+'/shot-'+String(index+1).padStart(2,'0')+'.jpg',buf)
  if(png&&!process.env.SHOTS)writeFileSync(dir+'/frame-'+f+'.png',Buffer.from(png.split(',')[1],'base64'))
  if(pipe&&!pipe.stdin.write(buf))await once(pipe.stdin,'drain')
  if(f%60===0||f===1039)console.log('Frame',f,Math.round((Date.now()-start)/100)/10,'s')
 }
 if(pipe){const finished=once(pipe,'exit');pipe.stdin.end();assert.equal((await finished)[0],0)}
 console.log('PASS',frames.length,'frames rendered, 26 shot intervals checked')
}finally{if(pipe&&!pipe.stdin.writableEnded)pipe.stdin.end();await browser?.close();server.close()}
