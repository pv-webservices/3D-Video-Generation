from direction import *
import sys
cast="cast" in sys.argv
def read(name):return wav.read(W/(name+'.wav'))[1].astype('f')/32768
vo,fx,score=map(read,['cast' if cast else 'performance','effects','score'])
# Sidechain from the dry take, with a short lookahead and slow release.
timeline=json.loads((W/'timing.json').read_text())
energy=np.sqrt(np.mean(vo.reshape(-1,250)**2,axis=1))
d=np.convolve(np.clip(energy*15,0,1),np.hanning(29)/14,'same')
duck=np.repeat(d,250)[:,None]
room=np.zeros_like(score)
for j in (0,1):
 for delay,v in [(.03,.057),(.061,.048),(.13,.036),(.257,.028),(.367,.014)]:
  n=round(R*delay*(1+.14*j));room[n:,j]+=v*vo[:-n]
# Bhabhi's double travels from left to right, then converges on the doorway.
for cue in timeline:
 i=cue['id']
 if i not in [7,10,12,25,26]:continue
 a0,a1=round(cue['at']*R),round(cue['end']*R)
 x=vo[a0:a1]
 y=signal.resample_poly(x,116,100)
 dark=signal.sosfilt(signal.butter(2,1780,fs=R,output='sos'),y)
 for j in (0,1):
  n=a0+int((.067+.047*j)*R)
  room[n:n+len(y),j]+=dark*(.165 if i==26 else .124)
  for k in range(1,6):
   n=a0+int((.155+.027*j)*R*k)
   room[n:n+len(x),j]+=x*(.113*.64**(k-1))
spoken=vo[:,None]+room
bed=score*(.98-.42*duck)+fx*(1.1-.2*duck)
if not cast:
 orig=read('source');side=(orig[:,1]-orig[:,0])*.137
 spoken[:len(side),0]-=side;spoken[:len(side),1]+=side
 spoken*=.85
 bed*=np.interp(np.arange(N)/R,[0,6,7.3,9,15,16,24,26,31,35,42,45,50,57,61,70,73,78,79,81,84,85,87,87.96],[.68,.6,.48,.84,.95,.56,.81,.48,.29,.72,.86,.79,.5,.69,.89,.35,1.02,.64,.51,.75,1.01,.59,.46,1.08])[:,None]
for k,x in [('music',score),('effects',fx),('voice',vo),('bed',bed)]:
 print(k,round(20*np.log10(rms(x)),2),'rms',round(np.max(abs(x)),3))
mix=bed+spoken
mix[-5000:]*=np.linspace(1,0,5000)[:,None]
write('castMix' if cast else 'mix',np.tanh(mix*.98))


