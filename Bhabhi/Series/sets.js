import * as T from 'three'
import {palm,closed} from './cast.js'
import {group as G,mesh as M,oval as O,line as L,stroke as S,form as F,grid,PI,cos,sin,gold} from './forms.js'
const sides=[-1,1],silver='dfe6ee',stone=['5d6076','666a80','545872']
const list=(n,f)=>Array.from({length:n},(_,i)=>f(i/(n-1),i))
/** Flat colour that keeps its own transparency. Skipped by the cel material pass. */
const film=(c,a,ripples=false)=>new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{c:{value:new T.Color('#'+c)},a:{value:a},time:{value:0},hit:{value:0}},
 vertexShader:'varying vec2 q; void main(){q=uv-.5;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:ripples?`uniform vec3 c;uniform float a,time,hit;varying vec2 q;void main(){float r=length(q)*2.;
  float w=sin(r*34.-time*5.)*(.25+hit)*(1.-r);float shine=smoothstep(.62,.98,sin(q.x*9.+w*2.2+q.y*3.)*sin(q.y*13.-w*3.+time*.4));
  gl_FragColor=vec4(mix(c,vec3(.35,.62,.86),clamp(shine*.34+max(0.,w)*.5,0.,.8)),clamp(a+.18*r+max(0.,w)*.35,0.,1.));}`
 :'uniform vec3 c;uniform float a;varying vec2 q;void main(){gl_FragColor=vec4(c,a);}'})
export function sets({set,box,ring,halo,diya,prop,rand,boy,living,ghost,gate}){
 const X={}
 const beads=(g,r,n=16)=>{ring(g,[0,0,0],r,.0055,gold);ring(g,[0,0,.013],r,.0045,'f2a52d');for(let i=0;i<n;i++)O(g,[r*sin(2*PI*i/n),r*cos(2*PI*i/n),-.011],[.0095,.0095,.0115],gold)}
 const signet=g=>{const o=G(g,'silver ring');ring(o,[0,0,0],.0148,.0034,silver);ring(o,[0,0,0],.0162,.0014,'8d9bb0')
  O(o,[0,-.0175,0],[.0082,.0038,.0082],silver);for(let i=0;i<6;i++)O(o,[.0074*sin(i*PI/3),-.0186,.0074*cos(i*PI/3)],[.0031,.0024,.0031],'aebccd');O(o,[0,-.0205,0],[.0033,.0025,.0033],'2f9aa8');return o}
 // 1. The old well, its stone lid, rope and bucket.
 const kuan=X.kuan=set('kuan')
 box(kuan,0,3.1,.42,7,.2,.92,'3a3654');for(let i=-6;i<=6;i++)box(kuan,i*.55,3.0,.9,.5,.27,.07,'4a4364')
 const curb=G(kuan,'curb',[0,.72,0])
 for(let row=0;row<4;row++)for(let i=0;i<18;i++){const a=2*PI*(i+row%2*.5)/18,b=box(curb,.53*sin(a),.53*cos(a),.085+row*.16,.176,.15,.15,stone[(i*7+row*5)%3]);b.rotation.z=-a}
 ring(curb,[0,0,.665],.53,.05,'71758c');M(curb,new T.CircleGeometry(.47,40),'0b0d1c',[0,0,.55])
 for(let d of sides){box(kuan,d*.66,.72,.93,.085,.085,1.86,'3b2939');box(kuan,d*.66,.72,1.82,.13,.13,.06,'50343c')}
 L(kuan,[[-.76,.72,1.76],[0,.72,1.775],[.76,.72,1.76]],.034,'50343c')
 const wheel=X.wheel=G(kuan,'pulley',[0,.72,1.7]);const w=ring(wheel,[0,0,0],.095,.018,'6d4a40');w.rotation.y=PI/2;for(let i=0;i<4;i++){const s=box(wheel,0,0,0,.02,.18,.016,'6d4a40');s.rotation.x=i*PI/4}
 X.rope=G(kuan,'rope',[0,.625,1.7]);L(X.rope,[[0,0,0],[0,0,-.5],[0,0,-1]],.0125,'b08a62')
 const bucket=X.bucket=G(kuan,'bucket',[0,.625,1.1])
 F(bucket,[[-.17,.092,.092],[-.165,.096,.096],[.03,.128,.128],[.045,.134,.134],[.045,.122,.122],[-.15,.088,.088]],'8f9cb0');for(let z of [-.1,.0])ring(bucket,[0,0,z],.108+.14*(z+.1),.0048,'5e6a80')
 L(bucket,[[-.128,0,.03],[-.09,0,.13],[0,0,.19],[.09,0,.13],[.128,0,.03]],.0065,'5e6a80');M(bucket,new T.CircleGeometry(.12,30),'31506f',[0,0,.018])
 X.anklet=G(bucket,'found anklet',[.012,-.07,.052]);beads(X.anklet,.058);X.anklet.rotation.set(1.02,.24,.1)
 for(let i=0;i<5;i++)L(X.anklet,[[.05*cos(i*1.7),.05*sin(i*1.7),0],[.07*cos(i*1.7+.4),.06*sin(i*1.7+.4),.014],[.05*cos(i*1.7+.9),.05*sin(i*1.7+.9),-.01]],.0042,'3f6b52')
 const slab=X.slab=G(kuan,'stone lid',[0,.72,.735]);M(slab,new T.CylinderGeometry(.6,.615,.085,30),'7a7e92').rotation.x=PI/2
 for(let i=0;i<9;i++)S(slab,[[-.4+.1*i,-.3+.06*sin(i*5),.045],[-.36+.1*i,-.1,.047],[-.33+.09*i,.16,.045]],.004,'4c5066')
 for(let i=0;i<13;i++)O(slab,[.6*sin(i*.48),.6*cos(i*.48)-.02,.02],[.07,.04,.014+.01*(i%3)],'3f6b52')
 X.lamp=diya(kuan,[-.36,.1,0])
 // 2. The shaft seen from above. Actors lie face up under the water film.
 const shaft=X.shaft=set('shaft')
 for(let row=0;row<8;row++)for(let i=0;i<20;i++){const a=2*PI*(i+row%2*.5)/20,r=.545+.018*row,b=box(shaft,r*sin(a),r*cos(a),.34+row*.15,.19,.13,.142,row<1?'22283f':row<3?'2e3350':stone[(i*7+row*5)%3]);b.rotation.z=-a}
 M(shaft,new T.CircleGeometry(.6,48),'070a18',[0,0,.02])
 X.water=new T.Mesh(new T.CircleGeometry(.56,64),film('0b1f3f',.44,true));X.water.position.z=.42;shaft.add(X.water)
 // 3. A closed door with a gap at the floor.
 const sill=X.sill=set('sill')
 for(let i=-6;i<=6;i++)box(sill,i*.151,-.42,1.34,.148,.07,2,i%2?'5f2f27':'6d3626')
 box(sill,0,-.47,.41,2,.04,.1,'382533');for(let i=-6;i<=6;i++)prop(sill,'stud','b4804e',[i*.15,-.5,.41]).scale.setScalar(.6)
 for(let d of sides)box(sill,d*1.02,-.42,1.1,.14,.15,2.4,'3c2332')
 // 4. Maa's trunk.
 const trunk=X.trunk=set('trunk'),tin='4a6370'
 for(let d of sides){box(trunk,d*.34,0,.17,.03,.46,.32,tin);box(trunk,0,d*.22,.17,.7,.03,.32,tin);for(let e of sides)box(trunk,d*.345,e*.225,.17,.05,.05,.33,'c48743')}
 box(trunk,0,0,.02,.68,.44,.03,'33222c');for(let i=-2;i<=2;i++)O(trunk,[i*.13,-.238,.17],[.04,.006,.04],i%2?'d8863a':'b33a3f')
 grid(trunk,24,32,(i,j)=>{let u=i/24-.5,v=j/32-.5;return [v*.62,u*.4,.158+.022*sin(v*21+u*9)+.02*cos(u*25-v*6)-.05*(1-4*u*u)*(1-4*v*v)]},'a01830')
 const shards=G(trunk,'broken bangles')
 for(let j=0;j<15;j++){const a=j*2.4,r=.045+.012*j,o=ring(shards,[r*cos(a)*1.15,r*sin(a)*.8,.152+.016*sin(j*3)],.049,.0047,j%4?'e51d22':'f7972b',.5+rand()*.9);o.rotation.set(.15*sin(j),.15*cos(j*2),rand()*6)}
 X.found=signet(G(trunk,'lying ring',[.012,-.008,.146]));X.found.scale.setScalar(1.55);X.found.rotation.set(.62,0,.3)
 X.lid=G(trunk,'lid',[0,.235,.34]);box(X.lid,0,-.235,.028,.73,.5,.045,tin);box(X.lid,0,-.235,.055,.69,.46,.02,'56717f');for(let d of sides)box(X.lid,d*.25,-.235,.066,.05,.5,.014,'c48743')
 box(X.lid,0,-.49,-.01,.08,.02,.09,'c48743')
 // 5. The narrator's own hand, fingers up. The ring slides along the third finger.
 const hand=X.hand=set('hand'),mine=X.mine=palm(hand,boy.skin);mine.position.set(0,0,1.1);mine.rotation.set(0,PI,0)
 F(mine,[[.17,.062,.06],[.24,.082,.08],[.34,.09,.088],[.46,.096,.092]],'f5d5a5',.02);ring(mine,[0,0,.18],.066,.005,'b18355')
 X.band=signet(mine)
 X.thread=G(mine,'red thread');for(let i=0;i<4;i++)ring(X.thread,[0,0,.034+.006*i],.0455,.0038,i%2?'f2a52d':'d8203c');for(let d of sides)L(X.thread,[[.004,-.046,.042],[d*.018,-.058,.056],[d*.026,-.056,.088]],.0034,'d8203c');O(X.thread,[0,-.05,.043],[.008,.006,.008],'f2a52d')
 X.giver=palm(hand,living.skin,true);X.giver.rotation.set(.16,.2,.1)
 X.helper=palm(hand,boy.skin);X.helper.rotation.set(.2,-.5,-.1)
 X.ringAt=k=>{X.band.position.set(.0117,-.003,-.166+.074*k);X.helper.position.set(-.012,-.052,1.312-.066*k);X.giver.position.copy(X.helper.position)}
 // 6. The end of the bed. Two hands on two ankles.
 const cot=X.cot=set('cot')
 box(cot,0,.05,.4,1.3,.1,.13,'5b3130');for(let d of sides){box(cot,d*.6,.04,.35,.11,.11,.72,'482130');O(cot,[d*.6,.04,.73],[.066,.066,.07],gold)}
 grid(cot,14,34,(i,j)=>[(j/34-.5)*1.16,.1+i*.09,.5+.016*sin(j*.8+i)+.012*cos(i*1.7)],'c9a58c')
 const feet=X.feet=G(cot,'feet',[0,0,0])
 X.soles=sides.map(d=>{const a=G(feet,'ankle',[d*.098,.12,.585])
  L(a,[[0,.62,.02],[0,.3,.012],[0,.06,0],[0,-.03,0]],.05,living.skin,[1.6,1.45,.9,.95])
  O(a,[0,-.055,.045],[.044,.048,.1],living.skin);O(a,[0,-.065,-.022],[.042,.046,.042],living.skin);O(a,[0,-.047,.118],[.05,.034,.046],living.skin)
  for(let j=0;j<5;j++)O(a,[d*(2-j)*.0195,-.047,.158-.0045*j],[.0112,.015,.018],living.skin)
  S(a,[[-.024,-.105,.02],[0,-.112,.03],[.024,-.105,.02]],.0014,'98513a')
  const k=G(a,'anklet',[0,.075,0]);beads(k,.054);k.rotation.x=PI/2;return a})
 F(feet,[[.0,.225,.1],[.04,.23,.105],[.3,.25,.12]],'b10e2f',.05,80).rotation.x=-PI/2
 feet.children.at(-1).position.set(0,.34,.6)
 const hem=F(feet,[[0,.232,.107],[.022,.232,.107]],gold,.05,80);hem.rotation.x=-PI/2;hem.position.set(0,.335,.6)
 X.grips=sides.map(d=>{const h=G(cot,'grip',[d*.098,.115,.6]),c=boy.skin
  // Back of the hand on top of the ankle, fingers wrapping down the outside.
  O(h,[0,-.004,.05],[.05,.058,.026],c)
  for(let j=0;j<4;j++){const y=.036-j*.026;L(h,[[d*.02,y,.056],[d*.052,y,.04],[d*.066,y,.004],[d*.052,y,-.034]],.0128,c,[1.1,1.05,1,.8]);O(h,[d*.052,y,-.034],[.0105,.0105,.0105],c);S(h,[[d*.05,y-.007,.047],[d*.058,y,.044],[d*.05,y+.007,.047]],.001,'853e38')}
  L(h,[[-d*.022,-.03,.05],[-d*.05,-.02,.034],[-d*.058,.004,.004]],.0145,c,[1.15,1,.8])
  L(h,[[0,-.03,.05],[d*.012,-.14,.052],[d*.06,-.36,.0],[d*.1,-.62,-.1]],.04,c,[1,.92,1.2,1.4]);L(h,[[d*.055,-.33,.004],[d*.085,-.5,-.05],[d*.12,-.8,-.16]],.066,'f5d5a5')
  if(d<0)X.worn=signet(G(h,'worn',[d*.06,-.016,.02]))
  return h})
 X.worn.rotation.set(PI/2,0,1.2)
 // 7. The lane outside the gate with the car.
 const lane=X.lane=set('lane'),car=X.car=G(lane,'car',[.1,1.95,0]),paint='e8e6ee'
 F(car,[[.24,.76,.3],[.3,.8,.34],[.5,.8,.34],[.6,.77,.33],[.66,.7,.3]],paint);box(car,0,.62,.66,1.5,.9,.52,paint);box(car,0,.5,.98,1.28,.62,.38,paint)
 const pane=box(car,0,.17,.95,1.14,.03,.3,'26354f');pane.rotation.x=-.42;box(car,0,-.33,.4,1.02,.05,.16,'2a2c3c');for(let i=-4;i<=4;i++)box(car,i*.11,-.362,.4,.02,.02,.15,'aab2c4')
 box(car,0,-.35,.25,1.56,.09,.09,'9aa2b6');for(let d of sides){const tyre=M(car,new T.CylinderGeometry(.24,.24,.2,26),'17182a',[d*.68,.12,.23]);tyre.rotation.z=PI/2;O(car,[d*.62,-.315,.44],[.115,.05,.085],'fffede')}
 X.beams=sides.map(d=>halo(car,[d*.62,-.42,.44],0xffe2a6,1.15))
 for(let i=0;i<27;i++){const u=i/26-.5;O(car,[u*1.42,-.3+.1*cos(u*3),.62-.2*Math.abs(sin(u*PI*3))],[.036,.036,.036],i%3?'f7982f':'c22a2e')}
 for(let d of sides){box(lane,d*1.05,.55,1.3,.3,.34,2.7,'4a3a52');box(lane,d*.93,.4,1.25,.09,.1,2.5,'643542')}
 box(lane,0,.5,2.55,2.4,.32,.3,'4a3a52');for(let i=0;i<35;i++){const u=i/34-.5;O(lane,[u*1.76,.33,2.34-.16*Math.abs(cos(u*PI*4))],[.035,.035,.035],i%4?'f7982f':'e4c04a')}
 X.salver=G(lane,'aarti thali',[0,0,0]);M(X.salver,new T.CylinderGeometry(.13,.12,.018,34),'f2a52d').rotation.x=PI/2;diya(X.salver,[0,0,.01]).scale.setScalar(.62);for(let i=0;i<9;i++)O(X.salver,[.095*sin(i*.7),.095*cos(i*.7),.018],[.016,.016,.009],i%2?'f7982f':'d8304f')
 // 8. The cell.
 const jail=X.jail=set('jail');box(jail,0,1.32,1.5,4.4,.16,3.1,'4b5468')
 for(let i=0;i<60;i++){const x=rand()*4-2,z=rand()*2.9;O(jail,[x,1.235,z],[.02+rand()*.06,.004,.008+rand()*.014],i%3?'414a5e':'59647a')}
 for(let z=.3;z<3;z+=.36)S(jail,[[-2.1,1.235,z],[0,1.232,z+.006],[2.1,1.235,z]],.0035,'39415a')
 box(jail,.62,1.23,2.03,.66,.06,.52,'0f1c3d');for(let i=-3;i<=3;i++)box(jail,.62+i*.09,1.19,2.03,.022,.03,.5,'1d2233');O(jail,[.7,1.205,2.1],[.12,.012,.12],'fffede');halo(jail,[.7,1.14,2.1],0x7fb2ff,1.1)
 box(jail,0,.96,.42,2.6,.56,.08,'59465a');for(let d of sides)box(jail,d*1.1,.96,.2,.1,.5,.4,'41344a')
 X.bars=G(jail,'bars',[0,-.52,0]);for(let i=-7;i<=7;i++)L(X.bars,[[i*.155,0,0],[i*.155,0,1.3],[i*.155,0,2.9]],.0165,'262b3b');for(let z of [.5,1.02,2.1])box(X.bars,0,0,z,2.5,.03,.045,'262b3b')
 // 9. Two wrists offered for the handcuffs.
 const cuffs=X.cuffs=set('cuffs')
 X.wrists=sides.map(d=>{const h=closed(cuffs,boy.skin);h.position.set(d*.082,-.04,1.16);h.rotation.set(-1.02,0,d*.16);h.scale.x=-d;F(h,[[.2,.064,.06],[.28,.08,.078],[.42,.092,.09]],'f5d5a5',.02);return h})
 X.irons=G(cuffs,'handcuffs');X.shackles=sides.map(d=>{const o=G(X.irons,'cuff',[d*.082,.012,1.19]);ring(o,[0,0,0],.05,.0085,'c3ccd9');ring(o,[0,0,.013],.05,.004,'8792a6');box(o,-d*.05,0,.004,.026,.024,.034,'9aa5b8');o.rotation.x=-1.02;return o})
 for(let i=0;i<5;i++){const o=ring(X.irons,[(i-2)*.0125,-.012,1.187-.003*(2-Math.abs(i-2))],.0088,.0026,'c3ccd9');o.rotation.set(i%2?1.4:.3,.4,0)}
 // 10. The glass that arrived three years late.
 const offer=X.offer=set('offer'),steel=X.steel=G(offer,'glass',[0,0,1.06]);prop(steel,'glass','cfd8e4',[0,0,0]);O(steel,[0,0,.139],[.0555,.0555,.004],'6fa7cf');O(steel,[-.018,-.012,.1425],[.014,.022,.0012],'bef3ff')
 for(let i=0;i<9;i++){const a=i*.7,o=O(steel,[.0585*sin(a),.0585*cos(a),.03+.012*(i*5%8)],[.0036,.0036,.0056],'9fc9e2')}
 function cup(d,c,sleeve,far){const h=G(offer,'cupped');const y=far?-1:1
  L(h,[[d*.085,.03,1.1],[d*.115,.14,1.09],[d*.15,.42,1.12],[d*.18,.8,1.2]],.043,c,[.9,.95,1.15,1.3]);if(sleeve)L(h,[[d*.145,.38,1.115],[d*.17,.6,1.16],[d*.2,.95,1.22]],.07,sleeve)
  O(h,[d*.082,.012,1.105],[.026,.046,.05],c);for(let i=0;i<4;i++){const z=1.142-.0225*i;L(h,[[d*.084,.0,z],[d*.079,-.044,z-.004],[d*.05,-.069,z-.008],[d*.017,-.074,z-.01]],.0118,c,[1.1,1,.95,.75]);O(h,[d*.017,-.074,z-.01],[.0094,.0094,.0094],c)}
  L(h,[[d*.074,.02,1.15],[d*.066,-.012,1.187],[d*.05,-.035,1.206]],.0135,c,[1.3,1,.8]);if(far)h.rotation.z=PI;return h}
 X.givers=sides.map(d=>cup(d,boy.skin,'f5d5a5',false));X.takers=G(offer,'pale hands');for(let d of sides){const h=cup(d,ghost.skin,null,true);X.takers.add(h);for(let i=0;i<6;i++){const o=ring(h,[d*(.128+.007*i),.21+.015*i,1.096],.049,.0045,i%3?'bf1033':'f2a52d');o.rotation.set(PI/2,0,-d*.2)}}
 // 11. What the police laid on the white cloth.
 const sheet=X.sheet=set('sheet');grid(sheet,26,30,(i,j)=>{let u=i/26-.5,v=j/30-.5;return [v*1.1,u*.9,.02+.012*sin(v*17+u*7)+.01*cos(u*19)]},'e6e3ea')
 X.relic=G(sheet,'anklets');for(let d of sides){const a=G(X.relic,'pair',[d*.085-.02,-.02+.03*d,.062]);beads(a,.062);a.rotation.set(.24*d,.2,d)}
 const whole=ring(sheet,[.1,.13,.055],.049,.0048,'e51d22');whole.rotation.x=.18;for(let i=0;i<30;i++)O(sheet,[(rand()-.5)*.8,(rand()-.5)*.62,.045],[.017,.013,.005],i%3?'f7982f':'f4c542').rotation.z=rand()*3
 // 12. Drops from wet hair.
 const wet=X.wet=set('wet');X.beads=Array.from({length:14},()=>O(wet,[0,0,0],[.0055,.0055,.0095],'9fd4ee'))
 return X
}
