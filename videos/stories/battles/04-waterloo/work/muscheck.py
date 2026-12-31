import sys,subprocess,numpy as np
from scipy.signal import find_peaks,stft
sr=22050
def ld(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).astype(float)
for f in sys.argv[1:]:
    x=ld(f);n=sr//10;e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1));m=np.sqrt((x**2).mean());q=e<m*.08
    gaps=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if j-i>=6:gaps.append((round(i/10,1),round((j-i)/10,1)))
            i=j
        i+=1
    F,T,Z=stft(x,sr,nperseg=1024,noverlap=1024-256);A=np.abs(Z);fl=np.maximum(0,np.diff(np.log1p(A*200),axis=1));o=fl.sum(0);o-=o.mean();fr=sr/256
    ac=np.correlate(o,o,'full')[len(o)-1:];lo,hi=int(fr*60/170),int(fr*60/55);pk,_=find_peaks(ac[lo:hi]);top=sorted(((ac[lo+p]/ac[0],round(60*fr/(lo+p),1)) for p in pk),reverse=True)[:4]
    P=(A**2).sum(1);b=lambda a,c:round(100*P[(F>=a)&(F<c)].sum()/P.sum(),1)
    lev=[round(20*np.log10(np.sqrt((x[k*sr*10:(k+1)*sr*10]**2).mean())/m+1e-9),1) for k in range(len(x)//sr//10)]
    print(f.split('/')[-1],round(len(x)/sr,1),'gaps',gaps,'tempo',[(round(a,2),t) for a,t in top],'bands <120',b(0,120),'120-500',b(120,500),'500-2k',b(500,2000),'2k+',b(2000,11000),'lev/10s',lev)
