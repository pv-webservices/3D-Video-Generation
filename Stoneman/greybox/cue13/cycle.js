// A village bicycle and its rider for cue 13. The bicycle is built along local +x, ground at z = 0.
import * as T from 'three'
import {plant,reach} from '../stage.js'

const V=(...p)=>new T.Vector3(...p)
export const WHEEL=.33,CRANK=.17,GEAR=2.4
// Frame points, in metres: rear hub, bottom bracket, seat top, head top, front hub, bar ends.
const P={rear:V(0,0,WHEEL),bracket:V(.42,0,.3),seat:V(.33,0,.86),head:V(.93,0,.9),front:V(1.06,0,WHEEL),bar:V(.86,0,1.02)}
export const SADDLE=P.seat.clone().add(V(-.02,0,.05))
const FRAME='#2b2a33',TYRE='#1d1a22',SADDLE_COLOR='#6b3b2a'

function rod(parent,a,b,r,color){
 const d=b.clone().sub(a),m=new T.Mesh(new T.CylinderGeometry(r,r,d.length(),8),new T.MeshStandardMaterial({color,roughness:.7}))
 m.position.copy(a).add(b).multiplyScalar(.5)
 m.quaternion.setFromUnitVectors(V(0,1,0),d.normalize())
 m.castShadow=m.receiveShadow=true
 parent.add(m);return m
}
function wheel(parent,at){
 const g=new T.Group();g.position.copy(at);parent.add(g)
 const tyre=new T.Mesh(new T.TorusGeometry(WHEEL-.02,.022,8,40),new T.MeshStandardMaterial({color:TYRE,roughness:.9}))
 tyre.rotation.x=Math.PI/2;tyre.castShadow=true;g.add(tyre)
 const spokes=new T.Group();g.add(spokes)
 for(let k=0;k<6;k++){
  const a=k*Math.PI/6
  rod(spokes,V(Math.cos(a)*(WHEEL-.03),0,Math.sin(a)*(WHEEL-.03)),V(-Math.cos(a)*(WHEEL-.03),0,-Math.sin(a)*(WHEEL-.03)),.004,'#8e8a94')
 }
 return spokes
}
/** The bicycle. roll(d) turns wheels and cranks for d metres travelled; pedal(s) gives pedal s. */
export function bicycle(){
 const bike=new T.Group();bike.name='Bicycle'
 for(const [a,b] of [['rear','bracket'],['bracket','seat'],['seat','rear'],['seat','head'],['bracket','head'],['head','front']])rod(bike,P[a],P[b],.016,FRAME)
 rod(bike,P.head,P.bar,.014,FRAME)
 rod(bike,P.bar.clone().add(V(0,-.27,0)),P.bar.clone().add(V(0,.27,0)),.013,FRAME)
 const saddle=new T.Mesh(new T.BoxGeometry(.24,.13,.05),new T.MeshStandardMaterial({color:SADDLE_COLOR,roughness:.8}))
 saddle.position.copy(SADDLE).add(V(0,0,-.025));saddle.castShadow=true;bike.add(saddle)
 const spokes=[wheel(bike,P.rear),wheel(bike,P.front)]
 const crank=new T.Group();crank.position.copy(P.bracket);bike.add(crank)
 for(const s of [-1,1]){
  rod(crank,V(0,s*.06,0),V(0,s*.06,-CRANK).applyAxisAngle(V(0,1,0),s>0?Math.PI:0),.012,FRAME)
 }
 let travelled=0
 return {bike,bars:s=>bike.localToWorld(P.bar.clone().add(V(0,s*.24,0))),
  roll(d){travelled=d;const a=d/WHEEL;for(const w of spokes)w.rotation.y=a;crank.rotation.y=a/GEAR},
  pedal(s){
   const a=travelled/WHEEL/GEAR+(s>0?Math.PI:0)
   return bike.localToWorld(P.bracket.clone().add(V(-Math.sin(a)*CRANK,s*.11,-Math.cos(a)*CRANK)))
  }}
}

/**
 * Seat a cast figure on the bicycle, hands on the bars and feet on the pedals.
 * @returns {Record<string,number>} how far each limb misses its target, in metres
 */
export function ride(man,cycle,{ankle,lean=.42}={}){
 const {bike}=cycle
 bike.updateMatrixWorld(true)
 const pelvis=man.getObjectByName('Pelvis')
 man.quaternion.copy(bike.quaternion).multiply(new T.Quaternion().setFromAxisAngle(V(0,0,1),Math.PI/2))
 man.updateMatrixWorld(true)
 // Put the pelvis just above the saddle.
 const seat=bike.localToWorld(SADDLE.clone()).add(V(0,0,.07))
 man.position.add(seat.clone().sub(pelvis.getWorldPosition(V())))
 man.getObjectByName('Torso').rotation.x=lean
 man.updateMatrixWorld(true)
 const miss={}
 const forward=V(1,0,0).applyQuaternion(bike.quaternion),up=V(0,0,1)
 for(const s of [-1,1]){
  const pedal=cycle.pedal(s).add(V(0,0,ankle))
  plant(man,s,pedal,V(s*.15,-1,.4))
  miss['foot'+s]=man.getObjectByName('Ankle '+s).getWorldPosition(V()).distanceTo(pedal)
  const bar=cycle.bars(s).add(V(0,0,.035)).addScaledVector(forward,-.03)
  reach(man,s,bar,forward.clone().add(up.clone().multiplyScalar(-.6)),up.clone().negate(),V(s*.45,.2,-.5))
  miss['hand'+s]=man.getObjectByName('Hand '+s).getWorldPosition(V()).distanceTo(bar)
 }
 man.updateMatrixWorld(true)
 return miss
}
