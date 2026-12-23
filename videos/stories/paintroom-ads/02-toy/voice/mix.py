"""Dialogue + 'playful-spark' (huashu music-v1, free for any use), ducked under speech, -14 LUFS."""
import numpy as np,soundfile as sf,json,subprocess,os,re
D=24.0; SR=48000; M=os.path.expanduser('~/cosmic-run/assets/music/huashu-v1/playful-spark.mp3'); r=lambda f,o:subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar',str(SR),'-ac','2',o],check=True)
r(M,'_m.wav'); r('dialogue.wav','_d.wav'); m,_=sf.read('_m.wav'); v,_=sf.read('_d.wav'); n=int(D*SR); v=np.pad(v[:n],((0,max(0,n-len(v))),(0,0)))
e=np.abs(m[:12*SR]).max(1); i0=max(0,int(np.argmax(e>.12*e.max()))-int(.03*SR)); m=m[i0:i0+n].copy(); print('music from',round(i0/SR,2)); print('music rms per s',[round(20*np.log10(np.sqrt((m[k*SR:(k+1)*SR]**2).mean())+1e-9),1) for k in range(24)])
TL=json.load(open('timeline.json')); t=np.arange(n)/SR; g=np.ones(n)
for s in TL['segs']: g=np.minimum(g,1-.62*np.clip(np.minimum((t-s['s']+.25)/.25,(s['e']+.45-t)/.45),0,1))
rm=np.sqrt((m**2).mean()); rv=np.sqrt((v[np.abs(v).max(1)>.02]**2).mean()); m*=rv/rm*10**(-9/20); f=int(.9*SR); m[-f:]*=np.linspace(1,0,f)[:,None]**1.5
# soft wooden 'bop' when each toy lands (no whoosh, no ticks)
def bop(t0,f,a=.10):
    k=int(.28*SR); q=np.arange(k)/SR; y=(np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*3.9*q)*np.exp(-q*60))*np.exp(-q*16)*np.minimum(1,q/.004); i=int(t0*SR); v[i:i+k]+=(a*y)[:,None]
for t0,f in ((14.02,392),(14.42,440),(14.82,523),(15.22,587)): bop(t0,f)
x=v+m*g[:,None]; sf.write('_x.wav',x/max(1,np.abs(x).max()),SR)
q=subprocess.run(['ffmpeg','-hide_banner','-i','_x.wav','-af','loudnorm=I=-14:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; I=float(re.search(r'"input_i" : "([-\d.]+)"',q)[1])
subprocess.run(['ffmpeg','-v','error','-y','-i','_x.wav','-af',f'volume={-14-I+.6:.2f}dB,alimiter=limit=0.76:level=false','-ar','48000','mix.wav'],check=True)
print(re.findall(r'(?:I|Peak): +[-\d.]+ \w+',subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr)[-2:])
