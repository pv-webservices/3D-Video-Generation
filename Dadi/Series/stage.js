// The stage every part shares: renderer, light, people and camera. The lens, grade and light rig are Chhutki's.
import * as T from 'three'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin} from '/Chhutki/forms.js'
import {light,halo} from '/Chhutki/light.js'
import {grade} from '/Chhutki/grade.js'
import {tone,gloom,shade} from './shade.js'
import {faces} from './portrait.js'
import {dadi,chhotu,lurker,wetHand,leg,sandal} from './cast.js'
export {T,G,M,O,L,S,F,V,PI,cos,sin,grid,halo}
export const part=new URLSearchParams(location.search).get('part')
export const clock=await (await fetch('/Dadi/Part'+part+'/work/film.json')).json()
export const scene=new T.Scene(),cam=new T.PerspectiveCamera(36,9/16,.02,120)
cam.up.set(0,0,1);scene.fog=new T.FogExp2(0x1b2450,.05)
const r=new T.WebGLRenderer({preserveDrawingBuffer:true})
r.setSize(720,1280);document.body.append(r.domElement);r.domElement.style.height='100vh';r.domElement.style.width='auto'
const post=grade(r,scene,true)
export const {sky,key,rim,fire}=light(scene,r)
export const sets=[]
export function set(name,parent=scene){const g=G(parent,name);sets.push(g);return g}
export const box=(g,x,y,z,a,b,d,c)=>M(g,new T.BoxGeometry(a,b,d),c,[x,y,z])
export const people={dadi:dadi(scene),chhotu:chhotu(scene)}
export const kesar={face:lurker(set('her face')),left:wetHand(set('left hand'),-1),right:wetHand(set('right hand'),1)}
export const shin=leg(scene);sets.push(shin)
/** Her sandal, worn back to front, and its partner. */
export const worn=G(shin.foot,'worn');{const s=sandal(worn,'kesar');s.rotation.z=PI;s.position.set(.055,0,-.0015)}
export const partner=set('partner');sandal(partner,'kesar')
export const loose=set('loose sandal');sandal(loose,'kesar').rotation.z=PI
let time=0,held=[]
export const now=()=>time
export const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x),lerp=(a,b,k)=>a+(b-a)*k,bump=(t,w)=>Math.exp(-(((time-t)/w)**2))
/** Progress of the clock from a to b, eased. */
export const during=(a,b)=>ease((time-a)/(b-a))
const skies=new Map()
function backdrop(stops){
 const id=stops.join();if(skies.has(id))return skies.get(id)
 const c=document.createElement('canvas');c.width=4;c.height=512;const x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,512);stops.forEach((s,i)=>g.addColorStop(i/(stops.length-1),s));x.fillStyle=g;x.fillRect(0,0,4,512)
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;skies.set(id,t);return t
}
/** tint of all lit surfaces, sky from top to bottom, lantern strength and place, fog colour and density. */
const MOODS={
 roof:{tint:[.8,.8,.98],sky:['#0c1434','#1a2a62','#3c4a8c','#5b4d7c'],lamp:3.2,at:[-.95,-.6,1.5],fog:0x27336a,thick:.045},
 bed:{tint:[.86,.82,.95],sky:['#0b1026','#0b1026'],lamp:2.7,at:[-.8,-.9,1.8],fog:0x151c3d,thick:.02},
 cold:{tint:[.55,.66,1],sky:['#060a1c','#101a40','#0a1029'],lamp:.5,at:[-.9,-.8,.7],fog:0x0c1434,thick:.13},
 under:{tint:[.42,.55,.86],sky:['#03050d','#070c1e','#04060f'],lamp:.12,at:[0,-1,.5],fog:0x050918,thick:.3},
 /** What he hears with his eyes shut: cold, close to a silhouette. */
 heard:{tint:[.42,.53,.98],sky:['#050818','#0d1a44','#1b2c62','#141c40'],lamp:.35,at:[-.95,-.6,1.5],fog:0x0e1840,thick:.07},
 pond:{tint:[.55,.68,1],sky:['#081030','#16285e','#27427c','#16285e','#081030'],lamp:.1,at:[0,-1,2],fog:0x1a2d63,thick:.05},
 dawn:{tint:[1.02,.9,.88],sky:['#31508f','#8c78b4','#f29a77','#ffcf8f'],lamp:1.1,at:[-.95,-.6,1.5],fog:0xc98c93,thick:.03},
 morning:{tint:[1.03,.95,.88],sky:['#6b5a7c','#6b5a7c'],lamp:1.5,at:[-.9,-.9,1.8],fog:0xb58a83,thick:.01},
 day:{tint:[1.06,1.02,.95],sky:['#6fa8cf','#a9cdd9','#e6dfc2'],lamp:.2,at:[-.95,-.6,1.5],fog:0xb9d2cf,thick:.05},
 room:{tint:[.84,.77,.88],sky:['#0a0c1c','#0a0c1c'],lamp:2.9,at:[-.92,.75,1.45],fog:0x15152f,thick:.06},
 photo:{tint:[1.05,.98,.86],sky:['#2b1d12','#2b1d12'],lamp:.5,at:[0,-2,1.8],fog:0x5a4128,thick:.004},
 /** The new moon: no lamp and no moon, only stars. */
 newmoon:{tint:[.66,.74,1.04],sky:['#050a1e','#0e1a48','#22336e','#2c2f62'],lamp:.22,at:[-.95,-.6,1.5],fog:0x18265c,thick:.05},
 /** Forty years ago: dust and late sun, then torches. */
 past:{tint:[1.04,.9,.74],sky:['#a8754a','#d9a468','#f3d59a'],lamp:.9,at:[-.95,-.9,1.7],fog:0xd3a46c,thick:.07},
 torch:{tint:[.86,.58,.52],sky:['#10070f','#2a0f1a','#63261c'],lamp:3.2,at:[.1,-.7,1.9],fog:0x2c1018,thick:.05},
 above:{tint:[.72,.76,1.06],sky:['#0a1431','#0a1431'],lamp:.4,at:[0,0,2],fog:0x17265a,thick:.03}
}
export function mood(name,{dark=0,from=0,to=1,dim=1}={}){
 const m=MOODS[name];tone.value.setRGB(...m.tint.map(v=>v*dim),T.LinearSRGBColorSpace);gloom.value.set(from,to,dark)
 // Painted faces are unlit, so they take the same tint here.
 for(const f of faces)f.color.setRGB(...m.tint.map(v=>Math.min(1,.12+.9*v)*dim),T.LinearSRGBColorSpace)
 scene.background=backdrop(m.sky);fire.intensity=m.lamp+.14*sin(time*23)+.1*sin(time*37);fire.position.set(...m.at)
 key.color.set(['bed','roof','dawn','morning','day','room','photo','past','torch'].includes(name)?0xffc692:0x9cbcff);key.intensity=name==='under'?.8:2;sky.intensity=1.15;scene.fog.color.set(m.fog);scene.fog.density=m.thick
}
export const flames=[]
export function reset(t){
 time=t;for(const g of held)g.visible=false;held=[]
 for(const p of Object.values(people)){p.root.visible=false;p.head.position.x=0}
 for(const g of sets)g.visible=false
 worn.visible=false;flames.forEach((f,i)=>{f.scale.set(1,1,1+.13*sin(t*26+2*i));f.rotation.y=.1*sin(t*31+2*i)})
}
export const show=(g,x=0,y=0,z=0)=>{g.visible=true;g.position.set(x,y,z);return g}
/** Put someone on stage. arms picks a pose; lying drops the small sway of a standing person. */
export function act(id,p={},x=0,y=0,{arms,turn=0,lean=0,tip=0,size=1,z=0,lying=false}={}){
 const a=people[id];a.root.visible=true;a.root.position.set(x,y,z);a.root.scale.setScalar(size);a.root.rotation.set(lean,tip,turn,'ZXY')
 if(arms){const g=a.poses[arms];g.visible=true;held.push(g)}
 const k=lying?.25:1,breath=sin((lying?1.9:3.1)*time)
 a.g.scale.set(1,1+.012*breath,1);a.g.position.z=lying?0:.004*breath
 a.head.rotation.set((p.pitch||0)+.013*k*sin(3.7*time)+.02*(p.say||0),(p.tilt||0)+.013*k*sin(2.6*time),(p.yaw||0)+.016*k*cos(3.9*time),'ZXY')
 a.paint(time,{blink:Math.pow(Math.max(0,cos(1.83*time+1.1*id.length)),145),...p,look:(p.look||0)+(p.blink===1?0:.03*sin(17*time))});return a
}
const shake=()=>(clock.hits||[]).reduce((v,[a,g])=>v+(time<a||time>a+.8?0:g*Math.exp(-7*(time-a))*cos(41*(time-a))),0)
/** Frame width in metres, then the point to look at, the angle round it, the height angle, the roll and the background blur. */
export function view(w,x=0,y=-.112,z=1.51,az=0,el=0,roll=0,blur=null){
 const d=w/.3655,j=shake()*.0045
 cam.position.set(x+sin(az)*cos(el)*d,y-cos(az)*cos(el)*d,z+sin(el)*d);cam.lookAt(x,y,z);cam.rotateZ(roll);cam.translateX(j*d*.7);cam.translateY(j*d)
 post(cam,d,blur??(d>3?2.4:5.6));return r.domElement.toDataURL('image/jpeg',.956)
}
export function play(shot){
 shade(scene)
 window.duration=clock.total;window.draw=t=>{t=Math.min(Math.max(0,t),clock.total-1e-3);reset(t);return shot(t,clock.lips[Math.round(t*24)]||0)}
 draw(0)
}
