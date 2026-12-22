"""Dialogue at fixed starts + 24 fps mouth envelopes (same voices/filters as opus56-lab)."""
import sys,os,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0, os.path.expanduser("~/cosmic-run/.claude/skills/story-video/scripts"))
import build_audio as B, align as A
SR=B.SR; D=24
def ff(x,af):
    sf.write('_a.wav',x,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','_a.wav','-af',af,'-ar',str(SR),'-ac','1','_b.wav'],check=True); return sf.read('_b.wav',dtype='float32')[0]
old=lambda x:ff(x,"asetrate=24000*0.94,aresample=24000,atempo=1.064,treble=g=-1")   # user picked voice 1
kid=lambda x:ff(x,"asetrate=24000*1.24,aresample=24000,atempo=0.86,treble=g=1.5")
V='af_bella'
L=[('m1','mia',"Don't... move.",V,.85,.35),('g1','gran',"Is that... a potato?",'bf_isabella',.86,3.55),('m2','mia',"It's Bunny!",V,.95,5.40),('m3','mia',"Fade the photo.",V,.95,6.60),('m4','mia',"Trace it.",V,.92,8.45),('m5','mia',"See? Bunny!",V,.92,11.75),('m6','mia',"Next!",V,.88,15.65)]
tot=np.zeros(SR*D,np.float32); stems={}; segs=[]; words=[]
for k,sp,tx,v,s,t in L:
    x=B.tts(tx,v,s); x=(kid if sp=='mia' else old)(x); x=x/np.abs(x).max()*.8; ws=A.word_times(tx,tx,x,SR,t); i=int(t*SR)
    tot[i:i+len(x)]+=x; stems.setdefault(sp,np.zeros_like(tot))[i:i+len(x)]+=x; segs.append(dict(k=k,sp=sp,text=tx,s=t,e=round(t+len(x)/SR,3))); words+=[dict(w=w['w'],s=round(w['t0'],3),e=round(w['t1'],3),k=k) for w in ws]
    print(k,t,segs[-1]['e'],tx)
FPS=24; env={}
for sp in('gran','mia'):
    x=stems[sp]; n=SR//FPS; a=[];w=[]
    for f in range(D*FPS):
        q=x[max(0,f*n-n//2):f*n+n]; a.append(float(np.sqrt((q**2).mean()+1e-12))); F=np.abs(np.fft.rfft(q*np.hanning(len(q)))); fr=np.fft.rfftfreq(len(q),1/SR); w.append(float(F[(fr>1500)&(fr<6000)].sum()/(F[(fr>150)&(fr<1200)].sum()+1e-3)) if a[-1]>.01 else 0)
    a=np.array(a); a=np.clip(a/np.percentile(a[a>.01],92),0,1.1); env[sp]=dict(open=a.round(3).tolist(),wide=np.clip(np.array(w)/1.6,0,1).round(3).tolist())
json.dump(dict(segs=segs,words=words,env=env,end=segs[-1]['e']),open('timeline.json','w')); sf.write('dialogue.wav',tot,SR)
