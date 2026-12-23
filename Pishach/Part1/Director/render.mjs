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
 await page.goto(url+(process.env.CAST?'?cast':''));await page.waitForFunction(()=>window.draw,null,{timeout:60000})
 const total=await page.evaluate(()=>cues.total),finish=given||total,middle=args[0]==='cues'
 const review=args[0]==='review',folder=process.env.REVIEW||'proof'
 const frames=review?Array.from({length:Math.floor(total*3)},(_,i)=>(i+.5)/3):full?Array.from({length:Math.round(24*(finish-start))},(_,i)=>start+i/24):middle?await page.evaluate(ns=>(ns.length?ns:cues.starts.slice(1).map((_,i)=>i+1)).flatMap(n=>{const a=cues.starts[n-1],d=cues.starts[n]-a;return [a+d*.12,a+d*.55,a+d*.93]}),args.slice(1).map(Number)):args.map(Number)
 const encode=tag=>spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-vf','ass=work/Mark.ass:shaping=complex','-threads','2','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','work/'+tag+start+'.mp4'],{stdio:['pipe','inherit','inherit']})
 const pipe=full&&encode('clean'),second=full&&encode('cast')
 let n=0,stamp=Date.now()
 for(const f of frames){
 let bytes=Buffer.from((await page.evaluate(t=>draw(t),f)).split(',')[1],'base64')
 if(full){
 let alt=bytes
 if(await page.evaluate(t=>different(t),f))alt=Buffer.from((await page.evaluate(t=>draw(t,true),f)).split(',')[1],'base64')
 if(!second.stdin.write(alt))await once(second.stdin,'drain')
 if(!pipe.stdin.write(bytes))await once(pipe.stdin,'drain');if(n%96===0)console.log('frame',n,f,Date.now()-stamp)}
 else if(f<0)writeFileSync('work/cover-frame.jpg',bytes)
 else writeFileSync('work/'+(review?folder+'/f':'shot')+n+'.jpg',bytes)
 n++
 }
 if(pipe){await Promise.all([pipe,second].map(async proc=>{let end=once(proc,'exit');proc.stdin.end();if((await end)[0])throw Error('ffmpeg')}))}
 else if(review)execFileSync('ffmpeg',['-v','error','-y','-i','work/'+folder+'/f%d.jpg','-vf','scale=200:356,tile=8x5:padding=2','-q:v','2','work/'+folder+'/page%d.jpg'])
 else if(frames[0]>=0)execFileSync('ffmpeg',['-v','error','-y','-i','work/shot%d.jpg','-vf','trim=end_frame='+n+',scale=216:384,tile='+Math.min(n,9)+'x'+Math.ceil(n/9)+':padding=2','-frames:v','1','-q:v','2','work/sheet.jpg'])
 console.log(n,Date.now()-stamp); setTimeout(()=>process.exit(0),3000).unref()
}finally{server.closeAllConnections();server.close();await browser.close()}

