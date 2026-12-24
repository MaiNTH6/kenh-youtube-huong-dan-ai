import sys,json,wave,numpy as np
from piper import PiperVoice,SynthesisConfig
v=PiperVoice.load(sys.argv[1]);sr=v.config.sample_rate
t=0.5;out=[np.zeros(int(sr*.5),np.float32)];segs=[];prev=None
for l in open("lines.txt",encoding="utf8"):
    i,cap,say=l.rstrip("\n").split("|");say=(say or cap).replace("AI","ây ai").replace("web","oép").replace("Video","Vi đê ô")
    if prev and i[0]!=prev: g=1.0;out.append(np.zeros(int(sr*g),np.float32));t+=int(sr*g)/sr
    prev=i[0];parts=[]
    for c in v.synthesize(say,syn_config=SynthesisConfig(length_scale=1.26,noise_scale=.55,noise_w_scale=.6)):
        parts+= [c.audio_float_array,np.zeros(int(sr*.36),np.float32)]
    a=np.concatenate(parts);n=len(a)/sr
    with wave.open(f"seg/{i}.wav","wb") as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32000).clip(-32767,32767).astype("<i2").tobytes())
    segs.append(dict(id=i,cap=cap,say=say,s=round(t,3),e=round(t+n-.36,3)));out+=[a,np.zeros(int(sr*.3),np.float32)];t+=n+int(sr*.3)/sr
out.append(np.zeros(sr*3,np.float32));t+=3
a=np.concatenate(out)
with wave.open("voice.wav","wb") as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32000).clip(-32767,32767).astype("<i2").tobytes())
json.dump(dict(tts=1,total=len(a)/sr,segs=segs),open("segs.json","w"),ensure_ascii=False);print(len(a)/sr,[(x["id"],x["s"]) for x in segs if x["id"][1]=="1"])
