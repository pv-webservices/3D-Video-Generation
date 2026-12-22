import {execFileSync} from 'node:child_process'
import {readFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
execFileSync(process.execPath,['../../sculta/bin/sculta.mjs','eval','--strict','--scene','--out','blocks.glb'],{input:readFileSync('blocks.sculta'),stdio:['pipe','inherit','inherit']})
