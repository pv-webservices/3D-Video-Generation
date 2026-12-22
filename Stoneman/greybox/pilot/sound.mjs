import {writeFileSync} from 'node:fs'
const rate=48000,mix=new Float32Array(rate*13),pi=Math.PI
let seed=234
const noise=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/2147483648)-1
function voice(start,len,fn){
 for(let i=0;i<len*rate;i++){
  const t=i/rate
  mix[Math.floor(start*rate)+i]+=fn(t,t/len)*Math.min(1,t*550,(len-t)*38)
 }
}
function note(start,hz,len,amp){
 voice(start,len,(t,u)=>amp*Math.exp(-5*u)*(.68*Math.sin(2*pi*t*hz)+.22*Math.sin(4.01*pi*t*hz)+.1*Math.sin(6.02*pi*t*hz)))
}
function rustle(start,len,amp,alpha){
 let low=0,bass=0
 voice(start,len,(t,u)=>{
  low+=(noise()-low)*alpha;bass+=(low-bass)*.012
  return (low-bass)*amp*Math.sin(pi*u)
 })
}
rustle(0,13,.053,.039)
rustle(.17,.53,.29,.57)
for(const f of [8,11,16,25,30,39]){
 const t=f/24
 note(t,181+noise()*49,.17,.21)
 note(t,897+noise()*150,.077,.09)
 rustle(t,.075,.32,.79)
}
for(const t of [1,2.28,3.49,8.04,10.2]){
 voice(t,.83,(s,u)=>Math.sin(2*pi*(59*s+.82*(1-Math.exp(-s*52))))*Math.exp(-6*u)*.4)
}
rustle(6.89,.8,.19,.28);note(7.56,97,.43,.18)
rustle(.73,.6,.13,.29);rustle(3.84,1.1,.14,.27)
note(4.17,664,.28,.059);note(4.24,1106,.29,.055)
rustle(4.42,2.1,.078,.45);rustle(4.8,2.43,.18,.42)
for(let i=0;i<217;i++){
 const hz=490+800*(noise()+1)
 voice(4.8+2.26*i/217,.077,(t,u)=>.051*Math.sin(2*pi*t*hz*(1+.23*u))*Math.exp(-6*u))
}
for(const [t,n] of [[.01,146.83],[.72,110],[1.63,98],[2.68,146.83],[3.43,164.81],[4,130.81],[5.68,110],[6.9,87.31],[8,98],[8.8,146.83],[9.34,196],[10.3,164.81],[11,146.83],[12.27,110]]){
 note(t,n,2.3,.144);note(t,n*2,1.5,.071);note(t,n*.5,2.88,.15)
}
let wav=Buffer.alloc(44+mix.length*2)
wav.write('RIFF');wav.writeUInt32LE(wav.length-8,4);wav.write('WAVEfmt ',8)
wav.writeUInt32LE(16,16);wav.writeUInt16LE(1,20);wav.writeUInt16LE(1,22)
wav.writeUInt32LE(rate,24);wav.writeUInt32LE(rate*2,28);wav.writeUInt16LE(2,32);wav.writeUInt16LE(16,34);wav.write('data',36);wav.writeUInt32LE(mix.length*2,40)
mix.forEach((x,i)=>wav.writeInt16LE(29500*Math.tanh(x*1.39)*Math.min(1,(mix.length-i)/17500),44+2*i))
writeFileSync(new URL('./sound.wav',import.meta.url),wav)
