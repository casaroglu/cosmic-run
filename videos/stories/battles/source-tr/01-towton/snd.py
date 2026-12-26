import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=80.2;N=int(sr*D);t=np.arange(N)/sr;r=np.random.default_rng(1);mix=np.zeros((N,2));Bo,Co=8.6,18.2
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,a,o=2): return sosfilt(butter(o,a,'low',fs=sr,output='sos'),x)
def put(x,at,g=1,pan=0,bus=None):
    i=int(at*sr);
    if i>=N: return
    x=x[:N-i];b=mix if bus is None else bus;b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
env=lambda pts:np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
rev=np.zeros((N,2))
# wind
w=env([(0,.25),(8,.35),(18,.4),(27,.5),(30,1),(44,1),(52,.6),(62,.5),(70,.7),(77,.4),(80.2,0)])
for ch in(0,1):
    n=r.standard_normal(N);g=.6+.4*np.interp(t,np.arange(0,D+1,.7),r.random(len(np.arange(0,D+1,.7))))
    mix[:,ch]+=(bp(n,180,700)*.20+bp(n,700,1500)*.09*g)*g*w
# pad: slow D minor harmony, original
def tone(f,d,a=1.2,rl=1.5,br=5):
    m=int(d*sr);x=np.arange(m)/sr;y=np.zeros(m)
    for det in(-.12,0,.13):
        for k in range(1,br+1): y+=np.sin(2*np.pi*(f*k+det*k)*x+r.random()*6)/k**1.7
    return y/3*np.minimum(1,x/a)*np.minimum(1,(d-x)/rl)
m=lambda n:440*2**((n-69)/12)
prog=[(0,[38,45,53,57]),(4.3,[34,46,53,58]),(8.6,[36,43,55,60]),(13.4,[33,45,52,57]),(18.2,[38,50,53,57]),(23,[34,46,50,58]),(27,[31,43,50,58]),(31,[38,45,50,53]),(35.8,[36,43,51,55]),(39.7,[34,41,50,53]),(44.6,[33,45,49,52]),(49.4,[31,43,46,50]),(55.8,[34,46,53,62]),(61.2,[36,48,55,64]),(65.8,[38,45,53,57]),(70.8,[34,46,50,58]),(76.6,[38,50,57,62])]
for i,(a,ch) in enumerate(prog):
    e=prog[i+1][0] if i+1<len(prog) else D
    for j,n in enumerate(ch): put(tone(m(n),e-a+1.2),a,.055 if j else .10,(j-1.5)*.35,rev)
# low plucked melody
def pluck(f,d=2.2):
    x=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*x)*np.exp(-x*(1.6+k*1.1))/k for k in range(1,8))*np.minimum(1,x/.004)
for a,n in[(.4,69),(1.3,65),(2.2,64),(3.1,62),(4.5,70),(5.4,69),(6.3,65),(7.2,62),(9.2,67),(10.6,64),(12.2,60),(18.8,62),(20,65),(21.2,64),(23.4,58),(24.8,62),(70.9,70),(72.1,69),(73.3,65),(74.5,62),(76.8,69),(78,74)]: put(pluck(m(n)),a,.10,r.uniform(-.4,.4),rev)
def drum(f=58,d=.9):
    x=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(f*x+22*(1-np.exp(-x*28))/28*2))*np.exp(-x*5.5)+lp(r.standard_normal(len(x)),900)*np.exp(-x*45)*.8
def beat(a,b,st,g0,g1,pat=(1,.0,.5,.35)):
    k=0;x=a
    while x<b:
        q=pat[k%len(pat)]
        if q: put(drum(r.uniform(54,60)),x,(g0+(g1-g0)*(x-a)/(b-a))*q,r.uniform(-.2,.2),rev)
        k+=1;x+=st
beat(4.3,8.4,.52,.18,.34);beat(9,18,.44,.2,.38);beat(Co+4.8,Co+12.8,.6,.2,.3,(1,0,0,.4));beat(Co+12.8,Co+26.4,.40,.28,.42);beat(Co+26.4,Co+29.8,.2,.25,.6,(1,.5,.7,.5));beat(Co+30,Co+43,.33,.5,.55,(1,.4,.6,.4,.9,.4));beat(Co+43,Co+50,.40,.5,.2)
def hit(at,g):
    x=np.arange(int(2.6*sr))/sr;put(np.sin(2*np.pi*(38*x+3*(1-np.exp(-x*9))))*np.exp(-x*2)+lp(r.standard_normal(len(x)),400)*np.exp(-x*9),at,g,0,rev)
for a in(0.05,8.6,18.2,Co+29.6,Co+58.6): hit(a,.55)
# arrow volleys: match volley pulses in the picture
for t0,t1 in((13.2,17.6),(17.8,21.6),(23.2,26)):
    pk=t0+(np.pi/2)/3.9
    while pk<t1+.1:
        for k in range(46):
            a=Co+pk+r.normal(0,.13);d=r.uniform(.05,.09);x=np.arange(int(.05*sr))/sr;put(bp(r.standard_normal(len(x)),250,900)*np.exp(-x*90),a,.10,r.uniform(-.9,.9),rev)
        d=1.7;x=np.arange(int(d*sr))/sr
        for p in(-.6,0,.6):
            y=bp(r.standard_normal(len(x)),1300,4200)*np.exp(-((x-.55)/.42)**2);put(y,Co+pk,.17,p,rev)
        for k in range(60):
            x=np.arange(int(.05*sr))/sr;put(lp(r.standard_normal(len(x)),1400)*np.exp(-x*110),Co+pk+1.4+r.normal(0,.16),.12,r.uniform(-.9,.9),rev)
        pk+=2*np.pi/3.9
# crowd roar + marching
cr=env([(0,0),(Co+26.4,0),(Co+29.5,1),(Co+37,.7),(Co+42,.95),(Co+46,.8),(Co+51,.35),(Co+55,0),(D,0)])
for ch in(0,1):
    n=r.standard_normal(N);y=sum(bp(n,f*.86,f*1.16)*g for f,g in((320,1),(560,.8),(980,.45)));y*=.7+.3*np.interp(t,np.arange(0,D+1,.23),r.random(len(np.arange(0,D+1,.23))));mix[:,ch]+=y*cr*.15
# blades
a=Co+29.4
while a<Co+47:
    x=np.arange(int(r.uniform(.12,.4)*sr))/sr;f=r.uniform(1500,3400);y=sum(np.sin(2*np.pi*f*k*x+r.random()*6)*np.exp(-x*(14+7*i)) for i,k in enumerate((1,1.47,2.09,2.9)))+bp(r.standard_normal(len(x)),2000,6000)*np.exp(-x*70)
    put(y,a,r.uniform(.006,.022)*(1 if a<Co+43 else .5),r.uniform(-.9,.9),rev);a+=r.exponential(.055)
# Norfolk horn
def horn(n,d):
    x=np.arange(int(d*sr))/sr;f=m(n)*(1-.03*np.exp(-x*18));ph=2*np.pi*np.cumsum(f)/sr;return sum(np.sin(ph*k)/k**.9*np.exp(-k*.18)*(1-np.exp(-x*(16/k))) for k in range(1,10))*np.minimum(1,(d-x)/.25)
for a,n,d in((37.7,50,.7),(38.4,57,1.9),(40.4,57,.4),(40.8,62,2.0)):
    put(horn(n,d),Co+a,.13,.3,rev);put(horn(n-12,d),Co+a,.07,-.2,rev)
# stream
st=env([(0,0),(Co+45,0),(Co+48.5,1),(Co+53,.8),(Co+57,0),(D,0)])
for ch in(0,1):
    n=r.standard_normal(N);mix[:,ch]+=bp(n,500,2600)*(.6+.4*lp(r.standard_normal(N),9)*40).clip(.2,1.4)*st*.06
x=np.arange(int(2.6*sr))/sr;out=mix+rev*.9
for ch in(0,1):
    ir=lp(r.standard_normal(len(x)),4200)*np.exp(-x*2.6);ir/=np.sqrt((ir**2).sum());out[:,ch]+=fftconvolve(rev[:,ch],ir)[:N]*.32
fo=np.minimum(1,(D-t)/1.6)*np.minimum(1,t/.05);out=np.tanh(out*fo[:,None]*1.1);wavfile.write('mix.wav',sr,(out/np.abs(out).max()*.9*32767).astype(np.int16))
