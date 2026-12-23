// Run from a part's folder. full | review | cues 5 9 | seconds ... | -1 for the cover frame.
import {createServer} from 'node:http'
import {fileURLToPath} from 'node:url'
import {resolve,extname,sep,basename} from 'node:path'
import {readFile} from 'node:fs/promises'
import {writeFileSync,mkdirSync} from 'node:fs'
import {execFileSync,spawn} from 'node:child_process'
import {once} from 'node:events'
import {createRequire} from 'node:module'
const series=fileURLToPath(new URL('.',import.meta.url)),part=process.cwd(),three=resolve(series,'../../node_modules/three')
const {chromium}=createRequire(import.meta.url)('playwright-core')
if(!/^Part\d$/.test(basename(part)))throw Error('Run this from a Part folder')
const page0='<!doctype html><meta charset="utf-8"><script type="importmap">{"imports":{"three":"/vendor/build/three.module.js","three/addons/":"/vendor/examples/jsm/"}}</script><body style="margin:0;background:#151326"><script type=module src="/film.js"></script></body>'
const server=createServer(async(req,res)=>{try{
 const name=decodeURIComponent(new URL(req.url,'http://localhost').pathname.slice(1))
 if(!name){res.setHeader('Content-Type','text/html');res.end(page0);return}
 const [root,rest]=name.startsWith('vendor/')?[three,name.slice(7)]:name.startsWith('series/')?[resolve(series),name.slice(7)]:[resolve(part),name]
 const file=resolve(root,rest),type={'.js':'text/javascript','.glb':'model/gltf-binary','.json':'application/json'}[extname(file)]
 if(!file.startsWith(root+sep)||!type)throw Error()
 res.setHeader('Content-Type',type);res.end(await readFile(file))}catch{res.writeHead(404);res.end()}})
await new Promise(ok=>server.listen(0,'127.0.0.1',ok))
const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader','--enable-gpu','--ignore-gpu-blocklist','--use-angle=d3d11']})
const args=process.argv.slice(2),mode=args[0],full=mode==='full',review=mode==='review'
try{
 mkdirSync('work/proof',{recursive:true})
 const page=await browser.newPage();let broken=''
 page.on('console',m=>{const x=m.text();if(!/404/.test(x))console.log(x.slice(0,500))});page.on('pageerror',x=>{broken=String(x.stack||x);console.error(broken)})
 await page.goto('http://127.0.0.1:'+server.address().port+'/')
 for(let i=0;!await page.evaluate(()=>!!window.draw);i++){if(broken||i>240)throw Error('Film did not load. '+broken);await new Promise(r=>setTimeout(r,250))}
 const {total,starts}=await page.evaluate(()=>({total:cues.total,starts:cues.starts}))
 const thirds=n=>[.1,.36,.64,.93].map(k=>starts[n-1]+k*(starts[n]-starts[n-1]))
 const frames=full?Array.from({length:Math.round(24*total)},(_,i)=>i/24):review?Array.from({length:Math.floor(total*(+args[1]||2))},(_,i)=>(i+.5)/(+args[1]||2)):mode==='cues'?args.slice(1).flatMap(k=>thirds(+k)):args.map(Number)
 const pipe=full&&spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-vf','ass=work/Mark.ass:shaping=complex','-threads','2','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','work/clean0.mp4'],{stdio:['pipe','inherit','inherit']})
 const stamp=Date.now();let k=0
 for(const at of frames){
  const bytes=Buffer.from((await page.evaluate(x=>draw(x),at)).split(',')[1],'base64')
  if(full){if(!pipe.stdin.write(bytes))await once(pipe.stdin,'drain');if(k%240===0)console.log('frame',k,Math.round((Date.now()-stamp)/1000)+'s')}
  else writeFileSync(at<0?'work/cover-frame.jpg':'work/proof/f'+k+'.jpg',bytes)
  k++}
 if(full){const end=once(pipe,'exit');pipe.stdin.end();if((await end)[0])throw Error('ffmpeg')}
 else if(frames[0]>=0){const cols=review?10:8;for(let i=0;i*(cols*4)<k;i++)execFileSync('ffmpeg',['-v','error','-y','-start_number',''+i*cols*4,'-i','work/proof/f%d.jpg','-vf',`scale=${review?160:200}:-2,tile=${cols}x4:padding=2`,'-frames:v','1','-q:v','3',`work/proof/page${i+1}.jpg`])}
 console.log(k,'frames',Math.round((Date.now()-stamp)/1000)+'s')
}finally{await browser.close();server.closeAllConnections();server.close()}
