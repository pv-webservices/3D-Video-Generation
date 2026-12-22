import {execFileSync} from 'node:child_process'
import {readFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
execFileSync(process.execPath,['../../sculta/bin/sculta.mjs','eval','--strict','--scene','--out','objects.glb'],{input:readFileSync('objects.sculta'),stdio:['pipe','inherit','inherit']})
