"""pick the best take per line (Whisper check), trim it, and write dur.json / words.json / line wavs"""
import sys,glob,re,json,difflib,numpy as np,soundfile as sf,os
sys.path.insert(0,'../work'); from script import SEG
from faster_whisper import WhisperModel
W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=6); SR=24000
NUM={'000':'thousand','1815':'eighteen fifteen','33000':'thirty three thousand','33':'thirty three','72000':'seventy two thousand','72':'seventy two','9000':'nine thousand','9':'nine','center':'centre','40':'forty','6':'six','4':'four','weight':'wait','1453':'fourteen fifty three','21':'twenty one','8000':'eight thousand','8':'eight','70':'seventy','29':'twenty nine','29th':'twenty ninth','2nd':'second','ii':'the second','1000':'thousand','meters':'metres','harbor':'harbour','defenders\'':'defenders','defender\'s':'defenders','mehmet':'mehmed','1461':'fourteen sixty one','1485':'fourteen eighty five','1996':'nineteen ninety six','28000':'twenty eight thousand','28':'twenty eight','18':'eighteen','2':'two'}
def nm(s):
    o=[]
    for w in s.lower().replace('-',' ').replace('’',"'").replace(',','').split():
        w=re.sub(r"[^a-z0-9']",'',w); o+=NUM.get(w,w).split()
    return [x for x in o if x]
def load(p):
    x,sr=sf.read(p,dtype='float32'); x=x if x.ndim==1 else x.mean(1); assert sr==SR
    e=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same')); k=np.nonzero(e>.02*e.max()+.0006)[0]; return x[max(0,k[0]-600):k[-1]+2400]
pick=json.load(open('pick.json')) if os.path.exists('pick.json') else {}
D,WD,rep={}, {}, []
os.makedirs('line',exist_ok=True)
ONLY=sys.argv[1].split(',') if len(sys.argv)>1 else None
if ONLY: D,WD=json.load(open('dur.json')),json.load(open('words.json'))
for s in SEG:
    if ONLY and s['id'] not in ONLY: continue
    ex=nm(s['say']);best=None
    for p in sorted(glob.glob(f"out/{s['id']}_s*.wav")):
        if s['id'] in pick and pick[s['id']] not in p: continue
        x=load(p);y=np.interp(np.arange(int(len(x)*16000/SR))*SR/16000,np.arange(len(x)),x).astype(np.float32)
        g,_=W.transcribe(y,language='en',beam_size=5,word_timestamps=True);g=list(g);tx=' '.join(q.text.strip() for q in g);lp=float(np.mean([q.avg_logprob for q in g])) if g else -9
        ws=[]
        for q in g:
            for w in q.words:
                n=nm(w.word)
                for i,z in enumerate(n): ws.append((z,w.start+(w.end-w.start)*i/len(n),w.start+(w.end-w.start)*(i+1)/len(n)))
        r=difflib.SequenceMatcher(None,ex,[w[0] for w in ws]).ratio(); wps=len(ex)/(len(x)/SR)
        sc=r*10+lp-abs(wps-2.9)*.35; rep.append((s['id'],p[4:],round(r,2),round(lp,2),round(len(x)/SR,2),round(wps,2),tx))
        if best is None or sc>best[0]: best=(sc,p,x,ws,r)
    sc,p,x,ws,r=best;x=x/np.sqrt((x[np.abs(x)>.02*np.abs(x).max()]**2).mean())*.12;x[:120]*=np.linspace(0,1,120);x[-1200:]*=np.linspace(1,0,1200)
    sf.write(f"line/{s['id']}.wav",x,SR);D[s['id']]=round(len(x)/SR,3)
    T=[None]*len(ex)
    for a,b,n in difflib.SequenceMatcher(None,ex,[w[0] for w in ws]).get_matching_blocks():
        for i in range(n): T[a+i]=[ws[b+i][1],ws[b+i][2]]
    L=len(x)/SR;i=0
    while i<len(T):
        if T[i] is None:
            j=i
            while j<len(T) and T[j] is None:j+=1
            t0=T[i-1][1] if i else .02;t1=T[j][0] if j<len(T) else L-.1
            for k in range(i,j):T[k]=[t0+(t1-t0)*(k-i)/(j-i),t0+(t1-t0)*(k-i+1)/(j-i)]
            i=j
        i+=1
    o=[];k=0
    for w in s['say'].split(): n=len(nm(w));o.append([w,round(T[k][0],3),round(T[k+n-1][1],3)]);k+=n
    WD[s['id']]=o;print('PICK',s['id'],p[4:],'match',round(r,2),'dur',D[s['id']])
json.dump(D,open('dur.json','w'));json.dump(WD,open('words.json','w'))
print();[print(*r) for r in rep]
