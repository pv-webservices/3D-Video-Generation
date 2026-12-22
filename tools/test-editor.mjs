import assert from 'node:assert/strict'
import {chromium} from 'playwright-core'
import {serve} from './serve.mjs'
import {existsSync,mkdirSync} from 'node:fs'
const {server,url}=await serve()
const executablePath=process.env.CHROME||['C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','/usr/bin/google-chrome','/usr/bin/chromium'].find(existsSync)
let browser
try{
 browser=await chromium.launch({executablePath,headless:true,args:['--enable-unsafe-swiftshader']})
 const errors=[]
 const page=await browser.newPage({viewport:{width:1366,height:800}})
 page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='error')errors.push(m.text())})
 await page.goto(url)
 await page.waitForSelector('#shots button')
 const text=selector=>page.locator(selector).textContent()
 for(let i=0;i<26;i++){
  await page.locator('#shots button').nth(i).click()
  assert.equal((await text('#scene')).slice(0,2),String(i+1).padStart(2,'0'))
  await page.click('#end')
  assert((await text('#range')).endsWith((await text('#frame')).slice(2)))
  await page.click('#start')
 }
 await page.click('[data-goto="369"]')
 await page.locator('#coords input').first().fill('5.2')
 const [download]=await Promise.all([page.waitForEvent('download'),page.click('#save')])
 await page.click('#reset')
 assert.notEqual(await page.locator('#coords input').first().inputValue(),'5.2')
 await page.setInputFiles('#file',await download.path())
 await page.waitForFunction(()=>document.querySelector('#coords input').value==='5.2')
 await page.click('#reset')
 await page.click('#loop')
 await page.click('#play');await page.waitForTimeout(1250);await page.click('#play')
 const value=Number(await page.locator('#timeline').inputValue())
 assert(value>=358&&value<382)
 await page.click('#loop')
 await page.click('[data-goto="120"]')
 await page.keyboard.press('ArrowRight');assert.equal(await text('#frame'),'F 0121')
 await page.locator('#shots button').nth(6).click()
 await page.evaluate(()=>{document.querySelector('#timeline').value='278';document.querySelector('#timeline').dispatchEvent(new Event('input'))})
 mkdirSync('caramelo/preview',{recursive:true})
 await page.screenshot({path:'caramelo/preview/editor.jpg',quality:90})
 for(const width of [1366,1024,768,390,320]){
  await page.setViewportSize({width,height:812})
  const metrics=await page.evaluate(()=>[document.documentElement.scrollWidth,document.querySelector('canvas').getBoundingClientRect().height])
  assert(metrics[0]<=width&&metrics[1]>240,JSON.stringify(metrics))
  if(width===390)await page.screenshot({path:'caramelo/preview/mobile.jpg',quality:90,fullPage:true})
 }
 assert.deepEqual(errors,[])
 console.log('PASS 26 shot boundaries, import/export, reset, playback, frame step, five viewport widths')
}finally{await browser?.close();server.close()}
