import {scene,start,render,boy,ma,ghost,gag,shh,room,kitchen,night,yard,doors,gate,lantern,vessel,ripples,photo,hands,spill,pieces} from './stage.js'
import {glint,band,worktop,bail,attach,bowl,drops} from './stage.js'
const json=async f=>(await fetch('work/'+f+'.json')).json()
const cues=window.cues=await json('cues'),lips=await json(location.search?'castLips':'lips').catch(()=>[])
const {PI,sin,cos,exp,abs}=Math
const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x)
const pulse=(x,r)=>x>=0?exp(-r*x):0
function cast(a,x,y,p,t,z=0){
 a.g.visible=true;a.g.position.set(x,y,z);a.pose(t,p)
}
const otherLips=await json('castLips')
window.different=t=>[7,10,11,12,17,18,19,21,22,23,25,26].includes(cues.starts.findIndex(v=>v>t))&&otherLips[Math.round(t*24)]!==lips[Math.round(t*24)]
window.draw=(sec,alt=false)=>{
 let t=sec<0?7.54:Math.min(sec,cues.total-.001),n=cues.starts.findIndex(v=>v>t),s=t-cues.starts[n-1],d=cues.starts[n]-cues.starts[n-1],u=s/d
 let f=(a,b)=>ease((u-a)/(b-a)),e=(a,b)=>ease((s-a)/(b-a)),say=(alt?otherLips:lips)[Math.round(t*24)]??.18
 const B=(p={},x=0,y=0)=>cast(boy,x,y,{fear:.93,look:.08*sin(6*t),up:.08,say:.24,blink:0,...p},t)
 const W=(p={},x=0,y=0)=>cast(ghost,x,y,{grin:.67,tilt:.02*sin(t*2.26),...p},t)
 const A=(p={},x=0,y=0)=>cast(ma,x,y,{fear:.84,look:-.41,up:.08,tilt:-.047,...p},t)
 let pull=1-ease(u)
 function v(x,y,z,w,az=0,el=0,roll=0){
  return render(x,y,z,w,az,el,roll)
 }
 glint(0)
 if(n<=3){
  let snap=e(1.8,2.32),impact=pulse(s-2.06,7)
  start(t,yard,n===3?impact*4:0)
  W({hairOpen:n===3?snap:.017,step:n===2?s*4.59:0,grin:n===3?.16+.81*e(2.23,3.42):.6,tilt:n===3?-.21+.35*snap:0})
  glint(n===1?1:n===3?(1-snap)*e(.96,1.3):0)
  if(n===1){
   let cut=e(.05,1.25)
   return v(.02,-.09,1.422-.38*cut,.627+.707*cut,-.11+.25*u,.016,-.037)
  }
  if(n===2)return v(0,.018,.16+.026*u,.604-.034*u,-.712+.098*u,.171)
  if(sec<0)return v(0,-.137,1.526,.588,.078,.021,-.062)
  return v(.011*sin(44*s)*impact,-.135,1.504+.096*snap,.658-.16*u-.17*snap,.121*pull,.034,-.034*impact)
 }
 if(n===4){
  start(t,yard);let y=.43-1.33*u
  B({fear:.04+.45*f(.5,.92),look:-.43+.99*f(.32,.49),step:s*5.61,yaw:.27*f(.35,.79),carry:1,say:.025,blink:e(.24,.33)-e(.39,.49)},0,y)
  lantern.visible=true;bail.rotation.set(.39+.13*cos(5.61*s),-.125,.06)
  if(s<.67)return v(-.292,y-.146,.524+.053*u,.47+.032*s,-.37+.28*s,.127)
  return v(.046,y-.04,1.182+.275*u,1.116-.534*u,-.39+.26*u,.015)
 }
 if(n<=10){
  start(t,kitchen,n===6?1.84*pulse(s-1.86,6):0)
  let open=n===5?0:n===6?.016*f(.24,.84):n===7?.016+.984*e(.13,.65):n===8?.023:1
  if(n===5){
   worktop.visible=true;worktop.position.set(-.202,-.106,.848)
   W({hairOpen:0,tilt:-.01},.105,.41)
   B({turn:2.97,yaw:.17,fear:.28},-.398,-.61)
   return v(.016,.09,1.24+.05*u,1.084-.248*u,.084-.155*u,.053)
  }
  if(n===6&&s<.91||n===8&&s<.51||n===10&&s>2.34){
   start(t,yard)
   let a=e(.055,.41)
   B({fear:.32+.68*a,look:.18-.34*e(.19,.24),yaw:-.16*a,up:.33,say:.065+.42*a,tilt:.09*a,lean:.032*a})
   return v(.015,-.127,1.583,.496-.172*a,.124,.01)
  }
  W({hairOpen:open,tilt:n===6?-.347*f(.39,.71):n===7?-.347+.448*e(.14,.78):n===10?.133+.247*f(.31,.58):-.064,grin:n===9?.04+.96*f(.22,.78):n===10?.42+.48*f(.4,.89):.26+.09*sin(t*4),yaw:n===7?.13-.18*u:n===10?-.12+.23*u:0,pitch:n===7?.048*sin(s*4):0,say:n===7||n===10?say:n===9?.5*f(.41,.88):0})
  glint(n===6?f(.56,.65):n===7?1-e(.13,.43):n===8?1:0)
  if(n===5)return v(0,-.04,1.017+.26*u,1.24-.365*u,-.27+.21*u,.041)
  if(n===6)return v(-.026,-.14,1.543+.054*u,.75-.37*u,.094-.11*u,.015,-.04*u)
  if(n===7&&s>1.77){
   B({fear:.93,say:.29,turn:2.59,yaw:.233,pitch:-.02,lean:.064},-.431,-.823-.18*e(1.77,2.77))
   return v(-.091,-.247,1.48,.776-.105*u,.22-.056*u,-.052)
  }
  if(n===7)return v(0,-.152,1.564,.593-.217*u,-.11+.11*u,.02)
  if(n===8)return v(0,-.19,1.605,.39-.162*u,.02+.076*u,-.026)
  if(n===9)return v(0,-.17,1.533+.075*f(.34,.83),.217+.166*f(.34,.83),-.187+.2*u,-.055)
  return v(.024,-.146,1.575,.473-.118*u,-.116+.175*u,.04,.037)
 }
 if(n===11||n===12&&s>=2.395&&s<3.82){
  if(n===11){
   start(t,yard);B({say,look:-.63+.66*f(.26,.37),pitch:.055*cos(t*9)+.061*(1-f(.17,.6)),yaw:.14*sin(t*11)*(1-u),tilt:.026*sin(t*18),lean:-.024*u,blink:e(.36,.42)-e(.49,.57)})
   return v(0,-.1,1.556,.527-.059*u,.083,-.026)
  }
  start(t,vessel);let a=sin(t*31);vessel.position.set(.008*a,0,.008*cos(t*23))
  ripples.forEach((o,i)=>{o.scale.setScalar(.13+.81*((s*1.65+i/3)%1))})
  return v(0,0,1.177,.495-.078*(s-2.395),.107,.78+.1*s,.026*a)
 }
 if(n===12){start(t,kitchen);W({say,grin:.59+.31*e(.27,.72),tilt:-.22+.291*f(.5,.88),pitch:.091*sin(t*14)*(1-e(.62,1.1)),yaw:.19-.23*u});return v(0,-.143,1.59,.536-.112*u,.059,.02)}
 if(n<=15){
  let phase=(t-35.45)*4.86+.025,walk=.391-.455*(t-35.45)
  let snap=[36.1,36.75,37.4,38.04,38.69,39.34,40,40.65,41.3,41.95,42.6,43.25].reduce((a,b)=>a+pulse(t-b,11)*cos(33*(t-b)),0)
  start(t,kitchen,.85*Math.max(0,snap));W({step:phase,tilt:.135*sin(phase*.5)+.207*snap+(n===15?.39*f(.39,.78):0),grin:.52+.39*f(.26,.9),say:n===15?.48*f(.46,.94):0},0,walk)
  if(n===13&&u<.739)return v(0,walk,.987,1.295-.101*u,-.679+.214*u,.047)
  if(n===15&&s>3.38){
   start(t,yard);bowl.visible=true
   let q=t-43.13,h=Math.max(0,.91-4.91*q*q),j=Math.max(0,q-.43)
   bowl.position.set(.073*q,0,.127+h+.07*abs(sin(j*29)));bowl.rotation.x=-.34-2.95*q
   for(let [i,o] of drops.entries()){
    let r=.35*Math.max(0,q-.12)
    o.position.set(r*sin(15*i),r*cos(i*19),.115+r*(.45+sin(i*6.7)));o.scale.z=.006+.019*q
   }
   return v(0,0,.21+.61*h,.814-.23*q,-.61,.213)
  }
  if(n===13){
   ghost.g.visible=false;kitchen.visible=false;yard.visible=true
   B({up:-.84*f(.76,.88),pitch:.26*f(.79,.97),look:-.27,say:.38},0,.095*f(.76,.95))
   return v(0,-.113,1.589,.456+.086*f(.76,.94),-.194,.036)
  }
  if(n===15&&s<1.02)return v(.04,walk,1.176,1.155-.289*s,-.515+.23*s,.016,.024)
  if(n===14)return v(0,walk+.046,.166,.656-.04*u,.704-.107*u,.136,.016*snap)
  return v(0,walk-.146,1.516+.081*u,.666-.369*u,.216-.241*u,-.06,.037*snap-.04)
 }
 if(n===16&&s<1.86){
  start(t,yard);let y=.26-2.69*s
  B({run:1,bend:.243,yaw:-.45*e(.14,.41)+.58*e(.51,.9),blink:0},0,y)
  W({grin:1,tilt:.42},-.456,.51)
  return v(.04,y-.32,1.154+.028*cos(s*23.06),1.324-.327*s,-.47+.57*u,.061,.027*sin(s*11.53))
 }
 if(n<=19||n===21||n===22||n===27){
  start(t,room)
  let duo=n===16||n===27,he=[17,19,21].includes(n),moving=n===16?1-e(1.849,2.66):0
  let glance=e(.22,.35),turn=e(.33,.72),loud=e(.21,.52)-e(1,1.19)
  if(duo||he)B({
   say:duo?.23+.085*sin(t*9):say,look:n===27?-.18+1.08*glance:.66-.6*moving,up:-.27,
   yaw:n===27?.46*turn:.26-.21*moving+.094*sin(s*4),turn:.28-.17*moving,
   pitch:.045+.061*sin(5*t)+.07*moving-.053*loud,tilt:-.08*sin(4*s),doubt:n===19?1:.21,
   raise:n===17?.91*(e(.51,.81)-e(2.1,2.74)):n===19||n===21?.79*(e(.27,.78)-f(.65,.98)):0,side:n===17?-1:1,
   fear:n===19?.54+.36*f(.34,.81):n===21?.98-.51*f(.5,.85):.95,
   blink:n===27?0:e(.87,.94)-e(1,1.092),lean:-.025+.044*loud},duo?-.323-.41*moving:0,-moving*.34)
  if(duo||!he)A({
   say:duo?.02:say,look:n===27?-.15-.73*e(.05,.25):n===18?-.67+1.37*e(1.55,1.73):-.68+.44*f(.56,.83),
   yaw:n===27?-.22*turn:n===18?-.32+.55*e(1.64,2.08):-.24-.033*sin(5*t),turn:duo?-.22:-.12,
   pitch:-.074+.044*sin(s*4)+(n===22?.14*f(.4,.89):0),tilt:-.054-.026*cos(s*7),
   fear:n===22?.72-.46*e(.16,1.4):.89,blink:e(.85,.959)-e(1.06,1.18),doubt:-.52},duo?.32:0,.015)
  ma.g.position.z=-.065
  if(duo)return v(-.083*moving,0,1.36+.1*u,1.284-.231*u,.074*sin(t),.034)
  if(n===18){let a=e(.17,.67)-e(1.47,1.98);shh.visible=true;shh.position.set(-.031,-.166,-.22-.34*(1-a));shh.rotation.set(-.096,PI,.02);attach(shh)}
  let d=he?1:-1
  if(n===22&&s>1.07)return v(-.037,-.146,1.532,.309-.026*f(.53,1),.087,.031)
  return v(.038*d,-.109,he?1.52:1.467,.609-.193*u,-.111*d+.112*u,.033)
 }
 if(n===20){
  if(s<4.02){start(t,photo);return v(.216*e(1,3.37),-.09,.91+.046*u,.995-.582*e(.4,3.78),-.085+.127*u,.015,-.046)}
  start(t,spill,1.5*pulse(s-4.74,5))
  band.visible=s<4.74;band.position.set(0,0,.008+.36*(1-e(4.26,4.74)));band.rotation.x=.55+Math.max(0,4.74-s)*3.14
  for(let {h,a,x,y,s:k} of pieces){
   h.visible=s>=4.74
   let q=s-4.74-.042*k,b=Math.max(0,q),d=ease(b*2)
   h.position.set(x*(.21+.79*d),y*(.21+.79*d),.006+Math.max(0,-q)*1.14+.148*abs(sin(17*b))*exp(-5*b))
   h.rotation.set(.8*exp(-9*b),0,a+d*3)
  }
  return v(0,0,.026+.328*(1-e(4.22,4.75)),.38+.11*e(4.74,5.46),-.21+.071*u,.492+.36*e(4.05,5.46),-.072)
 }
 if(n===23){
  start(t,room);let slip=e(1.01,1.14),drift=e(1.2,2.15)
  A({say,pitch:.124-.159*e(.24,.79),look:-.72+1.38*slip,up:-.53+.63*e(.21,.47),yaw:-.26+.34*drift,tilt:.012,doubt:.47,fear:.49+.439*drift})
  return v(-.031+.062*drift,-.128,1.553+.036*u,.489-.208*f(.06,.85),.328-.184*u,.019)
 }
 if(n===24||n===25){
  start(t,doors);yard.visible=true
  if(n===24&&s<1.48){
   start(t,room);let a=e(.19,.41),b=e(.32,.79)
   B({look:.66-.91*a,yaw:.41-.59*b,tilt:.041,say:.187+.21*a},-.32,0)
   A({look:-.72+.85*a,yaw:-.47+.47*b,tilt:-.12},.32,0)
   return v(0,-.07,1.389,1.23-.214*u,.077-.112*u,.015)
  }
  let jolt=[2.205,2.48,2.825].reduce((a,x)=>a+pulse(s-x,15)*sin((s-x)*51),0)
  if(n===25)W({grin:.52,say,tilt:-.16+.21*e(1.91,2.4),pitch:.12-.13*u},.035,.352)
  gate.forEach((g,i)=>g.rotation.z=(i?1:-1)*(n===24?jolt*.028:e(0,1.36)*1.13))
  return v(0,n===24?-.08:.19,n===24?1.19+.06*u:1.336+.215*u,n===24?.785-.21*u:.936-.44*u,0,0,.015*jolt)
 }
 if(n===26){
  let step=s>1.265&&s<2.821;start(t,yard,2.3*pulse(s-2.82,5))
  W({say,grin:.12+.82*e(2.8,3.38),tilt:-.11+.205*u})
  if(step)return v(0,.013,.211,.46-.012*s,.641-.162*u,.093)
  return v(0,-.143,1.574,s<1.28?.478-.052*u:.409-.12*e(2.81,3.95),.022,.04)
 }
 start(t,room)
 let a=ease((t-83.56)/.56),j=pulse(t-84.12,9),shock=ease((t-84.12)/.21)
 B({blink:0,yaw:.32*(1-a),look:.86-.91*ease((t-84.37)/.18)+.73*ease((t-86.34)/.27)-.68*ease((t-87.4)/.215),pitch:-.075*j,up:.075+.29*a,say:.22*(1-a),fear:.63+.36*shock})
 gag.visible=true;gag.position.set(.048+.304*(1-a),-.158-.125*(1-a)-.096*sin(PI*a),-.084-.46*(1-a));gag.rotation.set(.049,1.49,.004)
 A({look:-.86,pitch:.085,tilt:-.061,yaw:-.31,turn:-.19,fear:.97,say:.045,lean:-.039*a},.609,0);ma.g.position.z=-.043;attach(gag)
 if(n===28&&s<1.56){
  return v(.309,-.12,1.427,1.176-.077*s,.079)
 }
 if(n===29&&s>1.98){
  start(t,yard);W({grin:.15+.83*e(2.15,2.67),tilt:.13-.29*e(2.17,2.49)})
  return v(0,-.159,1.57,.429-.16*e(2.16,2.54),0,.023)
 }
 return v(.012,-.143,1.565,.474-.166*ease((t-83.62)/3.87),-.053,.027,.037*j)
}
