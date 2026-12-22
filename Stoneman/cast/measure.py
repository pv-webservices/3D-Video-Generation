"""Sample original frames in RGB, excluding the main subtitle band and borders."""
from pathlib import Path
import cv2, numpy as np, json
cv2.setRNGSeed(42)
root=Path(__file__).resolve().parents[2]
stats=[]
for path in sorted((root/'Reference Videos').glob('*.mp4')):
    cap=cv2.VideoCapture(str(path))
    fps=cap.get(cv2.CAP_PROP_FPS)
    total=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    pixels=[]
    for i in range(total):
        if not cap.grab(): break
        if i%round(fps*2): continue
        ok,img=cap.retrieve()
        if not ok: continue
        pixels.append(img[32:915:17,20:700:17,::-1].reshape(-1,3))
    cap.release()
    samples=np.vstack(pixels).astype('float32')
    _,labels,centers=cv2.kmeans(samples,8,None,(cv2.TERM_CRITERIA_MAX_ITER+cv2.TERM_CRITERIA_EPS,24,.3),2,cv2.KMEANS_PP_CENTERS)
    order=np.argsort(centers@[.2126,.7152,.0722])
    row=dict(file=path.name,samples=len(pixels),colors=['#%02X%02X%02X'%tuple(centers[i].round().astype(int)) for i in order],fps=round(fps,3))
    stats.append(row)
    print(row,flush=True)
assert len(stats)==6 and all(r['samples']>35 for r in stats)
Path(__file__).with_name('swatches.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False),encoding='utf8')
