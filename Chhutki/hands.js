import * as T from 'three'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold,cream} from './forms.js'
const dark='181323',hair='211827',brass='f2a52d',ruby='bf1033',pearl='fff3cc',kajal='240e20'
const ring=(g,p,r,w,c)=>M(g,new T.TorusGeometry(r,w,7,42),c,p)
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i))
const sides=[-1,1]
export function palm(g,c,bangles=false){
 const hand=G(g,'hand')
 O(hand,[0,0,-.032],[.046,.024,.058],c)
 for(let j=0;j<4;j++){
  let x=(j-1.5)*.021,h=[.074,.084,.077,.059][j],z=-.062-h
  L(hand,[[x,0,-.052],[x*1.08,.002,-.082],[x*1.14,-.005,z+.023],[x*1.1,-.017,z]],.0112,c,[1.1,1,.88,.7])
  O(hand,[x*1.1,-.017,z],[.008,.008,.009],c)
  O(hand,[x*1.11,-.022,z+.006],[.0055,.003,.008],bangles?'9c1f2b':'d58765')
  S(hand,[[x-.006,-.011,-.091],[x,-.012,-.093],[x+.006,-.011,-.092]],.0007,'853e38')
 }
 L(hand,[[-.026,0,-.014],[-.052,-.001,-.044],[-.061,-.014,-.073]],.015,c,[1.3,1,.68])
 O(hand,[-.061,-.014,-.073],[.01,.01,.011],c)
 L(hand,[[0,0,-.014],[0,0,.045],[0,.006,.157],[0,.014,.29]],.041,c,[.98,.9,1.18,1.35])
 if(bangles)for(let j=0;j<7;j++)ring(hand,[0,0,.023+.009*j],.046,j%3?.0045:.005,j%3?ruby:brass)
 return hand
}
