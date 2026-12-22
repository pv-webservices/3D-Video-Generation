// Part 3 moments, staged again on its original clock so the recap matches what viewers saw.
import {T,V,PI,sin,fire,A,boy,ma,chief,priest,glyph,swing,rope,hold,support,flash,shadowmap,film,begin,view,show,stairs,mob,raised,bracelet,gripTo,single,ease,at} from './stage.js'
const bellHits=[75.25,76,79.125]
export function past(t,say=0){
 const e=(a,b)=>ease((t-a)/(b-a))
 begin(t,t>=79.62)
  if(t<79.62){
  stairs()
  let u=e(70.93,72.97),lift=e(71.28,72.65),weight=sin(PI*u),v=e(73.46,76.81)
  let contact=0,impulse=0,recoil=0
  for(let a of bellHits){
   let dt=t-a,heavy=a>77
   contact+=e(a-(heavy?.351:.207),a)-e(a,a+(heavy?.391:.254))
   if(dt>=0){
    impulse+=(heavy?.216:.051)*sin(dt*9.51)*Math.exp(-dt*3.11)
    recoil+=(heavy?1:.26)*sin(dt*62)*Math.exp(-dt*9)
   }
  }
  const load=e(77.33,78.71)-e(78.71,79.125),braced=e(72.38,73.316)
  let y=-.459+1.409*e(71.97,72.93),z=.016+1.686*lift+.799*e(71.21,72.07)*(1-e(72.31,72.99))
  show(3,.144,.539,0,{fear:.88,up:.72,pitch:-.279,yaw:-.21,tilt:-.088*weight})
  priest.body.position.z-=.306*weight+.094*lift
  priest.h.position.y=-.163*lift
  priest.h.rotation.x+=.316*lift
  show(0,.156,y,z,{turn:true,fear:.86,up:.24-.72*braced,yaw:-.536-.203*load,pitch:-.17+.373*braced,talk:.36*load},.777)
  boy.body.rotation.y=-.046*braced+.082*load-.047*contact
  for(let j=0;j<2;j++){
   const dir=2*j-1
   const knee=V(dir*(.26+.581*lift),-.082-.717*lift,.634+.243*lift),foot=V(dir*(.251+.55*lift),-.006-.883*lift,.103+.109*lift)
   boy.legs[j](knee,foot)
   const grip=priest.body.worldToLocal(boy.g.localToWorld(knee.clone().lerp(foot,.36)))
   grip.z+=.59*(1-lift);grip.x+=dir*.042*(1-lift)
   at(support[j],...priest.body.localToWorld(grip.clone()).toArray())
   grip.y-=.089;grip.x+=dir*.071;grip.z-=.05
   priest.arms[j](grip,V(dir*(.84+.23*lift),-.151,1.286+.616*lift),2.94);priest.palms[j].visible=false
  }
  shadowmap[0].visible=false
  swing.rotation.y=impulse;rope.rotation.y=-.43*impulse
  // Use the animated rim's world coordinates, including recoil from the previous hit.
  const rimPoint=swing.localToWorld(V(.398,-.015,-.647))
  const scale=.792
  let pos=rimPoint.clone().add(V(.166*scale+(.181+.079*load)*(1-contact),-.112*(1-contact),-.23*(1-contact)+.483*load))
  pos.lerp(V(-.624,y-.427,z+1.269),1-braced)
  bracelet(...pos.toArray(),scale)
  gripTo(boy,0,V(-.997+.084*load,-.74,1.898+.448*load+.19*contact))
  boy.arms[1](V(.91,-.47,1.677+.342*weight),V(.71,-.102,1.617),1.68)
  at(flash,...rimPoint.toArray());flash.material.opacity=contact**17*.77
  fire.position.set(-1.488,-1.411,3.873);fire.intensity=5+6*contact**14
  if(t<73.46)view(.125,.21,1.731+1.476*lift+.33*weight,3.44-.64*u,-.486+.653*u,.128-.292*u)
  else if(t<74.9)view(-.348,.151,3.559+.223*v,2.71-.33*v,-.048+.186*v,.081)
  else if(t<76.81)view(-.588,-.127,3.869,.968-.284*v,.33-.37*v,.173)
  else if(t<78.61)view(-.191,.429,3.934+.073*load,1.826-.372*load,.089+.09*load,.124)
  else view(-.564+.041*recoil,-.118,3.827+.023*recoil,1.42-.568*e(78.61,79.125)+1.96*e(79.125,79.684),.257-.18*e(78.61,79.61),-.039-.27*e(79.12,79.62))
 }else if(t<81.98){
  let u=e(79.62,81.98)
  mob();film.clock=79.125
  show(1,0,0,0,{turn:true,fear:1,pitch:-.152,up:.659,drop:.59,tilt:-.113})
  raised(ma,0,.91,2.86)
  show(2,.942,1.297,0,{grin:.82,yaw:-.513})
  view(-.03,0,2.193-.694*u,1.87+3.64*u,.375-.693*u,.113+.162*u)
  fire.intensity=7-4*u
 }else if(t<88.42){
  let u=e(87.52,88.42)
  single(2,.814-.22*u,{grin:.82,talk:.42*(1+sin(t*26)),tilt:-.125},.207-.378*u,-.06,2.813-.124*u)
  fire.color.set(0xff5421)
 }else if(t<91.4){
  let u=e(88.42,90.83)
  show(2,0,0,0,{grin:.772,tilt:.061,yaw:-.088-.148*u})
  let pt=chief.h.localToWorld(V(.49,-.095,-.093))
  view(pt.x-.483*(1-u),pt.y-.241*(1-u),pt.z+.104*(1-u),1.47-1.087*u,.137+.68*u,.066)
  fire.position.set(1.28,-1.23,3.11);fire.intensity=2.76
 }else{
  const u=e(93.89,95.98),v=e(96.31,99)
  film.clock=79.125
  show(1,-.381,0,0,{turn:true,fear:1,pitch:-.152,up:.659,drop:.59,tilt:-.113})
  film.clock=t
  show(2,.632,.491-.21*u,0,{grin:.87-.31*say,talk:t>96.31?say:0,pitch:.166-.284*v,yaw:-.566+.48*v,up:-.71+1.13*v,gaze:-.54+.591*v,tilt:-.126+.252*v},1.056)
  at(hold,-.192+.457*(1-e(93.89,94.49)),-.487,2.396)
  chief.arms[0](chief.body.worldToLocal(hold.localToWorld(V(.135,.04,0))),V(-.417,-.681,1.845))
  chief.palms[0].visible=false
  if(t<96.31)view(-.085+.169*u,-.4+.201*u,2.404+.349*u,.891+1.671*u,.16+.141*u,.136-.066*u)
  else view(.181+.466*v,-.181,2.766+.281*v,2.373-1.55*v,.161-.31*v,.012-.101*v)
  fire.position.set(.422,-1.673,2.701);fire.color.set(0xff6a3b);fire.intensity=2.81+1.55*v
 }
}
