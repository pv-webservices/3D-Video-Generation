"""Voices in the open air of the roof, music and effects ducked beneath them."""
from common import *
C=clock();vo=read('performance');N=len(vo)
def layer(name):
 """A finished sound/<name>.wav replaces the guide layer. It is cut or padded to the film."""
 own=PART/'sound'/(name+'.wav')
 if not own.exists():return read(name)
 x=decode(own,channels=2).reshape(-1,2)[:N];return np.pad(x,((0,N-len(x)),(0,0)))
fx,score=layer('effects'),layer('score');room=np.zeros((N,2),'f')
for d,g in [(.041,.05),(.083,.03),(.171,.018)]:
 for j in (0,1):n=int(R*d*(1+.17*j));room[n:,j]+=vo[:-n]*g
for (a,b),who in zip(C['speech'],C['who']): # Kesar is heard from every side, and once more just behind.
 if who not in ('kesar','maa'):continue
 i,x=round(a*R),vo[round(a*R):round(b*R)]
 for j,(d,g) in enumerate([(.019,.42),(.027,.42),(.23,.2),(.31,.2),(.55,.09),(.68,.09)]):n=i+int(R*d);m=min(len(x),N-n);room[n:n+m,j%2]+=x[:m]*g*(-1)**j
energy=np.sqrt(np.mean(np.pad(vo,(0,-N%250)).reshape(-1,250)**2,axis=1));d=np.convolve(np.clip(energy*15,0,1),np.hanning(29)/14,'same')
duck=np.clip(np.repeat(d,250)[:N],0,1)[:,None]
mix=score*(1.02-.48*duck)+fx*(1.12-.24*duck)+vo[:,None]+room
mix[-6000:]*=np.linspace(1,0,6000)[:,None]
write('mix',np.tanh(mix*.98));print({k:round(20*np.log10(rms(x)),1) for k,x in [('voice',vo),('music',score),('effects',fx)]})
