"""Dialogue + 'bright-step' (huashu music-v1, free for any use), ducked under speech, -14 LUFS."""
import numpy as np,soundfile as sf,json,subprocess,os,re
D=24.0; SR=48000; M=os.path.expanduser('~/cosmic-run/assets/music/huashu-v1/bright-step.mp3'); r=lambda f,o:subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar',str(SR),'-ac','2',o],check=True)
r(M,'_m.wav'); r('dialogue.wav','_d.wav'); m,_=sf.read('_m.wav'); v,_=sf.read('_d.wav'); n=int(D*SR); v=np.pad(v[:n],((0,max(0,n-len(v))),(0,0)))
e=np.abs(m[:12*SR]).max(1); i0=max(0,int(np.argmax(e>.12*e.max()))-int(.03*SR)); m=m[i0:i0+n].copy(); print('music from',round(i0/SR,2)); print('music rms per s',[round(20*np.log10(np.sqrt((m[k*SR:(k+1)*SR]**2).mean())+1e-9),1) for k in range(24)])
TL=json.load(open('timeline.json')); t=np.arange(n)/SR; g=np.ones(n)
for s in TL['segs']: g=np.minimum(g,1-.62*np.clip(np.minimum((t-s['s']+.25)/.25,(s['e']+.45-t)/.45),0,1))
rm=np.sqrt((m**2).mean()); rv=np.sqrt((v[np.abs(v).max(1)>.02]**2).mean()); m*=rv/rm*10**(-9/20); f=int(.9*SR); m[-f:]*=np.linspace(1,0,f)[:,None]**1.5
def hush(a,b,u=.06,d=.10):
    global g; g*=1-np.clip(np.minimum((t-a)/u,(b-t)/d),0,1)
hush(-.2,2.33,.05,.03); hush(4.46,6.62); hush(15.02,17.0,.04,.03)      # quiet house, her stare, Leo caught
rng=np.random.default_rng(2)
def add(t0,y,a): i=int(t0*SR); y=y[:max(0,n-i)]; v[i:i+len(y)]+=(a*y)[:,None]
def lp(y,f0): k=max(1,int(SR/f0/2)); return np.convolve(y,np.hanning(2*k+1)/np.hanning(2*k+1).sum(),'same')
def bop(f): q=np.arange(int(.28*SR))/SR; return (np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*3.9*q)*np.exp(-q*60))*np.exp(-q*16)*np.minimum(1,q/.004)
def thud(f,d=.22): q=np.arange(int(d*SR))/SR; z=lp(rng.normal(size=len(q)),700); return np.sin(2*np.pi*(f*q-f*.9*q*q))*np.exp(-q*22)*np.minimum(1,q/.003)+1.6*z/np.abs(z).max()*np.exp(-q*70)*.5
nx=rng.normal(size=n); room=lp(nx,300); room/=np.sqrt((room**2).mean()); v+=(.0035*room*np.clip(np.minimum(t/.05,(17.0-t)/.2),0,1))[:,None]      # faint room tone
add(2.40,thud(150,.20),.08); add(2.70,bop(523),.07); add(2.78,bop(784),.06)      # Mia pops up
add(4.52,thud(95,.30),.10)      # Mom freezes
add(7.02,thud(180,.14),.06)      # tablet arrives
import json as _j; P_=_j.load(open('../ui/pen.json')); ft=lambda k:(220+k)/24
for i in range(6): add(ft(P_['g'][0]+i*4),bop(392*2**(i*2/12)),.040)
add(ft(P_['tap']),bop(620),.07)
for i in range(6): add(ft(P_['b'][0]+i*4),bop(494*2**(i*2/12)),.040)
add(12.62,thud(200,.10),.03)
add(15.04,thud(120,.22),.10); add(16.62,bop(659),.05)
x=v+m*g[:,None]; sf.write('_x.wav',x/max(1,np.abs(x).max()),SR)
q=subprocess.run(['ffmpeg','-hide_banner','-i','_x.wav','-af','loudnorm=I=-14:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; I=float(re.search(r'"input_i" : "([-\d.]+)"',q)[1])
subprocess.run(['ffmpeg','-v','error','-y','-i','_x.wav','-af',f'volume={-14-I+.6:.2f}dB,alimiter=limit=0.76:level=false','-ar','48000','mix.wav'],check=True)
print(re.findall(r'(?:I|Peak): +[-\d.]+ \w+',subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr)[-2:])
