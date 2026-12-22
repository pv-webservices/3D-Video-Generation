import http from 'node:http'
import {createReadStream,statSync} from 'node:fs'
import {resolve,extname,sep} from 'node:path'
import {pathToFileURL} from 'node:url'
const types={'.js':'text/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.glb':'model/gltf-binary','.html':'text/html','.css':'text/css','.mp4':'video/mp4','.svg':'image/svg+xml'}
export function serve(port=0){
 const server=http.createServer((req,res)=>{
  try{
   const name=decodeURIComponent(new URL(req.url,'http://localhost').pathname.slice(1))||'index.html'
   const root=resolve(name.startsWith('vendor/')?'node_modules/three':'caramelo')
   const path=resolve(root,name.replace(/^vendor\//,''))
   if(!path.startsWith(root+sep)||!types[extname(path)]||!statSync(path).isFile())throw Error()
   res.setHeader('Content-Type',types[extname(path)])
   res.setHeader('Cache-Control','no-cache')
   createReadStream(path).pipe(res)
  }catch{res.writeHead(404);res.end('File not found')}
 })
 return new Promise((ok,fail)=>server.on('error',fail).listen(port,'127.0.0.1',()=>ok({server,url:'http://127.0.0.1:'+server.address().port})))
}
if(import.meta.url===pathToFileURL(process.argv[1]).href)console.log((await serve(Number(process.env.PORT||4173))).url)
