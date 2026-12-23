// Part 3: माँ या नाना? The staging keeps the first edition's clock and is stretched cue by cue to the new voices.
import {T,V,PI,cos,sin,scene,key,rim,sky,fire,A,boy,ma,chief,priest,night,inside,unit,jew,glyph,swing,rope,tail,tufts,hands,halos,shadowmap,doorstep,band,fist,motherGrip,hold,support,heart,flash,wax,sleeve,wristEnd,stop,pads,dish,roti,floor,markings,glint,rosy,film,begin,view,show,stairs,raised,bracelet,gripTo,ease,at} from './stage.js'
export const ORIGINAL=[0,3.25,5.17,7.77,10.72,13.1,15.85,18.38,20.41,22.45,26.01,28.64,31.28,33.73,36.77,40.29,41.82,44.14,47.14,49.05,51.02,53.2,56.06,59.8,62.33,65.23,68.34,70.74,73.46,76.81,79.9,81.98,84.9,88.42,91.4,93.89,96.31,99,102.6]
const heartbeat=[.86,1.84,2.78,3.69,4.56,5.38,6.16,6.91,7.61,8.28,8.91,9.51,10.08,10.61,99.3,100.2,101.1,101.9],plateHits=[56.375,57.125,59.25],bellHits=[75.25,76,79.125]
/** Draw the film at a second of its first edition. Part 4 uses this for its recap. */
export function past(t,say=0){
 const e=(a,b)=>ease((t-a)/(b-a)),wave=sin(t*2.6),vib=sin(t*17),dawn=e(25,99)
 const outside=t>=26.01&&t<41.82||t>=44.14&&t<49.05||t>=65.23&&t<68.34||t>=79.62&&t<86.03||t>=87.52&&t<99,memory=t>=51.02&&t<59.8
 film.red=.26+.418*dawn;begin(t,outside,0);roti.visible=false;boy.g.rotation.set(0,0,0);band.rotation.set(0,0,0)
 if(memory)film.tint=0xffdfae
 rosy.material.opacity=outside?.43+.43*dawn:0
 if(memory)for(let i=0;i<4;i++)halos[i].visible=false
 const shot=(i,w,opt={},az=0,el=0,z=2.94,x=0)=>{
  let a=show(i,0,0,0,{turn:(i===0||i===1)&&!memory,...opt})
  view(x,-.388,z,w,az,el);return a
 }
 function mob(){
  let prev=film.clock
  for(let j=0;j<5;j++){
   film.clock=Math.min(t,79.13)+.54*j
   show(4+j,(j%2?1:-1)*(1.41+.78*Math.floor(j/2)),1.72+.52*j,0,{grin:.74,crawl:true,tilt:.07*j},.78)
  }
  film.clock=prev
 }
 function priestReach(v){
  priest.arms[0](V(-.5-.24*v,-.31-.62*v,1.25+1.164*v),V(-.69-.11*v,-.07-.25*v,1.65+.115*v),2.78*v)
 }
 const beat=heartbeat.reduce((m,a)=>m+(t>=a?Math.exp(-12*(t-a)):0)+(t>=a+.18?.55*Math.exp(-16*(t-a-.18)):0),0)
 if(t<.88){
  let v=e(.06,.46),q=Math.max(0,t-.07)
  at(glyph,0,0,4.15);swing.rotation.y=.108*cos(q*15)*Math.exp(-4*q);rope.rotation.y=-.18*sin(q*17)*Math.exp(-q*4)
  tail.visible=true;tail.position.set(.18*v,0,-.83-Math.min(1.37,6.7*q*q));tail.rotation.y=-.54*v
  tufts.forEach(p=>p.scale.setScalar(.19+.81*e(0,.14)))
  view(.01,0,2.94-.23*v,.48+.28*v,.074-.318*v,-.12);fire.position.set(-1,-1,3)
 }else if(t<3.25){
  let u=e(.88,3.25)
  shot(0,.724+.73*u,{fear:1,gaze:.95*e(1.69,1.96),yaw:.428*e(1.91,2.55),pitch:.067*u,up:-.42*u},.006+.247*u,.016,3.016-.281*u)
  key.intensity=.47+1.48*u;fire.intensity=.31+2.45*u+beat*2
 }else if(t<5.17){
  let u=e(3.25,4.27)
  shot(0,1.816-.609*u,{fear:1,up:-.89+.85*e(4.53,4.86),pitch:.32-.33*e(4.48,5.21),gaze:.85*e(4.58,4.79)},-.33+.21*u,.189,2.46-.16*u)
  boy.arms[1](V(.507-.504*u,-.494,1.48+.444*u),V(.794,-.174,1.55),1.14+1.87*u);boy.palms[1].rotation.y=-.52
 }else if(t<7.77){
  let u=e(5.17,7.81)
  shot(3,1.89-.95*u-.033*beat,{fear:.85,yaw:-.38+.09*u,up:-.51,pitch:.156,blink:e(5.41,5.57)-e(5.57,5.76)},-.247+.371*u,.061,2.657-.664*u,.121*u)
  heart.visible=true;heart.material.opacity=.17+beat*.8;heart.scale.setScalar(.86+.41*beat)
  fire.color.set(0xff401e);fire.intensity=3+beat*6
 }else if(t<10.72){
  let u=e(7.77,10.72)
  shot(0,1.267-.557*u,{fear:.59+.4*u,talk:.52*u,yaw:.356-.291*u,up:-.47+.39*u,gaze:.79-.81*u,pitch:.205-.192*u,tilt:.142*sin(u*PI)},.219-.28*u,.021,2.921-.109*u)
  fire.color.set(0xff5725);fire.intensity=2.69+beat*4
 }else if(t<13.1){
  let u=e(10.72,12.13)
  shot(0,1.096+.955*u,{talk:say,fear:1,yaw:.548*u+.084*sin(t*10),gaze:.91,up:.27,tilt:-.13*u},.278,.026,2.881-.287*u)
  boy.arms[1](V(.47+.22*u,-.47-.44*u,1.73+.79*u),V(.67,-.35,1.83),2.61+.36*u)
 }else if(t<15.85||t>=20.41&&t<22.45){
  let late=t>20,u=late?1:e(13.17,15.41),v=e(21.09,21.49),q=e(20.61,21.14)
  show(0,-.586,0,0,{turn:true,fear:1,yaw:.51+.23*u-.88*v,pitch:.123,up:-.66,gaze:.84-.88*v},.911)
  show(3,.69,.18,0,{fear:.84,yaw:-.466,up:-.57,pitch:.15})
  priestReach(u-.81*v)
  boy.arms[1](V(.54+.33*v,-.372-.496*q,1.237+1.24*q-.39*v),V(.641,-.28,1.722),.62+2.44*q)
  let wrist=boy.palms[1].localToWorld(V(0,0,-.095))
  bracelet(...wrist.toArray(),.881)
  fist.visible=false;band.quaternion.copy(boy.palms[1].getWorldQuaternion(new T.Quaternion()));band.rotateX(PI/2)
  view(.018,-.476,2.565-.152*u,2.635-.98*u+.964*v,.28-.52*u+.14*v,.073+.08*u)
 }else if(t<18.38){
  let u=e(15.85,18.38)
  shot(3,1.514-.45*u,{fear:.92,talk:say,pitch:.139-.084*u,yaw:-.398+.086*u,up:-.49,drop:.04+.52*u},-.347+.201*u,.022,2.721+.161*u)
  priestReach(1)
 }else if(t<20.41){
  let u=e(18.38,20.41)
  shot(3,1.105-.24*u,{fear:1,talk:say,yaw:-.34,up:-.89+.45*u,pitch:.12+.19*sin(u*PI)},-.36+.213*u,-.106)
  priestReach(1)
 }else if(t<26.01){
  stairs()
  let u=e(22.45,26.08),step=u*4,scale=.813
  show(3,.68,1.41,0,{fear:1,yaw:-.311,up:-.78,pitch:.19},.89);priestReach(1)
  show(0,-.15,.07-.46*step,-.214*step,{turn:true,fear:1,pitch:.241,yaw:.226*wave},scale)
  // Plant each foot for one tread before lifting it over the next edge.
  for(let j=0;j<2;j++){
   let i=Math.floor((step+j)/2)*2-j,f=ease(step-i)
   let contact=Math.max(0,Math.min(4,i-1+2*f)),dz=.214*(step-contact)/scale,dy=.46*(step-contact)/scale
   let lift=.21*sin(PI*f)
   let tread=Math.round(contact)
   at(pads[j],-.15+(2*j-1)*.24*scale,-.46*tread,-.214*tread).scale.set(.183,.174,.012)
   boy.legs[j](V((2*j-1)*.24,dy*.55-.17-lift,.63+.54*dz+lift),V((2*j-1)*.24,dy,.112+dz+lift))
  }
  bracelet(-.15+.421*scale,.07-.46*step-.44,1.18-.214*step,scale);gripTo(boy,1,V(.688,-.15,1.72))
  view(-.03,-.32-1.33*u,1.66-.974*u,4.53-1.66*u,-.32+.571*u,.106+.164*u)
 }else if(t<28.64){
  let u=e(26.01,28.64)
  mob();show(1,0,0,0,{turn:true,fear:.9,up:.64,pitch:-.16,tilt:.091})
  for(let j=0;j<2;j++)raised(ma,j,.43+.57*u)
  show(2,.857,1.247,0,{grin:.83,yaw:-.33})
  view(0,-.287,1.83+.59*u,4.238-1.66*u,-.279+.388*u,.37-.22*u)
 }else if(t<31.28){
  let u=e(28.64,31.29)
  show(1,-.448,-.29,0,{turn:true,up:.47,pitch:-.13,fear:.92,yaw:.06+.137*u})
  show(2,.64,.776-.476*u,0,{grin:.4+.6*u,yaw:-.373+.237*u,tilt:-.19+.11*u})
  view(.028+.574*u,-.15,2.672+.28*u,2.62-1.499*u,.474-.336*u,.038)
 }else if(t<36.77){
  let u=e(31.28,33.73),v=e(33.73,36.77)
  shot(2,t<33.73?1.81-.703*u:1.184-.481*v,{grin:.91-.327*say,talk:say,yaw:-.446+.481*u,tilt:.189-.339*v,up:.39-.48*v,pitch:-.098+.136*v},t<33.73?-.57+.29*u:.233-.29*v,-.076,2.74+.171*u-.124*v)
  fire.color.set(0xff5124);fire.intensity=2.1+2.69*v
 }else if(t<40.29){
  stairs()
  let u=e(36.77,39.12),v=e(39.61,40.29)
  show(0,0,-1.84,-.856,{turn:true,fear:1,pitch:.176})
  bracelet(.401,-2.231,.38);gripTo(boy,1,V(.678,-.106,1.77))
  boy.legs[0](V(-.24,-.18-.247*u,.66+.16*u),V(-.24,-.49*u,.106+.31*u-.197*v))
  view(-.11,-2.156,-.467+.13*u,1.82-.667*u+.174*v,-1.296+.247*u,.156-.18*u)
  fire.position.set(-1.53,-3.06,.15);fire.intensity=3.672
 }else if(t<41.82){
  let u=e(40.29,40.91)
  shot(1,2.281-1.039*u,{fear:1,talk:say,up:.64,pitch:-.175,tilt:.14-.176*u},.191-.13*u,.203,2.581+.247*u)
  ma.arms[0](V(-.356,-.537-.487*u,1.877+.616*u),V(-.756,-.431,1.926),2.854)
 }else if(t<44.14){
  let u=e(41.82,44.15)
  shot(0,1.704-.753*u,{fear:1,talk:say,yaw:.328-.274*u,gaze:.67-.711*u,up:-.54,pitch:.214,tilt:-.186*u},-.182+.212*u,-.181,2.776+.142*u)
 }else if(t<49.05){
  let u=e(44.14,46.17),v=e(47.14,49.05)
  shot(1,t<47.14?2.346-.663*u:1.351-.361*v,{fear:1,talk:t>47.14?say:0,up:.581-.521*u+.481*v,pitch:-.177+.21*u-.158*v,yaw:-.131+.25*u,tilt:.124*u},-.314+.455*u-.2*v,.16,2.443+.357*u+.111*v,.144*u-.139*v)
  at(stop,.372,-.57-.384*u,1.473+.821*u);stop.rotation.x=.12+.48*u
  stop.rotation.y=-.58*u
  ma.arms[1](ma.body.worldToLocal(stop.localToWorld(V(0,0,-.062))),V(.729,-.391,1.799))
  ma.palms[1].visible=false
 }else if(t<51.02){
  let u=e(49.05,51.03)
  bracelet(0,-.551,1.612+.129*u)
  band.rotation.set(-.19+.34*u,.15-.21*u,.55-.78*u)
  let wrist=band.localToWorld(V(.273,.061,0))
  at(wristEnd,...wrist.toArray()).scale.set(.099,.1,.102)
  at(hands[0],...wrist.toArray());hands[0].children.slice(0,-1).forEach(x=>x.visible=false)
  hands[0].rotation.y=-2.62;hands[0].position.z-=.079
  view(.076,-.55,1.649+.1*u,.919-.372*u,.132-.491*u,.173)
  fire.position.set(-.51,-1.63,2);fire.intensity=2.3
 }
 else if(t<53.2){
  let u=e(51.02,53.2)
  show(0,-.332,-.29,0,{fear:1-.23*u,blink:e(51.38,51.52)-e(51.66,51.87),yaw:.63*u,up:.87*u,pitch:-.27*u},.599)
  show(1,.29,.18,-.382,{fear:.45,yaw:-.36,up:-.81,pitch:.319,tilt:-.126})
  ma.arms[0](V(-1.041,-.367,1.791),V(-.982,-.118,1.64),1.49)
  view(-.175,-.387,1.996+.119*u,1.438+.476*u,.192-.374*u,.12)
  fire.color.set(0xffc473);fire.intensity=5.4
 }else if(t<59.8){
  const u=e(53.2,56.06),v=e(56.06,59.32)
  let tap=0,kick=0
  for(let a of plateHits){
   tap+=e(a-.266,a)-e(a,a+.36)
   if(t>=a)kick+=sin((t-a)*56)*Math.exp(-13*(t-a))*(a>58?1:.53)
  }
  const up=e(57.84,58.83)-e(58.83,59.25)
  const z=.503+.161*up-.302*tap
  at(dish,0,0,.009);dish.rotation.y=.023*kick
  bracelet(.038,0,z,1,motherGrip)
  let w=band.localToWorld(V(.249,.035,0))
  at(hands[1],...w.toArray());hands[1].children.slice(0,-1).forEach(x=>x.visible=false)
  hands[1].rotation.y=-2.08;hands[1].position.x-=.098;hands[1].position.z-=.064
  at(sleeve,...hands[1].localToWorld(V(0,.017,-.241)).toArray());sleeve.rotation.y=-2.08
  at(flash,.038,-.042,.042).scale.setScalar(.33);flash.material.opacity=tap**11
  fire.position.set(-.377,-.42,1.31);fire.color.set(0xffcc81);fire.intensity=1.8
  view(.019,0,.372-.112*u+.062*up,t<56.06?1.47-.786*u:1.159-.347*v,-.216+.49*u-.432*v,.973-.61*u+.192*v)
 }else if(t<61.04){
  let u=e(59.8,61.04)
  shot(0,1.072+.694*u,{fear:.91,yaw:-1.14*u,gaze:-.95*e(59.8,60.01),up:.87*u,pitch:.17-.505*u},-.18-.43*u,-.112,2.89)
  boy.g.rotation.z=-.63*u;halos[0].material.opacity*=1-e(60.06,60.47);boy.eyes[0].pupil.visible=t<60.53;halos[1].material.opacity*=1-e(60.64,60.99)
 }else if(t<62.33){
  stairs();let u=e(61.04,62.33)
  view(-1.135,-.093,3.567+.381*u,2.732-1.622*u,.331-.163*u,-.562+.281*u)
  fire.position.set(-1.6,-1.19,3.39);fire.intensity=6
 }else if(t<65.23){
  let u=e(62.33,65.23)
  shot(0,1.747-.697*u,{fear:.81+.19*u,talk:say,up:-.51,yaw:-.337+.356*u,pitch:.145,tilt:.16*sin(t*7)*(1-u)},-.285+.34*u,-.093,2.583+.315*u)
  bracelet(.086,-.68,2.147+.162*u,.864);gripTo(boy,1,V(.731,-.236,1.698))
 }else if(t<68.34){
  let u=e(65.23,66.69),v=e(66.69,68.34)
  show(2,.79,1.37-.39*u,0,{grin:.91-.591*u,yaw:-.51,up:.42-.78*u,tilt:.189*u})
  show(1,-.14,0,0,{turn:true,fear:1,talk:say,pitch:-.12-.082*u,up:.57,tilt:.132-.198*v,drop:.03+.75*v})
  raised(ma,0,u,2.86)
  view(.103-.275*u,-.266,2.48+.426*u,2.651-1.247*u-.431*v,.252-.434*u+.173*v,.132)
 }else if(t<70.74){
  stairs()
  let u=e(68.34,70.74)
  show(3,.289,1.432,0,{fear:.78,pitch:.263,yaw:-.22})
  raised(priest,0,.94,1.61);raised(priest,1,.92,1.63)
  show(0,-.092,-1.822+2.368*u,-.857+.857*u,{turn:true,run:true,fear:1},.738)
  boy.g.rotation.z=PI-.084
  bracelet(...boy.body.localToWorld(V(.654,-.485,1.868+.216*wave)).toArray(),.744)
  band.rotation.z=PI;gripTo(boy,1,V(.631,.025,1.616))
  view(.076,-.636+1.304*u,.893+1.075*u,3.725-1.572*u,.538-.37*u,.227-.167*u)
 }else if(t<79.62){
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
 }else if(t<86.03){
  let u=e(81.98,84.9)
  film.clock=79.125
  shot(1,1.216-.69*u,{fear:1,pitch:-.152,up:.659,drop:.59,tilt:-.113},-.414+.214*u,.163,2.878-.112*u,-.08-.115*u)
  raised(ma,0,.91,2.86)
  fire.position.set(-1.31,-1.98,2.569)
 }else if(t<87.52){
  let u=e(86.04,87.31)
  shot(0,1.237-.414*u,{fear:1,gaze:-.84+1.72*e(86.09,86.38),yaw:-.316+.668*u,pitch:.189,up:-.55},-.183+.41*u,-.07)
 }else if(t<88.42){
  let u=e(87.52,88.42)
  shot(2,.814-.22*u,{grin:.82,talk:.42*(1+sin(t*26)),tilt:-.125},.207-.378*u,-.06,2.813-.124*u)
  fire.color.set(0xff5421)
 }else if(t<91.4){
  let u=e(88.42,90.83)
  show(2,0,0,0,{grin:.772,tilt:.061,yaw:-.088-.148*u})
  let pt=chief.h.localToWorld(V(.405,-.07,-.093))
  view(pt.x-.483*(1-u),pt.y-.241*(1-u),pt.z+.104*(1-u),1.47-1.087*u,.137+.68*u,.066)
  fire.position.set(1.28,-1.23,3.11);fire.intensity=2.76
 }else if(t<93.89){
  let u=e(91.4,93.89)
  shot(2,1.074+.454*u,{grin:.87,gaze:-.99*e(91.45,91.86),pitch:.239*u,yaw:-.657*u,up:-.71*u,tilt:.165*u},.238-.484*u,-.094,2.962-.245*u)
  fire.color.set(0xff6336)
 }else if(t<99){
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
 }else{
  // The boy, and the only thing left in his hand.
  const u=e(99,102.4);night.visible=false;inside.visible=true
  const a=show(0,0,0,0,{turn:true,fear:1,up:.02,yaw:.05*(1-u),pitch:-.02,blink:0})
  bracelet(.16,-1.02,2.05+.12*u,.86);gripTo(boy,1,V(.72,-.36,1.7))
  view(.03,-.5,2.74+.12*u,1.72-.62*u,-.12+.12*u,.01);fire.color.set(0xff6a3b);fire.position.set(.6,-1.9,2.6);fire.intensity=2.4+2*beat;key.intensity=1.5
 }
}
export const shots={}
for(let n=1;n<ORIGINAL.length;n++)shots[n]=({raw,say})=>past(ORIGINAL[n-1]+raw*(ORIGINAL[n]-ORIGINAL[n-1]),say)
export function cover(){
 begin(4,false);roti.visible=false
 show(1,-.641,.486,.476,{turn:true,fear:.98,yaw:.233,up:-.617,gaze:.801,tilt:-.091,drop:.693})
 show(3,.638,.502,.476,{fear:.9,yaw:-.279,gaze:-.832,up:-.58,tilt:.065})
 show(0,0,-.689,-.83,{turn:true,fear:1,pitch:-.044,up:.121},1.064)
 bracelet(-.211,-1.369,1.544,1.32)
 gripTo(boy,1,V(.554,-.317,1.54))
 at(glyph,0,.044,4.806);glyph.scale.setScalar(.94)
 fire.position.set(.261,-2.54,2.534);fire.intensity=5.7
 rim.color.set(0xffa85b);rim.intensity=4.87
 view(0,-.41,2.47,2.3,0,.02)
}
