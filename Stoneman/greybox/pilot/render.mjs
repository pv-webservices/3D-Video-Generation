import {serve,dir} from '../serve.mjs'
import {chromium} from 'playwright-core'
import {writeFileSync} from 'node:fs'
import {spawn,execFileSync} from 'node:child_process'
import {once} from 'node:events'
import assert from 'node:assert/strict'
process.chdir(dir+'/pilot')
const {server,url}=await serve()
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader']})
const full=process.argv.includes('--full'),errors=[]
const samples=[0,10,17,21,29,41,58,74,94,96,108,117,126,136,142,143,152,166,178,190,192,228,264,311]
try{
 const page=await browser.newPage()
 page.on('pageerror',e=>{console.error(e);errors.push(e.message)})
 page.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,800))})
 await page.goto(url+'/?render');await page.waitForFunction(()=>window.box)
 await page.evaluate(async()=>{window.draw=await (await import('./pilot/main.js')).setup()})
 const frames=[]
 let pipe
 if(full)pipe=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-i','sound.wav','-c:a','aac','-b:a','160k','-c:v','libx264','-threads','4','-preset','fast','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart','Stoneman-pilot.mp4'],{stdio:['pipe','inherit','inherit']})
 for(const f of full?Array.from({length:312},(_,i)=>i):samples){
  const [data,url]=await page.evaluate(f=>draw(f),f)
  if(errors.length)throw Error(errors[0])
  const jpg=Buffer.from(url.split(',')[1],'base64')
  if(samples.includes(f)){
   const i=samples.indexOf(f)
   writeFileSync('review/img'+i+'.jpg',jpg)
   const [,clean]=await page.evaluate(f=>draw(f,false),f)
   writeFileSync('review/plain'+i+'.jpg',Buffer.from(clean.split(',')[1],'base64'))
  }
  if(pipe&&!pipe.stdin.write(jpg))await once(pipe.stdin,'drain')
  frames.push(data)
  if(full&&f%48===0)console.log(f)
 }
 if(pipe){const end=once(pipe,'exit');pipe.stdin.end();assert.equal((await end)[0],0)}
 writeFileSync(full?'review/metrics.json':'review/sample.json',JSON.stringify(frames))
 for(const k of ['img','plain'])execFileSync('ffmpeg',['-y','-loglevel','error','-i','review/'+k+'%d.jpg','-vf','scale=216:384,tile=6x4:padding=3','-frames:v','1','-q:v','2','review/'+k+'.jpg'])
 console.log('Saved',frames.length)
}finally{await browser.close();server.close()}
