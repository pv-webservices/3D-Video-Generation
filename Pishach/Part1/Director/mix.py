from cut import *
clock=np.arange(N)/R
def curve(knots):return np.interp(clock,*zip(*knots)).astype('f')
cast=get(W/'cast.wav');vo=get(W/'base.wav')
for l,h in [(6.88,8.35),(45.62,46.36),(49.89,51.35),(89.25,91.86)]:
 x=cast[cut(l,h)];y=vo[cut(l,h)]
 y+=x*[1.1,1.08,1.18,1.2][[6.88,45.62,49.89,89.25].index(l)]
# Cut and blend the two projects' existing orchestral, percussion and location stems.
mu=retime(get('../work/score.wav'))
fx=retime(get('../work/effects.wav'))
palette=Path('../../../Bhabhi/Part1/Director/work')
strings=get(palette/'score.wav');foley=get(palette/'effects.wav')
def overlay(target,src,ss,ts,dur,gain,fade=.11):
 a=src[cut(ss,ss+dur)];a=a[:N-idx(ts)];b=target[idx(ts):idx(ts)+len(a)]
 b+=a*ramp(len(a),fade)[:,None]*gain
mu*=curve([(0,.38),(3,.44),(7,.22),(9,.55),(11.5,.72),(15.72,.4),(18,.29),(22,.61),(26,.31),(31,.44),(33,.2),(36,.12),(38.7,.48),(41,.24),(45,.34),(46.3,.51),(49.1,.29),(51.3,.63),(58.83,.74),(59.1,.08),(60.9,.08),(66,.31),(68.4,.56),(71,.21),(75,.54),(78.6,.11),(82,.36),(85,.47),(89,.32),(90,.11),(91.95,.52),(94.5,.33),(97.5,.27),(100,.76),(101,0)])[:,None]
for ss,ts,d,g in [(7.71,0,6.12,.62),(11.31,6.88,5.52,.76),(17.04,12.02,7,.64),(20,19.3,5.77,.54),(38.14,25.02,5.48,.6),(29.86,30.14,4.83,.46),(36.17,36.34,5.88,.55),(41.45,44.72,1.91,.67),(74.95,46.75,5.22,.44),(35.11,51.75,7.42,.86),(62.86,61.08,5.81,.54),(77.48,66.76,3.8,.7),(52.66,71.06,6.44,.59),(10.67,80.71,5.6,.44),(74.7,85.8,5.47,.61),(5.76,91.85,1.82,.81),(50.21,93.4,4,.56),(86.19,98.26,2.54,.72)]:
 overlay(mu,strings,ss,ts,d,g)
fx*=.76
for ss,ts,dur,g in [(6.37,9.53,1.5,.73),(14.46,22.35,1.22,.62),(59.98,38.04,1.05,.36),(79.05,40.86,1.37,.38),(14.37,45.35,1.08,.57),(60.65,68.43,1.7,.61),(6.3,74.43,1.3,.46),(14.39,89.02,1.23,.42),(83.9,92.75,.95,.52),(6.39,99.84,1.13,.78)]:overlay(fx,foley,ss,ts,dur,g)
# Principal bell tail uses the original take at natural pitch.
i=idx(58.89);x=get('../work/effects.wav')[cut(58.388,61.05)]
f=ramp(len(x),.063)[:,None];fx[i:i+len(x)]=fx[i:i+len(x)]*(1-f)+x*f*.78
put('score',mu);put('effects',fx)
def echo(buf,y,l,h,delay,amp,pan,speedup=1):
 x=y[cut(l,h)]
 if speedup!=1:x=signal.resample_poly(x,round(100*speedup),100)
 x=signal.sosfilt(signal.butter(2,2440,fs=R,output='sos'),x)
 n=idx(l+delay)
 buf[n:n+len(x)]+=x[:,None]*ramp(len(x),.017)[:,None]*amp*np.array([1-pan,1+pan])
for alt,y in enumerate([vo,cast]):
 room=np.zeros((N,2),'f')
 for a,b,w in [(6.97,8.28,.11),(27.16,29.73,.14),(41,43.16,.15),(45.61,46.3,.22),(49.93,51.36,.16),(65.78,67.14,.08),(67.41,70.2,.08),(76.42,78.94,.12),(89.26,91.77,.25)]:
  for k in range(1,5):echo(room,y,a,b,.12*k,w*.61**(k-1),.38*(-1)**k)
  if a in [27.16,41,89.26]:echo(room,y,a,b,.064,.18,.13,1.12)
 env=np.sqrt(np.mean(y.reshape(-1,240)**2,axis=1))
 duck=np.repeat(np.convolve(np.clip(env*11,0,1),np.hanning(25)/12,'same'),240)[:,None]
 bed=mu*(1.14-.48*duck)+fx*(1.12-.35*duck)
 mix=(y[:,None]+room)*(1.03 if alt else .86)+bed*(1 if alt else .88)
 mix[-5000:]*=np.linspace(1,0,5000)[:,None]
 put('castMix' if alt else 'mix',np.tanh(mix))
 (W/('castLips.json' if alt else 'lips.json')).write_text(json.dumps(envelopes(y)))
put('performance',vo)
