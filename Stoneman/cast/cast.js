import {face} from './faces.js'
import {V,group,prop,oval,line,stroke,form,band,sin,cos,ink,black,cream,gold,PI} from './forms.js'
export const cast=[
 {id:'cutter',name:'Dashrath',label:'The stonecutter  /  early years',skin:'ae5737',shade:'63282b',hair:'201a24',top:'f1e2c2',cloth:'e7d3a6',accent:'b73427'},
 {id:'elder',name:'Dashrath',label:'The stonecutter  /  twenty-two years later',skin:'a85335',shade:'64272b',hair:'797782',top:'e7d4b4',cloth:'e7d3a6',accent:'ae3322',old:true},
 {id:'falguni',name:'Falguni',label:'The first crossing  /  indigo and madder',skin:'c27550',shade:'813437',hair:'161520',top:'243e63',cloth:'ac3137',accent:'f2ac4b',female:true},
 {id:'helper',name:'The neighbour',label:'Onlooker  /  later helps clear stone',skin:'8f4833',shade:'52262c',hair:'201924',top:'347373',cloth:'d8bf91',accent:'dd9342',size:1.1},
 {id:'youth',name:'The bystander',label:'Second onlooker  /  violet and clay',skin:'bb6c43',shade:'782e32',hair:'201824',top:'675179',cloth:'a8583a',accent:'e2994f',size:.9},
 {id:'carrier',name:'The water carrier',label:'The last crossing  /  saffron and teal',skin:'a95638',shade:'63222c',hair:'1a151e',top:'13626c',cloth:'ed8f23',accent:'953b2c',female:true}
].map(d=>({...d,role:d.id}))

function hand(pa,d,s,hold){
 const h=group(pa,'Hand '+s,[0,0,-.278]),{skin,shade}=d
 const shaft=group(h,'Grip '+s,[0,0,-.081])
 oval(h,[s*.016,0,-.048],[.022,.046,.064],skin)
 for(let j=0;j<4;j++){
  const y=(j-1.5)*.0215,L=[.076,.085,.079,.064][j]
  const finger=group(h,'Finger '+s+' '+j,[s*.019,y,-.085])
  const pts=hold?[[0,0,0],[-s*.004,0,-.017],[-s*.027,0,-.025],[-s*.043,0,-.012],[-s*.043,0,.006]]:
    [[0,0,0],[-s*.001,y*.21,-L*.38],[-s*.008,y*.32,-L*.74],[-s*.019,y*.4,-L]]
  line(finger,pts,.011,skin,[1.04,.99,.88,.71])
  oval(finger,pts.at(-1),[.008,.008,.008],skin)
  oval(finger,[0,0,0],[.013,.011,.015],skin)
  stroke(finger,[[s*.011,-.007,-.004],[s*.013,0,-.006],[s*.011,.007,-.004]],.0009,shade)
  if(!hold)oval(finger,[-s*.008,y*.39,-L+.006],[.002,.005,.008],'d68d6b').rotation.y=s*.38
 }
 const thumb=hold?[[s*.011,-.025,-.032],[0,-.049,-.054],[-s*.021,-.048,-.077],[-s*.03,-.02,-.089]]:
 [[s*.012,-.025,-.034],[0,-.05,-.061],[-s*.014,-.067,-.077],[-s*.026,-.069,-.097]]
 line(h,thumb,.017,skin,[1.22,1,.81,.63]);oval(h,thumb.at(-1),[.011,.011,.011],skin)
 if(hold&&s===-1){
  prop(shaft,'handle',[0,-.075,0],'97562f').rotation.x=PI/2
  prop(shaft,'hammerhead',[0,-.234,0],'424153')
  for(let z of [-.07,.07])oval(shaft,[0,-.234,z],[.028,.031,.005],'76788a')
 }else if(hold){
  prop(shaft,'chisel',[0,.019,0],'606879').rotation.x=PI/2
  line(shaft,[[0,.125,0],[0,.154,0]],.014,'424152',[1,.15])
 }
 return h
}
function arm(body,d,s,pose){
 const hold=pose==='grip',carry=pose==='carry',bent=pose==='bend',{female,skin,shade,role}=d
 const shoulder=group(body,'Shoulder '+s,[s*(female?.177:.198)*(d.size??1),0,.409])
 shoulder.rotation.y=carry?s*.073:-s*(hold?.105:bent?.22:.194)
 shoulder.rotation.x=carry?-.16:hold?-.18:bent?-.54:.02
 const sleeves=female||role==='helper'||role==='youth'
 form(shoulder,[[-.32,.035,.033],[-.284,.045,.046],[-.243,.047,.048],[-.19,.046,.052,-.006],[-.145,.054,.059,-.008],[-.082,.055,.057],[-.036,.065,.068],[.023,.059,.053],[.048,.028,.027]],skin)
 oval(shoulder,[0,0,.013],[.06,.061,.039],skin)
 if(sleeves){
  form(shoulder,[[-.166,.066,.068],[-.14,.067,.07],[-.034,.076,.077],[.026,.067,.071],[.049,.058,.05],[.058,.025,.024],[.059,.001,.001]],d.top)
  form(shoulder,[[-.165,.067,.069],[-.152,.068,.071]],female?d.accent:'d5b579')
  stroke(shoulder,[[s*.05,-.055,-.057],[s*.022,-.074,-.087],[s*.038,-.062,-.101]],.002)
 }
 stroke(shoulder,[[s*.031,-.041,-.163],[s*.041,-.028,-.211],[s*.037,-.028,-.232]],.0017,shade)
 const fore=group(shoulder,'Elbow '+s,[0,0,-.298])
 fore.rotation.x=carry?-1.63:hold?(s<0?-1.45:-1.17):bent?-.52:-.11
 oval(fore,[0,0,0],[.043,.045,.046],skin)
 form(fore,[[-.293,.024,.031],[-.247,.028,.036],[-.18,.034,.039],[-.094,.047,.05],[-.048,.049,.05],[-.009,.043,.045],[.005,.04,.04]],skin)
 for(let i=0;i<3;i++)stroke(fore,[[s*.044,-.02,-.079-i*.012],[s*.041,-.023,-.102-i*.012],[s*.038,-.021,-.113-i*.012]],.001,shade)
 if(female)for(let j=0;j<5;j++)prop(fore,'bangle',[0,0,-.26+j*.008],j%2?d.accent:gold).scale.y=1.17
 if(!female&&s<0)for(let j=0;j<2;j++)prop(fore,'bangle',[0,0,-.253+.006*j],'ac3127').scale.y=1.12
 const palm=hand(fore,d,s,hold)
 if(carry)palm.rotation.y=s*.21
}
function leg(hip,d,s,drop,back){
 const {skin,shade,cloth,female}=d
 const L=.417,h=.83-drop,dist=Math.hypot(h,back),q=Math.sqrt(L*L-dist*dist/4)
 const ky=-back/2-q*h/dist,kz=-h/2+q*back/dist
 const thigh=group(hip,'Hip '+s,[s*.108,0,0])
 thigh.rotation.x=Math.atan2(ky,-kz)
 if(!female)form(thigh,[[-.438,.053,.052],[-.4,.061,.061],[-.28,.073,.082],[-.12,.089,.092],[.02,.086,.093]],skin)
 if(!female){
  form(thigh,[[-.34,.091,.094],[-.317,.097,.097],[-.237,.105,.106],[-.117,.114,.116],[.035,.107,.116]],cloth,.029,72)
  form(thigh,[[-.34,.093,.096],[-.331,.096,.097]],d.accent,.027,72)
  for(let k=0;k<3;k++)stroke(thigh,[[s*.098,-.054,-.12-k*.037],[s*.061,-.091,-.2-k*.031],[s*.018,-.102,-.24-k*.033]],.002,'875238')
 }
 const calf=group(thigh,'Knee '+s,[0,0,-L])
 calf.rotation.x=Math.atan2(-back-ky,h+kz)-thigh.rotation.x
 oval(calf,[0,-.007,0],[.058,.062,.062],skin)
 form(calf,[[-L,.034,.044],[-.375,.03,.036],[-.299,.035,.043,.004],[-.183,.052,.062,.013],[-.117,.061,.072,.013],[-.048,.054,.059,.004],[.002,.055,.053]],skin)
 stroke(calf,[[-.037,-.049,-.033],[0,-.06,-.041],[.031,-.049,-.036]],.002,shade)
 for(let j=0;j<4;j++)stroke(calf,[[s*.055,-.017,-.15-j*.013],[s*.049,-.022,-.197-j*.012]],.001,shade)
 const foot=group(calf,'Ankle '+s,[0,0,-L])
 foot.rotation.x=-thigh.rotation.x-calf.rotation.x
 foot.rotation.z=s*.075
 form(foot,[[-.08,.042,.101,-.052],[-.07,.054,.115,-.053],[-.052,.054,.109,-.048],[-.03,.039,.069,-.009],[.012,.032,.042]],skin)
 for(let j=0;j<5;j++){
  const r=.0135-.0012*j
  oval(foot,[s*(j*.021-.04),-.161+.005*j,-.08+r],[r,.028-.002*j,r],skin)
 }
}
function wardrobe(hip,body,d,drop,back){
 const {skin,shade,top,cloth,accent,female,role}=d
 if(role!=='falguni')form(body,[[.29,.109,.077],[.407,.147,.077],[.451,.119,.063],[.484,.066,.061],[.55,.057,.06],[.594,.069,.071]],skin)
 form(body,[[.052,.143,.104],[.134,.144,.093],[.23,.151,.098],[.33,.177,.119],[.399,.185,.112],[.431,.172,.091],[.449,.133,.076],[.467,.108,.085],[.477,.062,.063]],top,.007,64)
 if(!female&&role!=='helper'&&role!=='youth'){
  form(body,[[.361,.007,.01,-.114],[.369,.041,.02,-.101],[.393,.072,.029,-.091],[.43,.091,.047,-.066],[.462,.088,.063,-.034],[.477,.065,.064,-.012],[.49,.056,.053]],skin)
  stroke(body,[[-.094,-.101,.436],[-.073,-.119,.39],[0,-.12,.354],[.073,-.119,.39],[.094,-.101,.436]],.0035,'af9473')
  for(let s of [-1,1])stroke(body,[[s*.013,-.119,.422],[s*.037,-.119,.429],[s*.079,-.106,.438]],.0019,shade)
 }else if(!female){
  line(body,[[0,-.094,.451],[0,-.113,.394],[0,-.12,.33],[0,-.11,.27]],.007,'342839')
  for(let i=0;i<3;i++)oval(body,[0,-.116-.003*i,.399-i*.048],[.005,.005,.005],cream)
 }
 if(female){
  // Shift the sari over the flexed knees while the hem stays at the ankles.
  const kneeY=-back/2-Math.sqrt(.417**2-((.83-drop)**2+back**2)/4)*(.83-drop)/Math.hypot(.83-drop,back)
  const skirt=[[-.81+drop,.225,.195,-back-.021],[-.71+drop,.218,.19,-back-.013],[-.55+.7*drop,.201,.165,kneeY*.56-back*.44],[-.405+.65*drop,.206,.173,kneeY],[-.22+.26*drop,.206,.17,kneeY*.67],[-.068,.202,.166,kneeY*.19],[.06,.178,.13],[.122,.15,.111]]
  form(hip,skirt,cloth,.048,96)
  for(const [z,w,c] of [[0,.047,accent],[.051,.009,gold],[.075,.004,accent]])
   form(hip,[[-.81+drop+z,.228,.2,-back-.021],[-.81+drop+z+w,.226,.199,-back-.021]],c,.048,96)
  for(let j=-3;j<=3;j++){
   const a=j*.177
   stroke(hip,skirt.map(([z,x,y,cy=0])=>[x*sin(a),cy-y*1.05*cos(a),z]),.0018,accent)
  }
  band(body,[[-.113,-.082,.092],[-.063,-.12,.154],[.047,-.133,.282],[.123,-.109,.418],[.124,-.046,.472]],.176,cloth,accent)
  band(body,[[.123,.037,.472],[.129,.11,.336],[.141,.141,.1],[.153,.138-drop*.45,-.182]],.168,cloth,accent)
  oval(body,[.125,0,.46],[.087,.079,.021],cloth)
  if(role==='falguni')line(body,[[-.045,.024,.489],[-.067,-.014,.486],[-.064,-.038,.485],[-.060,-.073,.469],[-.061,-.107,.435],[-.044,-.119,.393],[.001,-.131,.36],[.045,-.121,.395],[.058,-.108,.435],[.063,-.081,.467],[.060,-.035,.484],[.053,.002,.488]],.003,gold)
  else line(body,[[-.056,-.062,.485],[-.061,-.104,.425],[.001,-.129,.36],[.052,-.112,.415],[.066,-.069,.474]],.003,gold)
  oval(body,[0,-.131,.362],[.009,.004,.011],gold)
 }else{
  form(hip,[[-.104,.163,.093,-.036-drop*.28],[-.069,.193,.132,-.016-drop*.16],[.018,.192,.14],[.106,.15,.114]],cloth,.024,72)
  for(let i=0;i<3;i++)form(hip,[[.047+.02*i,.181-.006*i,.134-i*.004],[.066+.02*i,.175-.006*i,.13-i*.004]],i===1?'be9967':cloth,.014)
  band(hip,[[.054,-.139,.083],[.004,-.148,-.018],[-.012,-.156-drop*.34,-.112],[-.005,-.105-drop*.65,-.186]],.102,cloth,'b38d62')
  for(let i=0;i<3;i++)stroke(body,[[-.122,-.078,.147+i*.037],[-.052,-.097,.112+i*.03],[.038,-.101,.124+i*.027]],.0015,role==='helper'||role==='youth'?ink:'a79076')
  if(role==='cutter'||d.old){
   band(body,[[.099,-.018,.477],[.131,-.091,.43],[.118,-.127,.323],[.126,-.13,.208],[.143,-.138,.048]],.105,accent,'ffbd75')
   band(body,[[.099,.003,.479],[.125,.087,.431],[.129,.13,.283],[.141,.151,.124]],.105,accent,'ffbd75')
   oval(body,[.107,0,.464],[.053,.069,.023],accent)
   for(let j=0;j<8;j++)line(body,[[.1+j*.012,-.14,.055],[.102+j*.012,-.14,.03+.006*sin(j)]],.0023,accent)
  }
 }
}
export function figure(d,pose='stand',mood='steady'){
 const root=group(null,d.id),drop=pose==='bend'?.285:0,back=drop*1.02
 const hip=group(root,'Pelvis',[0,back,.91-drop]),body=group(hip,'Torso')
 body.rotation.x=(d.old?.11:.018)+(drop?.35:0)
 wardrobe(hip,body,d,drop,back)
 for(const s of [-1,1]){leg(hip,d,s,drop,back);arm(body,d,s,pose)}
 if(pose==='carry'){
  const pot=group(body,'Water pot',[0,-.39,.218])
  form(pot,[[-.145,.064,.064],[-.127,.101,.101],[-.076,.139,.139],[-.03,.155,.155],[.022,.153,.153],[.069,.126,.126],[.099,.078,.078],[.122,.062,.062],[.14,.066,.066],[.148,.082,.082],[.158,.082,.082],[.158,.068,.068],[.135,.052,.052]],'a44c2d')
  form(pot,[[.052,.141,.141],[.063,.132,.132]],'75352b')
  form(pot,[[.039,.147,.147],[.043,.146,.146]],'f9bc75')
  oval(pot,[0,0,.144],[.059,.059,.002],'41778a')
 }
 const head=face(body,d,mood)
 const pivot=d.role==='falguni'?head.parent:head
 pivot.rotation.x=-body.rotation.x*.71
 root.scale.setScalar(d.female?.944:d.role==='youth'?.963:d.old?.985:1)
 root.updateMatrixWorld(true)
 return root
}
