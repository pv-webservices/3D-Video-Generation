// Serves this story, the shared drawing code in Chhutki and Three.js, on this computer only.
import {createServer} from 'node:http'
import {fileURLToPath} from 'node:url'
import {resolve,extname,sep} from 'node:path'
import {readFile} from 'node:fs/promises'
export const repo=fileURLToPath(new URL('../../',import.meta.url))
const FOLDERS={Dadi:'Dadi',Chhutki:'Chhutki',vendor:'node_modules/three'}
const TYPES={'.html':'text/html','.js':'text/javascript','.json':'application/json'}
export function serve(port=0){
 const server=createServer(async(req,res)=>{
  try{
   const [folder,...rest]=new URL(req.url,'http://localhost').pathname.slice(1).split('/')
   if(!Object.hasOwn(FOLDERS,folder))throw Error('Unknown folder')
   const root=resolve(repo,FOLDERS[folder]),file=resolve(root,rest.join('/')),type=TYPES[extname(file)]
   if(!file.startsWith(root+sep)||!type)throw Error('Not served')
   const body=await readFile(file)
   res.setHeader('Content-Type',type);res.end(body)
  }catch{res.writeHead(404);res.end()}
 })
 return new Promise((ok,no)=>server.on('error',no).listen(port,'127.0.0.1',()=>ok({url:'http://127.0.0.1:'+server.address().port,server})))
}
