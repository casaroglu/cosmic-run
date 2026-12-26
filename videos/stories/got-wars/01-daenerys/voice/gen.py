import torch,torchaudio as ta,time,os,sys
sys.path.insert(0,'../work'); from script import SEG
from chatterbox.tts import ChatterboxTTS
RE={'s05':'Across a red desert, she reaches Karth. Three dragons, no army.','s09':'Next, Yoon-kai. Then Meer-een. Three slave cities, all freed.'}   # said as spelled here
only=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None; seeds=[int(x) for x in sys.argv[1].split(',')]
m=ChatterboxTTS.from_pretrained(device="mps"); t0=time.time(); print('loaded',flush=True)
P=dict(q=(.7,.4),a=(.6,.4))
for sd in seeds:
    for s in SEG:
        if only and s['id'] not in only: continue
        n=f"out/{s['id']}_s{sd}.wav"
        if os.path.exists(n): continue
        ex,cw=P[s['spk']]; torch.manual_seed(sd); w=m.generate(RE.get(s['id'],s['say']) if os.environ.get('SAY') else s['say'],audio_prompt_path=f"ref_{s['spk']}.wav",exaggeration=ex,cfg_weight=cw); ta.save(n,w,m.sr); print(n,round(w.shape[-1]/m.sr,2),round(time.time()-t0),flush=True)
print('DONE')
