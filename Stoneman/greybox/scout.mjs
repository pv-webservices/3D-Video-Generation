import {chromium} from 'playwright-core'
import {serve,dir} from './serve.mjs'
import {writeFileSync} from 'node:fs'
process.chdir(dir)
const {server,url}=await serve()
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader']})
try{
 const p=await browser.newPage()
 await p.goto(url+'/?render');await p.waitForFunction(()=>window.box)
 const data=await p.evaluate(()=>{
  const sheet=document.createElement('canvas');sheet.width=1152;sheet.height=1024
  const ctx=sheet.getContext('2d')
  const options=[[-44,10],[-51,12],[-60,14],[-64,9],[-73,17],[-83,9],[59,42],[68,50],[82,60],[88,68],[-83,46],[-93,52]]
  options.forEach(([yaw,pitch],i)=>{
   box.frame(i<6?0:2,yaw,pitch)
   ctx.drawImage(box.renderer.domElement,i%6*192,Math.floor(i/6)*512,192,341)
   ctx.font='18px Arial';ctx.fillStyle='white';ctx.fillText(yaw+' / '+pitch,i%6*192+10,Math.floor(i/6)*512+370)
  })
  return sheet.toDataURL('image/jpeg',.95)
 })
 writeFileSync('review/scout.jpg',Buffer.from(data.split(',')[1],'base64'))
}finally{await browser.close();server.close()}
