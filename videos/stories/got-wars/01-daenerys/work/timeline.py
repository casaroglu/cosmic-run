"""voice durations -> timeline. w(id,word) = video time at which that word is spoken"""
import json,os
from script import SEG
V=os.path.dirname(os.path.abspath(__file__))+'/../voice/'; LEAD=.10
def _j(n): return json.load(open(V+n)) if os.path.exists(V+n) else {}
D,WD=_j('dur.json'),_j('words.json')
for s in SEG:   # draft timing until the voice is ready
    q=s['say'].split()
    if s['id'] not in D: D[s['id']]=len(q)/2.95+.25
    if s['id'] not in WD: k=(D[s['id']]-.2)/len(q);WD[s['id']]=[[x,.05+i*k,.05+(i+.9)*k] for i,x in enumerate(q)]
S=[];t=0.
for s in SEG:
    d=LEAD+D[s['id']]+s.get('gap',.28);S.append(dict(s,a=t,b=t+d,va=t+LEAD,vb=t+LEAD+D[s['id']]));t+=d
TOTAL=t;BY={s['id']:s for s in S}
def w(id,word,k=0,end=False):
    m=[q for q in WD[id] if q[0].strip('.,?!:').lower()==word.lower()];assert m,(id,word)
    return BY[id]['va']+m[k][2 if end else 1]
def at(t): return next((s for s in S if s['a']<=t<s['b']),S[-1])
if __name__=='__main__':
    for s in S: print(f"{s['a']:6.2f}-{s['b']:6.2f} {s['id']} {s['spk']}: {s['say']}")
    print('TOTAL',round(TOTAL,2))
