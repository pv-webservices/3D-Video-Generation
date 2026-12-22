// Cue 5. `node render.mjs` writes sample stills; `--full` also encodes the clean 96-frame MP4 and
// the narrated review copy.
import {renderCue} from '../cues.mjs'
await renderCue({cue:5,first:408,last:503,full:process.argv.includes('--full'),
 samples:[408,416,422,428,434,438,442,447,451,452,460,470,484,503]})
