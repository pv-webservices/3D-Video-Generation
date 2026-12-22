"""Package the approved Hindi narration and English captions with a static listening copy."""
from pathlib import Path
import subprocess as sp
import zipfile
import os, json, re
from timing import lines, bounds, read, np, rate
from captions import build, phrases
from mix import assemble
base=Path(__file__).resolve().parent
os.chdir(base)

def ff(*args):
    sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*args],check=True)
def probe(name):
    raw=sp.check_output(['ffprobe','-v','error','-of','json','-show_entries','format=duration:stream=codec_type,codec_name,width,height,nb_frames,sample_rate,channels,duration,r_frame_rate:stream_tags=language',name])
    return json.loads(raw)
def check_audio():
    x=read('Stoneman-HI.wav')
    assert len(x)==60*rate and np.array_equal(x[:4*rate],read('work/01.wav'))
    assert np.max(np.abs(x))<.99
    for a,b in zip(bounds,bounds[1:]):
        assert np.mean(x[rate*a:rate*b]**2)>.0008
    for name in ('Stoneman-HI.mp3','Stoneman-HI-EN.mp4'):
        data=sp.check_output(['ffmpeg','-v','error','-xerror','-i',name,'-vn','-ac','1','-ar','24000','-f','f32le','-'])
        y=np.frombuffer(data,dtype='<f4')
        assert abs(len(y)-len(x))<=1024
        assert np.isfinite(y).all()
        length=min(len(y),len(x))
        corr=float(np.corrcoef(x[:length],y[:length])[0,1])
        assert corr>.975
        print(name,'decoded seconds',len(y)/rate,'correlation',round(corr,5))
def check_video():
    data=probe('Stoneman-HI-EN.mp4')
    v,a=data['streams']
    assert (int(v['nb_frames']),v['r_frame_rate'],v['width'],v['height'])==(1440,'24/1',720,1280)
    assert (float(a['duration']),a['tags']['language'])==(60,'hin')
    assert float(data['format']['duration'])==60
    ff('-xerror','-i','Stoneman-HI-EN.mp4','-f','null','-')
    cues=Path('Stoneman-EN.srt').read_text(encoding='utf-8').strip().split('\n\n')
    assert len(cues)==len(phrases)
    end='00:00:00,000'
    for i,c in enumerate(cues):
        index,stamp,body=c.split('\n',2)
        assert int(index)==i+1 and not re.search(r'[\u0900-\u097f]',body)
        left,right=stamp.split(' --> ')
        assert left==end and left<right
        end=right
    assert end=='00:01:00,000'
    print('Verified',len(cues),'English cues and 1,440 video frames')
def package():
    transcript=['# Stoneman • Hindi narration and English captions','',
       'Voice only, 60 seconds. The captioned listening copy uses an original still illustration.','']
    for i,(line,begin,end) in enumerate(zip(lines,bounds,bounds[1:])):
        tr=lambda k:f'{k//60:02d}:{k%60:02d}'
        english=' '.join(t.replace('/',' ') for a,t in phrases if begin<=a<end)
        transcript.extend([f'## {tr(begin)} – {tr(end)}','',line,'',english,''])
    Path('Stoneman-transcript.md').write_text('\n'.join(transcript),encoding='utf8')
    files=['Stoneman-HI.wav','Stoneman-HI.mp3','Stoneman-EN.srt','Stoneman-EN.vtt','Stoneman-HI-EN.mp4','Stoneman-transcript.md']
    with zipfile.ZipFile('Stoneman-narration.zip','w',zipfile.ZIP_DEFLATED) as z:
        for name in files:z.write(name)
    with zipfile.ZipFile('Stoneman-narration.zip') as z:
        assert z.testzip() is None and len(z.namelist())==len(files)
if __name__=='__main__':
    assemble()
    build()
    ff('-loop','1','-framerate','24','-i','work/ridge.png','-i','Stoneman-HI.wav',
       '-vf','ass=work/captions.ass','-c:v','libx264','-tune','stillimage','-preset','veryfast','-threads','3','-crf','18','-pix_fmt','yuv420p',
       '-c:a','aac','-b:a','128k','-metadata:s:a:0','language=hin','-metadata:s:v:0','language=eng',
       '-metadata','title=Stoneman | Hindi narration with English captions','-movflags','+faststart','-t','60','Stoneman-HI-EN.mp4')
    check_audio()
    check_video()
    package()
