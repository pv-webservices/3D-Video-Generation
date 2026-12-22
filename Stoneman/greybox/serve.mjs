import {createServer} from 'node:http'
import {fileURLToPath,pathToFileURL} from 'node:url'
import {resolve,extname,sep} from 'node:path'
import {readFile} from 'node:fs/promises'
export const dir=fileURLToPath(new URL('.',import.meta.url))
export function serve(port=0){
 const server=createServer(async(req,res)=>{
  try{
   let name=new URL(req.url,'http://localhost').pathname.slice(1)||'index.html'
   if(name==='tools.glb')name='cast/tools.glb'
   const root=resolve(dir,name.startsWith('vendor/')?'../../node_modules/three':name.startsWith('cast/')?'../cast':'.')
   const file=resolve(root,name.replace(/^(vendor|cast)\//,''))
   const type={'.html':'text/html','.js':'text/javascript','.glb':'model/gltf-binary','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.css':'text/css','.mp4':'video/mp4'}[extname(file)]
   if(!file.startsWith(root+sep)||!type)throw Error()
   res.setHeader('Content-Type',type);res.end(await readFile(file))
  }catch{res.writeHead(404);res.end()}
 })
 return new Promise((ok,no)=>server.on('error',no).listen(port,'127.0.0.1',()=>ok({url:'http://127.0.0.1:'+server.address().port,server})))
}
if(import.meta.url===pathToFileURL(process.argv[1]).href)console.log((await serve(4182)).url)
