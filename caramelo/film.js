import {lens} from './lens.js'
import * as T from 'three'
import {V,PI,clamp,ease,cos,sin,key,scene,camera,horse,light,load,uniforms} from './stage.js'
import {boat,rescue} from './rescue.js'
import {neighborhood,breach,recovery} from './locations.js'
const pitchKeys=[[0,-2,1],[22,5,1],[44,12,5],[65,-3,-1],[81,2,-3],[148,8,1],[202,2,3],[245,1,1],[255,6,8],[266,10,6],[272,-5,-8],[278,-1,1],[294,10,6],[323,-4,-4],[372,4,1],[405,1,1],[435,9,0],[470,7,-2],[513,7,0],[560,18,5],[591,32,7],[592,3,0],[759,3,0],[760,7,-2],[838,3,-1],[882,-4,3],[911,-3,0],[912,-3,-2],[945,1,-3],[964,11,2],[986,5,-1],[1018,-2,0],[1039,1,-2]]
function animate(h,f){
 const root=h.Caramelo,tow=f>=592&&f<760
 root.visible=f<88||f>=210
 if(!root.visible)return
 if(tow){let [x,y,z]=boat(f);root.position.set(x,y-1.06,z+.582)}
 else root.position.set(f<760?0:f<912?52:102,0,f<760?.425:.012)
 root.rotation.x=tow?-PI/2:0
 const [neck,head]=key(f,pitchKeys)
 h.Neck.rotation.y=neck*PI/180
 const breath=sin(f/(f<409?5:9))
 h.Head.rotation.y=head*PI/180+.014*breath
 h.Head.rotation.x=.026*sin(f*.116)+.09*ease((f-1000)/32)
 h.fringe.rotation.y=.024*sin(f*.37)+.046*sin(f*.21)+.115*Math.exp(-(((f-274)/5)**2))
 h.Head.rotation.z=key(f,[[0,-.03],[32,-.075],[56,-.21],[78,-.33],[111,0],[262,-.075],[272,-.32],[282,-.21],[296,0],[912,0],[1039,-.13]])[0]
 h.Neck.rotation.z=key(f,[[912,0],[941,-.15],[976,-.18],[1004,-.35],[1039,-.317]])[0]
 const inhale=tow?sin((f-591)*PI/23):breath
 h.Breathing.scale.set(1,1+(tow?.053:.023)*inhale,1+(tow?.044:.018)*inhale)
 h.Breathing.position.y=tow?-.017*inhale:0
 if(tow)h.Neck.rotation.y+=.024*inhale
 h.Tail.rotation.set(tow?0:.169*sin(f/9)+.053*sin(f/4.67),.06*cos(f/12),0)
 h.Halter.visible=f>=456&&f<912
 const [lx,lz]=key(f,[[0,.484,0],[233,.484,0],[245,.5,.004],[249,.574,.001],[253,.562,.046],[259,.454,.083],[264,.464,.012],[267,.463,0],[277,.46,.031],[292,.484,0],[759,.484,0],[760,.394,.042],[764,.441,.059],[770,.51,.001],[778,.51,0],[911,.51,0],[912,.484,0]])
 h.placeHoof(lx-.484,lz,key(f,[[244,0],[250,-.043],[259,.011],[265,0]])[0])
 const fright=ease((f-265)/6)*(1-ease((f-281)/12))
 const [gx,gz]=key(f,[[0,0,0],[43,-.009,-.005],[60,.002,0],[269,.003,-.005],[272,-.012,.002],[282,-.01,0],[286,.001,-.006],[407,0,0],[433,.004,-.003],[538,-.002,.001],[830,-.011,-.002],[849,0,0],[977,0,-.004],[992,-.009,.001],[1039,-.006,.002]])
 let awake=(.92+.21*fright-.86*ease((f-538)/19)+.86*ease((f-815)/16))
 for(let blink of [22,160,199,290,410,473,840,949,1002])awake=Math.min(awake,.07+.93*ease(Math.abs(f-blink)/3))
 for(let s of [-1,1]){
  const twitch=.32*Math.exp(-(((f-(s<0?277:274))/4)**2))+.27*Math.exp(-(((f-987-s*3)/4)**2))
  h['Ear '+s].rotation.set(s*(.14+.097*cos(f*.14)+.29*fright),.16*sin(f/11+s)-twitch,-s*twitch)
  h['Eye '+s].scale.z=awake
  h['Gaze '+s].position.set(gx,0,gz)
  h['Lid '+s].position.z=.004+.014*fright-.016*(1-awake)
  h['Nose '+s].scale.z=1+.085*breath+.17*fright
 }
}
function frameCamera(s,f){
 const x=clamp((f-s.start)/(s.end-s.start-1)),first=s.start===0
 const u=first?.1*x+.9*ease(x):.55*x+.45*ease(x)
 let pos=V(...s.fromPos).lerp(V(...s.toPos),u),aim=V(...s.fromAim).lerp(V(...s.toAim),u)
 if(first){
  const a=(-9+43*u)*PI/180,b=(50-40*u)*PI/180,d=28.65*(5.07/28.65)**u
  const center=V(.079+.269*u,.135*(1-u),1.051+.499*u)
  aim.add(center);pos.add(center).add(V(d*sin(a)*cos(b),-d*cos(a)*cos(b),d*sin(b)))
 }else{
  let diff=V(...s.toPos).sub(V(...s.fromPos))
  pos.addScaledVector(V(-diff.y,diff.x,0),.059*sin(PI*x))
  if(s.tow){const v=V(...boat(f));pos.add(v);aim.add(v)}
 }
 // Brief recoil at the break and hoof slip. Damped lateral arcs between cuts.
 const shock=(start,k)=>f<start?0:k*Math.exp(-(f-start)*.148)
 const impact=shock(118,.21)+shock(147,.09)+shock(248,.019)+shock(270,.023)
 pos.add(V(impact*cos(f*1.83),0,impact*sin(f*1.21)))
 if(!first){
  const pivot=pos.clone().sub(aim),arc=sin(PI*x)
  const close=[266,358,382,456,536,816,971].includes(s.start)
  pivot.applyAxisAngle(V(0,0,1),arc*(close?.075:.029))
  pivot.multiplyScalar(1-arc*(close?.083:.024))
  pos.copy(aim).add(pivot)
 }
 camera.position.copy(pos)
 camera.lookAt(aim)
 camera.rotateZ(impact*.066+(s.start===266?.048:s.start===140?-.034:0)*sin(PI*x))
 camera.fov=360/PI*Math.atan(18/s.lens)
 camera.updateProjectionMatrix()
 return aim
}
export async function createFilm(canvas,width=360){
 const renderer=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'})
 renderer.setSize(width,width*16/9,false)
 const paint=lens(renderer,scene,camera,uniforms)
 await load()
 const h=await horse(),updates=[neighborhood(),breach(),recovery(),rescue(h)]
 const shots=await (await fetch('./shots.json')).json()
 function draw(frame,list=shots){
  const f=clamp(frame/1039)*1039
  const index=list.findIndex(s=>frame<s.end)
  animate(h,frame)
  for(const update of updates)update(frame)
  const aim=frameCamera(list[index],frame)
  light(f);paint(aim,frame)
  return index
 }
 return {shots,draw,renderer}
}
