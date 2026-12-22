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
 const skin=papa?'c67d50':boy?'d78354':ma?'ba704c':old?'b06b48':chief?'88746b':'827e86',hair=old?'d8cad0':'201924'
 const cloak=papa?'34479c':boy?'ab2236':ma?'10655f':old?'e66120':chief?'841532':['484459','57546a','383153','69635d','235359','502046'][id-4]
 const shirt=papa?'c9b48c':boy?'b7783d':ma?'144045':old?'ab411e':'222235'
 const g=G(null,kind),body=G(g,'Body'),h=G(body,'Head',[0,0,3])
 const rows=[[-.55,.06,.121,-.195],[-.531,.162,.245,-.13],[-.464,.266,.324,-.084],[-.28,.382,.398,-.026],[-.11,.458,.45,0],[.063,.471,.455,0],[.29,.472,.451,.014],[.44,.408,.396,.036],[.561,.291,.29,.044],[.63,.116,.15,.04],[.65,.01,.02]]
 F(h,rows,skin)
 for(let s of [-1,1]){
 O(h,[s*.461,.003,-.083],[.105,.079,.175],skin).rotation.y=.24*s
 O(h,[s*.493,-.064,-.08],[.046,.021,.09],boy?'a34b39':'753933')
 S(h,[[.469*s,-.09,-.104],[.489*s,-.089,-.048],[.521*s,-.078,-.068]],.01)
 }
 if(boy){
 O(h,[0,.075,.333],[.506,.488,.37],hair)
 for(let i=-4;i<=4;i++){
 let x=i*.108,y=-.415+.83*x*x,z=.517-.22*x*x-.042*sin(i*1.5)
 let a=O(h,[x,y,z],[.12,.135,.213-.033*sin(i)],hair)
 a.rotation.y=i===4?-.53:.78
 S(h,[[x-.095,y-.066,z-.129],[x-.064,y-.147,z+.013],[x+.056,y-.104,z+.127]],.015,'493239')
 }
 for(let s of [-1,1]){O(h,[s*.425,-.113,.233],[.077,.124,.264],hair).rotation.x=-.22;S(h,[[s*.442,-.203,.3],[s*.409,-.216,.29],[s*.414,-.197,.005]],.038,hair)}
 }
 if(papa){
 // The boy's hair grown out, with a moustache.
 O(h,[0,.17,.06],[.475,.375,.46],hair)
 O(h,[0,.08,.325],[.503,.482,.36],hair)
 for(let i=-4;i<=4;i++){
 const x=i*.106,y=-.4+.8*x*x,z=.49-.24*x*x,a=O(h,[x+.03,y,z],[.115,.12,.19],hair);a.rotation.y=-.62
 S(h,[[x-.05,y-.1,z+.1],[x+.03,y-.125,z+.02],[x+.09,y-.08,z-.09]],.012,'493239')
 }
 for(let s of [-1,1]){
 O(h,[s*.43,-.1,.19],[.07,.12,.27],hair).rotation.x=-.2
 O(h,[.083*s,-.43,-.226],[.1,.034,.031],hair).rotation.y=.2*s
 }
 }
 if(ma){
 O(h,[0,.132,.214],[.506,.489,.472],hair)
 for(let s of [-1,1]){O(h,[.23*s,-.332,.402],[.298,.106,.135],hair).rotation.y=.43*s
 for(let i=0;i<4;i++)S(h,[[.02*s,-.454,.5+i*.025],[.233*s,-.459,.396+i*.025],[.447*s,-.32,.246+i*.025]],.009,'665062')
 }
 const hem=[[-.69,-.04,-1.04],[-.572,-.28,-.45],[-.532,-.315,.092],[-.436,-.42,.417],[0,-.481,.704],[.436,-.42,.417],[.532,-.315,.092],[.572,-.28,-.45],[.69,-.04,-1.04]]
 const path=new T.CatmullRomCurve3(hem.map(p=>V(...p)))
 grid(h,58,22,(i,j)=>{let p=path.getPoint(i/58),u=j/22;return [p.x*(1-.8*u**2),p.y+1.08*u,p.z+.13*sin(u*PI)-.6*u**3]},cloak)
 L(h,hem,.039,'0f544f');L(h,hem.map(([x,y,z])=>[x,y-.032,z]),.012,gold)
 O(h,[0,-.455,.244],[.043,.017,.051],'c01927')
 const ring=mesh(h,new T.TorusGeometry(.051,.009,7,24),gold,[.086,-.514,-.202]);ring.rotation.x=1.57
 }
 if(old){
 for(let i=0;i<24;i++){let a=i*.176-.39;O(h,[.431*cos(a),.426*sin(a),.228+.043*sin(i*2)],[.079,.091,.14],hair)}
 for(let i=-1;i<=1;i++)S(h,[[-.243,-.389,.277+.036*i],[0,-.446,.27+.036*i],[.243,-.389,.277+.036*i]],.017,'fde2b0')
 O(h,[0,-.459,.279],[.023,.01,.083],'c62322')
 for(let s of [-1,1])O(h,[.119*s,-.418,-.226],[.136,.046,.042],hair).rotation.y=.265*s
 }
 if(kind==='mob'){
 h.scale.set(.92+.07*(id%3),1,.98+.048*(id%3))
 if(id===5||id===8){
 O(h,[0,.07,.36],[.505,.456,.366],black)
 for(let s of [-1,1])for(let j=0;j<6;j++)
 L(h,[[s*.17,-.324,.58],[s*(.436+j*.012),-.23+j*.075,.319],[s*.52,.02+j*.061,-.28],[s*(.56+sin(j)*.09),.13+j*.08,-.81]],.079,black,[1,1,.86,.14])
 }else if(id===6||id===7)for(let j=0;j<8;j++)O(h,[(j-3)*.09,.016,.505+.043*sin(j*4)],[.131,.425,.15],id===6?'302435':'878396').rotation.y=.416
 }
 if(chief){
 for(let s of [-1,1]){
 S(h,[[s*.064,-.442,.27],[s*.18,-.421,.356],[s*.382,-.268,.39]],.009,'593537')
 S(h,[[s*.34,-.333,-.12],[s*.358,-.285,-.209],[s*.294,-.227,-.37]],.012,'432937')
 const loop=mesh(h,new T.TorusGeometry(.067,.011,8,26),gold,[s*.501,-.05,-.267]);loop.rotation.x=PI/2
 }
 for(let i=0;i<4;i++)S(h,[[.241+i*.009,-.352,.407-i*.022],[.282+i*.012,-.345,.382-i*.023],[.29+i*.007,-.341,.355-i*.022]],.006,'552534')
 }
 const eyes=[]
 for(let s of [-1,1]){
 const parent=G(h,'Eye socket',[s*.208,-.401,.016])
 parent.rotation.z=s*.392
 const e=G(parent,'Lids'),pupil=G(e,'Gaze')
 let size=evil?.112:boy?.113:.098
 O(parent,[0,.021,-.014],[.186,.04,.162],evil?'423440':boy?'813a39':'834537')
 O(e,[0,.002,0],[.172,.066,size+.013],ink)
 const sclera=O(e,[0,-.007,0],[.163,.068,size],evil?'1c1125':white)
 O(pupil,[0,-.072,0],[.077,.017,.083],ink)
 const iris=O(pupil,[0,-.081,0],[.063,.015,.07],evil?'ffae19':ma?'996442':'914923')
 O(pupil,[0,-.092,0],[.043,.012,.053],evil?'fff590':'150e1c')
 O(pupil,[-.022,-.106,.033],[.019,.009,.018],'fffede')
 O(pupil,[.033,-.102,-.023],[.009,.008,.009],'ffdd97')
 S(e,[[-.18,.001,.014],[-.114,-.045,size*.82],[0,-.047,size+.007],[.109,-.042,size*.84],[.18,.001,.005]],.014)
 const b=G(parent,'Brow',[0,-.034,.188])
 S(b,[[-s*.153,.014,.003],[-s*.071,-.022,.018],[s*.062,-.019,.02],[s*.18,.02,-.025]],old?.036:.029,old?hair:ink)
 for(let j=0;j<(boy?1:3);j++)S(parent,[[-s*.095,.008,-.124-j*.023],[s*.021,.003,-.155-j*.024],[s*.169,.018,-.091-j*.028]],.006,boy?'833d39':'4f3237')
 if(!boy)S(h,[[.118*s,-.432,-.157],[.199*s,-.379,-.246],[.232*s,-.32,-.363]],.009,'663939')
 if(boy)for(let j=0;j<5;j++){let x=.183+j*.031;O(h,[s*x,-.45*Math.sqrt(1-(x/.44)**2)-.007,-.166+.014*sin(j*5)],[.008,.008,.007],'934235')}
 eyes.push({s,e,b,pupil,sclera,iris})
 }
 if(!boy)for(let j=0;j<3;j++)S(h,[[-.257,-.361,.348+j*.034],[.013,-.435+j*.009,.338+j*.034],[.25,-.362,.35+j*.034]],.005,'704044')
 F(h,[[-.185,.018,.026,-.437],[-.154,.087,.061,-.46],[-.118,.072,.081,-.467],[.035,.041,.053,-.431],[.154,.048,.03,-.417]],skin)
 for(let s of [-1,1]){O(h,[s*.061,-.465,-.146],[.04,.045,.032],skin);O(h,[s*.052,-.501,-.161],[.023,.012,.011],'4c2631')}
 S(h,[[-.043,-.53,-.129],[-.013,-.548,-.111],[.032,-.541,-.115]],.008,'ffd28c')
 const lips=G(h,'Lips',[0,-.424,-.301])
 const width=evil?.274:.158
 const mouth=grid(lips,8,36,(i,j)=>{const x=j/18-1;return [width*x,(evil?.102:.032)*x*x-.009,((i/8-.5)*.16*(1-x*x)**.64)+(evil?.098:-.034)*x*x]},'2a111f')
 const teeth=G(lips,'Teeth')
 if(evil)for(let i=-5;i<=5;i++){
 let u=i/7.4;const a=mesh(teeth,new T.ConeGeometry(.022,.075+.039*(Math.abs(i)===4),6),cream,[u*width,.121*u*u-.027,.042+.032*u*u])
 a.rotation.x=-PI/2
 }
 S(h,[[-.12,-.393,-.361],[0,-.425,-.382],[.12,-.393,-.361]],.009,'833632')
 const tear=G(h,'Tear')
 O(tear,[0,0,0],[.027,.021,.046],'86cce4')
 O(tear,[-.007,-.018,.014],[.011,.008,.016],'fffede')
 F(body,[[.98,.36,.258],[1.18,.457,.28],[1.86,.411,.25],[2.17,.538,.285],[2.33,.568,.24],[2.44,.245,.214]],shirt,.032)
 O(body,[0,0,2.45],[.234,.215,.391],skin)
 const wrap=G(body,'Shawl',[0,0,2.346])
 F(wrap,[[-.31,.57,.365],[-.252,.639,.396],[-.14,.647,.39],[-.07,.59,.398],[.046,.555,.36],[.13,.428,.32],[.152,.203,.184]],cloak,.018)
 for(let i of [-.252,-.216,-.076]){
 let pts=Array.from({length:21},(_,j)=>{let a=(j-10)*.155;return [.65*sin(a),-.418*cos(a),i+.044*sin(a*2+.4)]})
 L(wrap,pts,i===-.252?.014:.007,i===-.076?'371f2e':gold)
 }
 for(let j=-4;j<=4;j++)for(let k=0;k<4;k++){
 let a=j*.27;O(wrap,[.636*sin(a)+.018*sin(k*1.57),-.409*cos(a),-.133+.02*cos(k*1.57)+.023*sin(j)],[.01,.01,.012],ma?'6db091':'f9904b')}
 if(old)for(let j=-12;j<=12;j++)O(body,[j*.031,-.334,1.715+.0023*j*j],[.036,.036,.036],'5f281d')
 const arms=[],legs=[],palms=[]
 for(let s of [-1,1]){
 const top=limb(body,shirt,.165),low=limb(body,skin,.114),palm=hand(body,skin)
 palms.push(palm);palm.scale.x=-s
 const elbow=O(body,[0,0,0],[.14,.134,.14],shirt)
 arms.push((p,q,r=0)=>{let a=V(s*.47,0,2.215);top(a,q);low(q,p);elbow.position.copy(q);palm.visible=true;palm.position.copy(p);palm.rotation.set(-PI+r,0,0)})
 let upper=limb(g,'302439',.184),lower=limb(g,'372942',.14),foot=O(g,[0,0,0],[.144,.251,.107],'241c2c')
 legs.push((k,f)=>{upper(V(s*.217,0,1.15),k);lower(k,f);foot.position.copy(f);foot.position.y-=.09})
 }
 function pose(t,{yaw=0,tilt=0,pitch=0,gaze=0,up=0,blink=0,talk=0,fear=0,grin=0,drop=-1,turn=false,run=false,crawl=false,sit=false}={}){
 let wave=sin(t*3),phase=t*12,z=.018*wave+(run?.12*Math.abs(sin(phase)):0)
 body.position.set(0,crawl?.71:0,(sit?-.99:crawl?-.153:0)+z)
 body.rotation.x=crawl?1.028+.038*wave:run?.197:.008*wave
 h.rotation.set(pitch+.018*cos(3*t)-(crawl?.932:run?.19:0),tilt+.017*wave,yaw+.026*sin(t*2),'ZXY')
 wrap.rotation.y=.073+.025*wave
 for(let {s,e,b,pupil,sclera,iris} of eyes){
 e.scale.z=(1-.96*blink)*(1+.1*fear-.22*grin)
 b.rotation.y=s*(evil?-.31:.08+.49*fear);b.position.z=.176+.032*fear+.008*sin(t*4)-.018*grin
 pupil.scale.set(turn?.65:1,1,turn?.65:1);pupil.position.set(gaze*.052-s*.003,0,up*.034)
 sclera.material.color.set('#'+(turn||evil?'160e25':white))
 iris.material.color.set('#'+(turn||evil?'ffcc0e':ma?'996442':'914923'))
 }
 lips.scale.set(.86+.15*grin,.84+.15*grin,(evil?.478:.038)+talk*.48+.246*fear+grin*.56)
 teeth.visible=grin>.18||talk>.18
 tear.visible=drop>=0&&drop<=1
 tear.position.set(-.208+.041*drop,-.443+.031*drop+.041*drop**2,-.089-.41*Math.max(0,drop)**1.5)
 for(let i=0;i<2;i++){
 let s=i*2-1,v=s*sin(phase),w=s*cos(phase)
 if(crawl){
 let local=(x,y,h)=>V(x,y,h).sub(body.position).applyAxisAngle(V(1,0,0),-body.rotation.x)
 arms[i](local(s*.691,-1.934-.568*v,.137+.454*Math.max(0,w)),local(s*1.007,-1.354-.31*v,.857+.203*Math.max(0,w)),.129)
 legs[i](V(s*.62,.36+.32*v,.37),V(s*.478,1.19+.38*v,.18))
 }else if(run){
 arms[i](V(s*.52,-.48+.872*v,1.77-.39*v),V(s*.633,.148+.58*v,1.592),1.61-.672*v)
 legs[i](V(s*.23,-.16-.49*v,.67+.145*v),V(s*.25,.17-.591*v,.127+.49*Math.max(0,-w)))
 }else{
 arms[i](sit?V(s*.401,-.628,1.318):V(s*.558,-.19,1.11),sit?V(s*.707,-.13,1.649):V(s*.64,.017,1.66),sit?1.1:0)
 legs[i](sit?V(s*.68,-.32,.278):V(s*.224,0,.63),sit?V(-s*.25,-.631,.131):V(s*.24,0,.102))
 }
 }
 }
 return {g,h,body,pose,arms,legs,palms,eyes,skin}
}


