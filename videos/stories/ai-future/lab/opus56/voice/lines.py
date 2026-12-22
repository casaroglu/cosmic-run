"""Dialogue + timeline. Same clip of 'Grandma?' is used for the fake (phone filter) and the real boy."""
import sys,os,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0, os.path.expanduser("~/cosmic-run/.claude/skills/story-video/scripts"))
import build_audio as B, align as A
SR=B.SR
def ff(x,af):
    sf.write('/tmp/_o56a.wav',x,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/_o56a.wav','-af',af,'-ar',str(SR),'-ac','1','/tmp/_o56b.wav'],check=True); return sf.read('/tmp/_o56b.wav',dtype='float32')[0]
old=lambda x:ff(x,"asetrate=24000*0.93,aresample=24000,atempo=1.10,vibrato=f=5.6:d=0.10,treble=g=-2")
boy=lambda x:ff(x,"asetrate=24000*1.05,aresample=24000,atempo=0.98")
phone=lambda x:ff(x,"highpass=f=420,highpass=f=420,lowpass=f=3100,lowpass=f=3300,acrusher=bits=9:mix=0.25,volume=1.25")
L=[('p1','phone',"Grandma?",'am_puck',.95),('p2','phone',"It's me. I crashed the car!",'am_puck',1.08),('g1','gran',"Tommy?! Are you hurt?",'bf_emma',1.0),('p3','phone',"Please... just send money!",'am_puck',1.05),('t1','boy',"Grandma?",'am_puck',.95),('t2','boy',"Who's on the phone?",'am_puck',1.08),('c1','claude',"By twenty thirty-one, this will be a free app.",'bm_fable',1.08)]
gap=dict(p1=.30,p2=.12,g1=.16,p3=.14,t1=.22,t2=.10,c1=.78); t=0; out=[]; words=[]; segs=[]; cache={}
tot=np.zeros(SR*16,np.float32); stems={}
for k,sp,tx,v,s in L:
    x=cache.get((tx,v,s)); 
    if x is None: x=cache[(tx,v,s)]=B.tts(tx,v,s)
    x=boy(x) if sp in('phone','boy') else old(x) if sp=='gran' else x
    x=x/np.abs(x).max()*.8; t+=gap[k]; ws=A.word_times(tx,tx,x,SR,t)
    y=phone(x) if sp=='phone' else x; i=int(t*SR); g={'phone':.72,'gran':1.0,'boy':.95,'claude':.95}[sp]; tot[i:i+len(y)]+=y*g; stems.setdefault(sp,np.zeros_like(tot))[i:i+len(y)]+=x
    segs.append(dict(k=k,sp=sp,text=tx,s=round(t,3),e=round(t+len(x)/SR,3))); words+=[dict(w=w['w'],s=round(w['t0'],3),e=round(w['t1'],3),k=k) for w in ws]; t+=len(x)/SR
print('end',t); [print(z['k'],z['s'],z['e'],z['text']) for z in segs]
# mouth envelopes at 24 fps: openness (rms) and a spectral 'width' cue (sibilant/ee vs oo)
FPS=24; env={}
for sp in('gran','boy'):
    x=stems[sp]; n=SR//FPS; a=[];w=[]
    for f in range(16*FPS):
        q=x[max(0,f*n-n//2):f*n+n]; a.append(float(np.sqrt((q**2).mean()+1e-12))); F=np.abs(np.fft.rfft(q*np.hanning(len(q)))) if len(q)>50 else np.zeros(9); fr=np.fft.rfftfreq(max(len(q),2),1/SR); w.append(float(F[(fr>1500)&(fr<6000)].sum()/(F[(fr>150)&(fr<1200)].sum()+1e-3)) if a[-1]>.01 else 0)
    a=np.array(a); a=np.clip(a/np.percentile(a[a>.01],92),0,1.1); env[sp]=dict(open=a.round(3).tolist(),wide=np.clip(np.array(w)/1.6,0,1).round(3).tolist())
json.dump(dict(segs=segs,words=words,env=env,end=t),open('timeline.json','w')); sf.write('dialogue.wav',tot[:int((t+.6)*SR)],SR)
