import {serve,dir} from './serve.mjs'
import {chromium} from 'playwright-core'
import {writeFileSync,existsSync} from 'node:fs'
import {execFileSync,spawn} from 'node:child_process'
import {once} from 'node:events'
process.chdir(dir)
const {url,server}=await serve()
const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader','--enable-gpu','--ignore-gpu-blocklist','--use-angle=d3d11']})
const args=process.argv.slice(2),full=args[0]==='full',start=+(args[1]||0),given=+(args[2]||0)
try{
 const page=await browser.newPage()
 page.on('console',m=>console.log(m.text().slice(0,600)));page.on('pageerror',console.error)
 await page.goto(url+(process.env.REEL?'?cast':''));await page.waitForFunction(()=>window.draw,null,{timeout:60000})

 const demo=process.env.REEL==='1',name=demo?'reel':'film'
 const total=await page.evaluate(()=>window.duration),finish=given||total
 const frames=full?Array.from({length:Math.round(24*(finish-start))},(_,i)=>start+i/24):args.map(Number)
 const encode=tag=>spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-vf','ass=work/Mark.ass:shaping=complex','-threads','2','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','work/'+tag+start+'.mp4'],{stdio:['pipe','inherit','inherit']})

 const pipe=full&&encode(name)
 let n=0,stamp=Date.now()
 for(const f of frames){
 let bytes=Buffer.from((await page.evaluate(t=>draw(t),f)).split(',')[1],'base64')
 if(full){
 if(!pipe.stdin.write(bytes))await once(pipe.stdin,'drain')
 if(n%96===0)console.log('frame',n,f,Date.now()-stamp)}
 else writeFileSync('work/'+name+n+'.jpg',bytes)
 n++
 }
 if(pipe){let end=once(pipe,'exit');pipe.stdin.end();if((await end)[0])throw Error('ffmpeg')}
 else execFileSync('ffmpeg',['-v','error','-y','-i','work/'+name+'%d.jpg','-vf','trim=end_frame='+n+',scale=189:336,tile='+Math.min(n,6)+'x'+Math.ceil(n/6)+':padding=2','-frames:v','1','-q:v','2','work/'+name+'-sheet.jpg'])
 console.log(n,Date.now()-stamp)
}finally{server.closeAllConnections();server.close();await browser.close()}
