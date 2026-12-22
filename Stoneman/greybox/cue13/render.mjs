// Cue 13. `node render.mjs` writes sample stills; `--full` also encodes the clean 96-frame MP4 and
// the narrated review copy.
import {renderCue} from '../cues.mjs'
await renderCue({cue:13,first:1224,last:1319,full:process.argv.includes('--full'),
 samples:[1224,1234,1244,1254,1264,1274,1284,1294,1304,1319]})
