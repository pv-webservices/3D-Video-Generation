from hindi import Voice,ROOT,save
m=Voice()
for k,t in enumerate(['भाग, मंदिर तक मत रुकना!', 'बेटा, जल्दी भाग!','भाग। भाग। भाग!']):
 save(ROOT/f'run{k}.wav',m.speak(t,'hf_beta',1.045))
