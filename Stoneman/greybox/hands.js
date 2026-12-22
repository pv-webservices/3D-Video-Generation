// Finger articulation for the cast's hands. cast.js builds each finger as one tube, either straight
// or wrapped around a tool. curl() bends the straight finger joint by joint toward the palm, so a
// hand can close gradually around a handle, rope or coins. At 0 the hand is exactly the cast's.
import * as T from 'three'
import {tube} from '../cast/forms.js'

const LENGTH=[.076,.085,.079,.064]
// Bend at each finger joint, in radians, when fully curled: enough to wrap a tool handle.
const BEND=[[.95,1.3,.95],[1,1.35,1],[1,1.35,1],[1.05,1.4,1.05]]
const FINGER_WIDTHS=[1.04,.99,.88,.71],THUMB_WIDTHS=[1.22,1,.81,.63]
// The same points cast.js uses for an open finger and for both thumb poses.
const openFinger=(s,j)=>{const y=(j-1.5)*.0215,L=LENGTH[j];return [[0,0,0],[-s*.001,y*.21,-L*.38],[-s*.008,y*.32,-L*.74],[-s*.019,y*.4,-L]].map(p=>new T.Vector3(...p))}
const THUMB_OPEN=s=>[[s*.012,-.025,-.034],[0,-.05,-.061],[-s*.014,-.067,-.077],[-s*.026,-.069,-.097]].map(p=>new T.Vector3(...p))
const THUMB_HOLD=s=>[[s*.011,-.025,-.032],[0,-.049,-.054],[-s*.021,-.048,-.077],[-s*.03,-.02,-.089]].map(p=>new T.Vector3(...p))

// Rotate v about the hand's y axis by s·angle, which turns a finger toward the palm (−s·x).
const bend=(v,s,angle)=>v.clone().applyAxisAngle(new T.Vector3(0,1,0),s*angle)

/**
 * @param {T.Object3D} hand a cast hand group ('Hand s') built open
 * @param {number} s the hand's side, −1 right or 1 left
 * @returns {(fingers:number,thumb?:number)=>void} sets the curl, 0 open to 1 closed
 */
export function articulate(hand,s){
 const fingers=[0,1,2,3].map(j=>{
  const g=hand.getObjectByName(`Finger ${s} ${j}`)
  if(!g)throw Error(`${hand.name} has no finger ${j}`)
  const [shaft,tip,,,nail]=g.children
  return {j,shaft,tip,nail,open:shaft.geometry,points:openFinger(s,j),nailAt:nail.position.clone(),nailTurn:nail.rotation.y}
 })
 const kids=hand.children,index=kids.findIndex(o=>o.isMesh&&o.geometry.type==='TubeGeometry')
 if(index<0)throw Error(`${hand.name} has no thumb`)
 const thumb={shaft:kids[index],tip:kids[index+1],open:kids[index].geometry,from:THUMB_OPEN(s),to:THUMB_HOLD(s)}
 const swap=(mesh,open,geometry)=>{if(mesh.geometry!==open)mesh.geometry.dispose();mesh.geometry=geometry}
 let state=[0,0]
 return function curl(c,t=c){
  if(state[0]===c&&state[1]===t)return
  state=[c,t]
  for(const f of fingers){
   if(c<=0){
    swap(f.shaft,f.open,f.open);f.tip.position.copy(f.points[3])
    f.nail.position.copy(f.nailAt);f.nail.rotation.y=f.nailTurn;continue
   }
   const pts=[f.points[0].clone()]
   let angle=0
   for(let k=0;k<3;k++){
    angle+=c*BEND[f.j][k]
    pts.push(pts[k].clone().add(bend(f.points[k+1].clone().sub(f.points[k]),s,angle)))
   }
   swap(f.shaft,f.open,tube(pts.map(p=>p.toArray()),.011,FINGER_WIDTHS))
   f.tip.position.copy(pts[3])
   f.nail.position.copy(pts[3]).add(bend(f.nailAt.clone().sub(f.points[3]),s,angle))
   f.nail.rotation.y=f.nailTurn+s*angle
  }
  if(t<=0){swap(thumb.shaft,thumb.open,thumb.open);thumb.tip.position.copy(thumb.from[3]);return}
  const pts=thumb.from.map((p,i)=>p.clone().lerp(thumb.to[i],t))
  swap(thumb.shaft,thumb.open,tube(pts.map(p=>p.toArray()),.017,THUMB_WIDTHS))
  thumb.tip.position.copy(pts[3])
 }
}
