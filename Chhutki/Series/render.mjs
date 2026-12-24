// node Series/render.mjs PART full | review [per second] | cues 5 9 | seconds ... | cover SECOND
import {serve,dir} from '../serve.mjs'
import {chromium} from 'playwright-core'
import {writeFileSync,mkdirSync,unlinkSync,readdirSync} from 'node:fs'
import {execFileSync,spawn} from 'node:child_process'
import {once} from 'node:events'
const [part,mode,...rest]=process.argv.slice(2)
if(!/^[2-7]$/.test(part))throw Error('Which part, 2 to 7?')
process.chdir(dir)
const work='Part'+part+'/work/',proof=work+'proof/';mkdirSync(proof,{recursive:true})
const {url,server}=await serve(),browsers=[]
async function open(){
 const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader','--enable-gpu','--ignore-gpu-blocklist','--use-angle=d3d11']});browsers.push(b)
 const page=await b.newPage();let broken=''
 page.on('console',m=>{if(!/404|ANGLE|GPU stall/.test(m.text()))console.log(m.text().slice(0,500))});page.on('pageerror',e=>{broken=String(e.stack||e)})
 await page.goto(url+'/Series/index.html?part='+part)
 for(let i=0;!await page.evaluate(()=>!!window.draw);i++){if(broken||i>360)throw Error('Film did not load. '+broken);await new Promise(r=>setTimeout(r,250))}
 return page
}
const draw=async(page,at)=>Buffer.from((await page.evaluate(x=>draw(x),at)).split(',')[1],'base64')
async function stretch(page,first,end,file){
 const pipe=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-vf','ass=work/Mark.ass:shaping=complex','-threads','2','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',file],{stdio:['pipe','inherit','inherit']}),stamp=Date.now()
 for(let k=first;k<end;k++){if(!pipe.stdin.write(await draw(page,k/24)))await once(pipe.stdin,'drain');if((k-first)%240===0)console.log('frame',k,Math.round((Date.now()-stamp)/1000)+'s')}
 const done=once(pipe,'exit');pipe.stdin.end();if((await done)[0])throw Error('ffmpeg')
}
try{
 const page=await open(),{total,starts}=await page.evaluate(()=>({total:cues.total,starts:cues.starts})),stamp=Date.now()
 if(mode==='full'){
  // Two browsers, one half each, meeting on a cut.
  const count=Math.round(24*total),cut=starts.map(a=>Math.round(24*a)).reduce((m,a)=>Math.abs(a-count/2)<Math.abs(m-count/2)?a:m),other=await open()
  // 'full second' keeps the finished first half and draws only the rest.
  const parts=['half0.mp4','half1.mp4'],mid=Math.round((cut+count)/2)
  if(rest[0]==='second'){
   parts.push('half2.mp4');execFileSync('ffmpeg',['-v','error','-y','-i',work+'film0.mp4','-c','copy','-frames:v',cut,work+parts[0]])
   await Promise.all([stretch(page,cut,mid,work+parts[1]),stretch(other,mid,count,work+parts[2])])
  }else await Promise.all([stretch(page,0,cut,work+parts[0]),stretch(other,cut,count,work+parts[1])])
  writeFileSync(work+'halves.txt',parts.map(f=>`file '${f}'\n`).join(''))
  execFileSync('ffmpeg',['-v','error','-y','-f','concat','-i',work+'halves.txt','-c','copy',work+'film0.mp4'])
  for(const f of [...parts,'halves.txt'])unlinkSync(work+f)
  console.log(count,'frames',Math.round((Date.now()-stamp)/1000)+'s')
 }else if(mode==='cover')writeFileSync(work+'cover-frame.jpg',await draw(page,+rest[0]))
 else{
  for(const f of readdirSync(proof))unlinkSync(proof+f)
  const span=(n,k)=>starts[n-1]+k*(starts[n]-starts[n-1]),wide=mode==='cues'&&rest.length>6
  const frames=mode==='review'?starts.slice(0,-1).flatMap((_,i)=>[.3,.88].map(k=>span(i+1,k))):mode==='cues'?rest.flatMap(n=>(wide?[.2,.85]:[.08,.36,.64,.94]).map(k=>span(+n,k))):[mode,...rest].map(Number)
  let k=0;for(const at of frames)writeFileSync(proof+'f'+(k++)+'.jpg',await draw(page,at))
  const cols=mode==='review'?10:Math.min(8,k),rows=mode==='review'?4:Math.ceil(k/cols),size=mode==='review'?160:230
  for(let i=0;i*cols*rows<k;i++)execFileSync('ffmpeg',['-v','error','-y','-start_number',''+i*cols*rows,'-i',proof+'f%d.jpg','-vf',`scale=${size}:-2,tile=${cols}x${rows}:padding=2`,'-frames:v','1','-q:v','3',work+`${mode==='review'?'review':'look'}${i+1}.jpg`])
  console.log(k,'frames',Math.round((Date.now()-stamp)/1000)+'s')
 }
}finally{for(const b of browsers)await b.close();server.closeAllConnections();server.close()}
