"""voice + sounds tied to the picture (same word times) + ducked music -> mix.wav. No whoosh, riser, tick or pencil sounds."""
import numpy as np,soundfile as sf,subprocess,sys
from scipy.signal import butter,sosfilt,fftconvolve
from timeline import S,BY,TOTAL,w
sr=48000;N=int(round(TOTAL*30)/30*sr);t=np.arange(N)/sr;r=np.random.default_rng(1)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
fx=np.zeros((N,2));rev=np.zeros((N,2));A=lambda i:BY[i]['a'];B=lambda i:BY[i]['b']
def put(x,at,g=1,pan=0,bus=fx):
    i=int(at*sr)
    if i<0 or i>=N: return
    x=x[:N-i];bus[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);bus[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
def win(L,f=.35):
    e=np.zeros(N)
    for a,b,g in L: e=np.maximum(e,g*np.clip((t-a)/f,0,1)*np.clip((b-t)/f,0,1))
    return e
sea=win([(A('s06'),w('s07','trades'),.8),(w('s13','sails'),B('s14'),.8),(A('s18'),B('s18')+.2,1)])
fire=win([(0,B('s01'),.7),(w('s04','funeral'),B('s04')+.4,.8),(w('s08','burns'),B('s08')+.5,1),(w('s12','burns'),B('s12'),.9),(w('s19','burns'),B('s20'),1),(w('s21','melts')-.2,B('s21'),.8),(w('s23','fire'),B('s23')+.3,.7)],.2)
cold=win([(w('s15','north'),B('s17'),.8)],.6)
men=win([(A('s11'),w('s11','flees')+.6,.9),(w('s11','horse'),B('s12'),.5),(w('s15','dead'),B('s15'),.5),(A('s17')+.3,w('s17','costs'),1),(w('s18','ambushed'),B('s18'),.35)],.25)
kn=np.arange(0,TOTAL+1,.9);k2=np.arange(0,TOTAL+1,.23)
for ch in(0,1):
    n=r.standard_normal(N);swell=.55+.45*np.sin(2*np.pi*t/3.7+ch)**2;fx[:,ch]+=lp(n,700)*.16*sea*swell
    n=r.standard_normal(N);fx[:,ch]+=(lp(n,260)*.42+bp(n,300,900)*.05)*fire*(.75+.25*np.interp(t,k2,r.random(len(k2))))
    n=r.standard_normal(N);fx[:,ch]+=bp(n,160,520)*.15*cold*(.7+.3*np.interp(t,kn,r.random(len(kn))))
    n=r.standard_normal(N);y=sum(bp(n,f*.86,f*1.16)*g for f,g in((320,1),(560,.8),(980,.45)));fx[:,ch]+=y*(.7+.3*np.interp(t,k2,r.random(len(k2))))*men*.12
# fire crackle: soft low pops
for a in np.cumsum(r.exponential(.055,int(TOTAL/.05))):
    if a<TOTAL-.1 and fire[int(a*sr)]>.15: x=np.arange(int(.03*sr))/sr;put(bp(r.standard_normal(len(x)),300,1500)*np.exp(-x*160),a,.16*fire[int(a*sr)]*r.uniform(.3,1),r.uniform(-.7,.7),rev)
def hit(at,g,f=42):
    x=np.arange(int(2.2*sr))/sr;put(np.sin(2*np.pi*(f*x+3*(1-np.exp(-x*9))))*np.exp(-x*2.4)+lp(r.standard_normal(len(x)),380)*np.exp(-x*9),at,g,0,rev)
for at,g in((.02,.55),(w('s04','three')-.1,.45),(w('s07','eight'),.4),(w('s08','burns')-.1,.45),(w('s15','loses')+.65,.6),(w('s16','break')-.05,.8),(w('s18','falls')+.35,.6),(w('s19','burns')-.05,.6),(w('s20','kills'),.6),(w('s23','burned'),.4)): hit(at,g)
x=np.arange(int(1.6*sr))/sr;put(lp(r.standard_normal(len(x)),1100)*np.exp(-x*3.2)*np.clip(x*60,0,1),w('s16','break'),.30,.2,rev)     # ice coming down
for at in(w('s15','loses')+.75,w('s18','falls')+.4): x=np.arange(int(.9*sr))/sr;put(bp(r.standard_normal(len(x)),250,1600)*np.exp(-x*6)*np.clip(x*80,0,1),at,.22,.1,rev)
# marching feet for the eight thousand and the crossing to Meereen
for a,b,g in((w('s07','eight'),B('s08'),.5),(A('s09'),B('s09'),.6)):
    q=a
    while q<b:
        for k in range(9): x=np.arange(int(.09*sr))/sr;put(lp(r.standard_normal(len(x)),420)*np.exp(-x*42),q+abs(r.normal(0,.018)),.10*g,r.uniform(-.6,.6),rev)
        q+=.52
x=np.arange(int(2.0*sr))/sr
for ch in(0,1):
    ir=lp(r.standard_normal(len(x)),4000)*np.exp(-x*3.2);ir/=np.sqrt((ir**2).sum());fx[:,ch]+=rev[:,ch]*.9+fftconvolve(rev[:,ch],ir)[:N]*.26
fx*=np.clip((TOTAL-t)/.12,0,1)[:,None]
vo=np.zeros(N)
for s in S:
    x,q=sf.read(f"../voice/line/{s['id']}.wav");x=np.interp(np.arange(int(len(x)*sr/q))*q/sr,np.arange(len(x)),x);i=int(s['va']*sr);x=x[:N-i];vo[i:i+len(x)]+=x
act=np.convolve((np.abs(vo)>.004).astype(float),np.ones(int(.30*sr))/int(.30*sr),'same')>.02;duck=np.convolve(act.astype(float),np.ones(int(.25*sr))/int(.25*sr),'same')
mu=np.zeros((N,2));mf=sys.argv[1] if len(sys.argv)>1 else None
if mf:
    raw=subprocess.run(['ffmpeg','-v','error','-i',mf,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True,check=True).stdout;m=np.frombuffer(raw,np.float32).reshape(-1,2).astype(float)
    e=np.convolve(np.abs(m).max(1),np.ones(4800)/4800,'same');k=np.nonzero(e>.01*e.max())[0];m=m[k[0]:k[-1]];m=m[int(float(sys.argv[2])*sr):] if len(sys.argv)>2 else m;X=int(3*sr)
    while len(m)<N: q=np.linspace(0,1,X)[:,None];m=np.vstack([m[:-X],m[-X:]*np.sqrt(1-q)+m[:X]*np.sqrt(q),m[X:]])
    m=m[:N]/np.sqrt((m**2).mean());mu=m*.045*(1-.52*duck)[:,None]*(np.minimum(1,t/.05)*np.minimum(1,(TOTAL-t)/.25))[:,None]
rms=lambda v:20*np.log10(np.sqrt((v[act]**2).mean())+1e-9)
F=fx*(1-.5*duck)[:,None];out=vo[:,None]+F+mu
print('while speaking, dB: voice',round(rms(vo),1),'fx',round(rms(F.mean(1)),1),'music',round(rms(mu.mean(1)),1),'total',round(TOTAL,2))
sf.write('raw.wav',out*.8,sr,subtype='FLOAT')
q=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;I=float([l for l in q.splitlines() if ' I:' in l and 'TARGET' not in l][-1].split()[1])
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={-13.0-I}dB,aresample=192000,alimiter=limit=0.76:level=false:attack=3:release=80,aresample=48000','mix.wav'],check=True)
