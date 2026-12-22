// The passage Dashrath cut through the hill, as an exact subtraction from the greybox rock.
// Every 'Rock mass' crag is convex, so the rock left beside a convex cut volume is a set of convex
// pieces: clip the crag by each face of the volume in turn and rebuild each piece as a hull.
import * as T from 'three'
import {ConvexGeometry} from 'three/addons/geometries/ConvexGeometry.js'

// The cut runs from cue 5's mark on the wall straight toward the hospital: t along it, w across.
export const ORIGIN=new T.Vector3(.22,1,0)
export const AXIS=new T.Vector3(.226,.974,0).normalize()
export const ACROSS=new T.Vector3(AXIS.y,-AXIS.x,0)
export const ENTRY=-.4,EXIT=21.5,HALF=1.45,DRAFT=.07
// EPS decides which side of a plane a point is on; pieces thinner than TOL or smaller than
// MIN_VOLUME are slivers left on shared planes and are dropped.
const SEGMENT=2.2,EPS=1e-7,TOL=1e-4,MIN_VOLUME=1e-6

/** World point from passage coordinates: t along the cut, w across it (east positive), z up. */
export const along=(t,w=0,z=0)=>ORIGIN.clone().addScaledVector(AXIS,t).addScaledVector(ACROSS,w).setZ(z)

// Deterministic jitter so every cue carves identical walls.
const jitter=i=>{const s=Math.sin(i*12.9898+4.1)*43758.5453;return s-Math.floor(s)-.5}

/**
 * Convex volumes, each a list of planes with normals pointing out of it.
 * @param {{level?:number,ramp?:number,end?:number}} state floor height of the cut (0 = path level),
 *   slope of the ramp up from the entrance (rise per metre) and how far the cut reaches along t.
 */
export function cutVolumes({level=0,ramp=Infinity,end=EXIT}={}){
 const volumes=[],up=new T.Vector3(0,0,1)
 const plane=(normal,point)=>new T.Plane().setFromNormalAndCoplanarPoint(normal.clone().normalize(),point)
 for(let i=0,t=ENTRY;t<end-EPS;i++,t+=SEGMENT){
  const t1=Math.min(end,t+SEGMENT)
  const sides=[-1,1].map(s=>{
   const half=HALF+.12*jitter(i*2+(s>0?1:0)),lean=DRAFT+.05*jitter(i*7+s)
   return plane(ACROSS.clone().multiplyScalar(s).addScaledVector(up,-lean),along((t+t1)/2,s*half,0))
  })
  const ends=[plane(AXIS.clone().negate(),along(t)),plane(AXIS,along(t1))]
  volumes.push([...sides,...ends,plane(up.clone().negate(),along(0,0,level))])
  // The ramp from the path at the entrance up to the floor of a cut that has not reached the path.
  if(level>0&&ramp<Infinity&&t<level/ramp)
   volumes.push([...sides,...ends,plane(AXIS.clone().multiplyScalar(ramp).addScaledVector(up,-1),along(ENTRY,0,0))])
 }
 return volumes
}

// A convex piece as world points and the edges between them.
function hullOf(points){
 if(points.length<4)return null
 let geometry
 try{geometry=new ConvexGeometry(points)}catch{return null}
 const pos=geometry.attributes.position
 if(!pos||pos.count<12){geometry.dispose();return null}
 const verts=[],key=v=>v.toArray().map(x=>x.toFixed(6)).join(),index=new Map(),edges=new Set()
 const id=v=>{const k=key(v);if(!index.has(k)){index.set(k,verts.length);verts.push(v.clone())}return index.get(k)}
 for(let i=0;i<pos.count;i+=3){
  const tri=[0,1,2].map(k=>id(new T.Vector3().fromBufferAttribute(pos,i+k)))
  for(const [a,b] of [[0,1],[1,2],[2,0]])edges.add(Math.min(tri[a],tri[b])+','+Math.max(tri[a],tri[b]))
 }
 let volume=0
 for(let i=0;i<pos.count;i+=3){
  const [a,b,c]=[0,1,2].map(k=>new T.Vector3().fromBufferAttribute(pos,i+k))
  volume+=a.dot(b.cross(c))/6
 }
 geometry.dispose()
 if(verts.length<4||Math.abs(volume)<MIN_VOLUME)return null
 return {verts,edges:[...edges].map(e=>e.split(',').map(Number))}
}
// The part of a convex piece on one side of a plane: sign +1 keeps the outside, −1 the inside.
function clip(piece,plane,sign){
 const d=piece.verts.map(v=>sign*plane.distanceToPoint(v))
 if(d.every(x=>x>=-TOL))return piece
 if(d.every(x=>x<=TOL))return null
 const points=piece.verts.filter((v,i)=>d[i]>=-EPS)
 for(const [a,b] of piece.edges)if((d[a]>EPS&&d[b]<-EPS)||(d[a]<-EPS&&d[b]>EPS)){
  points.push(piece.verts[a].clone().lerp(piece.verts[b],d[a]/(d[a]-d[b])))
 }
 return hullOf(points)
}
// The convex pieces of piece − volume.
function subtract(piece,volume){
 if(volume.some(p=>piece.verts.every(v=>p.distanceToPoint(v)>=-TOL)))return [piece]
 const out=[]
 let rest=piece
 for(const plane of volume){
  if(!rest)break
  const outside=clip(rest,plane,1)
  if(outside&&outside!==rest)out.push(outside)
  else if(outside===rest)return [...out,rest]
  rest=clip(rest,plane,-1)
 }
 return out
}

/**
 * Carve the cut into the rock under root. Crags it touches are replaced by their remaining pieces,
 * with the same material, name and shadow flags. Loose shoulder stones inside the cut are hidden.
 * @returns {{pieces:T.Mesh[],replaced:T.Mesh[],hidden:T.Object3D[]}}
 */
export function carve(root,volumes){
 root.updateMatrixWorld(true)
 const crags=[],stones=[]
 root.traverse(o=>{if(o.isMesh&&o.visible){if(o.name==='Rock mass')crags.push(o);else if(o.name==='Shoulder')stones.push(o)}})
 const inside=p=>volumes.some(v=>v.every(plane=>plane.distanceToPoint(p)<0))
 const result={pieces:[],replaced:[],hidden:[]}
 for(const stone of stones)if(inside(stone.getWorldPosition(new T.Vector3()))){stone.visible=false;result.hidden.push(stone)}
 for(const crag of crags){
  const world=crag.geometry.clone().applyMatrix4(crag.matrixWorld)
  let pieces=[hullOf(Array.from({length:world.attributes.position.count},(_,i)=>new T.Vector3().fromBufferAttribute(world.attributes.position,i)))]
  world.dispose()
  if(!pieces[0])continue
  const before=pieces[0]
  for(const volume of volumes)pieces=pieces.flatMap(p=>subtract(p,volume))
  if(pieces.length===1&&pieces[0]===before)continue
  crag.visible=false;result.replaced.push(crag)
  const toLocal=crag.parent.matrixWorld.clone().invert()
  for(const p of pieces){
   const mesh=new T.Mesh(new ConvexGeometry(p.verts).applyMatrix4(toLocal),crag.material)
   mesh.name='Rock mass';mesh.castShadow=crag.castShadow;mesh.receiveShadow=crag.receiveShadow
   mesh.userData.cut=true
   crag.parent.add(mesh);result.pieces.push(mesh)
  }
 }
 return result
}
/** Undo a carve, so a cue can carve a different stage of the cut. */
export function uncarve({pieces,replaced,hidden}){
 for(const m of pieces){m.parent.remove(m);m.geometry.dispose()}
 for(const m of [...replaced,...hidden])m.visible=true
}
