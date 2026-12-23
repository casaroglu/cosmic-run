"""transcribe + tail, length, pitch and pitch movement for every take"""
import glob,re,subprocess,json,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4); T=dict(m2='too quiet',m3="it's beautiful",l1='she started it',m1="it's quiet",m4='next time paint this one',m5='ah quiet',k1='i made it pretty'); SR=24000
nm=lambda s:re.sub(r"[^a-z' ]",'',s.lower().replace('...',' ')).split()
def f0(x):
    o=[]; n=int(.04*SR)
    for i in range(0,len(x)-n,n//4):
        q=x[i:i+n]*np.hanning(n)
        if np.sqrt((q**2).mean())<.04*np.abs(x).max(): continue
        a=np.correlate(q,q,'full')[n-1:]; l,h=SR//550,SR//90; p=l+int(np.argmax(a[l:h]))
        if a[p]>.5*a[0]: o.append(SR/p)
    o=np.array(o); return (round(float(np.median(o))),round(float(12*np.log2(np.percentile(o,90)/np.percentile(o,10))),1)) if len(o)>3 else (0,0)
def clean(p):
    x,sr=sf.read(p,dtype='float32'); x=x if x.ndim==1 else x.mean(1); assert sr==SR; e=np.convolve(np.abs(x),np.ones(240)/240,'same'); k=np.nonzero(e>.012*np.abs(x).max()*2)[0]; return x[max(0,k[0]-480):k[-1]+1800]
def pic(x): n=480; r=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); r/=r.max(); return ''.join('#' if v>.25 else '+' if v>.06 else '.' if v>.015 else ' ' for v in r)
R=[]
for p in sorted([p for k in('m1','m4','m5','k1') for p in glob.glob(f'out/{k}_*.wav')]):
    if '_leofx' in p: continue
    x=clean(p)
    if '_bella_' in p: sf.write('_t.wav',x,SR); subprocess.run('ffmpeg -v error -y -i _t.wav -af asetrate=24000*1.24,aresample=24000,atempo=0.86,treble=g=1.5 _u.wav',shell=True,check=True); x=sf.read('_u.wav',dtype='float32')[0]
    x=x/np.abs(x).max()*.8; sf.write('_t.wav',x,SR); k=p[4:6]
    g,_=W.transcribe(np.interp(np.arange(int(len(x)*16000/SR))*SR/16000,np.arange(len(x)),x).astype(np.float32),language='en',beam_size=5); g=list(g); tx=' '.join(s.text.strip() for s in g); lp=float(np.mean([s.avg_logprob for s in g])) if g else -9
    m,r=f0(x); R.append(dict(p=p,ok=[re.sub('^ahh*$','ah',w) for w in nm(tx)]==T[k].split(),tx=tx,d=round(len(x)/SR,2),f0=m,st=r,lp=round(lp,2)))
for r in sorted(R,key=lambda r:(r['p'][4:6],not r['ok'],-r['lp'])): print('OK ' if r['ok'] else '-- ',r['p'][4:],r['d'],'F0',r['f0'],'move',r['st'],'lp',r['lp'],repr(r['tx']),'|'+pic(clean(r['p']))+'|')
json.dump(R,open('judge2.json','w'))
