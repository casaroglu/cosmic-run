"""take 2 has 3 s of dead air at 16.8 s: cut it out on the beat with a short crossfade -> music.wav"""
import soundfile as sf,numpy as np
from scipy.signal import butter,sosfilt
x,sr=sf.read('b.wav');m=x.mean(1);h=480
def env(lo,hi):
    y=sosfilt(butter(4,[lo,hi],'band',fs=sr,output='sos'),m);e=np.sqrt(np.add.reduceat(y**2,np.arange(0,len(y),h)));d=np.maximum(0,np.diff(np.log(e+1e-3),prepend=0));return d
E=env(40,200)+env(1500,6000);fr=sr/h
s=E[int(20.2*fr):int(60*fr)];s=s-s.mean();ac=np.correlate(s,s,'full')[len(s)-1:];L=np.arange(len(ac))/fr;k=(L>1.6)&(L<3.6);bar=L[k][ac[k].argmax()];print('bar',bar.round(3),'=',round(240/bar,1),'bpm')
a=16.45;best=None                                   # leave at a, come back at b: the music before a and after b must share the beat
P=E[int((a-2*bar)*fr):int(a*fr)];Pn=(P-P.mean())/P.std()
for q in range(int(20.15*fr),int((20.15+bar)*fr)):
    Q=E[q:q+len(P)];c=(Pn*(Q-Q.mean())/Q.std()).mean()
    if best is None or c>best[0]: best=(c,q/fr)
print('match',best);b=best[1];n=int(.06*sr);i,j=int(a*sr),int(b*sr);f=np.linspace(0,1,n)[:,None]
y=np.vstack([x[:i-n],x[i-n:i]*np.sqrt(1-f)+x[j-n:j]*np.sqrt(f),x[j:int(106.8*sr)]]);sf.write('music.wav',y,sr);print('length',len(y)/sr)
