import * as T from 'three'
import {V,PI,sin,cos} from '../terrain.js'
export function water(b){
 const {joint,scene,renderer}=b
 const pot=joint('Water pot'),surface=pot.children.at(-1)
 const group=new T.Group();scene.add(group)
 const tex=new T.WebGLCubeRenderTarget(192)
 const probe=new T.CubeCamera(.018,75,tex)
 const time={value:0}
 const material=new T.ShaderMaterial({
  side:T.DoubleSide,uniforms:{sky:{value:tex.texture},time},
  vertexShader:`
   varying vec3 pos,n;
   void main(){
    pos=(modelMatrix*vec4(position,1.)).xyz;
    n=normalize(vec3(vec4(normalMatrix*normal,0.)*viewMatrix));
    gl_Position=projectionMatrix*viewMatrix*vec4(pos,1.);
   }`,
  fragmentShader:`
   uniform samplerCube sky;uniform float time;
   varying vec3 pos,n;
   void main(){
    vec3 ray=normalize(pos-cameraPosition);
    vec3 norm=normalize(n);
    norm=normalize(norm+vec3(.055*sin(124.*pos.x+time*8.),.046*sin(115.*pos.y+time*6.),.04*sin(61.*pos.z+time*12.)));
    vec3 R=reflect(ray,norm);
    vec3 mirror=textureCube(sky,R).rgb;
    float fres=pow(1.-abs(dot(norm,ray)),3.);
    vec3 c=mix(vec3(.036,.347,.527),mirror,.26+.48*fres);
    c+=vec3(.52,.79,.88)*smoothstep(.75,.83,dot(R,normalize(vec3(.54,-.3,.8))));
    gl_FragColor=vec4(c,1.);
   }`})
 surface.material=material
 const dropGeo=new T.SphereGeometry(1,14,10)
 function liquid(g){const m=new T.Mesh(g,material);group.add(m);return m}
 const puddle=dropGeo.clone(),vtx=puddle.attributes.position
 for(let i=0;i<vtx.count;i++){
  const a=Math.atan2(vtx.getY(i),vtx.getX(i)),r=1+.096*sin(5*a)+.064*cos(8*a)+.046*sin(12*a)
  vtx.setXY(i,vtx.getX(i)*r,vtx.getY(i)*r)
 }
 const pool=liquid(puddle)
 const inside=surface.geometry=surface.geometry.clone(),verts=inside.attributes.position,rest=verts.clone()
 surface.scale.set(1,1,1);surface.position.set(0,0,0)
 const rings=[1,2].map(()=>liquid(new T.TorusGeometry(1,.022,6,42)))
 const spray=Array.from({length:25},()=>liquid(dropGeo))
 function strip(N){
  const a=new T.BufferGeometry(),pos=new T.BufferAttribute(new Float32Array((N+1)*10*3),3),ind=[]
  a.setAttribute('position',pos)
  for(let i=1;i<=N;i++)for(let j=0;j<10;j++){
   let k=i*10+j,h=i*10+(j+1)%10;ind.push(k-10,h-10,h,k-10,h,k)
  }
  a.setIndex(ind)
  const o=liquid(a);o.frustumCulled=false
  return (start,end,path,width)=>{
   o.visible=end>start
   if(!o.visible)return
   for(let i=0;i<=N;i++){
    const t=start+(end-start)*i/N,c=path(t),tangent=path(t+.0001).sub(c).normalize()
    const u=V(0,1,0).cross(tangent).normalize(),v=tangent.clone().cross(u),r=width(t)
    for(let j=0;j<10;j++){
     const theta=j*PI/5,q=c.clone().addScaledVector(u,r*cos(theta)).addScaledVector(v,r*.74*sin(theta))
     pos.setXYZ(i*10+j,...q.toArray())
    }
   }
   pos.needsUpdate=true;a.computeVertexNormals()
  }
 }
 const jet=strip(40),run=strip(34),lip=strip(14)
 const rim=()=>pot.localToWorld(V(0,-.077,.159))
 const origins=[]
 for(let i=0;i<192;i++){b.pose(i);origins.push(rim())}
 let sampled=false
 function update(f){
  time.value=f/24
  const age=(f-106)/24
  group.visible=f>=106&&f<192
  if(!sampled||f===96||f===117||f===145){
   surface.visible=false;group.visible=false
   probe.position.copy(rim()).add(V(.08,0,.059));probe.update(renderer,scene)
   surface.visible=true;group.visible=f>=106&&f<192;sampled=true
  }
  const clamp=x=>Math.max(0,Math.min(1,x))
  surface.position.z=0
  const tilt=pot.getWorldQuaternion(new T.Quaternion()),axis=V(0,0,1).applyQuaternion(tilt.invert())
  const fill=.157-.065*Math.hypot(axis.x,axis.y)/axis.z-.041*clamp((f-142)/15)
  for(let i=0;i<verts.count;i++){
   const x=rest.getX(i)*.056,y=rest.getY(i)*.056
   const z=fill-(x*axis.x+y*axis.y)/axis.z
   verts.setXYZ(i,x,y,Math.min(.157,z)+.002*rest.getZ(i))
  }
  verts.needsUpdate=true;inside.computeVertexNormals()
  const source=t=>{
   const i=Math.min(190,Math.max(0,f-24*t)),a=Math.floor(i)
   return origins[a].clone().lerp(origins[a+1],i-a)
  }
  const path=t=>{
   const p=source(t)
   return p.add(V(.30*t+.004*sin(54*t-f*.5),-.16*t,-.34*t-4.905*t*t))
  }
  let hit=.35
  for(let j=0;j<5;j++)hit+=path(hit).z/(.34+9.81*hit)
  const impact=path(hit);impact.z=.004
  const size=t=>.022*(1+.13*sin(t*36-f*.6))*(1-.88*t)*clamp((f-105-24*t)/4)*clamp((149-f+24*t)/8)
  // Follow the falling fill line inside the neck and round the ceramic lip before free fall.
  const level=fill+(.037*axis.y)/axis.z-.012
  const bridge=t=>pot.localToWorld(V(0,-.035-.042*t,level+(.159-level)*Math.sin(t*PI/2)+.004*sin(PI*t)))
  lip(0,size(0)>.0001?1:0,bridge,t=>size(0)*(.39+.61*Math.sin(t*PI*.5)))
  jet(Math.max(0,(f-149)/24),Math.min(hit,age),path,size)
  const wet=clamp((age-hit)*5)
  rings.forEach((o,i)=>{
   const a=((f-116+i*5)%10)/10
   o.visible=f>=116&&f<169&&a>0
   o.position.copy(impact);o.position.z=.011
   o.scale.setScalar((.015+.089*a)*wet)
  })
  pool.visible=wet>0
  if(f>160)impact.set(.52,-.094,.004)
  const center=impact.clone()
  pool.position.copy(impact);pool.position.y-=.013;pool.scale.set(.131*wet,.125*wet,.008*wet)
  spray.forEach((m,i)=>{
   const t=((age-hit+i*.073)%.34),angle=i*2.4,s=.28+.31*sin(33*i)
   m.position.copy(impact).add(V(cos(angle)*s*t,sin(angle)*s*t,(.8+.9*(i%3)/2)*t-4.905*t*t))
   m.visible=age>=hit&&f<164&&m.position.z>.014&&t<age-hit&&t>(f-157)/24
   m.scale.set(.006,.005,.011);m.rotation.y=angle
  })
  run(Math.max(0,(f-160)/24),Math.min(.55,(f-122)/24),t=>V(center.x-.05*t,center.y-.10-.72*t,.002-4.905*t*t),t=>.019*(1+.17*cos(55*t-f*.6))*(1-t)*clamp((f-122-t*24)/6)*clamp((160+t*24-f)/8))
  return {rim:rim(),impact,reflection:tex.texture.isCubeTexture,hit:age>=hit&&f<158}
 }
 return update
}
