// Cue 9, frames 768–887: ten years pass in one locked shot. The notch Dashrath is cutting sinks
// into the skyline year by year while he breaks stone on its floor and his rubble heap grows below.
// The year counts from 1960 to 1970. u counts frames from 768.
import * as T from 'three'
import {V} from '../terrain.js'
import {ridgeSet,ramp,plant,soleHeight} from '../stage.js'
import {shapeRidge,cutVolumes,along,stone,AXIS,ACROSS} from '../passage.js'
import {headingOf} from '../walk.js'
import {blow,work,lift} from '../strike.js'
import {tag} from '../pilot/route.js'

export const FIRST=768,LAST=887
// The year steps from 1960 to 1970 between these frames, then holds.
export const YEARS={from:1960,span:10,start:8,end:86}
// The notch floor sinks from just under the crest to below the wall's front edge.
export const LEVEL={top:5.2,bottom:2.4}
// Frames per hammer blow, and where in the blow the cue opens.
const BLOW=17,OFFSET=5
// Where he works on the notch floor, in passage coordinates (t along the cut, w across).
const STAND={t:4.35,w:-.12},ROCK={t:4.92,w:-.05,r:.42}
// His rubble heap on the footing in front of the wall, one more course of stones a year.
const HEAP={t:-.75,w:.85,spread:.55,first:3,perYear:3}
export const SHOT={pos:along(-12,0,3.4),target:along(4,0,3.9),fov:40}

export const yearAt=u=>Math.floor(YEARS.span*ramp(u,YEARS.start,YEARS.end)+1e-9)
export const levelAt=y=>LEVEL.top-(LEVEL.top-LEVEL.bottom)*y/YEARS.span

export async function setup(){
 const set=await ridgeSet()
 const {renderer,cam,root,paint,light,project:pos}=set
 const man=set.person(0,'steady','Dashrath | cutting','grip')
 const extras=new T.Group();extras.name='Cue 9 props';root.add(extras);set.props.push(extras)
 let seed=1961
 const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 const rock=stone(extras,V(),ROCK.r,rand,'#a75d4d')
 const ray=new T.Raycaster()
 const groundAt=p=>{
  ray.set(V(p.x,p.y,1),V(0,0,-1))
  const hit=ray.intersectObject(root,true).find(h=>h.object.visible&&!man.getObjectById(h.object.id)&&!extras.getObjectById(h.object.id))
  return hit?hit.point.z:0
 }
 // The heap is built once on the footing below the wall (probed from 1 m up), so the notch never
 // changes it.
 const heap=[]
 for(let k=0;k<HEAP.first+HEAP.perYear*YEARS.span;k++){
  const a=rand()*Math.PI*2,d=HEAP.spread*Math.sqrt(rand())*(1-.5*k/(HEAP.first+HEAP.perYear*YEARS.span))
  const p=along(HEAP.t+Math.cos(a)*d,HEAP.w+Math.sin(a)*d*.8)
  const r=.07+.1*rand()
  p.z=groundAt(p)+(k>8?.06+.05*Math.floor(k/9):0)
  heap.push(stone(extras,p,r,rand))
 }

 // Rest measurements for planting his feet wherever the floor is.
 man.rotation.z=headingOf(AXIS);man.updateMatrixWorld(true)
 const sole=Math.min(soleHeight(man,-1),soleHeight(man,1))-man.position.z
 const ankles=[-1,1].map(s=>man.getObjectByName('Ankle '+s).getWorldPosition(V()).sub(man.position))

 let shaped=null,year=-1,errors={},b
 function setYear(y){
  if(y===year)return
  shaped?.undo()
  const level=levelAt(y)
  shaped=shapeRidge(set,{volumes:cutVolumes({level})})
  year=y
  rock.position.copy(along(ROCK.t,ROCK.w,level))
  rock.updateMatrixWorld(true)
  man.position.copy(along(STAND.t,STAND.w,level-sole))
  man.updateMatrixWorld(true)
  const top=new T.Box3().setFromObject(rock).max.z
  b=blow({tip:along(ROCK.t,ROCK.w,top-.015),into:V(0,0,-1),side:ACROSS,fingers:AXIS})
  heap.forEach((h,k)=>{h.visible=k<HEAP.first+HEAP.perYear*y})
 }
 function pose(u){
  setYear(yearAt(u))
  const level=levelAt(year)
  const pelvis=man.getObjectByName('Pelvis'),torso=man.getObjectByName('Torso')
  pelvis.position.z=.91-.16;torso.rotation.x=.62
  man.getObjectByName('Head').rotation.x=.3
  man.updateMatrixWorld(true)
  for(const [i,s] of [[0,-1],[1,1]])plant(man,s,man.position.clone().add(ankles[i]).setZ(level+ankles[i].z+sole))
  const miss=work(man,b,lift((u+OFFSET)/BLOW))
  errors={chisel:miss.chisel,hammer:miss.hammer}
  return {level,head:miss.head}
 }

 const can=document.createElement('canvas');can.width=720;can.height=1280
 const c=can.getContext('2d')
 function draw(f){
  if(f<FIRST||f>LAST)throw Error('Cue 9 covers frames '+FIRST+'–'+LAST)
  const u=f-FIRST,state=pose(u)
  light('noon',along(4,0,state.level),{fog:.012,shadow:9})
  const focus=set.aim(SHOT)
  paint(cam,focus,0)
  c.drawImage(renderer.domElement,0,0)
  tag(c,String(YEARS.from+year),360,150)
  const headTop=man.getObjectByName('Head').getWorldPosition(V()).add(V(0,0,.12))
  const info={f,year:YEARS.from+year,level:+state.level.toFixed(3),
   notch:pos(along(6,0,state.level+.6)),dashrath:pos(headTop),hammer:pos(state.head),
   blocked:set.blocker(cam.position,headTop),
   soles:[soleHeight(man,-1),soleHeight(man,1)].map(z=>+(z-state.level).toFixed(5)),
   heap:heap.filter(h=>h.visible).length,
   reachMM:Object.fromEntries(Object.entries(errors).map(([k,v])=>[k,+(v*1000).toFixed(2)]))}
  return [info,can.toDataURL('image/jpeg',.97)]
 }
 function inspect(f,at,look,fov=34){
  const state=pose(f-FIRST)
  light('noon',along(4,0,state.level),{fog:.012,shadow:9})
  return set.inspect(at,look,fov)
 }
 return {draw,inspect,report:{shot:{pos:SHOT.pos.toArray(),target:SHOT.target.toArray(),fov:SHOT.fov}}}
}
