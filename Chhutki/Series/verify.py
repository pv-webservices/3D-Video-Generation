"""Decode both films and check streams, frames, watermark, caption margins, loudness, stillness and that every line can be heard."""
from finish import *
from concurrent.futures import ThreadPoolExecutor
C=clock();T=C['total'];FRAMES=round(T*FPS);rows=json.loads((W/'phrases.json').read_text(encoding='utf8'))
def raw(*args,shape):return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-threads','2','-filter_threads','1',*args,'-pix_fmt','gray','-f','rawvideo','-']),'uint8').reshape(-1,*shape)
rect='crop=380:54:170:55';mark=raw('-f','lavfi','-i','color=black:s=720x1280:d=0.1','-vf','ass=../work/Mark.ass,'+rect,'-frames:v','1',shape=(54,380))[0];assert (mark>125).sum()>750
def check(name):
 probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,channels,duration,nb_frames','-of','json',name]));v,a=probe['streams']
 assert [v['codec_name'],v['width'],v['height'],v['r_frame_rate'],v['nb_frames']]==['h264',720,1280,'24/1',str(FRAMES)],v
 assert a['codec_name']=='aac' and a['channels']==2 and abs(float(a['duration'])-T)<.06,a
 gain,peak=meter(name);assert abs(gain+16)<.8 and peak<-1,(gain,peak)
 m=raw('-i',name,'-vf',rect,shape=(54,380));contrast=m[:,mark>125].mean(1)-m[:,mark<8].mean(1);assert len(m)==FRAMES and contrast.min()>15,contrast.min()
 x=raw('-i',name,'-vf','scale=54:96:flags=area',shape=(96,54));light=x.mean((1,2));move=np.abs(np.diff(x.astype('i2'),axis=0)).mean((1,2));still=np.flatnonzero(move<.03);run=max(map(len,np.split(still,np.where(np.diff(still)>1)[0]+1)))
 assert light.min()>8 and run<=16,(light.min(),run,still[:5]/FPS)
 return name,dict(seconds=T,frames=FRAMES,lufs=gain,truePeak=peak,minimumMarkContrast=round(float(contrast.min()),1),brightness=[round(float(light.min()),1),round(float(light.max()),1)],longestStillFrames=run)
def captions():
 items=[l for l in (W/'Hindi.ass').read_text(encoding='utf-8-sig').splitlines() if l.startswith('Dialogue:')];assert len(items)==len(rows)
 save(W/'bounds.ass',header+''.join(event(i,i+1,l.split(',',9)[9]) for i,l in enumerate(items)))
 f=raw('-f','lavfi','-i',f'color=black:s=720x1280:r=2:d={len(items)}','-vf',r'ass=work/bounds.ass:shaping=complex,select=mod(n\,2),crop=720:300:0:940','-fps_mode','passthrough',shape=(300,720))
 margins=[int(min(np.where(q>50)[1].min(),719-np.where(q>50)[1].max())) for q in f];assert len(margins)==len(items) and min(margins)>=20,sorted(margins)[:4]
 assert min(b-a for a,b,*_ in rows)>.2;return dict(count=len(rows),minimumMargin=min(margins))
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:films=dict(pool.map(check,[NAME+'.mp4',NAME+'-Clean.mp4']))
 vo=read('performance');level=[round(20*np.log10(rms(vo[round(a*R):round(b*R)])),1) for a,b in C['speech']];assert min(level)>-26 and all(a<=s<e<=b for (s,e),a,b in zip(C['speech'],C['starts'],C['starts'][1:]))
 qa=dict(captions=captions(),speech=dict(lines=len(level),quietest=min(level)),**films);Path('QA.json').write_text(json.dumps(qa,indent=2));print(json.dumps(qa))
 pick='+'.join(f'eq(n\\,{round(12*(a+b))})' for a,b,*_ in rows);cols=9
 ff('-i',NAME+'.mp4','-vf',f'select={pick},scale=180:320,tile={cols}x{-(-len(rows)//cols)}:padding=2','-frames:v','1','-q:v','2',W/'captions.jpg')
