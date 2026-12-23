import torch,torchaudio as ta,time,os
from chatterbox.tts import ChatterboxTTS
m=ChatterboxTTS.from_pretrained(device="mps" if torch.backends.mps.is_available() else "cpu"); t0=time.time(); print('loaded',flush=True)
J=[(k,tx,r,ex,cw) for k,tx in(("m2","Too quiet."),("m3","It's... beautiful.")) for r in("ref_mom","../ref_pixi_human") for ex,cw in((.5,.5),(.85,.35))]+[("l1","She started it.",r,ex,cw) for r in("ref_leo","ref_sarah") for ex,cw in((.6,.5),(.9,.35))]
for seed in(7,21,42):
    for k,tx,r,ex,cw in J:
        torch.manual_seed(seed); w=m.generate(tx,audio_prompt_path=r+'.wav',exaggeration=ex,cfg_weight=cw); n=f"out/{k}_{os.path.basename(r)[4:]}_e{int(ex*100)}_s{seed}.wav"; ta.save(n,w,m.sr); print(n,round(w.shape[-1]/m.sr,2),round(time.time()-t0),flush=True)
