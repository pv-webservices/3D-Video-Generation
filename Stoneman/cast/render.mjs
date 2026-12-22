import {chromium} from 'playwright-core'
import {writeFileSync,mkdirSync,existsSync} from 'node:fs'
import {serve,dir} from './serve.mjs'
process.chdir(dir)
const {server,url}=await serve()
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME||['C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','/usr/bin/chromium'].find(existsSync),args:['--enable-unsafe-swiftshader']})
try{
 const p=await browser.newPage(),errors=[]
 p.on('pageerror',e=>{console.error(e);errors.push(e.message)})
 p.on('console',m=>{if(m.type()==='error'){console.error(m.text());errors.push(m.text())}})
 await p.goto(url+'/?render')
 await p.waitForFunction(()=>window.studio)
 function save(file,s){if(errors.length)throw Error(errors[0]);writeFileSync(file,Buffer.from(s.split(',')[1],'base64'));console.log(file)}
 const quick=process.argv.includes('--quick')
 if(quick){
  save('study.png',await p.evaluate(()=>{
   const c=document.createElement('canvas');c.width=1500;c.height=1240;const x=c.getContext('2d')
   x.fillStyle='#f7f1e7';x.fillRect(0,0,c.width,c.height)
   for(let j=0;j<6;j++)x.drawImage(studio.draw(j,j===1?40:j===4?90:0,'stand','steady',250,600),250*j,0)
   for(let j=0;j<5;j++)x.drawImage(studio.draw(j,j===1?38:j===4?90:0,'stand','steady',300,300,'face'),j*300,600)
   for(let j=0;j<5;j++)x.drawImage(studio.draw(j===4?2:0,j===0?-62:j===1?-55:j===2?0:90,j===0?'stand':j===1?'grip':'bend','steady',300,340,j===0?'hand':j===1?'grip':'pose'),j*300,900)
   return c.toDataURL()
  }))
 }else{
  mkdirSync('sheets',{recursive:true});mkdirSync('models',{recursive:true})
  writeFileSync('checks.json',JSON.stringify(await p.evaluate(()=>studio.test()),null,2))
  const ids=await p.evaluate(()=>studio.cast.map(c=>c.id))
  for(const [i,id] of ids.entries()){
   save('sheets/'+id+'.png',await p.evaluate(i=>window.plate(i),i))
   if(!process.argv.includes('--sheets'))save('models/'+id+'.glb',await p.evaluate(i=>studio.glb(i),i))
  }
  for(const page of ['acting','movement','lineup','palette'])save('sheets/'+page+'.png',await p.evaluate(page=>window.plate(page),page))
 }
}finally{await browser.close();server.close()}
