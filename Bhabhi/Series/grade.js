import * as T from 'three'
// A depth pass separates touching grey surfaces. Only the reaction uses focus blur.
export function grade(renderer,scene,pilot){
 const w=720,h=1280
 const target=new T.WebGLRenderTarget(w,h,{samples:2,depthTexture:new T.DepthTexture(w,h)})
 const uniforms={photo:{value:target.texture},depth:{value:target.depthTexture},focus:{value:0},perspective:{value:false},aperture:{value:0}}
 const view=new T.Scene(),ortho=new T.OrthographicCamera(-1,1,1,-1,0,2)
 const material=new T.ShaderMaterial({uniforms,depthWrite:false,depthTest:false,
 vertexShader:'varying vec2 st; void main(){st=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:(pilot?'#define CEL 1\n':'')+`
 uniform sampler2D photo,depth;
 uniform float focus,aperture;
 uniform bool perspective;
 varying vec2 st;
 float readZ(vec2 uv){
  float v=texture2D(depth,uv).r;
  return perspective?2.4/(120.-119.98*v):.02+119.98*v;
 }
 void main(){
  vec2 scale=vec2(1./720.,1./1280.);
  vec3 color=texture2D(photo,st).rgb;
  float z=readZ(st);
  float blur=aperture*smoothstep(.12,.76,abs(1.-focus/z));
  float count=1.,shadow=0.;
  vec2 v=vec2(1.,0.);
  for(int i=0;i<12;i++){
   v=mat2(-.73737,.67549,-.67549,-.73737)*v;
   float t=(float(i)+.5)/12.;
   vec2 off=scale*v*(1.+t*16.);
   float diff=z-readZ(st+off);
   float radius=perspective?z*.09:.37;
   shadow+=smoothstep(.019,.12,diff/radius)*(1.-smoothstep(.25,1.,diff/radius));
   if(blur>.1){
    vec2 p=st+scale*v*sqrt(t)*blur;
    float keep=smoothstep(.88,.98,readZ(p)/z);
    color+=texture2D(photo,p).rgb*keep;
    count+=keep;
   }
  }
  color=color/count*(1.-.82*shadow/12.);
  vec2 q=st-.5;
  color*=1.05-dot(q,q)*.94;
  #ifdef CEL
  float edge=0.;
  for(int j=0;j<4;j++){
   vec2 dp=scale*1.45*vec2(cos(.785398*float(j)),sin(.785398*float(j)));
   float d=readZ(st+dp)+readZ(st-dp)-2.*z;
   edge=max(edge,smoothstep(.006,.018,d/z));
  }
  vec3 c=sRGBTransferOETF(vec4(color,1.)).rgb; c=pow(c,vec3(1.05,1.05,1.025))*vec3(1.08,1.04,1.05);
  float grain=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))-.5;
  c=mix(c,vec3(.08,.052,.117),edge*.96*(1.-smoothstep(.3,2.,blur)));
  gl_FragColor=vec4(c+.039*grain,1.);
  #else
  gl_FragColor=sRGBTransferOETF(vec4(color,1.));
  #endif
 }`})
 view.add(new T.Mesh(new T.PlaneGeometry(2,2),material))
 return (camera,focus=0,blur=0)=>{
  uniforms.focus.value=focus;uniforms.aperture.value=blur
  uniforms.perspective.value=!!camera.isPerspectiveCamera
  renderer.setRenderTarget(target);renderer.render(scene,camera)
  renderer.setRenderTarget(null);renderer.render(view,ortho)
 }
}

