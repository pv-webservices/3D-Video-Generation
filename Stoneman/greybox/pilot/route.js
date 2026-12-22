import * as T from 'three'
import {V} from '../terrain.js'
const clamp=t=>Math.max(0,Math.min(1,t))
// The schematic road from Gehlaur around the hill to the hospital, drawn over the overhead view.
const road=new T.CatmullRomCurve3([[-8,-31],[-14,-27],[-16,-14],[-19,-7],[-19,3],[-17,13],[-13,20],[-12,26],[-4,28],[6,26]].map(([x,y])=>V(x,y,-12)))
const points=road.getSpacedPoints(200)
// Label offsets from the route's ends, in pixels.
export const LABELS={GEHLAUR:[0,6,-59],HOSPITAL:[200,-30,-111]}
/** A dark rounded label with cream capitals, centred at (x, y). */
export function tag(c,text,x,y){
 c.fillStyle='#241c31';c.beginPath();c.roundRect(x-92,y-21,184,46,10);c.fill()
 c.font='bold 26px Arial';c.textAlign='center';c.fillStyle='#fff6dd';c.fillText(text,x,y+11)
}
/** A filled dot. */
export function dot(c,p,r,color){
 c.fillStyle=color;c.beginPath();c.arc(...p,r,0,Math.PI*2);c.fill()
}
/**
 * @param {CanvasRenderingContext2D} c 720 × 1280 overlay context
 * @param {(p:T.Vector3)=>number[]} pos world point to canvas pixels
 * @returns {(f:number,opacity?:number,options?:{labels?:string[],dash?:number[]})=>number[][]}
 *   draws the route at frame f and returns its pixels. Options pick the labels and a dash pattern.
 */
export function routeOverlay(c,pos){
 return function route(f,opacity=1,{labels=['GEHLAUR','HOSPITAL'],dash=[]}={}){
  const progress=clamp((f-208)/86)
  const pts=points.map(pos),last=Math.floor(progress*200)
  c.save();c.globalAlpha=opacity
  c.lineCap=c.lineJoin='round';c.setLineDash(dash)
  for(const [width,color] of [[17,'#391f30'],[10,'#ffcc4b']]){
   c.beginPath()
   for(let i=0;i<=last;i++)c.lineTo(...pts[i])
   c.lineWidth=width;c.strokeStyle=color;c.stroke()
  }
  for(const i of [0,200,last]){
   dot(c,pts[i],15,'#321f36');dot(c,pts[i],10,i===last?'#fff8dd':'#ffad34')
  }
  c.setLineDash([])
  for(const text of labels){
   const [i,x,y]=LABELS[text]
   tag(c,text,pts[i][0]+x,pts[i][1]+y)
  }
  c.restore()
  return pts
 }
}
