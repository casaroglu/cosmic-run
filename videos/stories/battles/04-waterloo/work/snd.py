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
def I(sc,ts):
    """scene second -> video second, in the run of that scene which contains it"""
    for q in RUNS:
        if q['sc']==sc and q['seg'][0]['t'][0]-1e-6<=ts<=q['seg'][-1]['t'][1]+1e-6: return float(np.interp(ts,q['g'][1],q['g'][0]))
    raise SystemExit(f'no run for {sc} {ts}')
def env(sc,pts):   # points in scene seconds, inside one run
    q=next(q for q in RUNS if q['sc']==sc and q['seg'][0]['t'][0]-1e-6<=pts[0][0] and pts[-1][0]<=q['seg'][-1]['t'][1]+1e-6);return np.interp(t,[I(sc,p) for p,_ in pts],[g for _,g in pts])*((t>=q['a'])&(t<q['b']))
def smooth(e): return uf(e.astype(float),int(.12*sr),mode='constant')
crowd=smooth(env('S',[(0,.4),(3.4,.4)])+env('S',[(4,.15),(4.8,.4),(8,.6),(12.4,.5)])+env('S',[(13,.08),(15,.12),(17.4,.4)])+env('F',[(10,.12),(12,.35),(14,.35),(16.4,.7),(19,.6)])+env('F',[(20,.2),(24.4,.45)])+env('F',[(25,.4),(27.5,.8),(29.5,.7),(34,.45)])+env('G',[(0,.15),(3.8,.3),(5,.7),(8.4,.9)]))
hoof=smooth(env('S',[(0,.8),(3.4,.8)])+env('S',[(4,.35),(4.7,.8),(8,.9),(12.4,.6)])+env('S',[(13,.15),(15,.25),(17.4,.8)])+env('F',[(16.3,0),(17,.7),(18.6,.6),(19,.4)]))
march=smooth(env('F',[(14,.6),(16.4,.6),(17,0)])+env('G',[(0,.8),(4.5,.8),(4.9,0)])+env('R',[(16,.25),(25,.3)])+env('F',[(30,.3),(34,.35)]))
wind=smooth(env('R',[(0,.4),(15.4,.4)])+env('R',[(16,.4),(25,.4)])+env('R',[(26,.5),(34,.5)])+env('F',[(0,.4),(9,.4)])+env('E',[(0,.4),(10.6,.3)]))
rain=smooth(env('F',[(4.9,0),(5.7,1),(7.4,.9),(8.8,0)]))
kn=np.arange(0,TOTAL+1,.7);k2=np.arange(0,TOTAL+1,.23)
for ch in(0,1):
    n=r.standard_normal(N);fx[:,ch]+=bp(n,160,600)*.16*(.75+.25*np.interp(t,kn,r.random(len(kn))))*wind
    n=r.standard_normal(N);y=sum(bp(n,f*.86,f*1.16)*g for f,g in((320,1),(560,.8),(980,.45)));fx[:,ch]+=y*(.7+.3*np.interp(t,k2,r.random(len(k2))))*crowd*.15
    n=r.standard_normal(N);fx[:,ch]+=bp(n,900,7000)*.045*rain
def drum(at,g=.5,f=52):
    x=np.arange(int(1.8*sr))/sr;put(np.sin(2*np.pi*(f*x+4*(1-np.exp(-x*16))))*np.exp(-x*3.2)+lp(r.standard_normal(len(x)),500)*np.exp(-x*22)*.7,at,g,0,rev)
def boom(at,g=1.,pan=0):      # cannon: crack, low thump, rolling tail
    x=np.arange(int(3.2*sr))/sr;n=r.standard_normal(len(x));put(bp(n,300,2600)*np.exp(-x*34)*.9+np.sin(2*np.pi*(34*x+7*(1-np.exp(-x*11))))*np.exp(-x*2.4)*1.1+lp(n,150)*np.exp(-x*1.7)*2.2,at,.62*g,pan,rev)
def shots(a,b,rate,g):        # musket fire
    while a<b: x=np.arange(int(.22*sr))/sr;n=r.standard_normal(len(x));put(bp(n,500,5200)*np.exp(-x*r.uniform(34,60))+lp(n,260)*np.exp(-x*26)*1.4,a,g*r.uniform(.35,1),r.uniform(-.8,.8),rev);a+=r.exponential(1/rate)
def beats(e,rate,mk):         # hooves and marching feet follow their envelopes
    a=0.
    while a<TOTAL-.2:
        v=e[int(a*sr)]
        if v>.03: mk(a,v)
        a+=r.exponential(1/rate) if rate>10 else 1/rate
def clop(a,v): x=np.arange(int(.11*sr))/sr;f=r.uniform(70,130);put(np.sin(2*np.pi*f*x)*np.exp(-x*42)+lp(r.standard_normal(len(x)),700)*np.exp(-x*70)*.6,a,.10*v*r.uniform(.4,1),r.uniform(-.7,.7),rev)
def step(a,v): x=np.arange(int(.14*sr))/sr;put(bp(r.standard_normal(len(x)),90,620)*np.exp(-x*32),a,.42*v,0,rev)
beats(hoof,34,clop);beats(march,2.4,step)
def snare(at,g): x=np.arange(int(.16*sr))/sr;put(bp(r.standard_normal(len(x)),700,6500)*np.exp(-x*30)+.5*np.sin(2*np.pi*185*x)*np.exp(-x*34),at,g,.1,rev)
for a0,a1 in((I('F',14.1),I('F',16.3)),(I('G',.2),I('G',4.2))):     # field drums while columns march
    a=a0;k=0
    while a<a1: snare(a,.085 if k%4==0 else .045);a+=.4167/(2 if k%4 in(2,3) else 1);k+=1
for i,s0 in enumerate((10.75,11.2,11.8,12.3,12.95,13.5)): boom(I('F',s0),.55 if i else .85,(-.4,.3,0,.5,-.2,.4)[i])
for i,s0 in enumerate((21.3,21.9,22.4,23.0,23.7)): boom(I('F',s0),(.9,.6,.6,.5,.5)[i],(.6,.3,.7,.5,.2)[i])
boom(I('S',.06),.8);boom(I('S',1.7),.4,.5);boom(I('F',31.0),.4,.5);boom(I('F',32.6),.35,.6)
for i,s0 in enumerate((29.6,30.2,30.8,31.3)): boom(I('R',s0),.20,-.6)           # heard from far away
shots(I('S',.2),I('S',3.2),9,.06);shots(I('S',4.9),I('S',12.2),10,.06);shots(I('S',15.6),I('S',17.3),7,.035)
shots(I('F',11.8),I('F',13.9),10,.05);shots(I('F',16.0),I('F',17.6),26,.07);shots(I('F',22.6),I('F',24.3),10,.05);shots(I('F',25.6),I('F',29.8),16,.06);shots(I('F',30.2),I('F',33.8),8,.04)
shots(I('G',3.95),I('G',4.35),90,.10);shots(I('G',4.4),I('G',6.4),26,.07)
for sc,at0 in(('R',.1),('F',.1),('G',.05),('E',3.4),('E',9.7)): drum(I(sc,at0),.42)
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
