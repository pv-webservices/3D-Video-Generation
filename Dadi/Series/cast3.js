// Part 3: Chhotu on his feet, and the two women in the photograph.
import * as T from 'three'
import {face} from './portrait.js'
import {COLORS,arm,leg,ring} from './cast.js'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,PI,cos,sin} from '/Chhutki/forms.js'
const sides=[-1,1],list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i))
/** Extra poses for Chhotu. All of these have legs, so he can be seen whole. */
export function onHisFeet(boy){
 const {skin,shorts}=COLORS.chhotu,small={size:.82}
 const pose=(name,arms)=>{const q=G(boy.g,name);q.visible=false;boy.poses[name]=q
  F(q,[[.44,.11,.085,0,-.088],[.6,.1,.092,0,-.082],[.76,.095,.1,0,-.07]],shorts,.02);F(q,[[.44,.11,.085,0,.088],[.6,.1,.092,0,.082],[.76,.095,.1,0,.07]],shorts,.02);for(const d of sides)F(q,[[.435,.113,.088,0,d*.088],[.465,.112,.087,0,d*.088]],'e8edf5',.02)
  for(const d of sides){const l=leg(q);l.position.set(d*.085,0,.42);l.rotation.z=-PI/2+d*.16;l.scale.y=d}
  arms.forEach(a=>arm(q,skin,a,small));return q}
 const R=[.176,0,1.235],Le=[-.176,0,1.235],flip=a=>a.map(([x,y,z])=>[-x,y,z])
 const down=[[.176,0,1.235],[.232,.01,1.02],[.222,-.05,.83],[.214,-.08,.75]],hold=[R,[.25,-.12,1.03],[.115,-.33,1.05],[.07,-.385,1.075]],fright=[R,[.25,-.1,1.05],[.105,-.2,1.24],[.07,-.215,1.3]],push=[R,[.24,-.2,1.12],[.15,-.42,1.02],[.13,-.5,1.0]]
 pose('stand',[down,flip(down)]);pose('hold',[hold,flip(hold)]);pose('fright',[fright,flip(fright)]);pose('push',[push,flip(push)])
}
const P={skin:'b8926c',shade:'8c6a4c',cloth:'dccaa6',mid:'8d7355',dark:'5a4533',hair:'241c18',red:'98303a',deep:'6a2029',gilt:'c39a52'}
function headOf(g,role,z){const head=G(g,'head',[0,0,z]);return {head,paint:face(head,role,'c98f68')}}
/** Dadi at twenty, in the photograph. */
export function youngDadi(parent){
 const g=G(parent,'young Dadi'),{head,paint}=headOf(g,'young',1.53)
 F(g,[[.17,.25,.185],[.42,.225,.16],[.8,.185,.14],[.97,.15,.115]],P.cloth,.04);F(g,[[.165,.256,.19],[.205,.252,.187]],P.dark,.04)
 F(g,[[.93,.15,.11],[1.08,.165,.122],[1.2,.18,.124],[1.285,.17,.104],[1.34,.1,.075]],P.mid);F(g,[[1.28,.09,.08],[1.39,.058,.055],[1.5,.053,.055]],P.skin)
 const sash=(u,v)=>{const x=.185-.33*u+.06*(v-.5)*(1-u),z=.88+.46*u+(v-.5)*(.24-.1*u);return [x,-.142*Math.sqrt(Math.max(0,1-(x/.215)**2))-.012-.006*cos(v*PI*7)*(1-.5*u),z]};grid(g,24,24,(i,j)=>sash(i/24,j/24),P.cloth);for(const v of [0,1])L(g,list(20,u=>sash(u,v)),.008,P.dark)
 grid(g,14,10,(i,j)=>[-.19+.012*j-.02*(i/14),.1-.02*cos(j),1.34-.75*i/14],P.cloth)
 const dress={sleeve:P.mid,trim:P.dark,bangles:[P.cloth,P.dark,P.cloth],size:.88};for(const d of sides)arm(g,P.skin,[[d*.172,0,1.25],[d*.225,-.02,1.04],[d*.13,-.17,.93],[d*.06,-.195,.915]],dress)
 for(const d of sides){const l=leg(g,{skin:P.skin,shade:P.shade,thread:false});l.position.set(d*.085,-.03,.42);l.rotation.z=-PI/2+d*.14;l.scale.y=d}
 O(head,[0,.05,.045],[.133,.122,.145],P.hair);for(const d of sides){for(let j=0;j<9;j++){const f=j/8;L(head,list(12,u=>[d*(.002+.128*sin(1.5*u)),(-.134-.006*f)*cos(1.35*u)+.03*f,.118+.055*f-.135*u*u]),.0105,j%4===2?'4a3a30':P.hair)}O(head,[d*.121,-.03,-.07],[.008,.008,.011],P.gilt)}
 O(head,[0,.19,.0],[.07,.05,.065],P.hair);for(let i=0;i<9;i++)O(head,[-.07+.0175*i,.17,.06+.025*Math.cos((i-4)*.4)],[.012,.012,.012],'efe3c8')
 O(head,[.022,-.139,-.045],[.004,.004,.004],P.gilt);return {g,head,paint}
}
/** Kesar on her wedding day. Her feet are on back to front. veiled hides her face; open shows it. */
export function kesarBride(parent){
 const g=G(parent,'Kesar'),{head,paint}=headOf(g,'kesar',1.51)
 F(g,[[.19,.33,.25],[.3,.31,.235],[.55,.25,.185],[.85,.175,.13],[.98,.145,.11]],P.red,.05);for(const [z,w] of [[.185,.02],[.25,.012]])F(g,[[z,.336-(z-.185)*.2,.256-(z-.185)*.16],[z+w,.334-(z-.185)*.2,.254-(z-.185)*.16]],P.gilt,.05);for(let i=0;i<13;i++){const a=(i-6)*.24;O(g,[.29*sin(a),-.215*cos(a)-.004,.42],[.013,.006,.018],P.gilt)}
 F(g,[[.95,.146,.108],[1.08,.16,.12],[1.2,.172,.12],[1.285,.16,.1],[1.34,.095,.072]],P.deep);F(g,[[1.28,.088,.078],[1.39,.056,.054],[1.49,.052,.054]],P.skin)
 for(let r=0;r<3;r++)for(let i=0;i<13;i++){const a=(i-6)*.2;O(g,[(.085+.02*r)*sin(a),-.045-(.075+.012*r)*cos(a),1.335-.035*r-.035*cos(a)],[.0075,.0065,.0085],r===1?P.red:P.gilt)}
 for(const d of sides){arm(g,P.skin,[[d*.165,0,1.245],[d*.225,-.02,1.03],[d*.12,-.18,.95],[d*.05,-.205,.94]],{sleeve:P.deep,trim:P.gilt,bangles:[P.red,P.gilt,P.red],size:.86})
  const l=leg(g,{skin:P.skin,shade:P.shade,thread:false});l.position.set(d*.09,-.05,.42);l.rotation.z=PI/2-d*.62;l.scale.y=d;ring(l,[0,0,-.345],.038,.0055,P.gilt);for(let i=0;i<9;i++)O(l,[.041*cos(i*.7),.041*sin(i*.7),-.355],[.005,.005,.006],P.gilt)}
 O(head,[0,.05,.045],[.133,.122,.145],P.hair);for(const d of sides){for(let j=0;j<9;j++){const f=j/8;L(head,list(12,u=>[d*(.002+.128*sin(1.5*u)),(-.134-.006*f)*cos(1.35*u)+.03*f,.118+.055*f-.135*u*u]),.0105,P.hair)}for(let i=0;i<4;i++)O(head,[d*.122,-.035,-.06-.018*i],[.013-.002*i,.009,.01],P.gilt)}
 for(let i=0;i<7;i++)O(head,[0,-.142+.004*i,.075+.014*i],[.004,.004,.006],P.gilt);O(head,[0,-.152,.068],[.011,.005,.014],P.gilt);ring(head,[.03,-.142,-.06],.019,.0022,P.gilt).rotation.x=PI/2;L(head,[[.047,-.135,-.055],[.09,-.115,-.01],[.122,-.04,.01]],.0018,P.gilt)
 const hood=(gap,name)=>{const q=G(g,name),at=(a,v)=>{const drop=Math.min(1,v*2.1),low=Math.max(0,v-.42)/.58;return [sin(a)*(.02+.158*Math.sin(drop*PI/2)+.13*low+.007*sin(a*11)*low),.02-cos(a)*(.02+.165*Math.sin(drop*PI/2)+.05*low),1.722-.235*drop*drop-(.5+.12*(1-cos(a))/2)*low]}
  grid(q,30,64,(i,j)=>at(gap+(2*PI-2*gap)*j/64,i/30),P.red);L(q,list(44,u=>at(gap+(2*PI-2*gap)*u,1)),.009,P.gilt)
  if(gap)for(const a of [gap,2*PI-gap])L(q,list(26,u=>at(a,u)),.0095,P.gilt);for(let i=0;i<34;i++){const [x,y,z]=at((i*2.4)%(2*PI-2*gap)+gap,.25+.7*((i*.37)%1));O(q,[x*1.01,y*1.01-.002,z],[.006,.005,.007],P.gilt)}return q}
 const veiled=hood(0,'veil down'),open=hood(.72,'veil up');return {g,head,paint,show(face){veiled.visible=!face;open.visible=face;head.visible=face}}
}
