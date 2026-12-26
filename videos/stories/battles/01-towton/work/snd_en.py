"""voice + battle sounds (tied to the picture through timeline.inv) + ducked music -> mix.wav"""
import numpy as np,soundfile as sf,subprocess,sys,json
from scipy.signal import butter,sosfilt,fftconvolve
from timeline import S,RUNS,TOTAL,inv
sr=48000;N=int(round(TOTAL*30)/30*sr);t=np.arange(N)/sr;r=np.random.default_rng(1)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
fx=np.zeros((N,2));rev=np.zeros((N,2))
def put(x,at,g=1,pan=0,bus=fx):
    i=int(at*sr)
    if i<0 or i>=N: return
    x=x[:N-i];bus[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);bus[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
C=[i for i,q in enumerate([q for q in RUNS if q['sc']=='C'])];cr=[q for q in RUNS if q['sc']=='C']
def env(pts,k):  # pts in scene-C seconds, only inside run k
    q=cr[k];return np.interp(t,[inv('C',p,k) for p,_ in pts],[g for _,g in pts])*((t>=q['a'])&(t<q['b']))
def smooth(e): return np.convolve(e,np.ones(int(.12*sr))/int(.12*sr),'same')
wind=smooth(env([(0,.5),(8,.6),(10.5,1),(26,1),(36,.6),(46,.5),(58,.4)],1)+env([(33.4,.8),(36.4,.8)],0)+env([(29.6,.7),(33.4,.8)],2)+np.where((t>=[q for q in RUNS if q['sc']=='B'][0]['a'])&(t<[q for q in RUNS if q['sc']=='B'][0]['b']),.35,0))
crowd=smooth(env([(0,0),(26.4,0),(29.5,1),(37,.75),(42,.95),(46,.8),(51,.35),(55,0),(58.4,0)],1)+env([(33.4,.9),(36.4,.9)],0)+env([(29.6,.55),(33.4,.9)],2))
stream=smooth(env([(0,0),(45,0),(48.5,1),(53,.7),(56,0),(58.4,0)],1))
kn=np.arange(0,TOTAL+1,.7)
for ch in(0,1):
    n=r.standard_normal(N);g=.75+.25*np.interp(t,kn,r.random(len(kn)));fx[:,ch]+=(bp(n,160,600)*.20)*g*wind
    n=r.standard_normal(N);y=sum(bp(n,f*.86,f*1.16)*g for f,g in((320,1),(560,.8),(980,.45)));k2=np.arange(0,TOTAL+1,.23);fx[:,ch]+=y*(.7+.3*np.interp(t,k2,r.random(len(k2))))*crowd*.15
    n=r.standard_normal(N);fx[:,ch]+=bp(n,500,2200)*stream*.035
def drum(f,d=.9):
    x=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f*x+22*(1-np.exp(-x*28))/28*2))*np.exp(-x*5.5)+lp(r.standard_normal(len(x)),900)*np.exp(-x*45)*.8
def hit(at,g):
    x=np.arange(int(2.2*sr))/sr;put(np.sin(2*np.pi*(40*x+3*(1-np.exp(-x*9))))*np.exp(-x*2.2)+lp(r.standard_normal(len(x)),380)*np.exp(-x*9),at,g,0,rev)
hit(.02,.5);[hit(inv('C',a,1),.5) for a in(.3,29.6,38.2)]
# bow strings and arrow landings only (no air swishes)
for t0,t1 in((13.2,17.6),(17.8,21.6),(23.2,26)):
    pk=t0+(np.pi/2)/3.9
    while pk<t1+.1:
        a=inv('C',pk,1);b=inv('C',min(pk+1.4,58),1)
        for k in range(46): x=np.arange(int(.05*sr))/sr;put(bp(r.standard_normal(len(x)),250,900)*np.exp(-x*90),a+r.normal(0,.13),.11,r.uniform(-.9,.9),rev)
        for k in range(60): x=np.arange(int(.05*sr))/sr;put(lp(r.standard_normal(len(x)),1300)*np.exp(-x*110),b+r.normal(0,.16),.12,r.uniform(-.9,.9),rev)
        pk+=2*np.pi/3.9
for k,(s0,s1) in enumerate(((33.4,36.4),(29.4,47),(30.2,33.4))):
    a,e=inv('C',s0,k),inv('C',s1,k)
    while a<e:
        x=np.arange(int(r.uniform(.12,.4)*sr))/sr;f=r.uniform(1500,3400);y=sum(np.sin(2*np.pi*f*q*x+r.random()*6)*np.exp(-x*(14+7*i)) for i,q in enumerate((1,1.47,2.09,2.9)));put(y,a,r.uniform(.006,.02),r.uniform(-.9,.9),rev);a+=r.exponential(.06)
def horn(n,d):
    x=np.arange(int(d*sr))/sr;f=440*2**((n-69)/12)*(1-.03*np.exp(-x*18));ph=2*np.pi*np.cumsum(f)/sr;return sum(np.sin(ph*k)/k**.9*np.exp(-k*.18)*(1-np.exp(-x*(16/k))) for k in range(1,10))*np.minimum(1,(d-x)/.25)
h=inv('C',37.7,1)
for a,n,d in((0,50,.7),(.7,57,1.6)): put(horn(n,d),h+a,.07,.3,rev);put(horn(n-12,d),h+a,.05,-.2,rev)
# skull taps in the grave scene are left silent on purpose
x=np.arange(int(2.2*sr))/sr
for ch in(0,1):
    ir=lp(r.standard_normal(len(x)),4200)*np.exp(-x*3);ir/=np.sqrt((ir**2).sum());fx[:,ch]+=rev[:,ch]*.9+fftconvolve(rev[:,ch],ir)[:N]*.28
# voice
vo=np.zeros(N)
for s in S:
    x,q=sf.read(f"../voice/line/{s['id']}.wav");x=np.interp(np.arange(int(len(x)*sr/q))*q/sr,np.arange(len(x)),x) if q!=sr else x;i=int(s['va']*sr);x=x[:N-i];vo[i:i+len(x)]+=x
act=np.convolve((np.abs(vo)>.004).astype(float),np.ones(int(.30*sr))/int(.30*sr),'same')>.02;duck=np.convolve(act.astype(float),np.ones(int(.25*sr))/int(.25*sr),'same')
# music
mu=np.zeros((N,2));mf=sys.argv[1] if len(sys.argv)>1 else None
if mf:
    raw=subprocess.run(['ffmpeg','-v','error','-i',mf,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True,check=True).stdout;m=np.frombuffer(raw,np.float32).reshape(-1,2).astype(float)
    e=np.convolve(np.abs(m).max(1),np.ones(4800)/4800,'same');k=np.nonzero(e>.01*e.max())[0];m=m[k[0]:k[-1]]
    X=int(3*sr)
    while len(m)<N: w=np.linspace(0,1,X)[:,None];m=np.vstack([m[:-X],m[-X:]*np.sqrt(1-w)+m[:X]*np.sqrt(w),m[X:]])
    m=m[:N]/np.sqrt((m**2).mean());fo=np.minimum(1,t/.05)*np.minimum(1,(TOTAL-t)/.25);mu=m*.045*(1-.52*duck)[:,None]*fo[:,None]
rms=lambda v:20*np.log10(np.sqrt((v[act]**2).mean())+1e-9)
out=vo[:,None]*np.array([1,1])+fx*1.05*(1-.5*duck)[:,None]+mu
print('while speaking, dB: voice',round(rms(vo),1),'fx',round(rms((fx*1.05*(1-.5*duck)[:,None]).mean(1)),1),'music',round(rms(mu.mean(1)),1),'total',round(TOTAL,2))
# steady gain to -14 LUFS, then a true-peak-safe limiter (no level pumping)
sf.write('raw.wav',out*.8,sr,subtype='FLOAT')
q=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float([l for l in q.splitlines() if ' I:' in l and 'TARGET' not in l][-1].split()[1])
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={-13.7-I}dB,aresample=192000,alimiter=limit=0.76:level=false:attack=3:release=80,aresample=48000','mix.wav'],check=True)
