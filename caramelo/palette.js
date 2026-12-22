// Shared world-space fields keep surface marks anchored to the scenery.
export const noise=`
float rand2(vec2 p){
 vec3 v=fract(p.xyx*vec3(.1031,.1030,.0973));
 v+=dot(v,v.yzx+33.33);return fract((v.x+v.y)*v.z);
}
float cloud(vec2 p){
 vec2 q=floor(p),s=fract(p);s=s*s*(3.-2.*s);
 return mix(mix(rand2(q),rand2(q+vec2(1.,0.)),s.x),
 mix(rand2(q+vec2(0.,1.)),rand2(q+1.),s.x),s.y);
}
float wash(vec2 p){
 return .55*cloud(p)+.27*cloud(p*2.2)+.13*cloud(p*4.8)+.05*cloud(p*10.);
}
`
const shade=`
 uniform sampler2D shadowMapInk;
 uniform mat4 sunPV;
 uniform vec3 keyLight;
 float shadowAt(vec3 p){
  vec3 q=(sunPV*vec4(p,1.)).xyz*.5+.5;
  float sum=0.;
  for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
   sum+=step(texture2D(shadowMapInk,q.xy+vec2(float(i),float(j))/2048.).r+.00032,q.z);
  return sum/9.*(1.-smoothstep(.43,.5,max(abs(q.x-.5),abs(q.y-.5))));
 }
`
export const skyColor=noise+`
 varying vec3 ray;uniform float sun,time;
 void main(){
  vec3 d=normalize(ray);
  float h=clamp(d.z*1.65,0.,1.);
  vec3 c=mix(vec3(1.,.76,.61),vec3(.225,.44,.72),sqrt(h));
  c=mix(c,mix(vec3(1.,.79,.53),vec3(.28,.73,.99),sqrt(h)),sun);
  vec2 p=d.xy/(max(.0,d.z)+.17)*1.4;
  float w=wash(p+vec2(.012*time,0.))+.07*cloud(p*14.);
  c=mix(c,mix(vec3(.75,.63,.69),vec3(1.,.87,.73),smoothstep(.51,.64,w)),smoothstep(.49,.57,w)*.89);
  c+=vec3(.34,.18,.069)*pow(max(dot(d,normalize(vec3(-.9,.48,.68))),0.),8.);
  gl_FragColor=vec4(c,1.);
 }`
export const pigments=noise+shade+`
 varying vec3 tint,norm,pos;
 uniform float sun;
 void main(){
  vec3 n=normalize(norm),view=normalize(cameraPosition-pos);
  float dist=length(cameraPosition-pos),edge=abs(dot(n,view));
  float l=dot(n,keyLight);
  float occlusion=shadowAt(pos+n*.008);
  // The hospital's high window throws a diagonal band across the far wall.
  if(pos.x>40.&&pos.x<65.&&pos.y>1.94){
   float cut=pos.z+.52*(pos.x-52.);
   occlusion=max(occlusion,.74*(1.-smoothstep(1.46,1.52,cut)));
  }
  if(pos.x>85.&&pos.x<120.&&pos.z<.15)
   occlusion=max(occlusion,.69*smoothstep(1.5,1.75,pos.y-.65*(pos.x-102.)+.4*cloud(pos.xy*2.)));
  float lit=(.72*smoothstep(.015,.08,l)+.28*smoothstep(.61,.71,l))*(1.-occlusion);
  vec3 c=sRGBTransferOETF(vec4(tint,1.)).rgb;
  vec3 night=c*vec3(.58,.6,.85)+vec3(.024,.02,.082);
  vec3 day=c*vec3(1.19,1.035,.943)+vec3(.037,.016,.014);
  c=mix(night,day,lit);
  float rim=(1.-smoothstep(.12,.39,edge))*smoothstep(.115,.71,l)*(1.-occlusion);
  c+=vec3(.48,.26,.11)*rim;
  c=mix(vec3(.076,.041,.104),c,smoothstep(.047,.105,edge));
  vec2 uv=vec2(pos.x+pos.y*.72,pos.z+pos.y*.36);
  float mottling=cloud(uv*14.)-.5;
  c+=.039*mottling;
  // Patches of slanted dry brush in shaded areas.
  float hatch=dot(uv,vec2(339.,-221.))+.55*mottling;
  float pen=smoothstep(.82,.98,sin(hatch))*(1.-smoothstep(1.3,3.,fwidth(hatch)));
  c*=1.-.19*pen*smoothstep(.59,.82,cloud(uv*11.))*(1.-lit);
  float fog=smoothstep(4.,26.,dist)*.43+smoothstep(12.,62.,dist)*.4;
  c=mix(c,mix(vec3(.53,.595,.73),vec3(.96,.78,.59),sun),fog);
  gl_FragColor=vec4(c,1.);
 }`
export const ripples=noise+shade+`
 varying vec3 pos;
 uniform float time,mud;
 void main(){
  vec2 p=pos.xy+vec2(-.25,mix(.18,2.,mud))*time;
  float w=wash(p*.54+vec2(time*.13,0.));
  vec2 field=p*vec2(.93,3.2)+vec2(w*3.,w*4.2);
  float a=wash(field+vec2(0.,.23*time));
  float b=cloud(field*vec2(1.23,5.5)+.34*time);
  float crest=a+.16*(b-.5);
  vec3 deep=mix(vec3(.052,.18,.289),vec3(.17,.173,.228),mud);
  vec3 surface=mix(vec3(.29,.621,.711),vec3(.53,.47,.415),mud);
  vec3 c=mix(deep,surface,.18+w*.48+.44*(a-.34)+.21*smoothstep(.498,.523,crest));
  c+=vec3(.117,.101,.081)*smoothstep(.664,.703,crest);
  c=mix(c,vec3(.88,.864,.744),smoothstep(.8,.837,crest));
  c*=1.-.53*shadowAt(pos+vec3(0.,0.,.057));
  float frame=time*24.;
  if(frame>=342.&&frame<408.){
   float age=mod(frame-342.,24.);
   vec2 hit=vec2(7.4-2.47*(frame-age-332.)/76.-1.07,-2.903);
   float r=length((pos.xy-hit)*vec2(.84,1.12))+.036*(b-.5);
   float ring=1.-smoothstep(.006,.026,abs(r-.05-.032*age));
   float echo=1.-smoothstep(.006,.02,abs(r-.026*age+.065));
   float opacity=(1.-smoothstep(8.,20.,age))*smoothstep(0.,2.,age);
   c=mix(c,vec3(.84,.95,.94),max(ring,.73*echo)*opacity*smoothstep(.19,.51,b));
  }
  c=mix(c,vec3(.593,.64,.731),smoothstep(8.,52.,length(cameraPosition-pos))*.64);
  gl_FragColor=vec4(c,1.);
 }`

// Advect the foam mask along the slope, separately from the moving mesh.
export const whitewater=noise+shade+`
 varying vec3 pos,norm,tint;
 uniform float time;
 void main(){
  vec2 q=vec2(pos.x*1.1,(pos.y+time*6.84)*.43);
  float w=wash(q+wash(q*.36+time*.36)*1.7);
  float lace=cloud(q*vec2(6.4,4.2)+2.*w);
  float impact=1.-smoothstep(.15,1.55,abs(pos.y+3.87));
  float crest=.163*tint.g+w*.75+.145*lace+.161*impact;
  vec3 c=mix(vec3(.115,.23,.324),vec3(.427,.498,.53),smoothstep(.2,.59,w));
  c+=.063*smoothstep(.51,.54,w);
  c=mix(c,vec3(.816,.786,.711),smoothstep(.649,.694,crest));
  c=mix(c,vec3(.97,.958,.856),smoothstep(.735,.77,crest));
  float diffuse=dot(normalize(norm),keyLight);
  c*=mix(vec3(.78,.81,.96),vec3(1.04,1.02,.98),smoothstep(-.3,.65,diffuse));
  c*=1.-.32*shadowAt(pos+vec3(0.,0.,.05));
  gl_FragColor=vec4(c,1.);
 }`
