"""voice + quiet field sounds (tied to the picture through timeline.inv) + ducked music -> mix.wav"""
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
def full(sc):      # whole length of every run of a scene
    return [(q['seg'][0]['t'][0],q['seg'][-1]['t'][1]) for q in RUNS if q['sc']==sc]
def E(sc,pts): return smooth(env(sc,pts))
wind=E('K',[(0,.35),(8,.35)])+E('Z',[(0,.55),(12,.55)])+E('B',[(0,.45),(4.4,.45)])+E('W',[(0,.5),(3.6,.5)])+E('M',[(0,.25),(8,.2)])+E('D',[(0,.3),(10,.2)])+E('C',[(0,.25),(13.6,.15)])
hum=E('K',[(0,0),(3.1,0),(4.6,.55),(8,.6)])+E('Z',[(0,.15),(1.6,.8),(4.6,.85),(5.6,.45),(7,.65),(12,.6)])+E('B',[(0,.30),(4.4,.30)])
motor=E('B',[(0,.5),(2.4,.5),(4.4,.6)])
walk=E('Z',[(0,.7),(1.8,.25),(4.4,.2),(4.7,1),(7,.6),(12,.5)])+E('W',[(0,.7),(3.6,.7)])
kn=np.arange(0,TOTAL+1,.7)
for ch in(0,1):
    n=r.standard_normal(N);fx[:,ch]+=bp(n,160,600)*.17*(.75+.25*np.interp(t,kn,r.random(len(kn))))*wind
    for j,(f0,lv) in enumerate(((172,1.),(209,.8),(246,.6))):      # small rotors: soft buzz, slightly wavering
        f=f0*(1+.02*np.sin(2*np.pi*(.31+.07*j)*t+j*2+ch*.6));ph=2*np.pi*np.cumsum(f)/sr;y=sum(np.sin(k*ph)/k for k in(1,2,3,4,5));fx[:,ch]+=lp(y,1300)*lv*.010*hum*(.7+.3*np.sin(2*np.pi*(.43+.1*j)*t+j+ch*1.5))
    ph=2*np.pi*np.cumsum(74*(1+.01*np.sin(2*np.pi*.8*t)))/sr;fx[:,ch]+=(sum(np.sin(k*ph)/k for k in(1,2,3))*.022+bp(r.standard_normal(N),300,900)*.02)*motor
def drum(at,g=.5,f=52):
    x=np.arange(int(1.8*sr))/sr;put(np.sin(2*np.pi*(f*x+4*(1-np.exp(-x*16))))*np.exp(-x*3.2)+lp(r.standard_normal(len(x)),500)*np.exp(-x*22)*.5,at,g,0,rev)
def rumble(at,g=.5):      # far away, no crack
    x=np.arange(int(3.2*sr))/sr;put(lp(lp(r.standard_normal(len(x)),130),130)*np.minimum(1,x/.05)*np.exp(-x*1.5)*4,at,g,-.2,rev)
a=0.
while a<TOTAL-.2:
    v=walk[int(a*sr)]
    if v>.03: x=np.arange(int(.14*sr))/sr;put(bp(r.standard_normal(len(x)),90,620)*np.exp(-x*32),a,.15*v*r.uniform(.4,1),r.uniform(-.5,.5),rev)
    a+=r.exponential(1/9.)
for sc,at0,g in(('M',.1,.40),('M',4.6,.34),('N',1.7,.30),('N',7.2,.16),('N',10.2,.22),('N',13.2,.30),('K',.1,.38),('K',2.95,.34),('Z',.1,.30),('D',.1,.36),('D',6.0,.30),('X',.1,.28)): drum(I(sc,at0),g)
rumble(I('T',5.15),.55)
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
    ev=np.sqrt(uf((m**2).mean(1),int(5*sr),mode='nearest'));m=m*(np.maximum(ev,.15*ev.max())/ev.max())[:,None]**-.65      # the piano opening is much softer than the rest
    X=int(3*sr)
    while len(m)<N: w=np.linspace(0,1,X)[:,None];m=np.vstack([m[:-X],m[-X:]*np.sqrt(1-w)+m[:X]*np.sqrt(w),m[X:]])
    m=m[:N]/np.sqrt((m**2).mean());fo=np.minimum(1,t/.05)*np.minimum(1,(TOTAL-t)/.25);quiet=1-.88*uf(((t>=I('S',.3))&(t<I('D',.4))).astype(float),int(.9*sr),mode='constant');mu=m*.050*(1-.45*duck)[:,None]*(fo*quiet)[:,None]
rms=lambda v:20*np.log10(np.sqrt((v[act]**2).mean())+1e-9)
out=vo[:,None]*np.array([1,1])+fx*1.05*(1-.5*duck)[:,None]+mu
print('while speaking, dB: voice',round(rms(vo),1),'fx',round(rms((fx*1.05*(1-.5*duck)[:,None]).mean(1)),1),'music',round(rms(mu.mean(1)),1),'total',round(TOTAL,2))
# steady gain to -14 LUFS, then a true-peak-safe limiter (no level pumping)
sf.write('raw.wav',out*.8,sr,subtype='FLOAT')
q=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float([l for l in q.splitlines() if ' I:' in l and 'TARGET' not in l][-1].split()[1])
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={-13.1-I}dB,aresample=192000,alimiter=limit=0.76:level=false:attack=3:release=80,aresample=48000','mix.wav'],check=True)
