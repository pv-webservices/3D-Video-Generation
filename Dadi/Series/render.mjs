// node Dadi/Series/render.mjs PART full | sheet | seconds ... | cover SECOND
import {serve,repo} from './serve.mjs'
import {chromium} from 'playwright-core'
import {writeFileSync,mkdirSync,unlinkSync,readdirSync,existsSync,readFileSync} from 'node:fs'
import {execFileSync,spawn} from 'node:child_process'
import {once} from 'node:events'
const [part,mode,...rest]=process.argv.slice(2)
if(!/^[1-5]$/.test(part)||!mode)throw Error('Which part, 1 to 5, and what: full, sheet, cover or seconds?')
process.chdir(repo+'Dadi/Part'+part)
const work='work/',proof=work+'proof/';mkdirSync(proof,{recursive:true})
const {total}=JSON.parse(readFileSync(work+'film.json')),{url,server}=await serve(),browsers=[]
async function open(){
 const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader','--enable-gpu','--ignore-gpu-blocklist','--use-angle=d3d11']});browsers.push(b)
 const page=await b.newPage();let broken=''
 page.on('console',m=>{if(!/404|ANGLE|GPU stall/.test(m.text()))console.log(m.text().slice(0,500))});page.on('pageerror',e=>{broken=String(e.stack||e)})
 await page.goto(url+'/Dadi/Series/index.html?part='+part)
 for(let i=0;!await page.evaluate(()=>!!window.draw);i++){if(broken||i>360)throw Error('Film did not load. '+broken);await new Promise(r=>setTimeout(r,250))}
 return page
}
const draw=async(page,at)=>Buffer.from((await page.evaluate(x=>draw(x),at)).split(',')[1],'base64')
const card=existsSync(work+'Card.ass')?',ass=work/Card.ass:shaping=complex':'' // The follow and subscribe card.
async function stretch(page,first,end,file){
 const filter=`setpts=PTS+${first/24}/TB,ass=../../Chhutki/work/Mark.ass:shaping=complex${card},setpts=PTS-STARTPTS`,stamp=Date.now()
 const pipe=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-vf',filter,'-threads','2','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',file],{stdio:['pipe','inherit','inherit']})
 for(let k=first;k<end;k++){if(!pipe.stdin.write(await draw(page,k/24)))await once(pipe.stdin,'drain');if((k-first)%240===0)console.log('frame',k,Math.round((Date.now()-stamp)/1000)+'s')}
 const done=once(pipe,'exit');pipe.stdin.end();if((await done)[0])throw Error('ffmpeg')
}
try{
 const page=await open(),stamp=Date.now()
 if(mode==='full'){
  const count=Math.round(24*total),half=Math.round(count/2),other=await open(),parts=['half0.mp4','half1.mp4']
  await Promise.all([stretch(page,0,half,work+parts[0]),stretch(other,half,count,work+parts[1])])
  writeFileSync(work+'halves.txt',parts.map(f=>`file '${f}'\n`).join(''));execFileSync('ffmpeg',['-v','error','-y','-f','concat','-i',work+'halves.txt','-c','copy',work+'film0.mp4'])
  for(const f of [...parts,'halves.txt'])unlinkSync(work+f);console.log(count,'frames',Math.round((Date.now()-stamp)/1000)+'s')
 }else if(mode==='cover')writeFileSync(work+'cover-frame.jpg',await draw(page,+rest[0]))
 else{
  for(const f of readdirSync(proof))unlinkSync(proof+f)
  const shots=mode==='sheet'?await page.evaluate(()=>window.shots):[],frames=mode==='sheet'?shots.flatMap(([a,b])=>[.2,.85].map(k=>a+k*(b-a))):[mode,...rest].map(Number)
  let k=0;for(const at of frames)writeFileSync(proof+'f'+(k++)+'.jpg',await draw(page,at))
  const sheet=mode==='sheet',cols=sheet?10:Math.min(6,k),rows=sheet?3:Math.ceil(k/cols),size=sheet?190:310
  for(let i=0;i*cols*rows<k;i++)execFileSync('ffmpeg',['-v','error','-y','-start_number',''+i*cols*rows,'-i',proof+'f%d.jpg','-vf',`scale=${size}:-2,tile=${cols}x${rows}:padding=3`,'-frames:v','1','-q:v','3',work+`${sheet?'sheet':'look'}${i+1}.jpg`])
  console.log(k,'frames',Math.round((Date.now()-stamp)/1000)+'s')
 }
}finally{for(const b of browsers)await b.close();server.closeAllConnections();server.close()}
