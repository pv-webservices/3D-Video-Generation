// A footstep walk for the cast figures. Steps are placed by distance along a path, so feet never
// slide: a foot is either planted on its footprint or swinging between two. The walk starts from
// standing with a quick half step and ends with the feet together.
import * as T from 'three'
import {plant,soleHeight} from './stage.js'

const V=(...p)=>new T.Vector3(...p)
const smooth=u=>{const t=Math.max(0,Math.min(1,u));return t*t*(3-2*t)}
// In a stride the body travels 0.8 step lengths while a foot swings and 0.2 in double support.
const SWING=.8,LEAD=.6,REACH=.975,LEG=.834

/** A straight path on level ground from a to b (both world points on the ground). */
export function line(a,b){
 const dir=b.clone().sub(a).setZ(0).normalize(),length=a.distanceTo(b)
 return {length,at:s=>({p:a.clone().lerp(b,s/length),dir:dir.clone()})}
}
/**
 * A smooth path through ground points, with the ground height under each point given by ground(p)
 * (a probe of the set), so steps follow kerbs and slabs.
 */
export function curve(points,ground){
 const c=new T.CatmullRomCurve3(points.map(p=>p.clone().setZ(0)),false,'centripetal'),length=c.getLength()
 return {length,at(s){
  const u=Math.max(0,Math.min(1,s/length)),p=c.getPointAt(u)
  p.z=ground(p)
  return {p,dir:c.getTangentAt(u).setZ(0).normalize()}
 }}
}
/** World heading for a figure (which faces local −y) looking along dir. */
export const headingOf=dir=>Math.atan2(dir.x,-dir.y)

// Rest measurements, taken once while the figure still stands as built.
function rest(man){
 if(man.userData.gait)return man.userData.gait
 man.updateMatrixWorld(true)
 const z=n=>man.getObjectByName(n).getWorldPosition(V()).z-man.position.z
 const sole=Math.min(soleHeight(man,-1),soleHeight(man,1))-man.position.z
 const pelvis=man.getObjectByName('Pelvis')
 const hipX=Math.abs(man.getObjectByName('Hip 1').getWorldPosition(V()).sub(man.getObjectByName('Hip -1').getWorldPosition(V())).length()/2)
 man.userData.gait={sole,ankle:z('Ankle 1')-sole,hipToAnkle:z('Hip 1')-z('Ankle 1'),pelvisZ:pelvis.position.z,
  shoulder:Object.fromEntries([-1,1].map(s=>[s,man.getObjectByName('Shoulder '+s).rotation.x])),
  elbow:Object.fromEntries([-1,1].map(s=>[s,man.getObjectByName('Elbow '+s).rotation.x])),hipX}
 return man.userData.gait
}

/**
 * The footstep plan for a walk of a given length: the first step is a quick half step, every
 * footprint lies a whole step further on, and the last step brings the feet together.
 * @returns {{step:number,steps:{s:number,from:number,to:number,lift:number,land:number}[]}}
 */
export function plan(length,step=.55){
 const n=Math.max(2,Math.round(length/step)),L=length/n,steps=[]
 const at={'-1':0,'1':0}
 for(let k=0;k<=n;k++){
  const s=k%2?1:-1,lift=k?(k-LEAD+.2)*L:0,to=Math.min(k+1,n)*L
  const land=k===n?length:k?lift+SWING*L:LEAD*L-.2*L
  steps.push({s,from:at[s],to,lift,land});at[s]=to
 }
 return {step:L,steps}
}

/**
 * Pose a figure d metres along a walk. Legs are solved to the footprints; the pelvis dips in
 * double support and turns with the stride; free arms swing against the legs.
 * @param {T.Object3D} man a cast figure
 * @param {{length:number,at:(s:number)=>{p:T.Vector3,dir:T.Vector3}}} path
 * @param {number} d distance walked, 0 … path.length
 * @param {{step?:number,lift?:number,swing?:number,arms?:boolean}} options
 * @returns {{feet:Record<string,T.Vector3>,planted:Record<string,boolean>}} the ground points under each foot
 */
export function gait(man,path,d,{step=.55,lift=.07,swing=.3,arms=true}={}){
 const r=rest(man),{step:L,steps}=plan(path.length,step)
 const dist=Math.max(0,Math.min(path.length,d))
 const feet={},planted={},ahead={},grounds=[]
 let swingPhase=0
 for(const s of [-1,1]){
  const mine=steps.filter(x=>x.s===s)
  // A foot about to lift (k = 0) is still planted.
  const current=mine.find(x=>dist>x.lift&&dist<x.land)
  if(current){
   const k=(dist-current.lift)/(current.land-current.lift)
   feet[s]=footAt(path,current.from+(current.to-current.from)*smooth(k),s,r.hipX)
   grounds.push(feet[s].z);feet[s].z+=lift*Math.sin(Math.PI*k);planted[s]=false;swingPhase=Math.max(swingPhase,Math.sin(Math.PI*k))
   ahead[s]=current.from+(current.to-current.from)*smooth(k)-dist
  }else{
   const last=[...mine].reverse().find(x=>dist>=x.land)
   const at=last?last.to:0
   feet[s]=footAt(path,at,s,r.hipX);planted[s]=true;ahead[s]=at-dist;grounds.push(feet[s].z)
  }
 }
 // Lower the pelvis enough for the legs to reach a footprint LEAD steps ahead, more while moving.
 const moving=smooth(dist/(.4*L))*smooth((path.length-dist)/(.4*L))
 const reach=Math.sqrt(Math.max(0,(REACH*LEG*man.getWorldScale(V()).x)**2-(LEAD*L)**2))
 const drop=Math.max(0,r.hipToAnkle-reach)*moving
 const {p,dir}=path.at(dist)
 // Carry the body over the lower foot, so a leg stepping down off a kerb still reaches.
 man.position.copy(p);man.position.z=Math.min(p.z,...grounds)-r.sole
 man.rotation.set(0,0,headingOf(dir))
 const pelvis=man.getObjectByName('Pelvis'),torso=man.getObjectByName('Torso')
 pelvis.position.z=r.pelvisZ-drop+.014*swingPhase*moving
 const twist=.1*(ahead[-1]-ahead[1])/L*moving
 pelvis.rotation.z=twist;torso.rotation.z=-.7*twist
 man.updateMatrixWorld(true)
 for(const s of [-1,1])plant(man,s,feet[s].clone().setZ(feet[s].z+r.ankle))
 if(arms)for(const s of [-1,1]){
  const forward=Math.max(-1,Math.min(1,ahead[-s]/(LEAD*L)))*moving
  man.getObjectByName('Shoulder '+s).rotation.x=r.shoulder[s]-swing*forward
  man.getObjectByName('Elbow '+s).rotation.x=r.elbow[s]-.25*Math.max(0,forward)*swing
 }
 man.updateMatrixWorld(true)
 return {feet,planted}
}
// The ground point under a foot: on the path at distance s, offset to the foot's side.
function footAt(path,s,side,hipX){
 const {p,dir}=path.at(s)
 return p.clone().add(V(-dir.y,dir.x,0).multiplyScalar(side*hipX*.9))
}
