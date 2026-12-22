import * as T from 'three'

// Work in display RGB in both passes. Depth stays in the projection's native units.
export function lens(renderer,scene,camera,lightUniforms){
 const {x:w,y:h}=renderer.getSize(new T.Vector2())
 const target=new T.WebGLRenderTarget(w,h,{
  samples:Math.min(renderer.capabilities.maxSamples,4),
  depthTexture:new T.DepthTexture(w,h,T.UnsignedIntType)
 })
 const shadow=new T.WebGLRenderTarget(2048,2048,{depthTexture:new T.DepthTexture(2048,2048)})
 const sun=new T.OrthographicCamera(-8,8,8,-8,.1,80)
 sun.up.set(0,0,1)
 const opaque=new T.MeshDepthMaterial({side:T.DoubleSide})
 lightUniforms.shadowMapInk.value=shadow.depthTexture
 const quad=new T.Scene(),ortho=new T.OrthographicCamera(-1,1,1,-1,0,1)
 const u={
  source:{value:target.texture},zMap:{value:target.depthTexture},
  pixel:{value:new T.Vector2(1/w,1/h)},clip:{value:new T.Vector2(camera.near,camera.far)},
  focus:{value:0},aperture:{value:0},warm:{value:0},tick:{value:0}
 }
 const mat=new T.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,
  vertexShader:'varying vec2 st; void main(){st=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:`
  varying vec2 st;
  uniform sampler2D source,zMap;
  uniform float focus,aperture,warm,tick;
  uniform vec2 clip,pixel;
  float depth(vec2 uv){
   return clip.x*clip.y/(clip.y-texture2D(zMap,uv).r*(clip.y-clip.x));
  }
  float hash(vec2 p){
   vec3 a=fract(p.xyx*.1031);
   a+=dot(a,a.yzx+33.33);
   return fract((a.x+a.y)*a.z);
  }
  void main(){
   float d=depth(st),res=1./(720.*pixel.x);
   float coc=smoothstep(.065,.69,abs(1.-focus/d))*aperture;
   vec3 c=texture2D(source,st).rgb;
   vec2 unit=pixel*max(1.,res);
   float contour=0.,ao=0.,seam=0.;
   // A line on the near side of a depth break. Suppress lines on sloping planes.
   for(int i=0;i<4;i++){
    float a=float(i)*.785398;
    vec2 v=vec2(cos(a),sin(a))*unit;
    float l=depth(st-v),r=depth(st+v);
    float jump=(r+l-2.*d)/d;
    contour=max(contour,smoothstep(.007,.024,jump));
    float nearSide=min(l,r);
    ao+=smoothstep(.002,.02,1.-nearSide/d)*(1.-smoothstep(.06,.25,1.-nearSide/d));
    vec3 diff=texture2D(source,st-v).rgb-texture2D(source,st+v).rgb;
    seam=max(seam,smoothstep(.21,.72,length(diff)));
   }
   c*=1.-ao*.046;
   c=mix(c,vec3(.059,.042,.102),max(.92*contour,.34*seam));
   vec3 glow=vec3(0.);
   float weight=1.;
   vec2 v=vec2(1.,0.);
   float radius=max(.48,coc)*res;
   for(int i=0;i<24;i++){
    v=mat2(-.73737,.67549,-.67549,-.73737)*v;
    vec2 t=v*sqrt((float(i)+.5)/24.);
    if(coc>.15){
     vec2 uv=st+t*pixel*radius;
     float z=depth(uv);
     float pass=smoothstep(.85,.98,z/d);
     c+=texture2D(source,uv).rgb*pass;
     weight+=pass;
    }
    vec3 b=texture2D(source,st+t*pixel*res*15.).rgb;
    glow+=b*smoothstep(.74,1.,dot(b,vec3(.35,.5,.15)));
   }
   c/=weight;
   c+=glow*(.14/24.);
   vec2 q=st-.5;
   c*=1.065-.37*dot(q,q);
   c=(c-.45)*1.06+.45;
   c+=vec3(.048,.021,-.025)*warm;
   c+=vec3(.004,.009,.033)*(1.-warm);
   c+=.044*(hash(gl_FragCoord.xy+floor(tick/3.))-.5);
   gl_FragColor=vec4(c,1.);
  }`})
 quad.add(new T.Mesh(new T.PlaneGeometry(2,2),mat))
 return (aim,f)=>{
  const d=camera.position.distanceTo(aim)
  u.focus.value=d
  u.aperture.value=10-4*T.MathUtils.smoothstep(d,2.65,4.1)-3*T.MathUtils.smoothstep(d,4.5,7)
  if(f>=88&&f<210||f>=912&&f<971)u.aperture.value=2.4
  u.warm.value=f>=912?1:f>=760?.45:0
  u.tick.value=f
  // Snap the light frustum to shadow texels to prevent crawling during dollies.
  const size=5+5*T.MathUtils.smoothstep(d,3,5)+12*T.MathUtils.smoothstep(d,6,10)
  sun.left=sun.bottom=-size;sun.right=sun.top=size;sun.updateProjectionMatrix()
  sun.position.copy(lightUniforms.keyLight.value).multiplyScalar(38);sun.lookAt(0,0,0)
  const center=aim.clone().applyQuaternion(sun.quaternion.clone().invert())
  const k=1024/size
  center.x=Math.round(center.x*k)/k;center.y=Math.round(center.y*k)/k
  sun.position.add(center.applyQuaternion(sun.quaternion));sun.updateMatrixWorld()
  lightUniforms.sunPV.value.multiplyMatrices(sun.projectionMatrix,sun.matrixWorldInverse)
  scene.overrideMaterial=opaque
  renderer.setRenderTarget(shadow);renderer.render(scene,sun)
  scene.overrideMaterial=null
  renderer.setRenderTarget(target);renderer.render(scene,camera)
  renderer.setRenderTarget(null);renderer.render(quad,ortho)
 }
}
