import {group,stick,tube,ball,box,bake,prop,along,V,PI,sin,cos,ease,clamp,rand} from './stage.js'
export function boat(f){
 if(f>=592)return [3.44-(f-592)*.05,-6.4,.024*sin(f*.24)]
 // Approach the gable, round the corner and settle against the far eave.
 return [7.4-2.47*clamp((f-332)/76)-4.86*ease((f-448)/68),
  -.82+4.37*ease((f-408)/42),.021*sin(f*.19)]
}
const navy='18334e', orange='ff5422',gold='ffbe38', cream='fff0c9'
function person(pa,medic){
 const skin=medic?'b96847':'db8657',suit=medic?'337f83':navy
 const base=group(pa),body=group(base),head=group(body,[0,-.034,.722]),eyes=[]
 prop(body,'clasp',[0,-.219,.195])
 prop(body,'radio',[.125,-.222,.399])
 for(let i=-2;i<=2;i++)box(body,[.125,-.242,.405+i*.009],[.051,.006,.004],'50627a')
 stick(body,[.149,-.227,.439],[.148,-.209,.539],.006,navy)
 ball(body,[.112,-.242,.367],[.004,.005,.004],'9bf6d6')
 ball(body,[0,0,.31],[.254,.161,.363],suit)
 ball(body,[0,-.07,.341],[.24,.122,.266],medic?suit:orange)
 for(let s of [-1,1]){
  ball(body,[s*.124,-.12,.389],[.097,.085,.244],medic?'52aa99':orange)
  box(body,[s*.123,-.206,.433],[.137,.013,.055],medic?cream:gold)
  box(body,[s*.123,-.208,.31],[.133,.015,.019],navy)
  ball(head,[s*.159,0,0],[.038,.036,.05],skin)
  const eye=group(head,[s*.066,-.144,.013]);eyes.push(eye)
  eye.rotation.z=s*.388
  ball(eye,[0,0,0],[.038,.011,.021],cream)
  ball(eye,[-.004,-.008,.001],[.015,.006,.019],'271b28')
  ball(eye,[-.009,-.014,.008],[.004,.003,.005],'fff8dc')
  tube(eye,[[-.039,0,.003],[-.013,-.011,.021],[.016,-.01,.019],[.042,0,.008]],.004,'26182a',false,[.05,1,1,.16])
  bake(eye)
  tube(head,[[s*.167,-.025,.068],[s*.145,-.072,-.056],[s*.093,-.083,-.147],[0,-.057,-.2]],.01,navy)
  tube(head,[[s*.163,-.035,.018],[s*.183,-.032,.031],[s*.191,-.025,.004],[s*.175,-.028,-.014]],.004,'863734')
  for(let i=0;i<3;i++)stick(head,[s*(.084+i*.008),-.14+.005*i,-.013],[s*(.093+i*.008),-.136+.005*i,-.026],.0017,'a44338')
  for(let z of [.243,.34])tube(body,[[0,-.197,z],[s*.149,-.201,z],[s*.236,-.086,z],[s*.235,.042,z],[s*.13,.136,z]],.014,navy)
  tube(body,[[s*.119,-.197,.469],[s*.117,-.119,.577],[s*.144,-.008,.616],[s*.13,.094,.534]],.027,medic?cream:gold)
  tube(head,[[s*.019,-.164,.041],[s*.061,-.159,.057],[s*.089,-.149,.061],[s*.124,-.118,.052]],.011,'301626',false,[.54,1,.79,.08])
 }
 stick(body,[0,0,.5],[0,0,.68],.094,skin)
 ball(head,[0,0,0],[.168,.16,.209],skin)
 ball(head,[0,-.155,-.025],medic?[.029,.045,.042]:[.024,.033,.033],skin)
 tube(head,[[-.049,-.141,-.079],[0,-.154,-.071],[.049,-.141,-.079]],.006,'73342c')
 ball(head,[0,.044,.066],[.186,.154,.184],'2a2030')
 if(!medic)ball(head,[0,.16,-.06],[.113,.136,.128],'41222b')
 else ball(head,[0,-.054,-.131],[.128,.082,.081],'3b2728')
 ball(head,[0,0,.133],[.205,.204,.152],medic?cream:gold)
 prop(head,'visor',[0,0,.101],medic?cream:gold)
 for(let s of [-1,1]){
  tube(head,[[s*.081,.149,.211],[s*.084,.049,.27],[s*.076,-.088,.259],[s*.072,-.173,.211]],.008,medic?'c6aa94':'d17925')
  for(let i=0;i<3;i++)ball(head,[s*.198,i*.025-.023,.163],[.006,.008,.014],navy)
 }
 box(head,[0,-.204,.183],[.099,.013,.086],medic?cream:navy)
 for(let [w,h] of [[.068,.021],[.021,.068]])box(head,[0,-.213,.184],[w,.013,h],medic?'e1402e':gold)
 for(let s of [-1,1])for(let i=0;i<3;i++)stick(body,[s*.155,-.202,.25+.022*i],[s*(.195-.009*i),-.178,.27+.022*i],.004,'273944')
 box(body,[0,-.18,.195],[.47,.057,.067],navy)
 bake(body);bake(head)
 const arms=[-1,1].map(s=>{
  const upper=group(base),fore=group(base),hand=group(base),thigh=group(base),leg=group(base)
  for(let [g,r,c] of [[upper,.081,suit],[fore,.063,suit],[thigh,.106,navy],[leg,.084,navy]]){
   stick(g,[0,0,-.52],[0,0,.52],r,c)
   ball(g,[0,0,-.46],[r,r,.19],c);ball(g,[0,0,.46],[r,r,.19],c)
   if(g===upper||g===fore){
    for(let j=0;j<3;j++){
     const z=g===upper?.34+j*.059:-.42+j*.067
     tube(g,[[-r,.003,z-.033],[-r*.64,-r*.79,z],[0,-r*1.013,z+.022],[r*.63,-r*.8,z+.052]],.003,medic?'193844':'101c31',false,[.2,1,1,.05])
    }
   }
   if(g===upper)stick(g,[0,0,-.19],[0,0,-.088],r+.003,medic?cream:gold)
   if(g===fore)stick(g,[0,0,.15],[0,0,.32],r+.006,medic?cream:gold)
   if(g===leg)ball(g,[0,.055,.43],[.091,.157,.147],'142539')
   bake(g)
  }
  ball(hand,[0,0,0],[.054,.047,.069],medic?'b5eee4':skin)
  for(let i=-1;i<=2;i++)ball(hand,[.019*i,-.032,-.026],[.014,.034,.047],medic?'a3dfdd':skin)
  ball(hand,[-s*.045,-.028,.022],[.024,.033,.043],medic?'a3dfdd':skin)
  for(let j=-1;j<2;j++)tube(hand,[[.019*j+.01,-.061,-.004],[.019*j+.01,-.064,-.027],[.019*j+.01,-.058,-.05]],.0024,medic?'427387':'9f4137',false,[.09,1,.1])
  bake(hand)
  return (target,seated)=>{
   const sh=body.localToWorld(V(.213*s,0,.46)),el=sh.clone().lerp(target,.47)
   const dir=target.clone().sub(sh),pole=V(s*.22,-.03,-.45)
   pole.applyQuaternion(base.quaternion)
   pole.addScaledVector(dir,-pole.dot(dir)/Math.max(.001,dir.lengthSq())).normalize()
   el.addScaledVector(pole,Math.sqrt(Math.max(.004,.345**2-dir.lengthSq()*.25)))
   const local=p=>base.worldToLocal(p.clone()).toArray()
   along(upper,local(sh),local(el));along(fore,local(el),local(target));hand.position.set(...local(target))
   const hip=[s*.115,0,0],knee=[s*.155,seated?-.33:-.095,seated?-.096:-.42]
   along(thigh,hip,knee);along(leg,knee,[s*.15,seated?-.35:0,seated?-.4:-.815])
  }
 })
 return {base,pose(pos,angle,lean,targets,seated,f){
  base.position.set(...pos);base.rotation.z=angle;body.rotation.x=lean;const phase=(f-332)*PI/12,row=f<408
  body.rotation.z=row?.13*cos(phase):.03*sin(f*.126)
  head.rotation.x=medic?-.081+.12*cos(f*.14):row?-.066+.106*sin(phase):-.13
  head.rotation.z=medic?.117+.078*sin(f*.18):row?.109*cos(phase)+.155:.04
  for(const eye of eyes)eye.scale.z=.06+.94*Math.min(...[356,379,441,505,573,644,691].map(b=>ease(Math.abs(b-f)/2)))
  arms.forEach((arm,i)=>arm(targets[i],seated))
 }}
}
function dinghy(tow){
 let g=group()
 prop(g,'keel',[0,0,.088])
 for(let i=0;i<15;i++)prop(g,'plank',[(i-7)*.25,0,.202])
 function ring(r,z,w,c){
  let pts=[],pow=a=>Math.sign(a)*Math.abs(a)**.42
  for(let i=0;i<60;i++){
   let a=2*PI*i/60
   pts.push([(2.11+r)*pow(cos(a)),(1.29+r)*pow(sin(a)),z])
  }
  tube(g,pts,w,c,true)
 }
 ring(0,.23,.239,tow?navy:orange);ring(.23,.247,.031,tow?gold:navy)
 ring(.062,.461,.018,cream)
 for(let s of [-1,1])for(let j=-1;j<=1;j++){
  tube(g,[[1.3*j-.12,s*1.41,.42],[1.3*j,s*1.446,.506],[1.3*j+.12,s*1.41,.42]],.026,navy)
 }
 for(let s of [-1,1]){
  prop(g,'cleat',[s*2.09,0,.47]).rotation.z=PI/2
  for(let j=-1;j<=1;j+=2){
   tube(g,[[0,s*1.45,.48],[j*.66,s*1.516,.384],[j*1.31,s*1.45,.47]],.014,cream)
   for(let k=0;k<3;k++)box(g,[j*(.76+.119*k),s*1.519,.307],[.063,.018,.082],cream).rotation.y=-j*.41
  }
 }
 if(tow){
  box(g,[.33,-.19,.418],[.52,1.11,.366],navy)
  box(g,[.33,-.19,.613],[.56,1.16,.078],cream)
  prop(g,'motor',[2.21,0,.41])
  box(g,[-.71,0,.555],[.68,1.32,.68],'f5e7ba')
  box(g,[-.87,0,1.02],[.083,1.33,.383],'648fa3').rotation.y=.27
  prop(g,'buoy',[-.69,-.693,.6]).rotation.x=PI/2
 }
 return bake(g)
}
export function rescue(h){
 const raft=dinghy(false),lead=dinghy(true)
 const seat=group(raft);box(seat,[0,-.67,.49],[.55,.96,.11],'684332');bake(seat)
 const boatwoman=person(undefined,false),vet=person(undefined,true)
 const paddle=group()
 stick(paddle,[0,0,-1.53],[0,0,0],.024,'93572c')
 stick(paddle,[-.082,0,0],[.082,0,0],.028,navy)
 const blade=prop(paddle,'paddle',[0,0,-1.44]);blade.rotation.set(-PI/2,0,PI/2,'ZYX')
 for(let z of [-.55,-1.2,-1.41])stick(paddle,[0,0,z],[0,0,z+.058],.027,navy)
 bake(paddle)
 const splash=group(),arcs=[]
 for(let i=0;i<32;i++){
  const spray=group(splash)
  ball(spray,[0,0,0],[.013,.011,.029],i%3?'dcfcff':'7cd1e0')
  arcs.push([bake(spray),rand()*PI*2,.17+.36*rand(),rand()])
 }
 const ropes=group()
 for(let s of [-1,1]){
  tube(ropes,[[-2,s*.87,.35],[-3,s*.68,.26],[-4.21,s*.36,.39]],.033,cream)
  for(let j=0;j<50;j++)ball(ropes,[rand()*3-3,s*(1.37+rand()*.39),.018],[rand()*.165,.042,.035],'e1f0e7',true)
 }
 bake(ropes)
 return f=>{
  let tow=f>=592,active=f>=332&&f<760
  raft.visible=boatwoman.base.visible=active
  lead.visible=ropes.visible=tow&&active;seat.visible=!tow
  vet.base.visible=f>=408&&active;paddle.visible=splash.visible=f>=332&&f<408
  if(!active)return
  const [x,y,z]=boat(f),t=(f-332)*PI/12
  raft.position.set(x,y,z);raft.scale.y=tow?1:.787
  if(!tow){
   // Pull the submerged blade aft. Feather the return above the surface.
   paddle.position.set(x-.612+.103*cos(t),y-.811-.045*sin(t),z+1.113-.063*sin(t))
   paddle.rotation.set(-.882-.171*sin(t),-.272*cos(t),.22*Math.max(0,sin(t)),'ZYX')
   const stroke=(f-390+72)%24
   splash.position.set(boat(f-stroke)[0]-1.07+.035*stroke,y-2.083,.016)
   for(let [drop,a,r,lag] of arcs){
    const age=(stroke-lag*4)/11
    drop.visible=age>=0&&age<1
    drop.position.set(cos(a)*r*age+.17*age,sin(a)*r*age,1.93*r*age*(1-age))
    drop.rotation.y=cos(a)*(.4+age*1.6)
   }
   const grip=f<408?[paddle.localToWorld(V(0,0,-.39)),paddle.localToWorld(V(0,0,0))]:
    [V(x-.35,y-1,.68),V(x-.35,y-.54,.68)]
   boatwoman.pose([x-.02,y-.69,z+.61],-1.42+.85*ease((f-460)/46),f<408?.162-.152*cos(t):.16+.027*sin(f*.135),grip,true,f)
  }else{
   lead.position.set(x-6.38,y,-z);ropes.position.set(x,y,z*.41)
   boatwoman.pose([x-6.05,y-.19,.76-z],-PI/2,.12,[V(x-6.76,y-.39,1-z),V(x-6.76,y+.08,1-z)],true,f)
  }
  if(f>=408){
   const a=ease((f-408)/35)
   let targets=[-1,1].map(s=>{
    if(tow){
     // Keep the lower hand under the jaw while the other checks the muzzle.
     const check=s<0?ease((f-633)/15)*(1-ease((f-666)/16)):0
     return h.Head.localToWorld(V(.19+.205*check,s*(.143-.01*check),-.135-.164*check))
    }
    return V(1.82,s*.2,1.35).lerp(h.Head.localToWorld(V(.28,.146*s,-.207)),a)
   })
   if(tow)vet.pose([x+1.65,y+.025,z+.66],-2.53,.622+.132*ease((f-632)/21)*(1-ease((f-660)/22)),targets,true,f)
   else vet.pose([2.04,.028,1.276],-1.59,.1+.12*a+.24*ease((f-535)/56)+.019*sin(f*.25),targets,false,f)
  }
 }
}
