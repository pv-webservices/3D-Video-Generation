// Staging that more than one part uses: his leg, her hands, the roof at night, the bed.
import {T,scene,people,kesar,shin,worn,partner,loose,show,act,now,ease,lerp,PI,sin} from './stage.js'
import {heavens,roof,thigh,puddle,ripple,drip,bed,hisSheet,ownPair} from './sets.js'
export const KNEE=[.045,-.12,.57],SOLE=.15
/** His leg past the foot of the cot. fall 0 lies along the bed, 1 hangs. */
export function limb(fall,{back=0,sway=0,flex=0}={}){show(shin,KNEE[0]-back,KNEE[1],KNEE[2]+.035*(1-fall));shin.rotation.set(0,-1.5*(1-fall)+sway,0);shin.foot.rotation.y=.25*(1-fall)+flex;show(thigh,-back,0,.02*(1-fall))}
export const hanging=(k=1)=>limb(1,{sway:k*(.035*sin(now()*1.7)+.012*sin(now()*3.9))})
export const wet=()=>{show(puddle,.1,-.12,0);ripple(1.2);drip([[.02,-.15,.128],[.1,-.165,.13],[.17,-.13,.128]],.01,{speed:1.35})}
/** Both hands hold the sandal from behind and below, or stroke the foot. */
export function hands(x,z,{curl=.5,spread=.35,gap=.062,lift=.95,wave=0}={}){
 for(const [h,d] of [[kesar.left,-1],[kesar.right,1]]){show(h.parent);h.position.set(x-.12,KNEE[1]+d*gap,z-.055);h.rotation.set(0,lift,d>0?-PI/2:PI/2,'ZYX');h.rotation.order='YZX';h.hold(curl,spread,wave)}
}
/** A hand flat on the floor: fingers to +x, palm down. */
export const FLAT=new T.Matrix4().makeBasis(new T.Vector3(0,1,0),new T.Vector3(0,0,1),new T.Vector3(1,0,0))
export const night=()=>{show(heavens);show(roof)}
export const eyes=(x,y,z,o={},size=1)=>{show(kesar.face.parent,x,y,z);kesar.face.scale.setScalar(size);kesar.face.pose({t:now(),...o})}
export const say=l=>({say:l})
export const boy=(p,o={})=>{show(bed);show(hisSheet);show(ownPair,.475,.19,1.55);return act('chhotu',p,0,0,{arms:'down',lying:true,...o})}
