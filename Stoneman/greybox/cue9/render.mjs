// Cue 9. `node render.mjs` writes sample stills; `--full` also encodes the clean 120-frame MP4 and
// the narrated review copy.
import {renderCue} from '../cues.mjs'
await renderCue({cue:9,first:768,last:887,full:process.argv.includes('--full'),
 samples:[768,780,792,804,816,828,840,852,864,887]})
