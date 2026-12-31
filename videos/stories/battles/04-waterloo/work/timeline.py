"""voice durations -> video timeline; video time <-> scene time (smooth, monotone)"""
import json,os,numpy as np
from scipy.interpolate import PchipInterpolator
H=os.path.dirname(os.path.abspath(__file__)); from script import SEG
D=json.load(open(H+'/../voice/dur.json')); LEAD=.10
def build():
    o=[];t=0.
    for s in SEG:
        v=D[s['id']]; d=max(LEAD+v+s.get('gap',.28),s.get('min',0),(s['t'][1]-s['t'][0])/s.get('maxrate',1.45)); o.append(dict(s,a=t,b=t+d,va=t+LEAD,vb=t+LEAD+v)); t+=d
    runs=[]
    for s in o:
        if runs and runs[-1]['sc']==s['sc'] and abs(runs[-1]['seg'][-1]['t'][1]-s['t'][0])<1e-6: runs[-1]['seg'].append(s)
        else: runs.append(dict(sc=s['sc'],seg=[s]))
    for r in runs:
        X=[r['seg'][0]['a']];Y=[r['seg'][0]['t'][0]]
        for s in r['seg']:   # pins = (voice second, scene second) inside a line
            for v,y in s.get('pins',()): X.append(s['va']+v);Y.append(y)
            X.append(s['b']);Y.append(s['t'][1])
       
        r['a'],r['b']=X[0],X[-1]; r['f']=PchipInterpolator(X,Y) if len(X)>2 else (lambda x,X=X,Y=Y:np.interp(x,X,Y)); g=np.linspace(X[0],X[-1],4000); r['g']=(g,np.array([float(r['f'](q)) for q in g]))
    return o,runs,t
S,RUNS,TOTAL=build();json.dump([{k:v for k,v in s.items()} for s in S],open(H+'/S.json','w'))
def at(t):
    for r in RUNS:
        if t<r['b']-1e-9: return r,float(r['f'](max(t,r['a'])))
    r=RUNS[-1]; return r,float(r['f'](r['b']))
def inv(sc,ts,k=-1):
    """scene time -> video time in the k-th run of that scene"""
    r=[r for r in RUNS if r['sc']==sc][k]; return float(np.interp(ts,r['g'][1],r['g'][0]))
if __name__=='__main__':
    for s in S: print(f"{s['a']:6.2f}-{s['b']:6.2f} {s['sc']} {s['t']} rate {(s['t'][1]-s['t'][0])/(s['b']-s['a']):.2f} {s['spk']}: {s['say']}")
    print('TOTAL',round(TOTAL,2))
