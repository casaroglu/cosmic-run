"""voice + battle sounds (tied to the picture through timeline.inv) + ducked music -> mix.wav"""
import numpy as np,soundfile as sf,subprocess,sys,json
from scipy.ndimage import uniform_filter1d as uf
from scipy.signal import butter,sosfilt,fftconvolve
from timeline import S,RUNS,TOTAL,inv as _inv
sr=48000;N=int(round(TOTAL*30)/30*sr);t=np.arange(N)/sr;r=np.random.default_rng(1)
def inv(sc,ts,k=0):
    q=[q for q in RUNS if q['sc']==sc][k];return float(np.interp(ts,q['g'][1],q['g'][0]))
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
fx=np.zeros((N,2));rev=np.zeros((N,2))
def put(x,at,g=1,pan=0,bus=fx):
    i=int(at*sr)
    if i<0 or i>=N: return
    x=x[:N-i];bus[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);bus[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
RN={k:[q for q in RUNS if q['sc']==k] for k in 'WRLCKHNMVZ'}
def env(sc,pts,k=0):   # points in scene seconds, inside the k-th run of that scene
    q=RN[sc][k];return np.interp(t,[inv(sc,p,k) for p,_ in pts],[g for _,g in pts])*((t>=q['a'])&(t<q['b']))
def smooth(e): return uf(e.astype(float),int(.12*sr),mode='constant')
crowd=smooth(env('W',[(0,.25),(3.8,.35)])+env('C',[(0,.45),(4.6,.5),(5,.15),(7.4,.1)])+env('K',[(0,.2),(9,.3),(14.6,.2)])+env('H',[(8,0),(9,.35),(16,.35),(17,.1)])+env('N',[(0,.12),(3,.3),(4.2,1),(5.6,.5),(6.9,1),(8.6,.45),(10,.4),(12.2,.9),(15.8,1.1),(17,.5),(19,.25),(21,.45),(25,.35)])+env('V',[(0,.3),(5.4,.3)]))
water=smooth(env('H',[(0,1),(6,.8),(8,.3),(13,.4),(14.5,.9),(17,.4),(21.4,.3)])+(env('H',[(23,.5),(28,.5)],1) if len(RN['H'])>1 else 0))
wind=smooth(env('R',[(0,.4),(6.4,.4)])+env('L',[(0,.8),(5.2,.8)])+env('M',[(0,.4),(10.4,.4)])+env('N',[(0,.5),(3,.4),(17,.3),(25,.3)]))
fire=smooth(env('N',[(20.2,0),(21.6,1),(25,1)]))
kn=np.arange(0,TOTAL+1,.7);k2=np.arange(0,TOTAL+1,.23);k3=np.arange(0,TOTAL+3,1.9)
for ch in(0,1):
    n=r.standard_normal(N);fx[:,ch]+=bp(n,160,600)*.16*(.75+.25*np.interp(t,kn,r.random(len(kn))))*wind
    n=r.standard_normal(N);y=sum(bp(n,f*.86,f*1.16)*g for f,g in((320,1),(560,.8),(980,.45)));fx[:,ch]+=y*(.7+.3*np.interp(t,k2,r.random(len(k2))))*crowd*.15
    n=r.standard_normal(N);fx[:,ch]+=bp(n,300,1500)*.05*(.35+.65*np.interp(t,k3,r.random(len(k3))))*water
    n=r.standard_normal(N);fx[:,ch]+=lp(n,240)*.10*fire
def drum(at,g=.5,f=52):
    x=np.arange(int(1.8*sr))/sr;put(np.sin(2*np.pi*(f*x+4*(1-np.exp(-x*16))))*np.exp(-x*3.2)+lp(r.standard_normal(len(x)),500)*np.exp(-x*22)*.7,at,g,0,rev)
def boom(at,g=1.,pan=0):      # cannon: crack, low thump, rolling tail, then falling stones
    x=np.arange(int(3.2*sr))/sr;n=r.standard_normal(len(x));put(bp(n,300,2600)*np.exp(-x*34)*.9+np.sin(2*np.pi*(34*x+7*(1-np.exp(-x*11))))*np.exp(-x*2.4)*1.1+lp(n,150)*np.exp(-x*1.7)*2.2,at,.62*g,pan,rev)
    for _ in range(26): q=np.arange(int(.09*sr))/sr;put(bp(r.standard_normal(len(q)),260,1500)*np.exp(-q*60),at+.32+r.exponential(.45),.16*g*r.uniform(.3,1),r.uniform(-.7,.7),rev)
def knock(at,g,f): x=np.arange(int(.12*sr))/sr;put((np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*2.3*x))*np.exp(-x*46)+lp(r.standard_normal(len(x)),900)*np.exp(-x*120)*.5,at,g,r.uniform(-.6,.6),rev)
boom(inv('W',.40,0),1.05);boom(inv('K',6.9,0),1.05);boom(inv('K',12.35,0),.8)
for i,t0 in enumerate((.5,1.08,1.66,3.2,3.78,4.36)): boom(inv('V',t0,0),.6 if i<3 else .5,(-.5,0,.5)[i%3])
boom(inv('N',4.1,0),.5,-.3);boom(inv('N',6.9,0),.5,.3)
for a0,a1 in((10.2,11.7),(13.6,14.5)):      # hammering at the stockade
    a=a0
    while a<a1: knock(inv('K',a,0),.10,r.uniform(240,420));a+=r.uniform(.10,.26)
a=8.2
while a<16: knock(inv('H',a,0),.045,r.uniform(110,190));a+=r.uniform(.12,.3)      # ships creaking over the logs
for a0,a1,g in((3.9,5.3,1),(6.6,8.2,1),(12.2,16.4,1.1)):      # steel
    a,e=inv('N',a0,0),inv('N',a1,0)
    while a<e:
        x=np.arange(int(r.uniform(.12,.4)*sr))/sr;f=r.uniform(1500,3400);y=sum(np.sin(2*np.pi*f*q*x+r.random()*6)*np.exp(-x*(14+7*i)) for i,q in enumerate((1,1.47,2.09,2.9)));put(y,a,g*r.uniform(.006,.018),r.uniform(-.9,.9),rev);a+=r.exponential(.07)
e=inv('N',25,0);a=inv('N',20.8,0)
while a<e: q=np.arange(int(.03*sr))/sr;put(bp(r.standard_normal(len(q)),900,4200)*np.exp(-q*160),a,.10*r.random(),r.uniform(-.8,.8));a+=r.exponential(.05)
for sc,at0 in(('N',.05),('N',9.0),('N',17.6),('R',.1),('M',5.3)): drum(inv(sc,at0,0),.42)
x=np.arange(int(2.2*sr))/sr
for ch in(0,1):
    ir=lp(r.standard_normal(len(x)),4200)*np.exp(-x*3);ir/=np.sqrt((ir**2).sum());fx[:,ch]+=rev[:,ch]*.9+fftconvolve(rev[:,ch],ir)[:N]*.28
# voice
vo=np.zeros(N)
for s in S:
    x,q=sf.read(f"../voice/line/{s['id']}.wav");x=np.interp(np.arange(int(len(x)*sr/q))*q/sr,np.arange(len(x)),x) if q!=sr else x;i=int(s['va']*sr);x=x[:N-i];vo[i:i+len(x)]+=x
act=uf((np.abs(vo)>.004).astype(float),int(.30*sr),mode='constant')>.02;duck=uf(act.astype(float),int(.25*sr),mode='constant')
# music
mu=np.zeros((N,2));mf=sys.argv[1] if len(sys.argv)>1 else None
if mf:
    raw=subprocess.run(['ffmpeg','-v','error','-i',mf,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True,check=True).stdout;m=np.frombuffer(raw,np.float32).reshape(-1,2).astype(float)
    e=uf(np.abs(m).max(1),4800,mode='constant');k=np.nonzero(e>.01*e.max())[0];m=m[k[0]:k[-1]]
    X=int(3*sr)
    while len(m)<N: w=np.linspace(0,1,X)[:,None];m=np.vstack([m[:-X],m[-X:]*np.sqrt(1-w)+m[:X]*np.sqrt(w),m[X:]])
    m=m[:N]/np.sqrt((m**2).mean());fo=np.minimum(1,t/.05)*np.minimum(1,(TOTAL-t)/.25);mu=m*.045*(1-.52*duck)[:,None]*fo[:,None]
rms=lambda v:20*np.log10(np.sqrt((v[act]**2).mean())+1e-9)
out=vo[:,None]*np.array([1,1])+fx*1.05*(1-.5*duck)[:,None]+mu
print('while speaking, dB: voice',round(rms(vo),1),'fx',round(rms((fx*1.05*(1-.5*duck)[:,None]).mean(1)),1),'music',round(rms(mu.mean(1)),1),'total',round(TOTAL,2))
# steady gain to -14 LUFS, then a true-peak-safe limiter (no level pumping)
sf.write('raw.wav',out*.8,sr,subtype='FLOAT')
q=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float([l for l in q.splitlines() if ' I:' in l and 'TARGET' not in l][-1].split()[1])
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={-13.1-I}dB,aresample=192000,alimiter=limit=0.76:level=false:attack=3:release=80,aresample=48000','mix.wav'],check=True)
