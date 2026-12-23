"""Mix only the project's isolated scores, effects, new foley and approved/new dialogue."""
from dialogue_edit import *

def curve(points):
 return np.interp(np.arange(L)/R,*zip(*points)).astype('f')[:,None]
def place(bus,src,start,end,at,level,d=.03):
 v=fade(src[ix(start):ix(end)],d)
 v=v[:L-ix(at)]
 if v.ndim==1:v=v[:,None]
 bus[ix(at):ix(at)+len(v)]+=level*v

def beds():
 f=read(json.loads((S/'files.json').read_text())['F'])
 m=read(W/'score.wav')*curve([(0,.68),(3.8,.84),(4.3,.39),(6.8,.49),(7.2,1.1),(9,.81),(20,.88),
 (26,.57),(27.7,.87),(32,1),(36,.87),(39.4,.56),(45,.97),(50,.87),(59,.68),(65,.76),(70,.52),
 (73,.92),(77,.73),(80,.7),(82.6,.49),(87.5,.54),(89,.89),(94,.62),(95.37,.09),(96.52,.12),
 (98.1,.75),(100,.77),(103.3,.48),(104.04,.05),(105,.39),(107,.62),(108.12,0)])
 fx=read(W/'effects.wav')*curve([(0,.93),(8,.94),(8.6,.3),(9.9,.26),(10.5,.88),(14,1),(29,.78),(31.8,.76),
 (32,1),(38,.95),(40,.92),(41.5,.63),(44,1),(59,.88),(60,.6),(62.5,.63),(63,1),
 (72,.98),(76.5,.65),(79,.48),(80,.33),(81,.18),(82.2,.83),(84,.54),(85,.56),(87,.93),
 (89,.6),(93,.54),(95.4,.55),(95.62,.74),(96.65,.78),(98.15,1.08),(104,.86),(106,.85),(108.12,0)])
 pm=read(P/'work/score.wav')
 pf=read(P/'work/effects.wav')
 for a,b,t,g in [(86.3,93.62,0,.48),(24.2,29,8.8,.33),(11.6,16.24,16.97,.29),
 (21.9,28.74,26.33,.52),(50.5,56.12,30.9,.47),(38.32,44.5,37.85,.58),(13,16.84,44.34,.45),
 (79.6,85.7,52.18,.28),(21.88,27.1,57.28,.51),(63.4,70,62.6,.45),(51,55.7,71.75,.32),
 (86,90.1,80,.25),(78.45,81.6,88.24,.42),(97.92,100.07,92.98,.52),(98.1,100.98,101.96,.49)]:
  place(m,pm,a,b,t,g,.24)
 # These are isolated production effects. The reference movie is never read.
 for a,b,t,g in [(9.39,11.15,6.7,.48),(23,24.61,10.15,.41),(38.89,40.32,22.51,.53),
 (51.33,54.41,29.08,.41),(38.78,40.47,38.90,.52),(23.06,24.66,47.36,.48),(42.5,43.4,57.45,.38),
 (23,24.5,59.89,.26),(9.36,10.71,68.52,.48),(57.86,58.66,75.41,.32),(88.7,90.14,82.12,.16),
 (90.9,92.05,87.75,.19),(38.67,40.01,97.54,.48),(99.59,100.99,103.58,.7)]:
  place(fx,pf,a,b,t,g,.064)
 # Match actual onsets to the contacts in Sound-Timing.csv.
 for a,b,t,g in [(.065,1.084,8.705,1.88),(1.08,1.81,10.39,1.19),(4.39,5.5,20.16,.77),
 (4.39,5.5,41.53,1.6),(6.42,7.96,56.03,1.65),(24.1,24.72,57.87,1.04),
 (12.206,17.48,76.536,.94),(12.206,15.18,77.836,.54),(12.206,14.71,78.986,.38),
 (18.19,19.73,89.38,1.52),(19.806,22.25,92.715,1.32),(22.43,23.53,95.224,1.33),
 (24.08,24.87,96.329,1.32)]:
  place(fx,f,a,b,t,g,.016)
 fx*=curve([(0,1),(94.76,1),(95.07,.35),(95.49,.19),(95.584,1),(T,1)])
 return m,fx

def mix():
 x=read(D/'Hindi-Dialogue.wav')
 room=np.zeros((L,2),'f')
 log=json.loads((D/'dialogue.json').read_text())
 for item in log:
  n=item['n'];a=ix(item['start']);b=ix(item['end'])
  y=x[a:b]
  depth=dict(nana=.76,ma=.88,narrator=.21)[item['role']]
  if n in [32,22,24,25]:depth=1.05
  for i,(delay,g) in enumerate([(17,.092),(27,.081),(39,.064),(53,.052),(69,.047),(83,.034),(102,.031),(123,.023),(157,.017),(194,.012),(234,.009),(302,.005)]):
   filt=signal.sosfilt(signal.butter(2,4750/(1+.22*i),fs=R,output='sos'),y)
   j=ix(delay/1000)
   room[a+j:b+j]+=filt[:,None]*depth*g*np.array([1.19,.67])[::(-1)**i]
 music,fx=beds()
 energy=np.sqrt(np.mean(x.reshape(-1,250)**2,axis=1))
 duck=np.repeat(np.convolve(np.clip(energy*11,0,1),np.hanning(25)/12,'same'),250)[:,None]
 bed=music*(1.2-.5*duck)+fx*(1.21-.29*duck)
 out=np.tanh((x[:,None]+room+bed)*.98)
 out[-9000:]*=np.linspace(1,0,9000)[:,None]
 save(D/'Soundtrack.wav',out)
 save(D/'Background.wav',np.clip(bed,-.999,.999))
 print('dB RMS',[(k,round(float(db(y)),1)) for k,y in [('speech',x),('score',music),('fx',fx),('master',out)]])
 print('bed before/during',[(t,round(float(db(bed[ix(t-.37):ix(t-.1)])),1),round(float(db(bed[ix(t):ix(t+.27)])),1)) for t in [7.11,10.56,39.32,60.29,76.58,95.63,104.08]])
if __name__=='__main__':mix()

