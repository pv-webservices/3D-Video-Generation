import {serve,dir} from '../serve.mjs'
import {chromium} from 'playwright-core'
import {once} from 'node:events'
import {spawn} from 'node:child_process'
process.chdir(dir+'/pilot')
const {server,url}=await serve()
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader']})
try{
 const page=await browser.newPage()
 await page.goto(url+'/?render')
 await page.waitForFunction(()=>window.box)
 await page.evaluate(async()=>{window.renderLine=await (await import('./pilot/main.js')).setup()})
 const pipe=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-c:v','libx264','-crf','11','-preset','veryfast','-pix_fmt','yuv420p','-threads','2','review/opening-clean.mp4'],{stdio:['pipe','inherit','inherit']})
 for(let i=0;i<96;i++){
  const jpg=await page.evaluate(i=>renderLine(i,false)[1],i)
  if(!pipe.stdin.write(Buffer.from(jpg.split(',')[1],'base64')))await once(pipe.stdin,'drain')
 }
 const end=once(pipe,'exit');pipe.stdin.end()
 if((await end)[0])throw Error('Failed to encode')
 console.log('96 clean opening frames rendered')
}finally{await browser.close();server.close()}
