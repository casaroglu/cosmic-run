import sys,os,torch,torchaudio as ta
from chatterbox.tts import ChatterboxTTS
m=ChatterboxTTS.from_pretrained(device="mps" if torch.backends.mps.is_available() else "cpu"); print('loaded',flush=True)
J=[("m1","It's quiet.","ref_mom",.5,.5),("m1","It's quiet.","ref_mom",.75,.4),("m4","Next time, paint this one.","ref_mom",.5,.5),("m4","Next time, paint this one.","ref_mom",.75,.4),("m5","Ahh... quiet.","ref_mom",.5,.5),("m5","Ahh, quiet.","ref_mom",.8,.35),("k1","I made it pretty!","ref_bella",.6,.5),("k1","I made it pretty!","ref_bella",.9,.35)]
for seed in(7,21,42):
    for k,tx,r,ex,cw in J:
        torch.manual_seed(seed); w=m.generate(tx,audio_prompt_path=r+'.wav',exaggeration=ex,cfg_weight=cw); n=f"out/{k}_{r[4:]}_e{int(ex*100)}_s{seed}.wav"; ta.save(n,w,m.sr); print(n,flush=True)
