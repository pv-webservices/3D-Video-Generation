// Cue 13, frames 1224–1319: the whole passage. Two villagers come along the ledge and turn into
// its south entrance while a cyclist rides out of its north end onto the landing. The camera rises
// from behind the villagers to look down the full length of the cut. u counts frames from 1224.
import * as T from 'three'
import {V} from '../terrain.js'
import {ridgeSet,ramp,soleHeight} from '../stage.js'
import {shapeRidge,finished,along,AXIS,MOUTH,ENTRY,SUN} from '../passage.js'
import {gait,curve,line} from '../walk.js'
import {bicycle,ride} from './cycle.js'

export const FIRST=1224,LAST=1319
// A villager on a bicycle, dressed apart from the cast's named onlookers.
export const CYCLIST={id:'cyclist',name:'The cyclist',skin:'94502f',shade:'572529',hair:'1c1720',top:'e9dcc0',cloth:'5b6d4e',accent:'c9a14a',role:'helper'}
// Walks along the ledge trail and into the south entrance, in passage coordinates [t, w].
const WALKERS=[
 {who:3,name:'The neighbour | entering',route:[[-.62,-2.35],[-.5,-1.2],[-.1,-.45],[1.2,-.32],[3.4,-.3]],start:0,end:94,step:.58},
 {who:4,name:'The bystander | entering',route:[[-.66,-3.4],[-.58,-2.2],[-.3,-1.05],[.5,-.45],[2.2,-.38]],start:4,end:95,step:.52}]
// The cyclist rides out of the north end and across the landing.
const RIDE={from:[8.6,.12],to:[17.6,.02],start:0,end:95}
// Camera: low behind the villagers at the south entrance, rising to look down the whole cut.
const RISE=[0,95]
const LOW={pos:along(-4.4,-.5,2.5),target:along(-.25,-1.55,.85),fov:50}
const HIGH={pos:along(-2.6,0,25.5),target:along(5.5,0,-.4),fov:58}

export async function setup(){
 const set=await ridgeSet()
 const {renderer,cam,root,paint,light,project:pos}=set
 shapeRidge(set,finished())
 const walkers=WALKERS.map(w=>({...w,man:set.person(w.who,'steady',w.name)}))
 const people=new Set(walkers.map(w=>w.man))
 const ray=new T.Raycaster()
 const ground=p=>{
  ray.set(V(p.x,p.y,3),V(0,0,-1))
  const hit=ray.intersectObject(root,true).find(h=>h.object.visible&&![...people].some(m=>m.getObjectById(h.object.id)))
  return hit?hit.point.z:0
 }
 for(const w of walkers)w.path=curve(w.route.map(([t,s])=>along(t,s)),ground)
 // The cyclist.
 const cycle=bicycle(),rider=set.person(CYCLIST,'steady','The cyclist')
 root.add(cycle.bike);set.props.push(cycle.bike);people.add(rider)
 cycle.bike.rotation.z=Math.atan2(AXIS.y,AXIS.x)
 const road=line(along(...RIDE.from),along(...RIDE.to))
 // The rider's ankle sits this high over his sole, as measured standing.
 rider.updateMatrixWorld(true)
 const ankle=rider.getObjectByName('Ankle 1').getWorldPosition(V()).z-soleHeight(rider,1)

 let errors={},planted={}
 function pose(u){
  errors={};planted={}
  for(const w of walkers){
   const d=w.path.length*ramp(u,w.start,w.end)
   const g=gait(w.man,w.path,d,{step:w.step})
   planted[w.name]=[-1,1].filter(s=>g.planted[s]).map(s=>[soleHeight(w.man,s),g.feet[s].z])
  }
  // Already riding at an even pace when the cue opens.
  const d=road.length*Math.max(0,Math.min(1,(u-RIDE.start)/(RIDE.end-RIDE.start)))
  cycle.bike.position.copy(road.at(Math.min(road.length,d)).p)
  cycle.roll(d)
  Object.assign(errors,ride(rider,cycle,{ankle}))
 }
 function shot(u){
  const k=ramp(u,...RISE)
  return {pos:LOW.pos.clone().lerp(HIGH.pos,k),target:LOW.target.clone().lerp(HIGH.target,k),fov:LOW.fov+(HIGH.fov-LOW.fov)*k}
 }
 const can=document.createElement('canvas');can.width=720;can.height=1280
 const c=can.getContext('2d')
 const lightUp=()=>light('noon',along(6,0),{fog:.012,shadow:13,sun:SUN})
 const headOf=m=>m.getObjectByName('Head').getWorldPosition(V()).add(V(0,0,.1))
 function draw(f){
  if(f<FIRST||f>LAST)throw Error('Cue 13 covers frames '+FIRST+'–'+LAST)
  const u=f-FIRST
  pose(u)
  const s=shot(u)
  lightUp()
  const focus=set.aim(s)
  paint(cam,focus,0)
  c.drawImage(renderer.domElement,0,0)
  const info={f,entrances:[pos(along(ENTRY,0)),pos(along(MOUTH+.4,0))],
   walkers:walkers.map(w=>pos(headOf(w.man))),rider:pos(headOf(rider)),
   walkerT:walkers.map(w=>+w.man.position.clone().sub(along(0)).dot(AXIS).toFixed(3)),
   riderT:+cycle.bike.position.clone().sub(along(0)).dot(AXIS).toFixed(3),
   blocked:[...walkers.map(w=>set.blocker(cam.position,headOf(w.man))),set.blocker(cam.position,headOf(rider))],
   soles:Object.values(planted).flat().map(([sole,ground])=>+(sole-ground).toFixed(5)),
   reachMM:Object.fromEntries(Object.entries(errors).map(([k,v])=>[k,+(v*1000).toFixed(2)]))}
  return [info,can.toDataURL('image/jpeg',.97)]
 }
 function inspect(f,at,look,fov=34){pose(f-FIRST);lightUp();return set.inspect(at,look,fov)}
 return {draw,inspect,report:{walks:walkers.map(w=>+w.path.length.toFixed(3)),ride:+road.length.toFixed(3)}}
}
