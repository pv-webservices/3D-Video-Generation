import {scene,start,render,boy,ma,ghost,gag,shh,room,kitchen,night,yard,doors,gate,lantern,vessel,ripples,photo,hands,spill,pieces} from './stage.js'
import {glint,band} from './stage.js'
const json=async f=>(await fetch('work/'+f+'.json')).json()
const cues=window.cues=await json('cues'),lips=await json('lips').catch(()=>[])
const {PI,sin,cos,exp,abs}=Math
const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x)
const pulse=(x,r)=>x>=0?exp(-r*x):0
function cast(a,x,y,p,t,z=0){
 a.g.visible=true;a.g.position.set(x,y,z);a.pose(t,p)
}
window.draw=sec=>{
 let t=sec<0?7.54:Math.min(sec,cues.total-.001),n=cues.starts.findIndex(v=>v>t),s=t-cues.starts[n-1],d=cues.starts[n]-cues.starts[n-1],u=s/d
 let f=(a,b)=>ease((u-a)/(b-a)),e=(a,b)=>ease((s-a)/(b-a)),say=lips[Math.round(t*24)]??.18
 const B=(p={},x=0,y=0)=>cast(boy,x,y,{fear:.93,look:.08*sin(6*t),up:.08,say:.145,blink:e(.42,.49)-e(.53,.625),...p},t)
 const W=(p={},x=0,y=0)=>cast(ghost,x,y,{grin:.67,tilt:.02*sin(t*2.26),...p},t)
 const A=(p={},x=0,y=0)=>cast(ma,x,y,{fear:.84,look:-.41,up:.08,tilt:-.047,...p},t)
 let pull=1-ease(u),v=render;glint(0)
 if(n<=3){
  let snap=e(1.8,2.32),impact=pulse(s-2.06,7)
  start(t,yard,n===3?impact*4:0)
  W({hairOpen:n===3?snap:.135-.11*e(.4,1.36),step:n===2?s*4.59:0,grin:n===3?.16+.81*e(2.23,3.42):.6,tilt:n===3?-.21+.35*snap:0})
  glint(n===1?1:n===3?(1-snap)*e(.96,1.3):0)
  if(n===1)return v(0,-.055,1.035+.15*u,1.404-.39*u,.06-.09*u,.016,-.037)
  if(n===2)return v(0,.018,.16+.026*u,.604-.034*u,-.712+.098*u,.171)
  if(sec<0)return v(0,-.137,1.526,.588,.078,.021,-.062)
  return v(.011*sin(44*s)*impact,-.135,1.54+.106*snap,.674-.179*u-.156*snap,.121*pull,.034,-.034*impact)
 }
 if(n===4){
  start(t,yard);let y=.64-.89*u
  B({fear:.13,look:-.43+.78*f(.41,.76),step:s*5.45,yaw:.14*f(.5,.99)},0,y)
  lantern.visible=true;lantern.rotation.x=.15*cos(5.45*s)
  return v(0,y-.04,.994+.26*u,1.25-.41*u,-.16+.13*u,.04)
 }
 if(n<=10){
  start(t,kitchen,n===7?2.5*pulse(s-.14,8):0)
  let open=n===5?0:n===6?.206*f(.24,.84):n===7?.21+.79*e(.02,.41):n===8?.027:1
  W({hairOpen:open,tilt:n===6?-.494*f(.2,.7):n===7?-.494+.54*e(0,.54):n===10?.133+.247*f(.31,.58):-.064,grin:n===9?.18+.8*f(.25,.79):.45+.07*sin(t*4),say:n===7||n===10?say:n===9?.5*f(.41,.88):0})
  glint(n===6?f(.33,.58):n===7?1-e(.02,.24):n===8?1:0)
  if(n===5)return v(0,-.04,1.017+.26*u,1.24-.365*u,-.27+.21*u,.041)
  if(n===6)return v(-.026,-.14,1.539+.059*u,.656-.196*u,.094-.11*u,.015,-.04*u)
  if(n===7)return v(0,-.152,1.608,.443-.06*u,-.11+.11*u,.02)
  if(n===8)return v(0,-.19,1.643,.322-.053*u,.02+.076*u,-.026)
  if(n===9)return v(0,-.17,1.526+.091*f(.34,.83),.265+.14*f(.34,.83),-.187+.2*u,-.055)
  return v(.024,-.146,1.599,.458-.077*u,-.116+.175*u,.04,.037)
 }
 if(n===11||n===12&&s<1.51){
  if(n===11){
   start(t,yard);B({say,look:-.58+.61*f(.26,.4),pitch:.034*cos(t*9),tilt:.03*sin(t*18)})
   return v(0,-.1,1.556,.527-.059*u,.083,-.026)
  }
  start(t,vessel);let a=sin(t*31);vessel.position.set(.008*a,0,.008*cos(t*23))
  ripples.forEach((o,i)=>{o.scale.setScalar(.13+.81*((s*1.65+i/3)%1))})
  return v(0,0,1.177,.535-.104*s,.107,.78+.1*s,.026*a)
 }
 if(n===12){start(t,kitchen);W({say,grin:.72,tilt:-.26+.275*f(.5,.9)});return v(0,-.143,1.59,.536-.112*u,.059,.02)}
 if(n<=15){
  let phase=(t-35.45)*4.86+.025,walk=.391-.455*(t-35.45)
  let snap=[36.1,36.75,37.4,38.04,38.69,39.34,40,40.65,41.3,41.95,42.6,43.25].reduce((a,b)=>a+pulse(t-b,11)*cos(33*(t-b)),0)
  start(t,kitchen,.85*Math.max(0,snap));W({step:phase,tilt:.135*sin(phase*.5)+.207*snap+(n===15?.326*f(.3,.85):0),grin:.52+.39*f(.26,.9),say:n===15?.48*f(.46,.94):0},0,walk)
  if(n===13)return v(0,walk,1.028+.228*u,1.371-.521*u,.169-.203*u,.012)
  if(n===13&&u>.759){
   ghost.g.visible=false;kitchen.visible=false;yard.visible=true
   B({up:-.84*f(.76,.88),pitch:.26*f(.79,.97),look:-.27,say:.38},0,.095*f(.76,.95))
   return v(0,-.113,1.589,.456+.086*f(.76,.94),-.194,.036)
  }
  if(n===14)return v(0,walk+.046,.166,.656-.04*u,.704-.107*u,.136,.016*snap)
  return v(0,walk-.146,1.531+.083*u,.584-.229*u,.216-.241*u,-.06,.037*snap-.04)
 }
 if(n===16&&s<1.86){
  start(t,yard);let y=.03-1.7*s
  B({run:1,bend:.19,yaw:-.45*e(.14,.41)+.58*e(.51,.9),blink:0},0,y)
  W({grin:1,tilt:.42},-.456,.51)
  return v(.04,y-.32,1.23+.028*cos(s*19),1.016-.096*s,-.111,.061,.019*sin(s*19))
 }
 if(n<=19||n===21||n===22||n===27){
  start(t,room)
  let duo=n===16||n===27,x=duo?-.34:0
  if(duo||[17,19,21].includes(n))B({say:duo?.19:say,look:n===27?.92*f(.28,.5):.652,yaw:n===27?.361*f(.41,.8):.23,pitch:.051*sin(s*5),tilt:-.023},x,0)
  if(duo||n===18||n===22)A({say:duo?.05:n===18?.55*say:say,look:n===27?-.78:-.545,yaw:-.225,pitch:-.037*sin(s*4),blink:e(1.08,1.16)-e(1.2,1.32)},duo?.34:0,0)
  if(duo)return v(0,0,1.463,1.178-.124*u,.035*sin(t),.034)
  if(n===18){let a=e(0,.47)-e(2.16,2.65);shh.visible=true;shh.position.set(-.022,-.218,-.256-.287*(1-a));shh.rotation.set(.16,PI,.02)}
  let d=n===18||n===22?-1:1
  return v(.034*d,-.125,1.579,.547-.105*u,-.117*d+.041*u,.026)
 }
 if(n===20){
  if(s<3.38){start(t,photo);return v(.142*e(1,2.9),-.09,.949+.04*u,.953-.45*e(.3,3.38),-.085+.127*u,.015,-.046)}
  start(t,spill,1.5*pulse(s-3.67,5))
  band.visible=s<3.61;band.position.set(0,0,.008+Math.max(0,3.61-s)*1.54);band.rotation.x=.55+Math.max(0,3.61-s)*3.14
  for(let {h,a,x,y,s:k} of pieces){
   h.visible=s>=3.61
   let q=s-3.61-.042*k,b=Math.max(0,q),d=ease(b*2)
   h.position.set(x*(.21+.79*d),y*(.21+.79*d),.006+Math.max(0,-q)*1.14+.148*abs(sin(17*b))*exp(-5*b))
   h.rotation.set(.8*exp(-9*b),0,a+d*3)
  }
  return v(0,0,.026,.557-.135*e(3.4,6),-.21+.071*u,.873,-.072)
 }
 if(n===23){start(t,hands);hands.rotation.y=.03*sin(t*11);hands.position.x=-sin(hands.rotation.y)*1.1;room.visible=true;return v(0,0,1.07,.453-.101*u,.152,.34)}
 if(n===24||n===25){
  start(t,doors);yard.visible=true
  let jolt=[1.928,2.222,2.711].reduce((a,x)=>a+pulse(s-x,15)*sin((s-x)*51),0)
  if(n===25)W({grin:.52,say,tilt:-.19},.035,.352)
  gate.forEach((g,i)=>g.rotation.z=(i?1:-1)*(n===24?jolt*.028:e(0,1.36)*1.13))
  return v(0,n===24?-.08:.19,n===24?1.19+.06*u:1.346+.215*u,n===24?.785-.21*u:.936-.44*u,0,0,.015*jolt)
 }
 if(n===26){
  let step=s>1.03&&s<2.56;start(t,yard,2.3*pulse(s-2.56,5))
  W({say,grin:.12+.82*e(2.44,3.4),tilt:-.11+.205*u})
  if(step)return v(0,.013,.211,.46-.012*s,.641-.162*u,.093)
  return v(0,-.143,1.605,s<1.03?.478-.052*u:.409-.084*e(2.56,3.91),.022,.04)
 }
 start(t,room)
 let a=ease((t-83.29)/.56),j=pulse(t-83.84,9)
 B({blink:0,yaw:.272*(1-a),look:.8-.741*ease((t-84.13)/.32),pitch:-.034*j,up:.035+.14*a,say:.12})
 gag.visible=true;gag.position.set(.046+.449*(1-a),-.203-.045*(1-a),-.111-.086*(1-a));gag.rotation.set(.037,1.49,.005)
 return v(.022,-.128,1.565,.542-.107*ease((t-83.1)/5.65),-.034,.027,.02*j)
}
