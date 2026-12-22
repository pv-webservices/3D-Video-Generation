// Cue 11. `node render.mjs` writes sample stills; `--full` also encodes the clean 120-frame MP4 and
// the narrated review copy.
import {renderCue} from '../cues.mjs'
await renderCue({cue:11,first:984,last:1103,full:process.argv.includes('--full'),
 samples:[984,992,1000,1016,1031,1040,1046,1052,1060,1075,1090,1103]})
