import * as T from 'three'
import {GLTFExporter} from 'three/addons/exporters/GLTFExporter.js'
import {load,PI,V} from './forms.js'
import {figure,cast} from './cast.js'
const renderer=new T.WebGLRenderer({preserveDrawingBuffer:true,alpha:true,antialias:true})
const camera=new T.OrthographicCamera(-1,1,1,-1,.1,12)
camera.up.set(0,0,1)
const scene=new T.Scene()
const rt=new T.WebGLRenderTarget(1,1,{samples:4,depthTexture:new T.DepthTexture(1,1)})
const overlay=new T.Scene(),postCam=new T.OrthographicCamera(-1,1,1,-1,0,2)
const uniforms={col:{value:rt.texture},depth:{value:rt.depthTexture},px:{value:new T.Vector2()},spread:{value:.015}}
overlay.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({
 uniforms,transparent:true,depthTest:false,
 vertexShader:'varying vec2 st;void main(){st=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:`
 varying vec2 st;
 uniform vec2 px;
 uniform float spread;
 uniform sampler2D col,depth;
 void main(){
  vec4 pixel=texture2D(col,st);
  float z=texture2D(depth,st).x;
  if(pixel.a<.02)discard;
  float line=0.;
  vec3 c=pixel.rgb/max(.01,pixel.a);
  for(int i=0;i<4;i++){
   vec2 v=px*vec2(cos(float(i)*.7854),sin(float(i)*.7854));
   float a=texture2D(depth,st+v).x,b=texture2D(depth,st-v).x;
   float jump=11.9*(a+b-2.*z);
   float edge=smoothstep(spread*.25,spread,jump);
   float border=length(texture2D(col,st+v).rgb-texture2D(col,st-v).rgb);
   line=max(line,max(edge,.29*smoothstep(.31,.77,border)));
  }
  c=mix(c,vec3(.068,.052,.103),line*.93);
  gl_FragColor=vec4(c,pixel.a);
 }`
})))
const materials=new Map()
function ink(o){
 if(!o.isMesh)return
 const c=o.material.color
 if(!materials.has(c.getHex()))materials.set(c.getHex(),new T.ShaderMaterial({
  uniforms:{base:{value:c.clone().convertLinearToSRGB()}},side:T.DoubleSide,
  vertexShader:`
   #include <skinning_pars_vertex>
   varying vec3 n;
   void main(){
    #include <beginnormal_vertex>
    #include <skinbase_vertex>
    #include <skinnormal_vertex>
    #include <begin_vertex>
    #include <skinning_vertex>
    n=normalMatrix*objectNormal;
    gl_Position=projectionMatrix*modelViewMatrix*vec4(transformed,1.);
   }`,
  fragmentShader:`
   uniform vec3 base;varying vec3 n;
   void main(){
    vec3 N=normalize(n);
    if(N.z<0.)N=-N;
    float l=dot(N,normalize(vec3(-.81,1.1,.67)));
    vec3 shade=base*vec3(.61,.635,.82)+vec3(.028,.027,.067);
    vec3 c=mix(shade,base,smoothstep(-.07,-.035,l));
    c+=vec3(.042,.032,.012)*smoothstep(.72,.745,l)*length(base);
    c+=vec3(.27,.14,.056)*(1.-smoothstep(.08,.25,N.z))*smoothstep(.28,.7,l);
    gl_FragColor=vec4(c,1.);
   }`
 }))
 o.material=materials.get(c.getHex())
}
let actor,signature
export function draw(id,yaw=0,pose='stand',mood='steady',w=520,h=900,view='full',inspection=null){
 const key=[id,pose,mood,inspection?.join(',')].join('/')
 if(signature!==key){
  if(actor){scene.remove(actor);actor.traverse(o=>{if(o.isMesh)o.geometry.dispose()})}
  actor=figure(cast[id],pose,mood)
  if(inspection)actor.getObjectByName('Skull').rotation.set(...inspection)
  actor.traverse(ink);scene.add(actor);signature=key
 }
 const focus=actor.getObjectByName('Head').localToWorld(V(0,-.022,.123))
 let span=1.91,target=V(0,0,.894)
 if(view==='neck'){span=.409;target=actor.getObjectByName('Skull').localToWorld(V(0,0,.034))}
 if(view==='pot'){span=.914;target=V(0,-.27,1.238)}
 if(view==='face'){span=.416;target=focus}
 if(view==='hand'){span=.31;target=actor.getObjectByName('Hand -1').localToWorld(V(0,0,-.086))}
 if(view==='grip'){span=.61;target=actor.getObjectByName('Grip -1').getWorldPosition(V());target.z+=.059}
 if(view==='chisel'){span=.52;target=actor.getObjectByName('Grip 1').getWorldPosition(V())}
 if(view==='arms'){span=1.38;target=V(0,-.22,1.145)}
 if(view==='knees'){span=1.15;target=V(0,0,.528)}
 if(view==='pose'){span=2.06;target=V(0,-.071,.951)}
 const a=yaw*PI/180
 camera.position.copy(target).add(V(5*Math.sin(a),-5*Math.cos(a),0))
 camera.left=-(camera.right=span*w/h*.5);camera.top=-(camera.bottom=-span*.5)
 camera.lookAt(target);camera.updateProjectionMatrix()
 if(rt.width!==w||rt.height!==h){rt.setSize(w,h);renderer.setSize(w,h,false)}
 uniforms.px.value.set(1.13/w,1.13/h)
 uniforms.spread.value=span*.009
 renderer.setRenderTarget(rt);renderer.render(scene,camera)
 renderer.setRenderTarget(null);renderer.render(overlay,postCam)
 return renderer.domElement
}
export function test(){
 const out=[]
 for(const [id,d] of cast.entries()){
  const p=(a,k)=>a.getObjectByName(k).getWorldPosition(V())
  const rest=figure(d),bend=figure(d,'bend'),hold=figure(d,'grip'),left=figure(d,'stand','left'),right=figure(d,'stand','right')
  const checks={}
  const blink=figure(d,'stand','blink'),alarm=figure(d,'stand','wary')
  for(let s of [-1,1]){
   const foot='Ankle '+s
   const lids='Lids '+s
   const aperture=a=>a.getObjectByName(lids).scale.z
   if(!(aperture(blink)<.05 && aperture(rest)>.75 && aperture(alarm)>1.1))throw Error(lids)
   checks['Lid opening '+s]=[aperture(blink),aperture(rest),aperture(alarm)]
   checks[foot+' displacement mm']=p(rest,foot).distanceTo(p(bend,foot))*1000
   const knee=bend.getObjectByName('Knee '+s)
   checks['Flex '+s]=knee.rotation.x*180/PI
   const gaze='Iris '+s
   checks['Gaze travel mm '+s]=p(left,gaze).distanceTo(p(right,gaze))*1000
   const handle=hold.getObjectByName(s<0?'handle':'chisel')
   const local=handle.worldToLocal(p(hold,'Grip '+s))
   checks['Tool axis offset mm '+s]=1000*Math.hypot(local.x,local.y)
   const fingers=hold.getObjectByName('Hand '+s).children.filter(o=>o.name.startsWith('Finger'))
   if(fingers.length!==4||checks[foot+' displacement mm']>.001||checks['Flex '+s]<75||checks['Gaze travel mm '+s]<16||checks['Tool axis offset mm '+s]>.001)throw Error(JSON.stringify(checks))
  }
  out.push({id:d.id,checks:JSON.parse(JSON.stringify(checks,(k,v)=>typeof v==='number'?+v.toFixed(4):v))})
 }
 return out
}
export async function glb(i){
 const a=figure(cast[i])
 const yUp=new T.Group();yUp.rotation.x=-Math.PI/2;yUp.add(a)
 const data=await new GLTFExporter().parseAsync(yUp,{binary:true})
 return await new Promise(resolve=>{const reader=new FileReader();reader.onload=()=>resolve(reader.result);reader.readAsDataURL(new Blob([data]))})
}
await load()
export {cast}
