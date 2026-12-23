"""Dialogue + 'playful-spark' (huashu music-v1, free for any use), ducked under speech, -14 LUFS."""
import numpy as np,soundfile as sf,json,subprocess,os,re
D=23.25; SR=48000; M=os.path.expanduser('~/cosmic-run/assets/music/huashu-v1/playful-spark.mp3'); r=lambda f,o:subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar',str(SR),'-ac','2',o],check=True)
r(M,'_m.wav'); r('dialogue.wav','_d.wav'); m,_=sf.read('_m.wav'); v,_=sf.read('_d.wav'); n=int(D*SR); v=np.pad(v[:n],((0,max(0,n-len(v))),(0,0)))
e=np.abs(m[:12*SR]).max(1); i0=max(0,int(np.argmax(e>.12*e.max()))-int(.03*SR)); m=m[i0:i0+n].copy(); print('music from',round(i0/SR,2)); print('music rms per s',[round(20*np.log10(np.sqrt((m[k*SR:(k+1)*SR]**2).mean())+1e-9),1) for k in range(23)])
TL=json.load(open('timeline.json')); t=np.arange(n)/SR; g=np.ones(n)
for s in TL['segs']: g=np.minimum(g,1-.62*np.clip(np.minimum((t-s['s']+.25)/.25,(s['e']+.45-t)/.45),0,1))
rm=np.sqrt((m**2).mean()); rv=np.sqrt((v[np.abs(v).max(1)>.02]**2).mean()); m*=rv/rm*10**(-9/20); f=int(.9*SR); m[-f:]*=np.linspace(1,0,f)[:,None]**1.5
g*=1-np.clip(np.minimum((t-4.05)/.06,(5.85-t)/.15),0,1)   # silence for 'I don't.'
g*=1-np.clip(np.minimum((t-12.62)/.06,(15.12-t)/.05),0,1)   # and for her stare
rng=np.random.default_rng(2)
def add(t0,y,a): i=int(t0*SR); y=y[:max(0,n-i)]; v[i:i+len(y)]+=(a*y)[:,None]
def lp(y,f0): k=max(1,int(SR/f0/2)); return np.convolve(y,np.hanning(2*k+1)/np.hanning(2*k+1).sum(),'same')
def bop(f): q=np.arange(int(.28*SR))/SR; return (np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*3.9*q)*np.exp(-q*60))*np.exp(-q*16)*np.minimum(1,q/.004)
def thud(f,d=.22): q=np.arange(int(d*SR))/SR; z=lp(rng.normal(size=len(q)),700); return np.sin(2*np.pi*(f*q-f*.9*q*q))*np.exp(-q*22)*np.minimum(1,q/.003)+1.6*z/np.abs(z).max()*np.exp(-q*70)*.5
nx=rng.normal(size=n); hum=lp(nx,260); hum/=np.sqrt((hum**2).mean()); air=lp(rng.normal(size=n),1400)-lp(rng.normal(size=n),300); air/=np.sqrt((air**2).mean())
cab=(hum+.35*air)*np.clip(np.minimum(t/.05,(16.45-t)/.3),0,1)*(1-.55*np.clip(np.minimum((t-5.95)/.1,(8.6-t)/.1),0,1)); v+=(.012*cab)[:,None]      # quiet cabin hum
def ding(f): q=np.arange(int(.9*SR))/SR; return (np.sin(2*np.pi*f*q)+.25*np.sin(2*np.pi*2*f*q)*np.exp(-q*6))*np.exp(-q*4.5)*np.minimum(1,q/.006)
add(12.02,ding(784),.045); add(12.20,ding(622),.045)      # cabin chime as the crew pops up
for t0,f in((6.50,520),(7.46,620)): add(t0,bop(f),.06)      # colour taps
for i,f in enumerate((523,659,784)): add(10.36+.07*i,bop(f),.09)      # the wing turns blue
for t0,f in((8.55,210),(8.62,240)): add(t0,thud(f,.12),.06)      # heads pop over the seat
add(12.55,thud(170,.14),.06); add(15.16,thud(120,.20),.10); add(16.25,bop(659),.06)
x=v+m*g[:,None]; sf.write('_x.wav',x/max(1,np.abs(x).max()),SR)
q=subprocess.run(['ffmpeg','-hide_banner','-i','_x.wav','-af','loudnorm=I=-14:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; I=float(re.search(r'"input_i" : "([-\d.]+)"',q)[1])
subprocess.run(['ffmpeg','-v','error','-y','-i','_x.wav','-af',f'volume={-14-I+.6:.2f}dB,alimiter=limit=0.76:level=false','-ar','48000','mix.wav'],check=True)
print(re.findall(r'(?:I|Peak): +[-\d.]+ \w+',subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr)[-2:])
