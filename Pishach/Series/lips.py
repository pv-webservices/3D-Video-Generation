"""Mouth opening per frame from the band where vowels carry, inside the spoken windows only. Same measure as Part 1."""
from common import *
c=cues();x=read('performance')
y=signal.sosfilt(signal.butter(3,[240,3300],fs=R,output='sos',btype='bandpass'),x)
env=np.sqrt(np.mean(y.reshape(-1,1000)**2,axis=1));out=np.zeros_like(env)
for a,b in c['speech']:
 p=slice(round(a*24),round(b*24));v=env[p]
 if len(v):v=np.clip((v/max(.01,np.quantile(v,.92))-.12)*1.125,0,1);out[p]=np.convolve(v,[.14,.72,.14],'same')
(W/'lips.json').write_text(json.dumps(np.round(out,3).tolist()));print('lips',len(out))
