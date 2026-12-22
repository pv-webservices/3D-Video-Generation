import {createFilm} from './film.js'
const get=id=>document.getElementById(id),pad=(n,d=2)=>String(n).padStart(d,'0')
const clock=f=>pad(Math.floor(f/1440))+':'+pad(Math.floor(f/24)%60)+':'+pad(f%24)
const notes=[
 'Canoas, May 2024. Descend over flooded rooftops to find Caramelo stranded above the water.',
 'The river climbs above the grassy crest of the levee.',
 'The embankment breaks apart. Water rushes through the opening.',
 'Follow the flood as it sweeps along the road.',
 'Pull back to show the water reaching the houses.',
 'Follow the wet roof up to the horse’s hooves on the narrow ridge.',
 'A sudden movement could send him into the flood.',
 'Look down past Caramelo to the water below.',
 'Establish the gap between the roof and the approaching raft.',
 'The rescuer rows slowly toward Caramelo.',
 'Follow the paddle blade into the water.',
 'The veterinarian approaches carefully and reaches for the muzzle.',
 'Cut to the halter in place.',
 'The vet keeps the horse steady on the roof.',
 'As the anesthetic takes effect, Caramelo’s eyes close.',
 'The vet supports his head as it lowers.',
 'The overhead view reveals how Caramelo fits inside the raft.',
 'The vet stays beside him during the crossing.',
 'A motorboat tows the raft toward dry land.',
 'Follow the towlines and rise above both boats to see the bank.',
 'Cut to his hooves on the hospital floor.',
 'About an hour and a half passes after arrival in the recovery room.',
 'Caramelo opens his eyes.',
 'Pull back to reveal Caramelo standing at the university hospital.',
 'December 2024. The university that cared for him adopts Caramelo.',
 'Free of the halter, he raises his head and turns toward the camera.'
]
const status=get('status')
try{
 const {shots,draw}=await createFilm(get('picture'),720)
 const base=structuredClone(shots),key='caramelo-v4-shots'
 let f=0,index=-1,playing=false,loop=false,side='from',anchor,offset,raf
 function use(data){
  if(!Array.isArray(data)||data.length!==26)throw Error('Expected 26 shots.')
  const next=base.map((s,i)=>{
   const obj=data[i],valid=x=>Number.isFinite(x)&&Math.abs(x)<10000
   if(obj.start!==s.start||obj.end!==s.end||!valid(obj.lens)||obj.lens<15||obj.lens>100)throw Error('Invalid shot timing or lens.')
   const out={...s,lens:obj.lens}
   for(let name of ['fromPos','toPos','fromAim','toAim']){
    if(!Array.isArray(obj[name])||obj[name].length!==3||!obj[name].every(valid))throw Error('Invalid camera coordinates.')
    out[name]=[...obj[name]]
   }
   return out
  })
  shots.splice(0,26,...next)
 }
 try{if(localStorage.getItem(key))use(JSON.parse(localStorage.getItem(key)))}catch{}
 function persist(){try{localStorage.setItem(key,JSON.stringify(shots))}catch{status.textContent='Save your shots before closing this tab.'}}
 const tabs=shots.map((s,i)=>{
  const b=document.createElement('button')
  b.innerHTML='<em>'+pad(i+1)+'</em><img src="preview/shot-'+pad(i+1)+'.jpg" alt=""><div>'+s.title+'<small>'+clock(s.start)+' &nbsp; · &nbsp; '+((s.end-s.start)/24).toFixed(2)+' s</small></div>'
  b.onclick=()=>jump(s.start)
  get('shots').append(b)
  return b
 })
 function controls(){
  const s=shots[index]
  get('scene').textContent=pad(index+1)+'   '+s.title
  get('note').textContent=notes[index]
  get('range').textContent='FRAMES  '+pad(s.start,4)+' – '+pad(s.end-1,4)
  get('lens').value=s.lens
  get('mm').textContent=s.lens+' mm'
  get('start').setAttribute('aria-pressed',side==='from')
  get('end').setAttribute('aria-pressed',side==='to')
  get('mode').textContent=(index===0?'Offsets from the aerial path':s.tow?'Relative to the raft':'World coordinates')+' in meters. Z points up. Changes stay in this browser.'
  get('coords').replaceChildren()
  for(let suffix of ['Pos','Aim']){
   const set=document.createElement('fieldset'),arr=s[side+suffix],title=suffix==='Pos'?'Camera position':'Look at'
   set.innerHTML='<legend>'+title+'</legend>'
   arr.forEach((v,i)=>{
    const label=document.createElement('label')
    label.textContent='XYZ'[i]
    const input=document.createElement('input')
    input.type='number';input.step='0.05';input.value=v
    input.oninput=()=>{const value=input.valueAsNumber;if(Number.isFinite(value)&&Math.abs(value)<10000){pause();arr[i]=value;persist();show(f)}}
    input.onblur=()=>input.value=arr[i]
    label.append(input);set.append(label)
   })
   get('coords').append(set)
  }
 }
 function show(frame){
  f=Math.min(1039,Math.max(0,Math.trunc(frame)))
  const i=draw(f,shots)
  if(i!==index){
   index=i;side='from';controls()
   tabs.forEach((b,j)=>b.setAttribute('aria-current',i===j))
   const b=tabs[index],nav=b.closest('nav')
   if(innerWidth>660){
    if(b.offsetTop<nav.scrollTop+56||b.offsetTop+b.offsetHeight>nav.scrollTop+nav.clientHeight)nav.scrollTop=b.offsetTop-58
   }else get('shots').scrollLeft=b.offsetLeft-10
  }
  get('timeline').value=f;get('frame').textContent='F '+pad(f,4)
  get('elapsed').textContent=clock(f)
 }
 function pause(){
  playing=false;cancelAnimationFrame(raf);get('play').textContent='▶';get('play').setAttribute('aria-label','Play')
 }
 function jump(frame){pause();show(frame)}
 function tick(t){
  if(!playing)return
  let frame=offset+Math.max(0,Math.floor((t-anchor)*.024*Number(get('speed').value)))
  const s=shots[index]
  if(loop)frame=s.start+(frame-s.start)%(s.end-s.start)
  if(frame!==f)show(frame)
  if(!loop&&frame>=1039)pause()
  else raf=requestAnimationFrame(tick)
 }
 function toggle(){
  if(playing)return pause()
  if(f===1039)show(loop?shots[index].start:0)
  playing=true;anchor=performance.now();offset=f
  get('play').textContent='Ⅱ';get('play').setAttribute('aria-label','Pause')
  raf=requestAnimationFrame(tick)
 }
 get('loop').onclick=()=>{loop=!loop;get('loop').setAttribute('aria-pressed',loop);offset=f;anchor=performance.now()}
 get('speed').onchange=()=>{offset=f;anchor=performance.now()}
 get('previous').onclick=()=>jump(shots[(index+25)%26].start)
 get('next').onclick=()=>jump(shots[(index+1)%26].start)
 get('play').onclick=toggle
 get('timeline').oninput=e=>jump(+e.target.value)
 for(let b of document.querySelectorAll('[data-goto]'))b.onclick=()=>jump(+b.dataset.goto)
 for(let name of ['start','end'])get(name).onclick=()=>{
  side=name==='start'?'from':'to';jump(shots[index][name]-(name==='end'?1:0));controls()
 }
 get('lens').oninput=e=>{shots[index].lens=+e.target.value;get('mm').textContent=e.target.value+' mm';persist();jump(f)}
 get('reset').onclick=()=>{shots[index]=structuredClone(base[index]);persist();jump(f);controls()}
 get('save').onclick=()=>{
  const a=document.createElement('a')
  a.download='caramelo-shots.json';a.href=URL.createObjectURL(new Blob([JSON.stringify(shots,null,2)],{type:'application/json'}))
  a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)
 }
 get('load').onclick=()=>get('file').click()
 get('file').onchange=async e=>{
  if(!e.target.files[0])return
  try{use(JSON.parse(await e.target.files[0].text()));persist();jump(f);controls()}
  catch{alert('Choose a valid Caramelo shot file with the original 26 frame ranges.')}
  finally{e.target.value=''}
 }
 document.addEventListener('keydown',e=>{
  if(e.target.matches('input, select, textarea')||e.altKey||e.ctrlKey||e.metaKey)return
  if(e.code==='Space'&&!e.target.matches('button, a')){e.preventDefault();toggle()}
  if(e.code==='ArrowRight'||e.code==='ArrowLeft'){e.preventDefault();jump(f+(e.code==='ArrowRight'?1:-1))}
 })
 status.textContent='';show(0)
}catch(e){console.error(e);status.textContent='Could not open the scene. Start the local server and check WebGL 2 support.'}
