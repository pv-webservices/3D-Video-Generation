// Part 2: अम्मा की रोटी का रहस्य. The staging keeps the first edition's clock and is stretched cue by cue to the new voices.
import {T,V,PI,cos,sin,scene,key,rim,sky,fire,A,boy,ma,priest,things,unit,inside,night,bangle as jew,flame,glyph,swing,rope,tail,tufts,grab,hands,halos,doorstep,bread,bars,baby,pan,stains,bead,clasp,probe,cuff,floor,markings,rosy,glint,film,begin,view,show,ease,at} from './stage.js'
const ORIGINAL=[0,3.7,5.6,9.45,12.65,16.35,19.12,21.2,23.35,27.37,30.12,32.47,35.27,38.28,41.93,45.66,50.42,54.93,57.86,60.72,63.96,67.75,70.98,73.12,76.38,78.27,81.95,84.52,86.86,88.8,91.2,94]
const OUTSIDE=[[0,1.49],[3.7,6.9],[11.05,12.65],[24.34,37.18],[41.93,43.89],[54.93,57.86],[70.98,78.27],[88.8,89.79]]
/** Draw the film at a second of its first edition. */
function stage(t,say=0){
 const outside=OUTSIDE.some(([a,b])=>t>=a&&t<b),e=(a,b)=>ease((t-a)/(b-a)),wave=sin(t*2.6),vib=sin(17*t),dawn=e(64,93)
 film.red=.1+.45*dawn;begin(t,outside,0)
 if(baby.parent!==things){things.add(baby);baby.visible=false}
 floor.visible=grab.visible=tail.visible=true;tail.rotation.set(0,0,0);tail.position.set(0,0,-.83);bread.rotation.set(0,0,0);boy.g.rotation.set(0,0,0)
 sky.intensity=outside?1.45:1.05;key.intensity=outside?1.05:2.26;key.color.set(outside?0x9cbaff:0xffc58a)
 fire.color.set(outside?0xb9dcff:0xff8426);rim.intensity=outside?4.1:2.74;rim.color.set(outside&&t>64?0xff8957:0x87caff)
 fire.intensity=(outside?2.38:4.4)+.28*sin(t*23)+.137*sin(t*41);rosy.material.opacity=outside&&t>64?dawn*.77:0
 halos.forEach((o,j)=>{o.visible=j>=4&&j<6||j>=8;o.material.opacity=.67})
 function face(i,w,opt={},az=0,el=0,z=2.94,x=0){
  let a=show(i,0,0,0,opt);view(x,-.388,z,w,az,el);return a
 }
 function lit(i,v=1){
  for(let j=2*i;j<2*i+2;j++){halos[j].visible=v>0;halos[j].material.opacity=v}
 }
 function offer(opt={},z=2.13){
  show(1,0,0,0,{turn:true,up:.52,pitch:-.09,...opt});lit(1,.45)
  at(bread,0,-.893,z);bread.rotation.x=.39
  for(let j=0;j<2;j++)ma.arms[j](V((2*j-1)*.433,-.923,z-.051),V((2*j-1)*.64,-.137,1.682),1.97)
  for(const palm of ma.palms)palm.visible=false
 }
 function crowd(){
  for(let j=0;j<4;j++){
   film.clock=57+j*.85
   show(j+4,(j%2?1:-1)*(1.54+(j>1?.81:0)),1.45+1.4*(j>1),0,{crawl:true,grin:.66,tilt:.05*j},.77)
  }
  film.clock=t
 }
 function trinket(n,x,y,z,angle){
  let m=at(hands[n],x,y+.069,z-.088);m.rotation.x=-.946; m.rotation.y=.058; m.scale.setScalar(1.21)
  at(jew,x,y+.023,z+.018);jew.rotation.x=.626+.042*sin(3*t);jew.scale.setScalar(.905)
 }
 function bell(){
  const time=t-66.95,snap=84.18,q=Math.min(t,snap)-66.95,dt=Math.max(0,t-snap)
  let force=e(66.94,67.38),sway=sin(PI*q/.93)*force,fade=Math.exp(-dt*2.1)
  at(glyph,-.774,-.668,4.15)
  swing.rotation.y=.107*sin(PI*(time-.11)/.93)*force*fade
  rope.rotation.y=.066*sway*fade-.14*sin(dt*12)*fade
  let release=e(snap,snap+.37)
  tail.position.set(.17*release,0,-.83-Math.min(.91,5.62*dt*dt))
  tail.rotation.y=-.71*release
  for(let tuft of tufts)tuft.scale.setScalar(.005+.37*e(82.06,83.94)+.625*e(84.07,84.26))
  let hand=boy.body.worldToLocal(grab.localToWorld(V(.098,.026,-.034)))
  boy.arms[0](hand,V(-.921+.047*sway,-.397,2.021+.04*sway-.545*release))
  boy.palms[0].visible=false
 }
 function reach(u){
  boy.arms[1](V(.531-.129*u,-.34-.68*u,1.71+.542*u),V(.71,-.361-.16*u,1.549+.329*u),1.28+.77*u)
 }
 function remember(run,transform){
  show(1,0,0,0,transform||{fear:.97,pitch:.124,yaw:-.282+.24*wave,gaze:wave,run})
  at(baby,-.045,-.636,2.01+.037*wave);baby.rotation.y=.357+.044*wave
  ma.body.add(baby)
  let band=ma.body.localToWorld(V(-.424,-.542,1.855));at(cuff,...band.toArray());cuff.rotation.set(1.39,0,.53,'ZXY');cuff.scale.setScalar(.94)
  for(let j=0;j<2;j++)ma.arms[j](V((2*j-1)*.31,-.7,1.821-(2*j-1)*.116),V((2*j-1)*.624,-.204,1.63),2.58)
 }
 if(t<1.49){
  let u=e(0,1.57);offer({tilt:.072},2.04+.232*u)
  view(0,-.86,2.126+.28*u,.889+.647*u,.182-.146*u,.691-.42*u)
  fire.position.set(-.475,-1.66,2.47);fire.color.set(0xffbb6d);fire.intensity=1.47
 }else if(t<3.7){
  let u=e(1.49,3.7)
  face(0,1.43-.551*u,{fear:.44+.55*u,up:-.88+.977*e(2.55,2.9),pitch:.161-.156*u,gaze:.32-.38*u},-.29+.291*u,.023,2.818+.153*u)
 }else if(t<5.6){
  let u=e(3.7,5.62)
  offer({talk:t<5.32?say:0,tilt:.142-.13*u,fear:.62},2.083+.215*u)
  view(0,-.495,2.55+.275*u,1.799-.641*u,.193-.165*u,.189)
 }else if(t<6.9){
  let u=e(5.6,6.91)
  unit.visible=true;at(doorstep);floor.visible=false
  show(0,-.19,1.37-1.3*u,0,{fear:.85,pitch:.18,run:true},.764)
  show(3,.821,1.83-.733*u,0,{fear:.93,yaw:-.46},.856)
  priest.arms[0](V(-.81,-.76,1.846),V(-.746,-.38,1.63),1.64)
  at(glyph,0,1.188,4.403);grab.visible=false
  view(-.13,0,1.253,4.13-1.45*u,-.284+.15*u,.013);fire.color.set(0xffa067);fire.intensity=16
 }else if(t<9.45){
  let u=e(6.92,7.85),v=e(7.5,7.63),x=-.109+.109*u-.048*v,z=1.44+.14*u+.071*v
  let m=at(hands[0],x,-.49,z);m.rotation.x=.243;m.rotation.y=-.192*v
  at(clasp,x+.9*(1-v),-.447,z-.24)
  view(-.025,-.497,1.282+.169*u,.958-.342*e(6.92,9.46),.115-.34*u,.058)
  fire.position.set(.521,-1.85,2.01);fire.intensity=2.66
 }else if(t<11.05){
  let u=e(9.45,11.09)
  face(3,1.563-.56*u,{fear:.97,talk:say,yaw:-.167,up:-.39,tilt:-.124*u},-.07,-.136,2.84+.095*u)
 }else if(t<12.65){
  let u=e(11.05,12.72);offer({fear:.43},2.06);crowd()
  view(0,-.18,1.734+.391*u,4.339-1.652*u,-.17+.193*u,.31-.161*u)
 }else if(t<16.35){
  let u=e(12.65,16.35)
  face(0,1.71-.662*u,{fear:.81,up:.56-.99*e(15.79,16.23),gaze:.74-.74*e(15.78,16.11),talk:t>13.52?say:0,yaw:.31-.17*u,pitch:-.14+.164*u},.148+.061*u,.084,2.752+.16*u)
 }else if(t<18.02){
  let u=e(16.35,18.05)
  trinket(2,0,-.591,1.74,.97+.17*u)
  view(0,-.598,1.701,.725-.233*u,-.253+.455*u,.88)
  fire.position.set(-.628,-1.415,2.11);fire.intensity=1.431
 }else if(t<19.12){
  show(0,-.598,0,0,{talk:say,up:.6,fear:.83,yaw:.58,gaze:1},.911)
  show(3,.67,.161,0,{fear:.83,up:-.58,yaw:-.474,gaze:-1})
  view(.031,-.24,2.59,2.474-.228*e(18,19.13),.283,.043)
 }else if(t<21.2){
  let u=e(19.12,21.21)
  face(3,1.038-.271*u,{fear:1,yaw:-.146+.15*u,up:-.753,drop:.82*u,blink:.86*(e(19.31,19.58)-e(19.59,19.78)),pitch:.033+.068*u},-.191+.156*u,.068,2.996-.187*u,-.127)
 }else if(t<24.34){
  let u=e(21.2,23.4)
  face(3,1.809-.807*u,{fear:1,up:-.72+u,talk:say*.84,yaw:-.305*u,pitch:.203-.27*u},-.56+.339*u,.058,2.525+.409*u);priest.arms[0](V(-.281,-.673,1.961),V(-.741,-.268,1.602),PI-.995)
  at(jew,-.279,-.733,2.041);jew.rotation.x=PI/2-.995;jew.scale.setScalar(.89)
 }else if(t<27.37){
  let u=e(24.34,27.41)
  for(let j=0;j<5;j++){
   film.clock=t+.308*j
   show(4+j,(j%2?1:-1)*Math.ceil(j/2)*1.343,3.13-3.691*u+j*.879,0,{crawl:true,grin:1,tilt:.092*wave},.921)
  }
  view(0,-1.137,1.12+.12*u,3.5-1.5*u,.3-.5*u,.07-.1*u)
  fire.position.set(-1.37,-3.6,1.112);fire.color.set(0xff6124);fire.intensity=10
 }else if(t<30.12){
  let u=e(27.37,30.2);remember(true)
  for(let j=0;j<2;j++)show(4+j,(j?1:-1)*1.481,4.1-1.843*u,0,{crawl:true,grin:.87},.89)
  view(-.145,-.697,2.061+.295*u,3.062-1.419*u,.407-.672*u,.114)
  fire.color.set(0xff9d53);fire.intensity=6
 }else if(t<32.47){
  let u=e(30.12,32.5);remember(false)
  view(-.184,-.697,2.012+.473*u,.952+.634*u,-.198+.347*u,.237-.149*u)
  fire.position.set(-.241,-1.612,2.523);fire.color.set(0xffb158);fire.intensity=1.664
 }else if(t<35.27){
  let u=e(32.47,35.3),v=e(33.7,34.01)
  remember(false,{turn:v>.54,fear:1,tilt:-.161+.213*u,yaw:.32-.31*u,up:-.76+.96*u,talk:.71*sin(PI*u)});view(0,-.401,2.513+.471*u,1.876-1.062*u,-.21+.216*u,-.035)
  show(2,-.716,.945,0,{grin:1,tilt:-.27,yaw:.375})
  fire.color.set(0xff2515);fire.intensity=2+13*v;lit(1,v)
 }else if(t<37.18){
  let u=e(35.27,37.18);at(jew,0,0,.034+.158*(1-e(35.27,35.69)));jew.rotation.x=.25*(1-u)*sin(14*t)
  view(0,0,.09,.619+.924*u,.83-.9*u,.62-.46*u);fire.position.set(.61,-.38,1);fire.intensity=1.7
 }else if(t<38.28){
  face(3,1.227-.209*e(37.18,38.29),{fear:1,talk:say*.64,up:-.6,pitch:.11},-.244,.012)
 }else if(t<39.97){
  let u=e(38.28,40);trinket(0,.024*vib,-.601,1.7+.021*sin(23*t),1.14+.127*wave)
  view(0,-.59,1.64,.786-.254*u,.341-.478*u,.9)
 }else if(t<41.93){
  let u=e(39.96,41.94);face(0,1.399-.662*u,{fear:1,gaze:-.86+.83*e(40.16,40.49),up:-.91+.93*u,pitch:.22-.24*u,talk:.22*u},-.165+.19*u,.044,2.855+.134*u)

 }else if(t<43.89){
  let u=e(41.93,43.91)
  offer({fear:1,tilt:.16-.145*u},1.896)
  view(0,-.404,2.905,1.535-.456*u,-.224+.26*u,.122)
  fire.color.set(0xffaf72);fire.intensity=4
 }else if(t<45.66){
  let u=e(43.89,45.66)
  face(3,1.483-.322*u,{fear:.76,yaw:-.44+.277*u,up:-.24,pitch:.151*u,blink:e(44.58,44.75)-e(44.83,45.02)},-.159,.042,2.858)
 }else if(t<48.02){
  let u=e(45.67,48.03)
  show(1,.167,.33,0,{fear:.63,yaw:-.42*u,up:-.42,pitch:.18})
  show(0,-.549,-.47,0,{gaze:.89,yaw:.584,fear:.42,blink:e(46.19,46.31)-e(46.31,46.46)},.76)
  ma.arms[0](V(-.556,-.921,1.725),V(-.79,-.42,1.767),1.39)
  view(-.289,-.296,2.364,2.216-.421*u,-.22+.087*u,.13)
 }else if(t<50.42){
  let u=e(48.11,50.44)
  show(1,0,.088,0,{fear:.58,yaw:.371-.38*u,up:-.81,pitch:.213*u})
  at(bars,0,-.683,0);bars.children.forEach((b,j)=>b.position.x=(j*2-1)*(.94-.521*u))
  view(0,-.51,2.864,1.613-.497*u,.144-.141*u,.041)
  fire.intensity=3*(1-u)+.57
 }else if(t<54.93){
  let u=e(50.42,54.89)
  at(pan,0,0,.01)
  const land=[52.38,53.32,54.08]
  let j=t<52.72?0:t<53.61?1:2
  let d=t-land[j],fall=Math.max(0,Math.min(1,1+d/.439))
  let [x,y]=stains[j].position.toArray(),z=.185+.543*(1-fall*fall)
  let h=at(hands[1],x+.039,y-.008,1.029+.039*sin(4*t)*(1-fall));h.rotation.x=PI;h.position.x-=.765*e(54.04,54.46)
  at(bead,x,y,z);bead.scale.setScalar(e(land[j]-1.14,land[j]-.42)*(1-e(land[j],land[j]+.039)))
  stains.forEach((spot,k)=>spot.scale.setScalar(.001+e(land[k],land[k]+.24)))
  let tilt=e(50.52,52.81),look=e(53.33,54.94)
  view(-.033+.049*u,-.01,.534-.352*tilt,1.15-.51*tilt+.32*look,-.241+.422*u,.22+.35*tilt+.757*look)
  fire.position.set(-.577,-.663,1.328);fire.intensity=1.924
 }else if(t<57.86){
  let u=e(54.93,57.86)
  show(0,-.386,0,0,{fear:.91,gaze:-.86+1.68*e(55.99,56.37),pitch:.109},.872)
  show(2,.526,.248,0,{grin:.52-.44*u,yaw:-.79+.776*e(56,57.62),tilt:-.141,pitch:.31})
  show(5,-1.193,1.73,0,{grin:.73,yaw:.19})
  view(-.16,-.32,2.689,2.626-.984*u,.248-.483*u,.064)
  fire.color.set(0xf99e59);fire.intensity=3.981
 }else if(t<59.22){
  let u=e(57.85,59.23)
  at(bread,0,0,.041);view(0,0,.128,1.116-.58*u,-.1+.28*u,1.47)
  fire.position.set(-.613,-.926,1.179);fire.intensity=2.12
 }else if(t<63.96){
  let u=e(59.22,61.94),touch=e(60.68,61.74),release=e(62.82,63.84),v=touch-release
  face(0,1.458-.637*u+.081*release,{fear:1,up:-.91+.99*e(59.83,60.57),gaze:-.72+.762*e(60.64,61.2),pitch:.098*(1-u),talk:.271*v},.266-.479*u,.041,2.78+.209*u,-.102*u)
  let p=boy.body.worldToLocal(boy.h.localToWorld(V(-.58+.158*v,-.763+.182*v,-.861+.482*v)))
  boy.arms[0](p,V(-.77,-.416,1.733+.553*v),2.774+.536*v)
  boy.palms[0].visible=false
  at(probe,...boy.body.localToWorld(p).toArray());probe.quaternion.copy(boy.h.getWorldQuaternion(new T.Quaternion()));probe.rotation.y=.041*vib*v
  fire.position.set(.467,-1.69,2.929);fire.intensity=1.95+.463*vib
 }else if(t<66.58){
  let u=e(63.96,65.49)
  face(3,2.15-1.05*u,{talk:t>64.94?say:0,fear:.79+.21*u,up:.84*e(64.08,64.61)-.929*e(65.22,65.56),yaw:-.36+.29*u,pitch:-.231+.277*u},-.293+.224*u,-.093,2.694+.215*u)
  priest.arms[0](V(-.69,-.54,2.44+.51*u),V(-.773,-.215,1.95+.42*u),2.926)
 }else if(t<69.11){
  let u=e(66.59,69.11)
  show(0,0,0,0,{fear:1,up:.61,yaw:-.23,pitch:-.114})
  bell()
  view(-.718,-.659,2.654+.84*u,1.834-.717*u,-.259+.059*u,-.247)
  fire.position.set(-1.661,-1.843,3.149);fire.intensity=4.91
 }else if(t<70.98){
  let u=e(69.11,70.99)
  face(3,1.301-.415*u,{talk:t<70.76?say:0,fear:1,yaw:-.12,tilt:.16-.255*u},-.15,-.021,2.916)
 }else if(t<73.12){
  let u=e(70.98,73.17)
  offer({fear:1,drop:.046+.909*u,tilt:-.096+.151*u},1.913)
  view(-.11,-.413,2.996-.319*u,.954+.121*u,-.24+.189*u,.101)
  fire.color.set(0xff8646);fire.intensity=3.02
 }else if(t<76.38){
  let u=e(73.12,76.39)
  offer({fear:1,talk:say,tilt:.144-.26*u},1.877+.274*u);crowd()
  view(0,-.503,2.153+.577*u,3.618-2.247*u,-.246+.421*u,.29-.168*u)
 }else if(t<78.27){
  let u=e(76.38,78.29)
  offer({fear:1,talk:t<77.96?say:0,tilt:.121*u,drop:.04+.721*u},2.118+.183*u)
  view(-.017,-.514,2.643+.219*u,1.46-.44*u,.04-.162*u,.174)
  fire.color.set(0xffac6d);fire.intensity=4.43
 }else if(t<81.95){
  let u=e(78.27,81.95),v=e(79.45,81.53)
  show(0,0,0,0,{fear:1,gaze:-.922+1.55*e(79.15,79.61),yaw:-.374+.648*v,up:.57-1.02*v,pitch:-.19+.407*v})
  bell();reach(v)
  view(-.452+.48*u,-.597,2.732-.155*u,1.671+1.02*sin(PI*u)-.112*u,.173-.271*u,.088+.265*u)
 }else if(t<83.22){
  let u=e(81.95,83.26)
  show(0,0,0,0,{fear:1,gaze:-1,up:.51,yaw:.15-.594*u,pitch:.073-.24*u});bell();reach(1)
  view(-.253,-.403,2.943,1.403-.201*u,-.185,.052)
 }else if(t<86.86){
  let u=e(83.22,84.08),v=e(84.36,86.67),shake=Math.max(0,t-84.18)
  show(0,0,0,0,{fear:1,up:.22-1.15*v,yaw:-.41+.32*v,gaze:-.53-.228*v,pitch:-.101+.414*v,talk:.37*v})
  boy.body.rotation.y=-.113*e(84.18,84.54)+.089*e(84.54,86.25);bell();reach(1-v)
  const anchor=rope.localToWorld(V(0,0,-.83))
  view(anchor.x+.19*v+.038*sin(shake*73)*Math.exp(-shake*8),-.65,anchor.z-.12-.524*v,.94-.481*u+1.223*v+.151*e(84.18,84.35),.094-.381*v,.014+.17*v)
  fire.position.set(-1.278,-1.897,3.18);fire.intensity=3.68
 }else if(t<88.8){
  let u=e(86.86,88.8)
  face(0,1.427-.455*u,{gaze:.91-1.73*e(87.73,88.06),yaw:.181-.317*u,fear:1,up:-.758+.837*u,pitch:.211-.28*u,talk:.176},-.141+.246*u,.042,2.84+.102*u)
 }else if(t<89.79){
  offer({fear:1,drop:e(88.8,89.81)*.68},2.15)
  view(0,-.452,2.801,1.43-.326*e(88.8,89.8),-.073,.168)
 }else if(t<90.65){
  face(3,1.389-.314*e(89.79,90.65),{up:-.29,fear:1,yaw:-.227},-.11,-.073)
 }else{
  let u=e(90.65,91.97),v=e(91.02,91.39)
  face(0,1.118-.394*u,{fear:1,yaw:.037*(1-u),turn:false},.067-.065*u,.012,2.973+.042*u)
  lit(0,v*(.82+.18*wave))
  for(const q of boy.eyes)q.change=v
  fire.intensity=4.3-3.984*v;key.intensity=2.22-1.81*v

 }
}
export const shots={}
for(let n=1;n<ORIGINAL.length;n++)shots[n]=({raw,say})=>stage(ORIGINAL[n-1]+raw*(ORIGINAL[n]-ORIGINAL[n-1]),say)
/** The boy between the two of them. */
export function cover(){
 film.red=.55;begin(4,true,0);sky.intensity=1.5;key.intensity=1.2;fire.color.set(0xffa050);fire.position.set(0,-2.4,2.2);fire.intensity=5
 show(1,-.66,.45,.1,{turn:true,fear:1,yaw:.16,up:.05,tilt:-.07,drop:.6});show(3,.68,.5,.12,{fear:.85,yaw:-.18,up:.1,tilt:.06})
 show(0,0,-.6,-.75,{fear:1,up:.25,tilt:.02});for(const q of [1])boy.eyes[q].change=1;halos[1].visible=true;halos[1].material.opacity=.8;halos[0].visible=false
 view(0,-.3,2.52,2.45,0,.02)
}
