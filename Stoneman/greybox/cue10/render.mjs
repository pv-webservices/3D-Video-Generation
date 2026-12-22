// Cue 10. `node render.mjs` writes sample stills; `--full` also encodes the clean 96-frame MP4 and
// the narrated review copy.
import {renderCue} from '../cues.mjs'
await renderCue({cue:10,first:888,last:983,full:process.argv.includes('--full'),
 samples:[888,896,904,912,920,928,936,944,956,968,983]})
