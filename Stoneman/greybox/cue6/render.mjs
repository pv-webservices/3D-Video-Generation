// Cue 6. `node render.mjs` writes sample stills; `--full` also encodes the clean 96-frame MP4 and
// the narrated review copy.
import {renderCue} from '../cues.mjs'
await renderCue({cue:6,first:504,last:599,full:process.argv.includes('--full'),
 samples:[504,512,518,524,532,540,546,556,562,570,576,582,588,599]})
