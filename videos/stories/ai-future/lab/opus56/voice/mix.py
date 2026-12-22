"""Music (synthesised here), room tone, heartbeat, final fake 'Grandma?' that loops into the start."""
import numpy as np,soundfile as sf,json,subprocess
SR=24000; v,_=sf.read('dialogue.wav',dtype='float32'); TL=json.load(open('timeline.json')); END=TL['end']; g0=v[int(.28*SR):int(.96*SR)].copy(); D=END+.12+.72; n=int(D*SR); t=np.arange(n)/SR; out=np.zeros(n); m=min(n,len(v)); out[:m]+=v[:m]
i=int((END+.10)*SR); q=g0[:n-i]; out[i:i+len(q)]+=q
def note(f,s,d,a,kind):
    k=(t>=s)&(t<s+d); u=t[k]-s
    if kind=='bell': y=(np.sin(2*np.pi*f*u)+.35*np.sin(4*np.pi*f*u)*np.exp(-u*3)+.12*np.sin(2*np.pi*f*5.4*u)*np.exp(-u*9))*np.exp(-u*1.6)*np.clip(u/.006,0,1)
    else: y=sum(np.sin(2*np.pi*f*h*u*(1+.0015*np.sin(2*np.pi*4.6*u))+h)*b for h,b in((1,1),(2,.45),(3,.25),(4,.1)))*np.clip(u/.35,0,1)*np.clip((d-u)/.4,0,1)
    M[k]+=y*a
M=np.zeros(n)
for j,f in enumerate((392,493.9,587.3,784)): note(f,.05+j*.36,2.2,.05,'bell')   # warm G major, dies when he says 'crashed'
note(110,1.62,3.55,.040,'pad'); note(116.5,2.4,2.75,.026,'pad'); note(164.8,3.7,1.45,.020,'pad')
note(73.4,7.35,D-7.4,.055,'pad'); note(110,7.45,D-7.5,.030,'pad'); note(174.6,8.4,D-8.5,.018,'pad')
for b in(6.74,6.90,7.36,7.52): k=t>=b; u=t[k]-b; M[k]+=np.sin(2*np.pi*(52*u+6*(1-np.exp(-u*18))))*np.exp(-u*13)*.30   # heartbeat in the silence
r=np.random.default_rng(0).normal(size=n); r=np.convolve(r,np.ones(40)/40,'same')*.012
mix=out*.8+M+r; f=int(.03*SR); mix[:f]*=np.linspace(0,1,f); mix[-f:]*=np.linspace(1,0,f); sf.write('mix_raw.wav',mix/max(1,np.abs(mix).max()),SR)
subprocess.run('ffmpeg -v error -y -i mix_raw.wav -af aecho=0.9:0.5:28|41:0.10|0.07,loudnorm=I=-14:TP=-1.5:LRA=11,volume=2dB,alimiter=limit=0.84:level=false -ar 48000 -ac 2 mix.wav'.split(),check=True); print('dur',D,'frames',int(np.ceil(D*24)))
