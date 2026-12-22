// Cue 12. `node render.mjs` writes sample stills; `--full` also encodes the clean 120-frame MP4 and
// the narrated review copy.
import {renderCue} from '../cues.mjs'
await renderCue({cue:12,first:1104,last:1223,full:process.argv.includes('--full'),
 samples:[1104,1112,1120,1128,1140,1152,1164,1176,1188,1200,1212,1223]})
