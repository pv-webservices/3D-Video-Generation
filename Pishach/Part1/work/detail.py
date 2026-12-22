from pathlib import Path
def edit(f,a,b):
 p=Path(f+'.js');s=p.read_text(encoding='utf8');assert a in s,a;p.write_text(s.replace(a,b),encoding='utf8')
edit('cast','actor(kind)','actor(kind,id=0)')
edit('cast',":'484459'",":['484459','57546a','383153','69635d','235359','502046'][id-4]")
edit('cast',' const eyes=[]',""" if(kind==='mob'){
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
 const eyes=[]""")
edit('cast','i=-6;i<=6','i=-5;i<=5')
edit('cast','u=i/7','u=i/7.4')
edit('cast','u*width,.12*u*u-.012,.031+.043*u*u','u*width,.121*u*u-.027,.042+.032*u*u')
edit('cast','evil?.123:.032','evil?.102:.032')
edit('cast','lips.scale.set(.86+.15*grin,.85+.15*grin','lips.scale.set(.86+.15*grin,.84+.15*grin')
edit('cast','-s*.008','-s*.003')
edit('film','.map(k=>actor(k))','.map((k,i)=>actor(k,i))')
edit('film','-.09,.015,l','-.03,.17,l')
edit('film','outgoingLight=.55*outgoingLight+.51*base','outgoingLight=.63*outgoingLight+.29*base')
edit('film','-3,-5,3','-4,-3,1.7')
edit('film','scene.traverse(o=>{',"""const shadowmap=[]
for(let a of A){
 let s=O(sets,[0,0,.007],[.894,.65,.015],'130f1f');shadowmap.push(s)
}
const ash=G(things,'Ash')
for(let j=0;j<16;j++)O(ash,[(rand()-.5)*.32,0,.093*(rand()-.5)],[.026+rand()*.04,.008,.013],'716372')
const bglights=G(inside,'Oil lamps')
for(let i of [-1,1])for(let j=0;j<4;j++){
 let p=flame.clone();bglights.add(p);p.position.set(i*(1.01+j*.15),2.1,.12+j*.023);halo(p,[0,0,.061],0xff8c37,.54)
}
scene.traverse(o=>{""")
edit('film',' let i=Math.floor(t)%5', ' /*TIMELINE*/\n let i=Math.floor(t)%5')
edit('film','post(cam,focus,6)','post(cam,focus,10)')
edit('film','inside.visible=true','shadowmap.forEach(a=>a.visible=false);inside.visible=true')
edit('film','a.pose(clock,opt);return a','a.pose(clock,opt);at(shadowmap[i],x,y,.004).scale.set(.836*size,.68*size,.016);return a')
edit('film',"const color=o.material.color,k=color.getHexString()","const color=o.material.color.clone(),k=color.getHexString();if(inside.getObjectById(o.id)&&!['fff9b8','ff9419'].includes(k))color.multiplyScalar(.35)")
edit('film','let metal=',"let metal=")
edit('grade','vec3 c=sRGBTransferOETF(vec4(color,1.)).rgb;', 'vec3 c=sRGBTransferOETF(vec4(color,1.)).rgb; c=pow(c,vec3(1.14,1.14,1.05))*vec3(1.08,1.04,1.05);')

