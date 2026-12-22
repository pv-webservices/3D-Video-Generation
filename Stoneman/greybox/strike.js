// Hammer and chisel work for a figure built in the 'grip' pose: the left fist holds the chisel to
// the rock, the right swings the hammer onto its head. Offsets are measured in the cast's grip
// frames: the chisel's blade lies along +y of 'Grip 1', its struck end at y = −0.096, and the
// hammerhead centre sits 0.234 along −y of 'Grip -1' with its faces 0.09 out along ±z.
import * as T from 'three'
import {armTo} from './stage.js'

const V=(...p)=>new T.Vector3(...p)
export const CHISEL={tip:.163,cap:-.096},HAMMER={head:.234,face:.09},GRIP=.081
// How far the hammer swings back from impact by default, in radians, and the share of a blow spent
// lifting and holding at the top.
const RAISE=1.95,LIFT=.62,HOLD=.12
// The swing back for a blow into an upright face, which stays beside the shoulder.
export const WALL_RAISE=1.2
// How far the elbow rises as the hammer comes up.
const PIVOT_RISE=.18

const basis=(x,y,z)=>new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(x,y,z))
const wristOf=(grip,q)=>grip.clone().add(V(0,0,GRIP).applyQuaternion(q))

/**
 * Where the tools sit for one blow.
 * @param {{tip:T.Vector3,into:T.Vector3,side:T.Vector3,fingers:T.Vector3,raise?:number}} o the
 *   chisel's tip on the rock, the direction it cuts, the swing axis (the worker's right), the chisel
 *   fist's finger direction and how far back the swing goes (smaller for blows into a wall)
 * @returns {{chisel:{wrist:T.Vector3,q:T.Quaternion},cap:T.Vector3,impact:{grip:T.Vector3,q:T.Quaternion},pivot:T.Vector3,side:T.Vector3}}
 */
export function blow({tip,into,side,fingers,raise=RAISE}){
 const y=into.clone().normalize(),z=fingers.clone().normalize().negate()
 z.addScaledVector(y,-z.dot(y)).normalize()
 const q=basis(V().crossVectors(y,z),y,z)
 const grip=tip.clone().addScaledVector(y,-CHISEL.tip),cap=grip.clone().addScaledVector(y,CHISEL.cap)
 // At impact the hammer's face meets the cap moving along `into`; the handle lies across the cut.
 const headDir=V().crossVectors(side,y).normalize()
 const hy=headDir.clone().negate(),hz=y.clone().negate(),hq=basis(V().crossVectors(hy,hz),hy,hz)
 const head=cap.clone().addScaledVector(y,-HAMMER.face)
 const hammerGrip=head.addScaledVector(headDir,-HAMMER.head)
 const pivot=wristOf(hammerGrip,hq).addScaledVector(hz,.26)
 return {chisel:{wrist:wristOf(grip,q),q},cap,impact:{grip:hammerGrip,q:hq},pivot,side:side.clone().normalize(),raise}
}

/** How far the hammer is lifted back from impact (0…1) at phase u (0…1) of a blow. */
export function lift(u){
 const k=((u%1)+1)%1
 if(k<LIFT){const a=k/LIFT;return a*a*(3-2*a)}
 if(k<LIFT+HOLD)return 1
 const d=(k-LIFT-HOLD)/(1-LIFT-HOLD);return 1-d*d
}

/** The hammer hand's wrist and orientation with the swing lifted back by `raised` (0…1). */
export function hammerFrame(b,raised){
 const angle=b.raise*raised,turn=new T.Quaternion().setFromAxisAngle(b.side,angle)
 const pivot=b.pivot.clone().add(V(0,0,PIVOT_RISE*raised))
 const grip=b.impact.grip.clone().sub(b.pivot).applyQuaternion(turn).add(pivot)
 const q=turn.multiply(b.impact.q)
 return {wrist:wristOf(grip,q),q}
}

/**
 * Pose both arms for a blow and report how far each hand misses its target, in metres.
 * @returns {{chisel:number,hammer:number,head:T.Vector3}}
 */
export function work(man,b,raised,poles={chisel:V(.4,.5,-.6),hammer:V(-.5,.5,-.6)}){
 const h=hammerFrame(b,raised)
 armTo(man,1,b.chisel.wrist,b.chisel.q,poles.chisel)
 armTo(man,-1,h.wrist,h.q,poles.hammer)
 man.updateMatrixWorld(true)
 const miss=(s,w)=>man.getObjectByName('Hand '+s).getWorldPosition(V()).distanceTo(w)
 const head=man.getObjectByName('hammerhead').getWorldPosition(V())
 return {chisel:miss(1,b.chisel.wrist),hammer:miss(-1,h.wrist),head}
}
