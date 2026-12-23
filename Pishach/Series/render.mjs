// Run from PartN/Director. full | review | cues 5 9 | seconds ... | -1 for the cover frame.
import {createServer} from 'node:http'
import {fileURLToPath} from 'node:url'
import {resolve,extname,sep} from 'node:path'
import {readFile} from 'node:fs/promises'
import {writeFileSync,mkdirSync,unlinkSync} from 'node:fs'
import {execFileSync,spawn} from 'node:child_process'
import {once} from 'node:events'
import {createRequire} from 'node:module'
const series=fileURLToPath(new URL('.',import.meta.url)),part=process.cwd(),three=resolve(series,'../../node_modules/three')
const {chromium}=createRequire(import.meta.url)('playwright-core')
if(!/[\\/]Part[2-8][\\/]Director$/.test(part))throw Error('Run this from Pishach/PartN/Director')
const page0='<!doctype html><meta charset="utf-8"><script type="importmap">{"imports":{"three":"/vendor/build/three.module.js","three/addons/":"/vendor/examples/jsm/"}}</script><body style="margin:0;background:#151326"><script type=module src="/film.js"></script></body>'
const server=createServer(async(req,res)=>{try{
 const name=decodeURIComponent(new URL(req.url,'http://localhost').pathname.slice(1))
 if(!name){res.setHeader('Content-Type','text/html');res.end(page0);return}
 const [root,rest]=name.startsWith('vendor/')?[three,name.slice(7)]:name.startsWith('series/')?[resolve(series),name.slice(7)]:[resolve(part),name]
 const file=resolve(root,rest),type={'.js':'text/javascript','.glb':'model/gltf-binary','.json':'application/json'}[extname(file)]
 if(!file.startsWith(root+sep)||!type)throw Error()
 res.setHeader('Content-Type',type);res.end(await readFile(file))}catch{res.writeHead(404);res.end()}})
await new Promise(ok=>server.listen(0,'127.0.0.1',ok))
const launch=()=>chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader','--enable-gpu','--ignore-gpu-blocklist','--use-angle=d3d11']}),browser=await launch()
const args=process.argv.slice(2),mode=args[0],full=mode==='full',review=mode==='review'
async function open(owner){
 const page=await owner.newPage();let broken=''
 page.on('console',m=>{const x=m.text();if(!/404|ANGLE/.test(x))console.log(x.slice(0,500))});page.on('pageerror',x=>{broken=String(x.stack||x);console.error(broken)})
 await page.goto('http://127.0.0.1:'+server.address().port+'/')
 for(let i=0;!await page.evaluate(()=>!!window.draw);i++){if(broken||i>240)throw Error('Film did not load. '+broken);await new Promise(r=>setTimeout(r,250))}
 return page
}
const draw=async(page,at)=>Buffer.from((await page.evaluate(x=>draw(x),at)).split(',')[1],'base64')
/** Draw one stretch of the film into its own file. */
async function stretch(page,first,end,file,stamp){
 const pipe=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-vf','ass=work/Mark.ass:shaping=complex','-threads','2','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',file],{stdio:['pipe','inherit','inherit']})
 for(let k=first;k<end;k++){if(!pipe.stdin.write(await draw(page,k/24)))await once(pipe.stdin,'drain');if((k-first)%240===0)console.log('frame',k,Math.round((Date.now()-stamp)/1000)+'s')}
 const done=once(pipe,'exit');pipe.stdin.end();if((await done)[0])throw Error('ffmpeg')
}
let second
try{
 mkdirSync('work/proof',{recursive:true})
 const page=await open(browser),{total,starts}=await page.evaluate(()=>({total:cues.total,starts:cues.starts})),stamp=Date.now()
 if(full){
  // Two browsers, one half each, meeting on a cut.
  const count=Math.round(24*total),cut=starts.map(a=>Math.round(24*a)).reduce((m,a)=>Math.abs(a-count/2)<Math.abs(m-count/2)?a:m)
  second=await launch();const other=await open(second)
  await Promise.all([stretch(page,0,cut,'work/half0.mp4',stamp),stretch(other,cut,count,'work/half1.mp4',stamp)])
  writeFileSync('work/halves.txt',"file 'half0.mp4'\nfile 'half1.mp4'\n")
  execFileSync('ffmpeg',['-v','error','-y','-f','concat','-i','work/halves.txt','-c','copy','work/clean0.mp4'])
  for(const f of ['half0.mp4','half1.mp4','halves.txt'])unlinkSync('work/'+f)
  console.log(count,'frames',Math.round((Date.now()-stamp)/1000)+'s')
 }else{
  const thirds=n=>[.1,.36,.64,.93].map(k=>starts[n-1]+k*(starts[n]-starts[n-1]))
  const frames=review?Array.from({length:Math.floor(total*(+args[1]||2))},(_,i)=>(i+.5)/(+args[1]||2)):mode==='cues'?args.slice(1).flatMap(k=>thirds(+k)):args.map(Number)
  let k=0
  for(const at of frames)writeFileSync(at<0?'work/cover-frame.jpg':'work/proof/f'+(k++)+'.jpg',await draw(page,at))
  if(frames[0]>=0){const cols=review?10:8;for(let i=0;i*(cols*4)<k;i++)execFileSync('ffmpeg',['-v','error','-y','-start_number',''+i*cols*4,'-i','work/proof/f%d.jpg','-vf',`scale=${review?160:200}:-2,tile=${cols}x4:padding=2`,'-frames:v','1','-q:v','3',`work/proof/page${i+1}.jpg`])}
  console.log(k,'frames',Math.round((Date.now()-stamp)/1000)+'s')
 }
}finally{await browser.close();await second?.close();server.closeAllConnections();server.close()}
