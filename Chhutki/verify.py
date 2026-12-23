from finish import *
import numpy as np,cv2
cv2.setNumThreads(1)
def sample(file,points,cols,dim,name):
 cap=cv2.VideoCapture(file)
 out=[]
 for t in points:
  cap.set(cv2.CAP_PROP_POS_FRAMES,int(t*24))
  ok,im=cap.read()
  assert ok,t
  out.append(cv2.resize(im,dim,interpolation=cv2.INTER_AREA))
 cap.release()
 while len(out)%cols:out.append(out[-1]*0)
 sheet=np.vstack([np.hstack(out[i:i+cols]) for i in range(0,len(out),cols)])
 cv2.imwrite(str(name),sheet,[cv2.IMWRITE_JPEG_QUALITY,96])
def check(file,duration):
 probe=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,channels,duration,nb_frames','-of','json',file]))
 v,a=probe['streams']
 assert [v['codec_name'],v['width'],v['height'],v['r_frame_rate'],v['nb_frames']]==['h264',720,1280,'24/1',str(round(duration*24))]
 assert a['codec_name']=='aac' and a['channels']==2 and abs(float(a['duration'])-duration)<.045
 gain,peak=meter(file)
 assert abs(gain+16)<.8 and peak<-1
 # Compare the actual glyphs against the handle rendered on black. Count every frame.
 def pipe(*args):
  return sp.Popen(['ffmpeg','-loglevel','error','-threads','2','-filter_threads','1',*args,'-pix_fmt','gray','-f','rawvideo','-'],stdout=sp.PIPE)
 rect='crop=380:54:170:55'
 m=pipe('-f','lavfi','-i','color=black:s=720x1280:d=0.1','-vf','ass=work/Mark.ass,'+rect,'-frames:v','1')
 mark=np.frombuffer(m.communicate()[0],'uint8').astype(float)
 assert len(mark)==380*54 and (mark>125).sum()>750
 p=pipe('-i',file,'-vf',rect)
 contrast=[]
 while b:=p.stdout.read(380*54):
  frame=np.frombuffer(b,'uint8')
  contrast.append(float(frame[mark>125].mean()-frame[mark<8].mean()))
 assert p.wait()==0 and len(contrast)==round(duration*24)
 print(file,len(contrast),min(contrast),gain,peak,flush=True)
 assert min(contrast)>15
 return dict(**probe,lufs=gain,truePeak=peak,markedFrames=len(contrast),minimumContrast=round(min(contrast),1))
def captions():
 rows=Path('captions.tsv').read_text(encoding='utf8').splitlines()
 times=[float(r.split('\t')[0]) for r in rows]+[72.9]
 mid=[(a+b)/2 for a,b in zip(times,times[1:])]
 # Render each subtitle against black and check both outer margins.
 items=[x for x in (W/'Hindi.ass').read_text(encoding='utf-8-sig').splitlines() if x.startswith('Dialogue:')]
 assert len(items)==len(mid)
 save(W/'bounds.ass',header+''.join(event(i,i+1,row.split(',',9)[9]) for i,row in enumerate(items)))
 b=sp.check_output(['ffmpeg','-loglevel','error','-filter_threads','1','-f','lavfi','-i','color=black:s=720x1280:r=2:d='+str(len(mid)),'-vf',r"ass=work/bounds.ass:shaping=complex,select=mod(n\,2),crop=720:300:0:940",'-fps_mode','passthrough','-pix_fmt','gray','-f','rawvideo','-'])
 frames=np.frombuffer(b,'uint8').reshape(-1,300,720)
 widths=[np.where(f>50)[1].min().item() for f in frames]
 print('narrow margins',[(i+1,v) for i,v in enumerate(widths) if v<32],flush=True)
 sample('Chhutki-Part-1.mp4',mid,8,(162,288),W/'captions.jpg')
 assert min(widths)>=20
 return dict(count=len(widths),minimumMargin=min(widths))
if __name__=='__main__':
 sample('Cast-Hindi.mp4',[1.85,4.58,7.27,10.65,13.94,17.38,21.04,24.81],4,(360,640),'Cast.jpg')
 qa={'captions':captions()}
 for file,duration in [('Cast-Hindi.mp4',26.625),('Chhutki-Part-1.mp4',73),('Chhutki-Part-1-Clean.mp4',73)]:
  qa[file]=check(file,duration)
  sample(file,[0,duration-1/24],2,(270,480),W/(file+'.jpg'))
 Path('QA.json').write_text(json.dumps(qa,indent=2))
