"""Finish Part 1 with the project narrator where the series session has no matching line."""
from series_cast import *
speech,stereo=voices()
guide=get(W/'cast.wav')
replaced={202,8,101,102,103,212,213,15,19,20,23,27,30,230}
for row in json.loads((W/'timing.json').read_text()):
 n=row['id']
 if n in replaced:continue
 a,b=idx(row['at']),idx(row['end'])
 x=guide[a:b]*ramp(b-a,.008)
 level={1:-19,2:-20,7:-19,11:-20,16:-16.8,17:-17.3,21:-19,25:-18.5,28:-18,29:-19.6}.get(n,-18.5)
 x=np.tanh(x*10**(level/20)/rms(x))
 assert not np.any(speech[a:b]),n
 speech[a:b]=x
 stereo[a:b]+=x[:,None]
write(D/'Dialogue.wav',speech)
write(D/'Mix.wav',mix(speech,stereo))
print('Part 1',metrics(D/'Mix.wav'))
