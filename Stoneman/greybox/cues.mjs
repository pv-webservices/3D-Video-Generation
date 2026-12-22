// Shared rendering and verification for the Stoneman cues after the pilot. Each cue folder has a
// main.js exporting setup() -> {draw(f), report}. Frames are film frames at 24 fps.
import {serve,dir} from './serve.mjs'
import {chromium} from 'playwright-core'
import {existsSync,mkdirSync,readFileSync,writeFileSync} from 'node:fs'
import {spawn,spawnSync,execFileSync} from 'node:child_process'
import {once} from 'node:events'
import assert from 'node:assert/strict'

const CHROME=process.env.CHROME||['C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find(existsSync)
const PYTHON=[dir+'../../.venv/Scripts/python.exe'].find(existsSync)??'python'
const NARRATION=dir+'../narration/'
const name=cue=>'Cue'+cue

/**
 * Render a cue. Writes review/plain{i}.jpg for each sample and review/sample.json, or with
 * full=true every frame to Cue{n}-clean.mp4, review/metrics.json and the narrated review copy.
 * @param {{cue:number,first:number,last:number,samples:number[],full?:boolean,before?:(browser:any,url:string)=>Promise<void>}} o
 */
export async function renderCue({cue,first,last,samples,full=false,before}){
 const folder=dir+'cue'+cue
 process.chdir(folder)
 mkdirSync('review',{recursive:true});mkdirSync('work',{recursive:true})
 const {server,url}=await serve()
 const browser=await chromium.launch({executablePath:CHROME,args:['--enable-unsafe-swiftshader']})
 const errors=[]
 try{
  if(before)await before(browser,url)
  const page=await browser.newPage()
  page.on('pageerror',e=>{console.error(e);errors.push(e.message)})
  page.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,800))})
  await page.goto(url+'/?render');await page.waitForFunction(()=>window.box)
  const report=await page.evaluate(async n=>{const m=await (await import(`./cue${n}/main.js`)).setup();window.draw=m.draw;return m.report},cue)
  if(errors.length)throw Error(errors[0])
  let pipe
  if(full)pipe=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','-','-an','-c:v','libx264','-threads','4','-preset','fast','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart',name(cue)+'-clean.mp4'],{stdio:['pipe','inherit','inherit']})
  const frames=[]
  for(const f of full?Array.from({length:last-first+1},(_,i)=>first+i):samples){
   const [data,jpg]=await page.evaluate(f=>draw(f),f)
   if(errors.length)throw Error(errors[0])
   const bytes=Buffer.from(jpg.split(',')[1],'base64')
   if(samples.includes(f))writeFileSync('review/plain'+samples.indexOf(f)+'.jpg',bytes)
   if(pipe&&!pipe.stdin.write(bytes))await once(pipe.stdin,'drain')
   frames.push(data)
  }
  if(pipe){const end=once(pipe,'exit');pipe.stdin.end();assert.equal((await end)[0],0)}
  writeFileSync(full?'review/metrics.json':'review/sample.json',JSON.stringify({report,frames}))
  sheet('review/plain%d.jpg',samples.length,'review/plain.jpg')
  console.log('Saved',frames.length,'frames',JSON.stringify(report))
 }finally{await browser.close();server.close()}
 if(full)reviewCopy({cue,first,last,samples})
}

// A contact sheet of n stills in two rows.
function sheet(pattern,n,out,select=''){
 execFileSync('ffmpeg',['-y','-loglevel','error','-i',pattern,'-vf',`${select}scale=216:384,tile=${Math.ceil(n/2)}x2:padding=3`,'-frames:v','1','-q:v','2',out])
}

// The cue's Hindi line, processed as the full mix processes it, with its English captions burned in.
function reviewCopy({cue,first,last,samples}){
 const start=first/24,end=(last+1)/24
 console.log(execFileSync(PYTHON,['-X','utf8',dir+'voice.py',String(cue),'work'],{encoding:'utf8'}).trim())
 const ass=readFileSync(NARRATION+'work/captions.ass','utf8')
 const head=ass.slice(0,ass.indexOf('Dialogue:'))
 const sec=t=>{const [h,m,s]=t.split(':');return 3600*h+60*m+ +s}
 const stamp=t=>{const cs=Math.round(t*100);return `0:00:${String(Math.floor(cs/100)).padStart(2,'0')}.${String(cs%100).padStart(2,'0')}`}
 const events=ass.split('\n').filter(l=>l.startsWith('Dialogue:')).map(l=>{
  const p=l.split(',');return [sec(p[1]),sec(p[2]),p]
 }).filter(([a,b])=>b>start+1e-6&&a<end-1e-6).map(([a,b,p])=>{
  p[1]=stamp(Math.max(a,start)-start);p[2]=stamp(Math.min(b,end)-start);return p.join(',')
 })
 assert(events.length>0,`No narration captions between ${start} and ${end} seconds`)
 writeFileSync('work/captions.ass',head+events.join('\n')+'\n')
 execFileSync('ffmpeg',['-loglevel','error','-y','-i',name(cue)+'-clean.mp4','-i','work/voice.wav','-vf','ass=work/captions.ass',
  '-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-metadata:s:a:0','language=hin',
  '-shortest','-movflags','+faststart',name(cue)+'-review.mp4'])
 const pick=samples.map(f=>'eq(n\\,'+(f-first)+')').join('+')
 sheet(name(cue)+'-review.mp4',samples.length,'review/captioned.jpg',`select='${pick}',`)
 console.log(`Wrote ${name(cue)}-clean.mp4 and ${name(cue)}-review.mp4 with`,events.length,'captions')
}

const probe=file=>JSON.parse(execFileSync('ffprobe',['-loglevel','error','-of','json','-show_entries','stream=codec_type,codec_name,width,height,nb_frames,duration,r_frame_rate:stream_tags=language',file])).streams
const decode=file=>execFileSync('ffmpeg',['-v','error','-xerror','-i',file,'-f','null','-'])

/** Verify both MP4s of a cue and return its metrics and voice timing. */
export function checkVideos({cue,first,last}){
 const n=last-first+1,seconds=n/24
 const [clean,...extra]=probe(name(cue)+'-clean.mp4')
 assert.equal(extra.length,0,'The clean render has no audio')
 assert.deepEqual([clean.width,clean.height,+clean.nb_frames,clean.r_frame_rate],[720,1280,n,'24/1'])
 assert(Math.abs(clean.duration-seconds)<.01)
 const [video,audio]=probe(name(cue)+'-review.mp4')
 assert.deepEqual([+video.nb_frames,audio.codec_type,audio.tags.language],[n,'audio','hin'])
 assert(Math.abs(audio.duration-seconds)<.05)
 decode(name(cue)+'-clean.mp4');decode(name(cue)+'-review.mp4')
 const metrics=JSON.parse(readFileSync('review/metrics.json'))
 assert.deepEqual(metrics.frames.map(x=>x.f),Array.from({length:n},(_,i)=>first+i))
 return {...metrics,voice:JSON.parse(readFileSync('work/voice.json'))}
}

/** PSNR in dB between two stills, or 'inf' when identical. */
export function psnr(a,b){
 const r=spawnSync('ffmpeg',['-hide_banner','-i',a,'-i',b,'-lavfi','psnr','-f','null','-'],{encoding:'utf8'})
 const v=/average:(inf|[\d.]+)/.exec(r.stderr)?.[1]
 assert(v,'PSNR measurement failed: '+r.stderr.slice(-300))
 return v==='inf'?'inf':+v
}
export const onScreen=([x,y])=>x>=0&&x<=720&&y>=0&&y<=1280
export const CAPTION_TOP=960
