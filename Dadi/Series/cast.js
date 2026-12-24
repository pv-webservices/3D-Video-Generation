// The people of this story: Dadi, Chhotu, the sleepers on the roof, and what can be seen of Kesar.
import * as T from 'three'
import {face} from './portrait.js'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,V,PI,cos,sin,ink,gold} from '/Chhutki/forms.js'
export const COLORS={dadi:{skin:'c07a5a',cloth:'f1e7d3',trim:'a8212f',blouse:'2f7059',hair:'c4bcbf'},chhotu:{skin:'e39a68',vest:'f3efe6',shorts:'2f5f9e',hair:'1b1526'},kesar:{skin:'6f9c98',nail:'2a1626',bangle:'b0142c'}}
const sides=[-1,1],list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i)),mix=(p,q,k)=>p.map((v,i)=>v+(q[i]-v)*k)
export const ring=(g,p,r,w,c)=>M(g,new T.TorusGeometry(r,w,8,40),c,p)
const along=(o,a,b)=>{o.quaternion.setFromUnitVectors(V(0,0,1),V(...b).sub(V(...a)).normalize());return o}
/** A sleeve, a forearm and a closed hand along one path: shoulder, elbow, wrist, fingertips. */
export function arm(g,skin,[a,b,c,d],{sleeve,trim,bangles,size=1,open=false}={}){
 const low=mix(b,c,.12)
 L(g,[a,mix(a,b,.5),b,c],.047*size,skin,[1.12,1.08,1,.74]);O(g,c,[.043*size,.04*size,.043*size],skin)
 if(sleeve){L(g,[a,mix(a,b,.5),mix(a,b,.86)],.067*size,sleeve,[1.05,1.08,1]);L(g,[mix(a,b,.8),mix(a,b,.86),mix(a,b,.92)],.0685*size,trim)}
 const e=V(...d).sub(V(...c)),l=e.length(),u=e.clone().normalize(),s=V().crossVectors(u,V(0,-1,0)).normalize()
 for(let i=0;i<4;i++){
  const k=(i-1.5)*(open?.026:.02)*size,p=V(...c).addScaledVector(s,k),q=V(...d).addScaledVector(s,k*(open?1.35:.85)).addScaledVector(u,[-.012,.006,0,-.02][i])
  L(g,[p.toArray(),p.clone().lerp(q,.55).add(V(0,-.008,0)).toArray(),q.toArray()],.0125*size,skin,[1.4,1,.75]);O(g,q.toArray(),[.0095*size,.0095*size,.0095*size],skin)
 }
 const t=V(...c).addScaledVector(s,.045*size);L(g,[c,t.toArray(),t.clone().addScaledVector(u,l*.55).toArray()],.014*size,skin,[1.4,1,.7])
 for(let j=0;j<(bangles?3:0);j++)along(ring(g,mix(b,c,.76+.07*j),.046*size,.0055*size,bangles[j%bangles.length]),b,c)
}
/** Rubber chappals have a flat white sole. Kesar's is a wooden bridal sandal with a heel block, faded red velvet and gold studs. The toe is at +x. */
export function sandal(parent,kind,{studs=true}={}){
 const g=G(parent,kind),bride=kind==='kesar'
 const half=x=>x<-.07?.036*Math.sqrt(Math.max(0,1-((x+.07)/.036)**2)):x>.075?.047*Math.sqrt(Math.max(0,1-((x-.075)/.045)**2)):.036+(x+.07)/.145*.011-.008*Math.exp(-(((x+.01)/.04)**2))
 const slab=(z0,z1,c,k=1,from=-.106,to=.12)=>{
  const n=30,edge=[];for(let i=0;i<=n;i++){const x=from+(to-from)*(i/n);edge.push([x,-half(x)*k])}for(let i=n;i>=0;i--){const x=from+(to-from)*(i/n);edge.push([x,half(x)*k])}
  const shape=new T.Shape(edge.map(p=>new T.Vector2(...p)));return M(g,new T.ExtrudeGeometry(shape,{depth:z1-z0,bevelEnabled:false}),c,[0,0,z0])
 }
 if(bride){
  slab(-.02,-.002,'6d3426');slab(-.0025,.0015,'8f4a30',.93);slab(-.046,-.019,'4a2220',.9,-.106,-.03)
  for(const s of sides)for(let i=0;i<9;i++)O(g,[-.08+.022*i,s*(half(-.08+.022*i)+.0005),-.011],[.0045,.002,.0045],'d9a13b')
  for(let i=0;i<4;i++)S(g,[[-.08+.03*i,-.018+.012*(i%3),.002],[-.05+.035*i,-.012+.01*(i%3),.0022],[-.02+.03*i,-.016+.012*(i%3),.002]],.0011,'4a2220')
 }else{slab(-.014,-.006,'2c6fb8');slab(-.0065,.001,'f6f4ee',.985)}
 const strap=bride?'a3182c':'2f7fd0',w=bride?.0125:.0072
 for(const s of sides){
  const p=u=>[.068-.098*u,s*(.043*Math.sin(u*PI/2)**.85+.002),.002+.047*Math.sin(Math.min(1,u*1.08)*PI*.93)**.8*(1-.18*u)]
  L(g,list(14,p),w,strap,[.75,1,1.1,1.1,.95])
  if(bride&&studs)for(let i=1;i<8;i++){const q=p(i/8.2);O(g,[q[0],q[1]*1.02+s*.006,q[2]+w*.85],[.0036,.0036,.0036],'ffd98a')}
 }
 if(bride){O(g,[.068,0,.024],[.009,.009,.011],gold);O(g,[.068,0,.036],[.0065,.0065,.007],'ffd98a')}else O(g,[.068,0,.012],[.007,.007,.012],strap)
 return g
}
/** A bare foot and shin that swing from the knee, at the origin. Toes point to +x. */
export function leg(parent,{skin:c=COLORS.chhotu.skin,shade='c67a4c',thread=true}={}){
 const g=G(parent,'leg')
 const foot=G(g,'foot',[0,0,-.42])
 F(g,[[-.372,.0335,.036],[-.335,.029,.031],[-.28,.031,.034,.002],[-.2,.043,.047,.006],[-.12,.05,.053,.006],[-.04,.047,.05],[.02,.052,.054],[.05,.04,.045],[.062,.012,.012]],c)
 const cut=[[-.064,.034,.006,.006],[-.06,.035,.024,.024],[-.045,.039,.036,.034],[-.015,.05,.05,.037],[.02,.05,.047,.037],[.055,.041,.036,.04],[.09,.031,.026,.044],[.122,.023,.019,.0455],[.143,.019,.0155,.042],[.152,.018,.006,.03]]
 grid(foot,cut.length-1,30,(i,j)=>{const [x,z,h,w]=cut[i],a=PI*2*j/30,flat=Math.sin(a)<0?.74:1;return [x,w*cos(a),Math.max(.002,z+h*sin(a)*flat)]},c,true)
 O(foot,[-.012,-.034,.062],[.014,.008,.015],'eaa777')
 for(let i=0;i<5;i++){
  const y=-.034+.0165*i,r=[.0148,.0112,.0105,.0098,.009][i],x=[.176,.18,.174,.165,.153][i]
  L(foot,[[.132,y*.93,.02],[(x+.132)/2,y,.023],[x,y*1.04,.0145]],r,c,[1.1,1,.95]);O(foot,[x,y*1.04,.0145],[r*1.02,r*.98,r*.94],c);O(foot,[x+.004,y*1.04,.0145+r*.68],[r*.62,r*.6,r*.42],'f9d3b4')
  S(foot,[[x-.016,y*1.03-.005,.0145+r*.93],[x-.016,y*1.03,.0145+r*1.02],[x-.016,y*1.03+.005,.0145+r*.93]],.0009,'8d4c35')
 }
 S(foot,[[.05,-.0405,.03],[.02,-.0395,.02],[-.02,-.036,.018]],.0013,shade);for(let i=0;i<3;i++)S(g,[[.0435-.003*i,-.024,-.02-.016*i],[.05-.003*i,0,-.026-.016*i],[.0435-.003*i,.024,-.02-.016*i]],.0012,shade)
 // The black thread that Dadi ties on every child in the house.
 if(!thread)return Object.assign(g,{foot})
 const t=ring(g,[0,0,-.33],.0355,.0042,'120d18');t.rotation.y=.1;O(g,[.012,-.036,-.332],[.0075,.007,.0075],'120d18');L(g,[[.012,-.038,-.334],[.016,-.043,-.35],[.013,-.041,-.364]],.0026,'120d18')
 return Object.assign(g,{foot})
}
/** Kesar's hand rises from the wrist, along +z. Fingers are jointed so that they can hold and stroke. */
export function wetHand(parent,side=1){
 const {skin,nail,bangle}=COLORS.kesar,g=G(parent,'wet hand'),fingers=[],dark='4b7476',henna='6b3230'
 F(g,[[-.62,.05,.046],[-.4,.041,.037],[-.2,.031,.028],[-.06,.024,.021],[0,.03,.021]],skin);O(g,[0,0,.045],[.041,.018,.054],skin)
 for(let i=0;i<4;i++)L(g,[[(i-1.5)*.012,-.017,.0],[(i-1.5)*.017,-.0205,.045],[(i-1.5)*.021,-.016,.088]],.0042,dark,[.4,1,1.2])
 O(g,[0,-.0185,.045],[.012,.0035,.013],henna);for(let i=0;i<7;i++){const a=i*PI*2/7;O(g,[.019*cos(a),-.0175,.045+.021*sin(a)],[.0036,.003,.0042],henna)}
 const digit=(x,z,sizes,w,lean)=>{
  const root=G(g,'finger',[x,0,z]);root.rotation.y=lean;let at=root;const joints=[root]
  sizes.forEach((l,i)=>{
   const r=w*[1,.86,.7][i];O(at,[0,0,0],[r*1.24,r*1.2,r*1.2],dark);L(at,[[0,0,0],[0,-.001,l*.5],[0,0,l]],r,skin,[1.02,.86,.94])
   if(i<sizes.length-1){const next=G(at,'joint',[0,0,l]);joints.push(next);at=next}
   else{O(at,[0,0,l],[r*.92,r*.92,r*1.1],skin);L(at,[[0,-r*.55,l-.006],[0,-r*.75,l+.014],[0,-r*.2,l+.036]],r*.62,nail,[1,.9,.12]);S(at,[[-r*.5,-r,l*.25],[0,-r*1.1,l*.27],[r*.5,-r,l*.25]],.0012,henna);S(at,[[-r*.5,-r,l*.42],[0,-r*1.1,l*.44],[r*.5,-r,l*.42]],.0012,henna)}
  });joints.lean=lean;return joints
 }
 for(let i=0;i<4;i++)fingers.push(digit((i-1.5)*.0225,.09,[[.056,.047,.04],[.066,.055,.044],[.062,.052,.043],[.048,.04,.036]][i],.0102,(i-1.5)*.09))
 const thumb=digit(-side*.036,.022,[.05,.044],.0115,-side*.72)
 for(let j=0;j<6;j++)ring(g,[0,0,-.115-.0125*j],.0345+.0008*j,.0052,j%3===1?'d9a13b':j===4?'f1e7d3':bangle)
 /** curl bends every joint towards the viewer's side, spread fans the fingers; both 0 to 1. */
 g.hold=(curl,spread=.3,wave=0)=>{
  fingers.forEach((joints,i)=>{joints[0].rotation.y=joints.lean*(.35+1.7*spread);joints.forEach((q,k)=>{q.rotation.x=curl*[.55,.75,.6][k]+.05*sin(wave*2.3+i*1.3+k)})})
  thumb[0].rotation.set(curl*.45,-side*(.5+.5*spread),0);thumb[1].rotation.x=curl*.5
 }
 g.hold(.2);return g
}
/** Wet hair, two eyes and a mouth: all that Part 1 shows of her face. */
export function lurker(parent){
 const g=G(parent,'her face'),skin='26454e',eyes=[],hair='07060d'
 F(g,[[-.17,.022,.03,.02],[-.14,.06,.07,.02],[-.07,.098,.1,.02],[.02,.115,.113,.02],[.1,.108,.108,.02],[.16,.07,.08,.02],[.185,.002,.002,.02]],skin)
 L(g,[[0,-.094,.022],[0,-.107,-.03],[0,-.109,-.052]],.0095,'2a4c56',[.6,1,1.25]);for(const d of sides)O(g,[d*.0075,-.119,-.058],[.0035,.003,.0026],'0c121c');for(const d of sides)O(g,[d*.062,-.077,-.035],[.026,.02,.02],'2f5560')
 for(const d of sides){
  O(g,[d*.045,-.081,.022],[.036,.02,.032],'0c121c')
  const e=G(g,'eye',[d*.045,-.09,.022]);eyes.push(e)
  O(e,[0,0,0],[.0265,.02,.0215],'f3f7ff');const iris=G(e,'iris');iris.userData.moves=true
  O(iris,[0,-.0165,0],[.0125,.006,.0125],'b98a2c');ring(iris,[0,-.0205,0],.0112,.0018,'5a2f12').rotation.x=PI/2;O(iris,[0,-.0208,0],[.0046,.003,.0066],'090510');O(iris,[-.0045,-.0235,.005],[.0024,.001,.0026],'fffede')
  for(let i=0;i<5;i++){const a=i*1.31+d;L(e,[[.0245*cos(a),-.008,.0195*sin(a)],[.019*cos(a+.16),-.0125,.015*sin(a+.16)],[.0135*cos(a-.1),-.0155,.0115*sin(a-.1)]],.0008,'a02a35',[1,.8,.2])}
  L(g,[[d*.05,-.1,-.002],[d*.054,-.099,-.045],[d*.046,-.088,-.1]],.0042,'070a12',[1,.8,.2]);S(g,[[d*.013,-.101,.036],[d*.043,-.105,.05],[d*.077,-.092,.036]],.0042,'070a12')
  e.iris=iris
 }
 // Her bindi, half washed off.
 O(g,[0,-.094,.083],[.0085,.003,.0095],'8d1b2b');S(g,[[.002,-.096,.078],[.003,-.099,.066],[.002,-.1,.053]],.0022,'8d1b2b')
 const smile=G(g,'smile',[0,0,-.088]);{
  const at=u=>[.066*u,-.099+.034*u*u,.03*u*u],n=15
  L(smile,list(17,u=>{const [x,y,z]=at(2*u-1);return [x,y+.004,z-.004]}),.012,'08060e',[.1,.9,1,.9,.1])
  for(let i=0;i<n;i++){const u=(i/(n-1)*2-1)*.88,[x,y,z]=at(u),h=.0105*(1-.55*u*u)*(1+.18*sin(i*5));for(const s of sides)F(smile,[[z-.004-s*.0005,.0038,.003,y-.007,x],[z-.004+s*h*.55,.0034,.0026,y-.0085,x],[z-.004+s*h,.0004,.0004,y-.008,x]],'e6ead0',0,8)}
 }
 const strands=G(g,'hair');O(strands,[0,.045,.05],[.125,.1,.15],hair)
 for(let i=0;i<25;i++){
  const u=(i-12)/12,x=.128*u,gap=Math.abs(u)<.58?1:0;if(gap&&(i%3||i===12))continue;const y=-.098*Math.sqrt(1-.72*u*u)-.012
  L(strands,[[x*.25,-.01,.192],[x*.8,y*.72,.155],[x*(gap?1.18:1),y-.003,.06],[x*(gap?1.28:1.04),y-.004,-.05],[x*1.08+.01*sin(i*3),y+.006,-.2],[x*1.1+.016*sin(i*2),y+.02,-.42-.07*sin(i*7)]],gap?.0036:.0088,i%4?hair:'16222c',[.6,1,1,.9,.8,.1])
 }
 g.pose=({open=1,look=0,up=0,grin=0,t=0})=>{for(const e of eyes){e.visible=open>.03;e.scale.z=Math.max(.02,open);e.iris.position.set(.011*look,0,.008*up);e.iris.rotation.z=.32*look}smile.visible=grin>.01;smile.scale.set(.55+.5*grin,1,Math.max(.05,grin));strands.rotation.y=.012*sin(1.7*t)}
 return g
}
export function dadi(scene){
 const {skin,cloth,trim,blouse,hair}=COLORS.dadi,root=G(scene,'Dadi'),g=G(root,'body'),head=G(g,'head',[0,0,1.55]),paint=face(head,'dadi',skin),poses={}
 const pose=(name,build)=>{const q=G(g,name);q.visible=false;poses[name]=q;return build(q)??q}
 F(g,[[.06,.31,.212],[.42,.272,.18],[.8,.226,.166],[.97,.2,.142]],cloth,.03);F(g,[[.055,.316,.217],[.1,.311,.214]],trim,.03)
 F(g,[[.93,.19,.13],[1.05,.196,.137],[1.2,.21,.144],[1.284,.2,.122],[1.345,.13,.088]],blouse);F(g,[[1.27,.115,.094],[1.39,.071,.063],[1.52,.062,.063]],skin)
 for(let i=0;i<3;i++)S(g,[[-.05,-.043,1.4+.026*i],[0,-.064,1.392+.026*i],[.05,-.043,1.4+.026*i]],.0018,'8b4a3a')
 // The sari runs from the right hip over the left shoulder.
 const torso=x=>-.158*Math.sqrt(Math.max(0,1-(x/.238)**2))-.012
 const sash=(u,v)=>{const x=.215-.37*u+.075*(v-.5)*(1-u),z=.9+.46*u+(v-.5)*(.3-.14*u);return [x,torso(x)-.007*cos(v*PI*7)*(1-.5*u)-.006,z]}
 grid(g,30,28,(i,j)=>sash(i/30,j/28),cloth);for(const [v,w,c] of [[1,.0105,trim],[.93,.003,gold],[0,.0085,trim]])L(g,list(24,u=>sash(u,v)),w,c)
 for(const v of [.22,.45,.68])S(g,list(9,u=>{const [x,y,z]=sash(.08+.8*u,v);return [x,y-.004,z]}),.0022,'cbb99c')
 for(const d of sides){
  const wing=(u,v)=>[d*(.122+.075*u+.082*v+.008*sin(v*15+u*5)),.05+.05*v+.014*cos(v*15)-.165*u,1.655-.7*u+.016*sin(v*11)]
  grid(g,30,20,(i,j)=>wing(i/30,j/20),cloth);L(g,list(22,u=>wing(u,0)),.0085,trim);L(g,list(22,u=>wing(u,.09)),.0026,gold);for(const v of [.35,.65])S(g,list(9,u=>{const [x,y,z]=wing(.1+.85*u,v);return [x,y-.004,z]}),.002,'cbb99c')
 }
 O(g,[0,.09,1.4],[.2,.066,.3],cloth)
 // Hair, parted, with the end of the sari over it.
 O(head,[0,.047,.049],[.144,.136,.152],hair)
 for(const d of sides){
  for(let j=0;j<12;j++){const f=j/11;L(head,list(14,u=>[d*(.002+.133*sin(1.53*u)),(-.133-.008*f)*cos(1.4*u)+.022*f,.112+.062*f+.015*sin(u*5)-.151*u*u]),.009,j%4===2?'f1e9e6':j%5===1?'857d88':hair)}
  for(let i=0;i<3;i++)L(head,[[d*(.072+.005*i),-.061,.122],[d*(.119+.005*i),-.077,.018],[d*(.129+.005*i),-.1,-.1],[d*.118+.011*sin(i),-.118,-.15+.03*i]],.0075,i%2?'f1e9e6':hair,[1,1,.82,.05])
  O(head,[d*.128,-.03,-.068],[.0085,.0085,.0095],'fff5dc');ring(head,[d*.128,-.03,-.083],.0085,.0022,gold).rotation.x=PI/2
 }
 const hood=(a,v)=>{const drop=Math.max(0,Math.abs(a)-1.38),q=Math.min(1.38,Math.abs(a));return [sin(q)*Math.sign(a)*(.167+.042*v+.041*drop),-.145+.115*(1-cos(a))+.31*v-.16*drop,.239*cos(q)-.019-.093*v*v-.52*drop]}
 grid(head,24,64,(i,j)=>hood((j/32-1)*1.91,i/24),cloth);for(const [v,w,c] of [[0,.0082,trim],[.05,.0085,trim],[.1,.0028,gold]])L(head,list(64,u=>hood((2*u-1)*1.91,v)),w,c)
 for(const i of [-3,-2,-1,1,2,3])S(head,list(7,u=>hood(i*.33,.14+.5*u)).map(([x,y,z])=>[x*1.005,y-.003,z+.004]),.0018,'cbb99c')
 // The back of the veil, needed only when she walks away.
 const back=G(head,'veil from behind');back.visible=false;F(back,[[-.42,.235,.05,.19],[-.2,.225,.09,.17],[0,.205,.12,.13],[.12,.175,.12,.11],[.2,.11,.09,.09],[.235,.01,.01,.07]],cloth,.02);for(const x of [-.1,0,.1])S(back,[[x*.6,.22,.16],[x,.262,0],[x*1.2,.268,-.3]],.0022,'cbb99c')
 O(head,[.022,-.144,-.045],[.0055,.0045,.0055],gold)
 // Tulsi beads.
 for(let i=0;i<27;i++){const a=(i-13)*.115;O(g,[.1*sin(a),-.02-.105*cos(a)-.028*(1-Math.abs(i-13)/13),1.352-.075*cos(a)+.012],[.0078,.0078,.0078],i%2?'6d3a22':'8a4d2c')}
 const dress={sleeve:blouse,trim,bangles:['f4ead6',trim,'f4ead6']},R=[.198,0,1.262],Le=[-.198,0,1.262]
 const rest=q=>arm(q,skin,[Le,[-.262,-.03,1.03],[-.2,-.17,.86],[-.165,-.21,.79]],dress)
 // One finger raised: do as I say.
 pose('warn',q=>{rest(q);arm(q,skin,[R,[.315,-.1,1.06],[.235,-.27,1.21],[.215,-.3,1.272]],dress);L(q,[[.196,-.285,1.222],[.186,-.305,1.295],[.178,-.312,1.362]],.0128,skin,[1.25,1,.74]);O(q,[.178,-.312,1.362],[.0094,.0094,.0094],skin);L(q,[[.185,-.29,1.2],[.196,-.325,1.222],[.228,-.334,1.232]],.0135,skin,[1.1,1,.85]);O(q,[.228,-.334,1.232],[.0112,.0112,.0112],skin)})
 pose('rest',q=>{rest(q);arm(q,skin,[R,[.262,-.03,1.03],[.232,-.09,.83],[.222,-.11,.75]],dress)})
 pose('slippers',q=>{rest(q);arm(q,skin,[R,[.29,-.1,1.0],[.11,-.33,1.05],[.055,-.375,1.045]],dress)
  q.pair=G(q,'in her hand',[.045,-.385,1.0]);for(const [i,x] of [-.034,.034].entries()){const s=sandal(q.pair,'chhotu');s.rotation.set(0,PI/2,0);s.rotation.order='ZYX';s.rotation.z=-PI/2+.12*(i?1:-1);s.position.set(x,-.012*i,-.055)}})
 const fan=q=>{L(q,[[0,0,0],[0,.004,.16]],.0095,'8a5430');grid(q,16,30,(i,j)=>{const a=PI+(j/30-.5)*PI*1.94,r=.142*i/16;return [r*sin(a)*1.04,.004+.006*sin(j*1.55),.285-r*cos(a)]},'d9b45a')
  for(let i=0;i<9;i++){const a=(i-4)*.58;S(q,[[.012*sin(a),-.004,.285-.012*cos(a)],[.07*sin(a),-.006,.285-.07*cos(a)],[.136*sin(a),-.004,.285-.136*cos(a)]],.0022,'9c7630')}
  for(let i=0;i<24;i++){const a=(i-11.5)*.243;O(q,[.15*sin(a),.002,.285-.146*cos(a)],[.0165,.008,.0165],i%2?'c42a35':'e8862f')}}
 pose('fan',q=>{rest(q);arm(q,skin,[R,[.33,-.08,1.03],[.3,-.27,1.16],[.29,-.3,1.215]],dress);q.fan=G(q,'fan',[.293,-.3,1.17]);fan(q.fan);q.fan.scale.setScalar(1.12)})
 pose('asleep',q=>{arm(q,skin,[R,[.292,-.07,1.02],[.085,-.215,1.03],[.02,-.226,1.045]],dress);arm(q,skin,[Le,[-.288,-.05,1.0],[-.14,-.2,.92],[-.075,-.218,.91]],dress);q.fan=G(q,'fan',[.05,-.243,1.035]);fan(q.fan);q.fan.rotation.set(.04,2.25,0);q.fan.scale.setScalar(.8)})
 return {root,head,g,poses,paint,back,neck:.62}
}
export function chhotu(scene){
 const {skin,vest,shorts,hair}=COLORS.chhotu,root=G(scene,'Chhotu'),g=G(root,'body'),head=G(g,'head',[0,-.01,1.53]),paint=face(head,'chhotu',skin),poses={}
 const pose=(name,build)=>{const q=G(g,name);q.visible=false;poses[name]=q;return build(q)??q}
 head.scale.setScalar(1.08)
 F(g,[[.74,.14,.098],[.95,.145,.1],[1.12,.168,.108],[1.22,.168,.1],[1.285,.13,.08],[1.33,.07,.06],[1.42,.052,.053],[1.5,.052,.055]],skin)
 F(g,[[.7,.156,.114],[.82,.154,.113],[.98,.158,.115],[1.08,.166,.119],[1.13,.158,.117]],vest,.012)
 // Vest straps and the scooped neck.
 for(const d of sides){L(g,[[d*.098,-.1,1.09],[d*.094,-.109,1.17],[d*.09,-.075,1.262],[d*.089,-.0,1.293],[d*.092,.07,1.25],[d*.098,.1,1.1]],.0265,vest,[1.5,1.05,.85,.8,.9,1.5]);S(g,[[d*.066,-.128,1.09],[d*.069,-.128,1.17],[d*.066,-.092,1.262]],.0022,'c3b9ad')}
 S(g,list(13,u=>{const a=(u-.5)*PI;return [.07*sin(a),-.129+.006*Math.abs(sin(a)),1.135-.028*cos(a)]}),.0026,'c3b9ad');for(let i=0;i<3;i++)S(g,[[-.12+.08*i,-.112,1.0-.02*i],[-.09+.08*i,-.121,.95-.02*i],[-.1+.08*i,-.119,.88]],.0019,'d0c6b8')
 for(const d of sides){S(g,[[d*.018,-.079,1.29],[d*.055,-.09,1.297],[d*.1,-.071,1.292]],.0024,'b56f4a');O(g,[d*.168,0,1.232],[.052,.055,.06],skin)}
 // The amulet Dadi tied there.
 L(g,[[-.058,-.02,1.35],[-.05,-.082,1.29],[-.022,-.126,1.2],[0,-.136,1.166]],.0036,'120d18');L(g,[[.058,-.02,1.35],[.05,-.082,1.29],[.022,-.126,1.2],[0,-.136,1.166]],.0036,'120d18')
 M(g,new T.BoxGeometry(.034,.013,.044),'b9c0cf',[0,-.143,1.142]);O(g,[0,-.15,1.142],[.0075,.004,.0095],'a3182c');for(const z of [1.123,1.161])M(g,new T.BoxGeometry(.037,.0155,.0045),'8d95a8',[0,-.143,z])
 // Hair: a cap, a ragged fringe and the lock that never lies down.
 O(head,[0,.052,.042],[.134,.114,.142],hair);O(head,[0,.012,.095],[.139,.139,.097],hair)
 for(let j=0;j<17;j++){const u=(j-8)/8,a=u*1.32,x=.137*sin(a),y=-.142*cos(a)+.004,z=.062+.02*sin(j*2.4)-.03*u*u;L(head,[[x*.25,-.02,.193],[x*.72,y*.72,.17],[x,y,.118],[x*1.01+.004*sin(j*3),y-.004,z]],.0215,j%5===2?'33283f':hair,[.8,1.1,1,.06])}
 for(const d of sides)for(let i=0;i<4;i++)L(head,[[d*.118,-.05+.03*i,.105],[d*.134,-.052+.03*i,.055],[d*.131,-.05+.028*i,.004-.007*i]],.0175,hair,[1,1,.08])
 for(let i=0;i<5;i++)S(head,[[-.05+.026*i,-.085,.183],[-.066+.032*i,-.132,.15],[-.074+.035*i,-.15,.108]],.0019,'4a3d5c')
 for(let i=0;i<3;i++)L(head,[[.004*i,.02,.175],[-.006+.004*i,.004,.232+.006*i],[.02+.008*i,-.02,.27+.004*i],[.062+.004*i,-.035,.262-.012*i]],.02,i===1?'33283f':hair,[1,.95,.7,.05])
 const R=[.176,0,1.235],Le=[-.176,0,1.235],small={size:.82}
 pose('down',q=>{for(const d of sides)arm(q,skin,[[d*.176,0,1.235],[d*.232,.01,1.02],[d*.222,-.05,.83],[d*.214,-.08,.75]],{...small})})
 pose('clutch',q=>{arm(q,skin,[R,[.232,-.05,1.03],[.075,-.19,1.12],[.022,-.187,1.138]],small);arm(q,skin,[Le,[-.232,-.02,1.02],[-.22,-.08,.84],[-.212,-.1,.76]],small)})
 // Sitting up with both feet pulled well away from the edge.
 pose('huddle',q=>{
  for(const d of sides){
   L(q,[[d*.09,.0,.76],[d*.105,-.16,.92],[d*.098,-.292,1.07]],.077,shorts,[1.1,1.05,.92]);L(q,[[d*.099,-.27,1.05],[d*.098,-.29,1.07],[d*.097,-.306,1.088]],.074,'e8edf5')
   O(q,[d*.096,-.312,1.09],[.058,.056,.058],skin);L(q,[[d*.096,-.315,1.075],[d*.09,-.345,.92],[d*.082,-.352,.755]],.05,skin,[1.08,1.05,.72]);L(q,[[d*.082,-.345,.735],[d*.088,-.41,.728],[d*.094,-.475,.716]],.036,skin,[1,1.05,.95]);for(let i=0;i<5;i++)O(q,[d*(.068+.0135*i),-.512+.007*i,.712],[.0095,.013,.0095],skin)
   along(ring(q,[d*.083,-.351,.782],.0385,.0042,'120d18'),[0,0,0],[0,.03,1])
  }
  arm(q,skin,[R,[.262,-.19,1.05],[.07,-.415,.955],[.0,-.432,.945]],small);arm(q,skin,[Le,[-.262,-.19,1.04],[-.06,-.42,.925],[.02,-.45,.93]],small)
 })
 return {root,head,g,poses,paint,neck:.62}
}
/** Kesar as the village last saw her: bridal red, the veil over her face, her feet turned round. Not shown from the front before Part 3. */
export function bride(parent){
 const {skin}=COLORS.kesar,g=G(parent,'bride'),red='8e1626',deep='5f0f20',hair='07060d'
 F(g,[[.07,.36,.27],[.2,.34,.25],[.5,.275,.2],[.85,.2,.145],[.98,.165,.12]],red,.05);F(g,[[.065,.366,.276],[.12,.356,.266]],gold,.05);F(g,[[.15,.352,.262],[.17,.348,.258]],gold,.05)
 F(g,[[.96,.166,.121],[1.1,.176,.125],[1.24,.182,.12],[1.33,.11,.08],[1.44,.055,.055]],deep)
 for(const d of sides)arm(g,skin,[[d*.18,0,1.25],[d*.235,.01,1.03],[d*.222,-.05,.83],[d*.214,-.08,.74]],{sleeve:deep,trim:gold,bangles:['b0142c','d9a13b','b0142c'],size:.86})
 O(g,[0,.01,1.55],[.118,.115,.15],hair)
 for(let i=0;i<9;i++)L(g,[[-.09+.0225*i,-.1,1.6],[-.1+.025*i,-.13,1.3],[-.11+.0275*i,-.15,.98-.05*sin(i*3)]],.011,hair,[1,1,.2])
 const veil=(a,v)=>[sin(a)*(.15+.13*v+.012*sin(a*9+v*3)),.02-cos(a)*(.15+.1*v),1.735-.012*cos(a*3)-.17*v**.5-.62*v*(.75+.25*(1-cos(a))/2)]
 grid(g,20,56,(i,j)=>veil(.62+(2*PI-1.24)*j/56,i/20),red);O(g,[0,.03,1.67],[.15,.145,.085],red)
 for(const k of [0,1])L(g,list(20,u=>veil(k?2*PI-.62:.62,u)),.009,gold);L(g,list(40,u=>veil(.62+(2*PI-1.24)*u,1)),.008,gold)
 for(const d of sides)for(let i=0;i<5;i++)O(g,[d*.1+(i-2)*.016,.2+.004*i,.03],[.011,.05,.016],skin)
 return g
}
/** Family asleep in the background, wrapped to the chin. Lies along x with the head at -x. */
export function sleeper(parent,cloth,{hair='241a2b',skin='d08a5e',long=1.34,seed=0,feet=true}={}){
 const g=G(parent,'sleeper');O(g,[0,0,.085],[.098,.09,.1],skin);O(g,[-.034,0,.105],[.09,.101,.094],hair)
 for(const d of [-1]){S(g,[[.012,d*.082,.128],[.004,d*.087,.118],[.012,d*.084,.108]].map(([x,y,z])=>[x+.02,y,z]),.003,'2a1724');O(g,[.02,d*.01,.183],[.012,.012,.014],skin)}
 grid(g,30,24,(i,j)=>{const u=i/30,a=PI*j/24,w=(.24+.03*sin(u*9+seed))*(1-.25*u),h=.13+.075*Math.exp(-(((u-.24)/.2)**2))+.05*Math.exp(-(((u-.62)/.12)**2))*(1+sin(seed))+(feet?.075*Math.exp(-(((u-.95)/.045)**2)):0);return [.09+long*u,-w*cos(a),Math.max(0,h*sin(a)*(1+.05*sin(u*31+j*.6+seed)))]},cloth)
 for(let k=0;k<3;k++)S(g,list(7,u=>[.2+.3*k+.12*u,-.13+.02*k+.03*sin(u*5),.155-.02*k]),.0034,ink)
 return g
}
