import json, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import os
M=os.path.expanduser("~/.cache/kokoro")
k=Kokoro(M+"/kokoro-v1.0.onnx", M+"/voices-v1.0.bin")
lines=json.load(open(sys.argv[1])); out=sys.argv[2]
V={"n":("bm_fable","en-gb",1.0),"e":("am_michael","en-us",1.0)}
sr=24000; t=0.25; buf=[np.zeros(int(sr*t))]; tl=[]
for sp,text in lines:
    v,lang,spd=V[sp]; a,sr=k.create(text,voice=v,speed=spd,lang=lang)
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+1200]
    tl.append({"sp":sp,"text":text,"start":round(t,3),"end":round(t+len(a)/sr,3)})
    buf.append(a); t+=len(a)/sr
    gap=0.35; buf.append(np.zeros(int(sr*gap))); t+=gap
sf.write(out+"/voice.wav",np.concatenate(buf),sr); json.dump(tl,open(out+"/timeline.json","w"),indent=1)
print(json.dumps(tl,indent=1)); print("dur",round(t,2))
