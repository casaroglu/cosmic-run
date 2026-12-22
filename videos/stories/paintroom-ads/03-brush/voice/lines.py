"""Dialogue at fixed starts + 24 fps mouth envelopes (same voices/filters as opus56-lab)."""
import sys,os,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0, os.path.expanduser("~/cosmic-run/.claude/skills/story-video/scripts"))
import build_audio as B, align as A
SR=B.SR; D=24
def ff(x,af):
    sf.write('_a.wav',x,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','_a.wav','-af',af,'-ar',str(SR),'-ac','1','_b.wav'],check=True); return sf.read('_b.wav',dtype='float32')[0]
old=lambda x:ff(x,"asetrate=24000*0.94,aresample=24000,atempo=1.064,treble=g=-1")   # user picked voice 1 (bf_isabella)
boy=lambda x:ff(x,"asetrate=24000*1.05,aresample=24000,atempo=0.98")
def notail(x,th=.02):   # bf_isabella adds a 't'-like burst after 'are': cut at the silent gap before it, soft fade
    n=int(.01*SR); r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); h=int(len(r)*(.6 if th<.03 else .78)); pk=r.max(); g=next(i for i in range(h,len(r)) if r[i]<th*pk); y=x[:g*n].copy(); f=int(.13*SR); y[-f:]*=np.cos(np.linspace(0,np.pi/2,f))**1.2; print('cut at',round(g*.01,2),'of',round(len(x)/SR,2)); return y
muf=lambda x:ff(x,"lowpass=f=2600,highpass=f=160")   # she speaks from behind the pile
L=[('t1','boy',"Grandma?",'am_puck',.92,.35),('g1','gran',"I'm painting!",'bf_isabella',.92,1.30),('g2','gran',"One brush?",'bf_isabella',.80,4.45),('t2','boy',"Which one was thirty-three?",'am_puck',1.0,6.05),('g3','gran',"All of them. Now.",'bf_isabella',.84,9.15),('g4','gran',"Tap. Tap.",'bf_isabella',.80,11.20),('g5','gran',"Oh, I like this!",'bf_isabella',.86,13.05),('g6','gran',"And it fits in my bag.",'bf_isabella',.88,15.15)]
def cutdip(x):   # cut at the dip before a trailing noise burst, soft fade
    n=int(.01*SR); r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); r=np.convolve(r,np.ones(3)/3,'same'); h=int(len(r)*.72); e=len(r)-1
    while r[e]<.02*r.max(): e-=1
    pk=max(range(e-14,e+1),key=lambda i:r[i]); g=min(range(max(h,pk-14),pk),key=lambda i:r[i]); y=x[:g*n].copy(); f=int(.06*SR); y[-f:]*=np.cos(np.linspace(0,np.pi/2,f)); print('   cut',round(g*.01,2),'of',round(len(x)/SR,2),'dip',round(r[g]/r.max(),3),'burst',round(r[pk]/r.max(),3)); return y
def trim(x):
    k=np.nonzero(np.abs(x)>.006*np.abs(x).max())[0][-1]; return x[:min(len(x),k+int(.04*SR))]
def tailcheck(k,x):   # look for a silent gap followed by a burst in the last 40 %
    n=int(.01*SR); r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); r/=r.max(); h=int(len(r)*.6); print('   tail',k,''.join('#' if v>.25 else '+' if v>.06 else '.' if v>.015 else ' ' for v in r[h:])+'|')
tot=np.zeros(SR*D,np.float32); stems={}; segs=[]; words=[]
for k,sp,tx,v,s,t in L:
    x=B.tts(tx,v,s); x=(boy if sp=='boy' else old)(x); x=muf(x) if k=='g1' else x; x=cutdip(x) if k in('g3','g5') else x; x=x[:int(1.2*SR)]*np.minimum(1,(int(1.2*SR)-np.arange(min(len(x),int(1.2*SR))))/(.08*SR)) if k=='g2' else x; x=trim(x); x=x/np.abs(x).max()*(.62 if k=='g1' else .8); tailcheck(k,x); ws=A.word_times(tx,tx,x,SR,t); i=int(t*SR)
    tot[i:i+len(x)]+=x; stems.setdefault(sp,np.zeros_like(tot))[i:i+len(x)]+=x; segs.append(dict(k=k,sp=sp,text=tx,s=t,e=round(t+len(x)/SR,3))); words+=[dict(w=w['w'],s=round(w['t0'],3),e=round(w['t1'],3),k=k) for w in ws]
    print(k,t,segs[-1]['e'],tx)
FPS=24; env={}
for sp in('gran','boy'):
    x=stems[sp]; n=SR//FPS; a=[];w=[]
    for f in range(D*FPS):
        q=x[max(0,f*n-n//2):f*n+n]; a.append(float(np.sqrt((q**2).mean()+1e-12))); F=np.abs(np.fft.rfft(q*np.hanning(len(q)))); fr=np.fft.rfftfreq(len(q),1/SR); w.append(float(F[(fr>1500)&(fr<6000)].sum()/(F[(fr>150)&(fr<1200)].sum()+1e-3)) if a[-1]>.01 else 0)
    a=np.array(a); a=np.clip(a/np.percentile(a[a>.01],92),0,1.1); env[sp]=dict(open=a.round(3).tolist(),wide=np.clip(np.array(w)/1.6,0,1).round(3).tolist())
json.dump(dict(segs=segs,words=words,env=env,end=segs[-1]['e']),open('timeline.json','w')); sf.write('dialogue.wav',tot,SR)
