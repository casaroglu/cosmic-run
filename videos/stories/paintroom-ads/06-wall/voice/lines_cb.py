"""Dialogue at fixed starts + 24 fps mouth envelopes (same voices/filters as opus56-lab)."""
import sys,os,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0, os.path.expanduser("~/cosmic-run/.claude/skills/story-video/scripts"))
import build_audio as B, align as A
SR=B.SR; D=24
def ff(x,af):
    sf.write('_a.wav',x,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','_a.wav','-af',af,'-ar',str(SR),'-ac','1','_b.wav'],check=True); return sf.read('_b.wav',dtype='float32')[0]
kid=lambda x:ff(x,"asetrate=24000*1.24,aresample=24000,atempo=0.86,treble=g=1.5")
leo=lambda x:ff(x,"asetrate=24000*1.27,aresample=24000,atempo=0.84")
mom=lambda x:x
FX=dict(mia=kid,leo=leo,mom=mom)
L=[('m1','mom',"It's quiet.",'af_heart',.88,.18),('m2','mom',"Too quiet.",'af_heart',.80,1.22),('k1','mia',"I made it pretty!",'af_bella',.92,2.62),('m3','mom',"It's... beautiful.",'af_heart',.82,5.0),('m4','mom',"Next time, paint this one.",'af_heart',.94,7.0),('m5','mom',"Ahh... quiet.",'af_heart',.80,12.55),('l1','leo',"She started it.",'af_sarah',.86,15.5)]
CB=os.path.expanduser('~/cizgi/voice-lab/wall/out/')      # Chatterbox takes (voice-lab/wall/gen*.py), cloned from the Kokoro voices above; kids: adult take + the same kid filter
PICK=json.load(open('pick.json')); START=dict(m1=.14,m2=1.26,m3=4.98,l1=15.42)
def take(k):
    x,sr=sf.read(CB+PICK[k]+'.wav',dtype='float32'); assert sr==SR; x=x if x.ndim==1 else x.mean(1); e=np.convolve(np.abs(x),np.ones(240)/240,'same'); q=np.nonzero(e>.024*np.abs(x).max())[0]; x=x[max(0,q[0]-480):q[-1]+1800].copy(); x[-600:]*=np.linspace(1,0,600); return x
def lv(x): x=x*(.13/np.sqrt((x[np.abs(x)>.02*np.abs(x).max()]**2).mean())); return (np.tanh(x*1.1)/1.1).astype(np.float32)
def tailcheck(k,x):   # look for a silent gap followed by a burst in the last 40 %
    n=int(.01*SR); r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); r/=r.max(); h=int(len(r)*.6); print('   tail',k,''.join('#' if v>.25 else '+' if v>.06 else '.' if v>.015 else ' ' for v in r[h:])+'|')
tot=np.zeros(SR*D,np.float32); stems={}; segs=[]; words=[]
for k,sp,tx,v,s,t in L:
    t=START.get(k,t); x=lv(FX[sp](take(k))); tailcheck(k,x); ws=A.word_times(tx,tx,x,SR,t); i=int(t*SR)
    tot[i:i+len(x)]+=x; stems.setdefault(sp,np.zeros_like(tot))[i:i+len(x)]+=x; segs.append(dict(k=k,sp=sp,text=tx,s=t,e=round(t+len(x)/SR,3))); words+=[dict(w=w['w'],s=round(w['t0'],3),e=round(w['t1'],3),k=k) for w in ws]
    print(k,t,segs[-1]['e'],tx)
FPS=24; env={}
for sp in('mom','mia','leo'):
    x=stems[sp]; n=SR//FPS; a=[];w=[]
    for f in range(D*FPS):
        q=x[max(0,f*n-n//2):f*n+n]; a.append(float(np.sqrt((q**2).mean()+1e-12))); F=np.abs(np.fft.rfft(q*np.hanning(len(q)))); fr=np.fft.rfftfreq(len(q),1/SR); w.append(float(F[(fr>1500)&(fr<6000)].sum()/(F[(fr>150)&(fr<1200)].sum()+1e-3)) if a[-1]>.01 else 0)
    a=np.array(a); a=np.clip(a/np.percentile(a[a>.01],92),0,1.1); env[sp]=dict(open=a.round(3).tolist(),wide=np.clip(np.array(w)/1.6,0,1).round(3).tolist())
json.dump(dict(segs=segs,words=words,env=env,end=segs[-1]['e']),open('timeline.json','w')); sf.write('dialogue.wav',tot,SR)

def f0(x):   # median pitch by autocorrelation
    o=[]; n=int(.04*SR)
    for i in range(0,len(x)-n,n//2):
        q=x[i:i+n]*np.hanning(n)
        if np.sqrt((q**2).mean())<.05: continue
        a=np.correlate(q,q,'full')[n-1:]; l,h=SR//450,SR//90; p=l+int(np.argmax(a[l:h])); o.append(SR/p) if a[p]>.4*a[0] else None
    return round(float(np.median(o))) if o else 0
for g in segs: print(g['k'],'F0',f0(tot[int(g['s']*SR):int(g['e']*SR)]))
