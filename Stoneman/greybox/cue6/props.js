// Cue 6 props: a goat on a tether, the rope itself, the coins and the hammer.
import * as T from 'three'
import {group,oval,line,prop,mesh,tube} from '../../cast/forms.js'

/** A greybox village goat, head toward +y, standing on z = 0. Returns the group and its collar point. */
export function goat(coat='3b2c2e',pale='e8dcc6',horn='2c2422'){
 const g=group(null,'Goat')
 oval(g,[0,0,.5],[.12,.29,.14],coat)
 oval(g,[0,-.03,.43],[.1,.2,.07],pale)
 for(const [x,y] of [[-.065,.19],[.065,.19],[-.065,-.2],[.065,-.2]]){
  line(g,[[x,y,.44],[x*1.06,y+.012,.25],[x,y,.03]],.019,coat,[1.25,1,.8])
  oval(g,[x,y+.006,.018],[.017,.021,.018],horn)
 }
 line(g,[[0,.22,.58],[0,.3,.7],[0,.33,.77]],.05,coat,[1.1,.85])
 const head=group(g,'Goat head',[0,.36,.79])
 head.rotation.x=-.55
 oval(head,[0,.05,0],[.05,.11,.055],coat)
 oval(head,[0,.14,-.012],[.035,.04,.035],pale)
 for(const s of [-1,1]){
  const ear=oval(head,[s*.06,.0,-.03],[.016,.03,.075],coat);ear.rotation.y=s*.35
  line(head,[[s*.022,.0,.04],[s*.04,-.05,.085],[s*.05,-.12,.08]],.009,horn,[1.4,1,.4])
  oval(head,[s*.044,.075,.018],[.006,.006,.006],'120e12')
 }
 line(head,[[0,.12,-.05],[0,.13,-.09]],.008,coat,[1,.3])
 line(g,[[0,-.28,.58],[0,-.33,.66]],.014,coat,[1,.4])
 line(g,[[-.055,.27,.64],[0,.3,.615],[.055,.27,.64],[0,.235,.665],[-.055,.27,.64]],.008,'8a3424')
 return {goat:g,collar:new T.Vector3(0,.32,.6)}
}

/** A jute rope through world points, rebuilt each frame. */
export function rope(parent){
 const m=mesh(parent,new T.BufferGeometry(),'a98451')
 m.name='Tether';m.castShadow=true;m.frustumCulled=false
 return function lay(points){
  m.geometry.dispose()
  m.geometry=tube(points.map(p=>p.toArray()),.0055)
 }
}

/** Old rupee coins: nickel discs 25 mm across. Their axis is local y. */
export function coins(parent,count){
 const disc=new T.CylinderGeometry(.0125,.0125,.0022,22)
 return Array.from({length:count},(_,i)=>{
  const c=mesh(parent,disc,'a39d8f');c.name='Coin '+i;c.castShadow=true
  return c
 })
}

/**
 * The cast's hammer, in the frame of the hand that grips it: the handle along y through the
 * fist at the origin, the head on the thumb side at y = −0.234.
 */
export function hammer(parent){
 const h=group(parent,'Hammer')
 prop(h,'handle',[0,-.075,0],'97562f').rotation.x=Math.PI/2
 prop(h,'hammerhead',[0,-.234,0],'424153')
 for(const z of [-.07,.07])oval(h,[0,-.234,z],[.028,.031,.005],'76788a')
 h.traverse(o=>{if(o.isMesh)o.castShadow=true})
 return h
}
