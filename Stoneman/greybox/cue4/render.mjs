// Cue 4. `node render.mjs` writes sample stills; `--full` also encodes the clean 96-frame MP4,
// the narrated review copy and the pilot's last frame for the continuity check.
import {renderCue} from '../cues.mjs'
import {writeFileSync} from 'node:fs'
const full=process.argv.includes('--full')
await renderCue({cue:4,first:312,last:407,full,samples:[312,322,330,338,342,350,356,364,372,380,388,393,400,407],
 before:full?async(browser,url)=>{
  const pilot=await browser.newPage()
  await pilot.goto(url+'/?render');await pilot.waitForFunction(()=>window.box)
  const last=await pilot.evaluate(async()=>(await (await import('./pilot/main.js')).setup())(311,false)[1])
  writeFileSync('review/pilot-311.jpg',Buffer.from(last.split(',')[1],'base64'))
  await pilot.close()
 }:undefined})
