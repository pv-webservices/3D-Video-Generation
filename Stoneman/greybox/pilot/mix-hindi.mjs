import {execFileSync} from 'node:child_process'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
process.chdir(fileURLToPath(new URL('.',import.meta.url)))
const mix='[1:a]asplit=3[p][q][r];[p]atrim=0.099:1.262,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=1.13:d=0.03[a];[q]atrim=1.49:3.616,asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st=2.09:d=0.03[b];[r]atrim=3.747:5.289,asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st=1.49:d=0.045[c];[a][b][c]concat=n=3:v=0:a=1,highpass=f=55,atempo=1.204,volume=0.96,apad,atrim=0:4[out]'
const output='Stoneman-Hindi-English-preview.mp4'
execFileSync('ffmpeg',['-v','error','-y','-i','review/opening-clean.mp4','-i','review/hindi-timing.mp4',
 '-filter_complex',mix+';[0:v]ass=Opening-hi.ass[video]','-map','[video]','-map','[out]',
 '-metadata:s:a:0','language=hin','-metadata:s:v:0','language=eng','-c:v','libx264','-threads','2','-crf','14','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','144k','-movflags','+faststart',output])
const {streams}=JSON.parse(execFileSync('ffprobe',['-v','error','-show_entries','stream=codec_type,nb_frames,duration,r_frame_rate:stream_tags=language','-of','json',output]))
console.log(streams)
const [v,a]=streams
assert.equal(+v.nb_frames,96)
assert.equal(v.r_frame_rate,'24/1')
assert.equal(+a.duration,4)
assert.equal(a.tags.language,'hin')
execFileSync('ffmpeg',['-v','error','-xerror','-i',output,'-f','null','-'])
