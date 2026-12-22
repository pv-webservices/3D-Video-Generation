import {execFileSync} from 'node:child_process'
import {readFileSync} from 'node:fs'
const cli = 'sculta/bin/sculta.mjs'
execFileSync(process.execPath,[cli,'eval','--strict','--scene','--out','caramelo/assets/props.glb'],{input:readFileSync('caramelo/assets/props.sculta'),stdio:['pipe','inherit','inherit']})
execFileSync(process.platform==='win32'?'.venv/Scripts/python.exe':'python3',['tools/horse.py'],{stdio:'inherit'})
