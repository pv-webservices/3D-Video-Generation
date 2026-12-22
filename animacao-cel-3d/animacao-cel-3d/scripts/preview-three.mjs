// Run from the project root. Use child-only settings so a pilot cannot redirect a later export.
import {execFileSync} from 'node:child_process'
import {mkdirSync, mkdtempSync, readFileSync} from 'node:fs'
import {join} from 'node:path'

const shots = JSON.parse(readFileSync('caramelo/shots.json', 'utf8'))
const args = process.argv.slice(2)
const [start, end] = args.map(Number)
if (args.length !== 2 || !args.every(arg => /^\d+$/.test(arg)) ||
    start >= end || end > shots.at(-1).end) {
  console.error('Supply two frame numbers, start inclusive and end exclusive. Example: 382 592')
  process.exit(1)
}

const root = join('comparison', 'previews')
mkdirSync(root, {recursive: true})
const dir = mkdtempSync(join(root, start + '-' + end + '-'))
const video = join(dir, 'pilot.mp4')
const sheet = join(dir, 'frames.jpg')
const env = {...process.env, WIDTH: '360', START: String(start), END: String(end),
  PREVIEW: dir, OUTPUT: video, SHOTS: ''}
execFileSync(process.execPath, ['tools/render.mjs', '--film'], {env, stdio: 'inherit'})

// Sample evenly across the range, always including the first and last frames.
const count = end - start
const stride = Math.ceil((count - 1) / 39) || 1
const samples = Math.ceil((count - 1) / stride) + 1
const cols = Math.min(samples, 8)
const rows = Math.ceil(samples / cols)
const filter = "select='not(mod(n," + stride + "))+eq(n," + (count - 1) +
  ")',scale=162:288,tile=" + cols + 'x' + rows + ':padding=2'
execFileSync('ffmpeg', ['-v', 'error', '-i', video, '-vf', filter, '-frames:v', '1',
  '-q:v', '2', sheet], {stdio: 'inherit'})
console.log(video)
console.log(sheet)
