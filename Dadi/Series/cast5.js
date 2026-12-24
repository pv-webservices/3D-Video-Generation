// Part 5: Chhotu as a father, and his daughter.
import {T,G,M,O,L,S,F,PI,cos,sin,grid,people,scene} from './stage.js'
import {face} from './portrait.js'
import {arm,ring,COLORS} from './cast.js'
const sides=[-1,1],HAIR='1b1526',GLOSS='33283f'
const amulet=g=>{for(const d of sides)L(g,[[d*.055,-.02,1.35],[d*.05,-.08,1.29],[d*.022,-.128,1.2],[0,-.14,1.166]],.0036,'120d18');M(g,new T.BoxGeometry(.034,.013,.044),'b9c0cf',[0,-.147,1.142]);O(g,[0,-.154,1.142],[.0075,.004,.0095],'a3182c');for(const z of [1.123,1.161])M(g,new T.BoxGeometry(.037,.0155,.0045),'8d95a8',[0,-.147,z])}
function father(){
 const skin='cf8a5c',kurta='56789c',dark='3d5879',root=G(scene,'Chhotu, grown'),g=G(root,'body'),head=G(g,'head',[0,0,1.56]),paint=face(head,'baba',skin),poses={}
 F(g,[[.3,.27,.19],[.6,.245,.175],[.9,.225,.16],[1.1,.24,.155],[1.24,.245,.14],[1.32,.17,.105],[1.38,.08,.075]],kurta,.015);F(g,[[1.28,.085,.08],[1.4,.066,.064],[1.52,.062,.064]],skin)
 L(g,[[0,-.105,1.355],[0,-.146,1.28],[0,-.16,1.15],[0,-.163,1.02]],.014,dark,[.7,1,1,.7]);for(let i=0;i<3;i++)O(g,[0,-.176,1.25-.08*i],[.007,.005,.007],'f1e7d3');for(const d of sides)L(g,[[d*.075,-.02,1.385],[d*.06,-.07,1.37],[d*.008,-.112,1.35]],.017,dark)
 for(const d of sides)for(let i=0;i<3;i++)S(g,[[d*(.08+.04*i),-.15+.015*i,1.12-.05*i],[d*(.09+.04*i),-.16+.02*i,.98-.05*i],[d*(.07+.04*i),-.165+.02*i,.84]],.002,dark)
 O(head,[0,.05,.045],[.134,.116,.144],HAIR);O(head,[0,.012,.098],[.137,.137,.094],HAIR)
 for(let j=0;j<15;j++){const u=(j-7)/7;L(head,[[-.06+.03*u,-.03,.194],[.02+.075*u,-.105+.03*Math.abs(u),.186-.012*u*u],[.05+.09*u,-.128+.06*u*u,.128-.012*Math.abs(u)]],.02,j%4===1?GLOSS:HAIR,[.8,1.1,.25])}
 for(const d of sides)for(let i=0;i<4;i++)L(head,[[d*.118,-.05+.03*i,.105],[d*.131,-.056+.03*i,.05],[d*.127,-.056+.028*i,-.012+.006*i]],.016,i===1?'6c6470':HAIR,[1,1,.2])
 const dress={sleeve:kurta,trim:dark},Rs=[.225,0,1.25],Ls=[-.225,0,1.25],pose=(n,arms)=>{const q=G(g,n);q.visible=false;poses[n]=q;arms.forEach(a=>arm(q,skin,a,dress))}
 // One hand lies on her sheet.
 pose('tuck',[[Ls,[-.3,-.1,1.03],[-.24,-.36,.93],[-.22,-.44,.915]],[Rs,[.3,-.05,1.02],[.17,-.24,.94],[.1,-.27,.935]]])
 return {root,head,g,poses,paint}
}
function daughter(){
 const skin='e6a272',frock='e9a93f',trim='c8455a',root=G(scene,'his daughter'),g=G(root,'body'),head=G(g,'head',[0,-.01,1.53]),paint=face(head,'beti',skin),poses={}
 head.scale.setScalar(1.06)
 F(g,[[.7,.2,.15],[.92,.16,.115],[1.02,.15,.11],[1.18,.158,.112],[1.27,.125,.085],[1.31,.075,.065]],frock,.02);F(g,[[1.26,.08,.07],[1.36,.052,.053],[1.5,.05,.053]],skin);for(let i=0;i<13;i++){const a=(i-6)*.24;O(g,[.115*sin(a),-.02-.09*cos(a),1.272-.012*cos(a)],[.016,.011,.013],'fff0ce')}
 for(const d of sides)O(g,[d*.16,0,1.222],[.062,.06,.058],frock)
 for(let i=0;i<12;i++){const x=-.11+.075*(i%4),z=.98+.07*Math.floor(i/4);O(g,[x+(i%3)*.012,-.114*Math.sqrt(Math.max(.1,1-(x/.17)**2))-.004,z],[.009,.004,.009],trim)}
 amulet(g)
 // Parted hair and two plaits on the pillow.
 O(head,[0,.05,.045],[.135,.118,.144],HAIR);for(const d of sides){for(let j=0;j<10;j++){const f=j/9;L(head,Array.from({length:12},(_,i)=>{const u=i/11;return [d*(.002+.131*sin(1.5*u)),(-.137-.006*f)*cos(1.33*u)+.03*f,.12+.055*f-.125*u*u]}),.0115,j%4===2?GLOSS:HAIR)}
  const path=u=>[d*(.128+.075*sin(u*2.4)),.0-.05*u,-.02-.31*u];for(let i=0;i<9;i++){const [x,y,z]=path(i/9);O(head,[x+(i%2?.007:-.007),y,z],[.026-.0012*i,.024-.001*i,.026],i%2?GLOSS:HAIR)}
  const [x,y,z]=path(1);for(const k of sides){O(head,[x+k*.027,y-.012,z+.004],[.027,.009,.017],trim)}O(head,[x,y-.016,z],[.01,.009,.011],'a3182c');L(head,[[x,y,z],[x+.004*d,y,z-.03],[x+.01*d,y,z-.055]],.017,HAIR,[1,1,.1])}
 const q=G(g,'sleep');q.visible=false;poses.sleep=q;arm(q,skin,[[.165,0,1.225],[.27,-.05,1.1],[.215,-.13,1.27],[.185,-.15,1.33]],{size:.78});arm(q,skin,[[-.165,0,1.225],[-.225,-.05,1.02],[-.1,-.17,.99],[-.03,-.185,1.0]],{size:.78})
 return {root,head,g,poses,paint}
}
Object.assign(people,{baba:father(),beti:daughter()})
