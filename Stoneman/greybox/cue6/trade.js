// Cue 6 staging helpers: the two traders, the village spot and hand frames for gripping.
import * as T from 'three'
import {V} from '../terrain.js'
import {handBasis} from '../stage.js'

// Extras who appear only as hands, sleeves and soft shapes. Sleeved like the cast's onlookers.
export const BUYER={id:'buyer',name:'The goat buyer',skin:'9b5236',shade:'5a2529',hair:'1d1820',top:'5d6f8f',cloth:'dac8a2',accent:'c0613a',role:'helper'}
export const SELLER={id:'smith',name:'The toolseller',skin:'86452f',shade:'4e2329',hair:'2a2328',top:'7d3a2c',cloth:'cdb894',accent:'e0a040',role:'helper'}
// The grip point of a cast hand: the 'Grip s' group, 8.1 cm down the hand from the wrist.
export const GRIP=V(0,0,-.081)

/** A flat spot in the Gehlaur field west of the trees, at ground height. */
export function spot(set){
 const p=V(-3.5,-33,0)
 const corners=[[-.8,-.8],[.8,-.8],[-.8,1.6],[.8,1.6]].map(([x,y])=>set.ground(V(p.x+x,p.y+y,0)))
 const z=set.ground(p)
 if(z===null||corners.some(c=>c===null||Math.abs(c-z)>.002))throw Error('The trading spot is not flat ground')
 return p.setZ(z)
}
/** rotation.z that turns a cast figure, which faces −y, toward a point. */
export const faceToward=(from,to)=>{const d=to.clone().sub(from);return Math.atan2(d.x,-d.y)}

/**
 * A hand frame whose grip point sits at point, fingers toward forward and palm toward palm.
 * @returns {{wrist:T.Vector3,q:T.Quaternion}}
 */
export function holdAt(s,point,forward,palm){
 const q=handBasis(s,forward,palm)
 return {wrist:point.clone().sub(GRIP.clone().applyQuaternion(q)),q}
}
/** The hand frame that holds a frame's origin at its grip point with the same orientation. */
export function holding(frame,offset=V(),turn=null){
 const q=turn?frame.q.clone().multiply(turn):frame.q.clone()
 const grip=frame.p.clone().add(offset.clone().applyQuaternion(frame.q))
 return {wrist:grip.sub(GRIP.clone().applyQuaternion(q)),q}
}
export const lerpFrame=(a,b,t)=>({wrist:a.wrist.clone().lerp(b.wrist,t),q:a.q.clone().slerp(b.q,t)})
export const lerpPose=(a,b,t)=>({p:a.p.clone().lerp(b.p,t),q:a.q.clone().slerp(b.q,t)})
/** World position and orientation of an object. */
export const poseOf=o=>({p:o.getWorldPosition(V()),q:o.getWorldQuaternion(new T.Quaternion())})
/** Place an object at a world pose, whatever its parent's transform. */
export function setPose(o,pose){
 o.parent.updateMatrixWorld(true)
 o.position.copy(o.parent.worldToLocal(pose.p.clone()))
 o.quaternion.copy(o.parent.getWorldQuaternion(new T.Quaternion()).invert().multiply(pose.q))
 o.updateMatrixWorld(true)
}
