import {face} from './portrait.js'
import * as T from 'three'
import {group as G,mesh,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold,cream} from './forms.js'
const black='171424',white='fff1d3'
export function limb(g,c,w){
 const a=O(g,[0,0,0],[w,w,1],c)
 return (p,q)=>{a.position.lerpVectors(p,q,.5);a.scale.z=p.distanceTo(q)*.57+w*.24;a.quaternion.setFromUnitVectors(V(0,0,1),q.clone().sub(p).normalize())}
}
export function hand(g,c){
 const p=G(g,'Palm')
 O(p,[0,0,0],[.146,.064,.158],c)
 for(let j=-1;j<=2;j++){
 let x=(j-.5)*.068,h=.33-.023*(j-.5)**2
 L(p,[[x,.005,.061],[x*1.14,-.015,.18],[x*1.34,-.034,h],[x*1.34,-.05,h+.015]],.036,c,[1,.95,.83,.35])
 S(p,[[x*1.08-.024,-.05,.174],[x*1.08,-.051,.17],[x*1.08+.022,-.049,.18]],.003,'79392d')
 }
 L(p,[[.076,.004,-.061],[.163,-.03,.013],[.228,-.073,.108],[.226,-.08,.125]],.058,c,[1,.84,.65,.32])
 S(p,[[-.068,-.051,-.045],[.023,-.064,.01],[.105,-.042,.014]],.004,'743433')
 return p
}
export function actor(kind,id=0){
 const boy=kind==='boy',ma=kind==='ma',old=kind==='priest',chief=kind==='chief',evil=chief||kind==='mob',papa=kind==='papa'
 const skin=papa?'d08a5e':boy?'ed9369':ma?'c67655':old?'c98257':chief?'a59ba3':['978090','8685a1','af9491','958e9c','95868a'][id-4],hair=old?'d8cad0':'201924'
 const cloak=papa?'34479c':boy?'ab2236':ma?'10655f':old?'e66120':chief?'4f254d':['484459','57546a','383153','69635d','235359','502046'][id-4]
 const shirt=papa?'c9b48c':boy?'b7783d':ma?'144045':old?'ab411e':'222235'
 const g=G(null,kind),body=G(g,'Body'),h=G(body,'Head',[0,0,3])
 const portrait=face(h,kind,id,skin),mouth={smile:0,tear:-1}
 /** Each eye can change, close or look on its own. pose() resets them. */
 const eyes=[-1,1].map(d=>({s:d,pupil:G(h,'eye light',[d*.158,-.362,.006]),change:0,lid:0,gaze:null}))
 F(body,[[.98,.36,.258],[1.18,.457,.28],[1.86,.411,.25],[2.17,.538,.285],[2.33,.568,.24],[2.44,.245,.214]],shirt,.032)
 F(body,[[2.31,.247,.245],[2.52,.207,.193],[2.89,.172,.181]],skin)
 const wrap=G(body,'Shawl',[0,0,2.346])
 F(wrap,[[-.31,.57,.365],[-.252,.639,.396],[-.14,.647,.39],[-.07,.59,.398],[.046,.555,.36],[.13,.428,.32],[.152,.203,.184]],cloak,.018)
 for(let i of [-.252,-.216,-.076]){
 let pts=Array.from({length:21},(_,j)=>{let a=(j-10)*.155;return [.65*sin(a),-.418*cos(a),i+.044*sin(a*2+.4)]})
 L(wrap,pts,i===-.252?.014:.007,i===-.076?'371f2e':gold)
 }
 for(let j=-4;j<=4;j++)for(let k=0;k<4;k++){
 let a=j*.27;O(wrap,[.636*sin(a)+.018*sin(k*1.57),-.409*cos(a),-.133+.02*cos(k*1.57)+.023*sin(j)],[.01,.01,.012],ma?'6db091':'f9904b')}
 if(old)for(let j=-12;j<=12;j++)O(body,[j*.031,-.334,1.715+.0023*j*j],[.036,.036,.036],'5f281d')
 for(let s of [-1,1]){
  for(let j=0;j<13;j++){
   let a=.095*j+.056,z=-.2+.032*cos(7*a)
   S(wrap,[[s*.643*sin(a),-.415*cos(a),z],[s*.644*sin(a+.01),-.416*cos(a+.01),z+.021],[s*.642*sin(a+.02),-.415*cos(a+.02),z+.029]],.0037,'401f33')
  }
  for(let j=0;j<4;j++){
   let z=1.324+j*.184
   S(body,[[s*.397,-.113,z],[s*.286,-.213,z-.084],[s*.075,-.274,z-.13]],.007,ma?'102932':boy?'803e2a':old?'702135':'16112b')
  }
 }
 if(ma||boy||old){
  let fall=G(body,'selvedge')
  function path(u,v){
   if(ma)return [-.47+.74*u+v*.257,-.297-.165*(1-T.MathUtils.smoothstep(u,.02,.28))-.035*sin(PI*u)-.013*cos(v*23),2.12-1.097*u+.078*v]
   if(old)return [.237-.584*u+v*.278,-.318-.109*(1-T.MathUtils.smoothstep(u,.01,.31))-.038*sin(PI*u)+.015*sin(18*v),2.331-u*1.32-.127*v]
   return [-.363+.041*sin(4*u)+.208*v,-.37-.078*cos(PI*u)+.012*sin(19*v),2.246-u*1.33+.055*v]
  }
  let a=Array.from({length:28},(_,j)=>j/27)
  grid(fall,27,20,(i,j)=>path(i/27,j/20),cloak)
  for(let v of [.03,.126,.85,.96])L(fall,a.map(u=>path(u,v)),.006,gold)
  for(let j=0;j<10;j++){
   let [x,y,z]=path((j+.6)/10,.5)
   if(ma)O(fall,[x,y-.017,z],[.013,.011,.025],gold).rotation.y=.46
   if(boy){
    let q=path(.995,j/9)
    L(fall,[q,[q[0]+.003,q[1],q[2]-.068]],.008,'e8a353')
    S(fall,[path(j/11,.23),path(j/11+.009,.5),path(j/11,.83)],.004,'652038')
   }
  }
 }
 if(chief){
  for(let i=-4;i<=4;i++){
   let x=i*.116
   L(body,[[x,-.421,2.159+.165*x*x],[x,-.412,2.019+.17*x*x],[x*1.063,-.377,1.926+.53*x*x]],.041,'cca578',[.68,1,.022])
   O(body,[x,-.411,2.17+.165*x*x],[.048,.042,.041],gold)
  }
 }
 const arms=[],legs=[],grips=[],palms=[]
 for(let s of [-1,1]){
 const top=limb(body,shirt,.165),low=limb(body,skin,.114),palm=hand(body,skin)
 palm.scale.x=-s
 const fist=G(body,'running fist')
 O(fist,[0,0,.056],[.133,.104,.129],skin)
 for(let j=-1;j<=2;j++){
  let x=(j-.5)*.061
  L(fist,[[x,-.046,.053],[x,-.08,.132],[x,-.011,.177],[x,.067,.131]],.033,skin)
 }
 L(fist,[[.079,.023,.018],[.142,-.023,.086],[.092,-.072,.134],[.038,-.098,.132]],.044,skin)
 fist.scale.x=-s;fist.visible=false;grips.push({fist,palm});palms.push(palm)
 const elbow=O(body,[0,0,0],[.14,.134,.14],shirt)
 arms.push((p,q,r=0)=>{let a=V(s*.47,0,2.215);top(a,q);low(q,p);elbow.position.copy(q);palm.position.copy(p);palm.rotation.set(-PI+r,0,0);palm.visible=!fist.visible;fist.position.copy(palm.position);fist.rotation.copy(palm.rotation)})
 let upper=limb(g,'302439',.184),lower=limb(g,'372942',.14),foot=O(g,[0,0,0],[.144,.251,.107],'241c2c')
 legs.push((k,f)=>{upper(V(s*.217,0,1.15),k);lower(k,f);foot.position.copy(f);foot.position.y-=.09})
 }
 function pose(t,{yaw=0,tilt=0,pitch=0,gaze=0,up=0,blink=0,talk=0,fear=0,grin=0,drop=-1,turn=false,run=false,crawl=false,sit=false,smile=0,doubt}={}){
 let wave=sin(t*3),phase=t*12,z=.018*wave+(run?.12*Math.abs(sin(phase)):0)
 body.position.set(0,crawl?.71:0,(sit?-.99:crawl?-.153:0)+z)
 body.rotation.x=crawl?1.028+.038*wave:run?.197:.008*wave
 body.rotation.y=(run?.074*sin(phase):crawl?.073*cos(phase):.018*sin(2.3*t))
 body.rotation.z=run?.164*cos(phase):crawl?.117*sin(phase):.053*sin(2*t)+(sit?0:.31*yaw)+(old?-.081:chief?.071:0)
 wrap.rotation.y=(ma?.17:boy?-.105:chief?.007:.083)+.022*wave
 h.position.y=evil?-.068:ma?-.034:-.021
 for(const q of eyes){q.change=turn||evil?1:0;q.lid=0;q.gaze=null}
 mouth.smile=smile;mouth.tear=papa?1:-1
 for(const q of grips)q.fist.visible=run
 portrait.place(t,{yaw,pitch:pitch-(crawl?.932:run?.19:0),tilt,look:gaze,up,blink,say:talk,fear,grin,drop,doubt})
 for(let i=0;i<2;i++){
 let s=i*2-1,v=s*sin(phase),w=s*cos(phase)
 if(crawl){
 let local=(x,y,h)=>V(x,y,h).sub(body.position).applyQuaternion(body.quaternion.clone().invert())
 let stride=((phase/(2*PI)+(i?.5:0))%1+1)%1,travel=Math.max(0,stride*2-1)
 let backward=2.52*(stride-T.MathUtils.smoothstep(travel,0,1)-.25)
 arms[i](local(s*.691,-1.893+backward,.112+.419*sin(PI*travel)**2),local(s*1.007,-1.354-.31*v,.857+.203*Math.max(0,w)),.129)
 legs[i](V(s*.62,.36+.32*v,.37),V(s*.478,1.19+.38*v,.18))
 }else if(run){
 arms[i](V(s*.52,-.48+.872*v,1.77-.39*v),V(s*.633,.148+.58*v,1.592),1.61-.672*v)
 legs[i](V(s*.23,-.16-.49*v,.67+.145*v),V(s*.25,.17-.591*v,.127+.49*Math.max(0,-w)))
 }else{
 arms[i](sit?V(s*.401,-.628,1.318):V(s*.558,-.19,1.11),sit?V(s*.707,-.13,1.649):V(s*.64,.017,1.66),sit?1.1:0)
 legs[i](sit?V(s*.68,-.32,.278):V(s*.224,0,.63),sit?V(-s*.25,-.631,.131):V(s*.24,0,.102))
 }
 const {palm}=grips[i]
 if(crawl)palm.quaternion.copy(body.quaternion).invert().multiply(new T.Quaternion().setFromEuler(new T.Euler(1.63,0,s*.166)))
 }
 }
 return {g,h,body,pose,arms,legs,palms,eyes,mouth,skin,grips,paint:()=>portrait.paint(eyes,mouth)}
}
