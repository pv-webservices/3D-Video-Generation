import {chromium} from 'playwright-core'
import {serve,dir} from './serve.mjs'
import {writeFileSync} from 'node:fs'
process.chdir(dir)
const {server,url}=await serve()
const browser=await chromium.launch({executablePath:process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader']})
try{
 const p=await browser.newPage()
 await p.goto(url+'/?render')
 const boards=await p.evaluate(async()=>await (await import('./boards.js')).boards())
 for(const [name,data] of boards)writeFileSync(name,Buffer.from(data.split(',')[1],'base64'))
 await p.setContent('<style>@page{size:780px 860px;margin:0}body{margin:0}img{display:block;width:780px;height:860px;break-after:page}img:last-child{break-after:auto}</style>'+boards.slice(0,5).map(([n])=>'<img src="'+url+'/'+n+'">').join(''))
 await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())))
 await p.pdf({path:'Greybox-review.pdf',printBackground:true,preferCSSPageSize:true})
}finally{await browser.close();server.close()}
