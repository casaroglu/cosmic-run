# looks for one-frame camera jumps inside a scene (terrain not drawn)
import numpy as np,film2 as F
from timeline import TOTAL,at
cams=[]
class T:
    def __init__(s,l): s.l=l
    def __getattr__(s,n):
        if n=='terrain': return lambda *a:0
        if n=='cam':
            def f(*a): H=s.l.camh(float(a[0]),float(a[1]));cams.append([H/float(a[2])*1000*2.2,float(a[2])]); return s.l.cam(*a)
            return f
        return getattr(s.l,n)
F.E_=T(F.E_)
import inspect
F.c=type('N',(),{'__getattr__':lambda s,n:(lambda *a,**k:(0,0,0,0,0,0)),'status':lambda s:0})() if 0 else F.c
import sys;F.E_.l.camh.restype=F.ct.c_float if hasattr(F,'ct') else __import__('ctypes').c_float;F.E_.l.camh.argtypes=[__import__('ctypes').c_float]*2
prev=None;pd=None;pr=None;out=[]
for i in range(0,round(TOTAL*30)):
    r,t=at(i/30)
    if r['sc']=='Z': break
    if r['sc'] not in sys.argv[1]: continue
    # only the camera matters: stop the scene once it is set
    class Stop(Exception): pass
    if F.frame.r is not r: F.setup(r['sc']);F.frame.r=r
    sg=next((s for s in F.TS if s['a']<=i/30<s['b']),F.TS[-1]);F.VT[:]=[i/30,sg]
    o=F.E_.l
    n=len(cams)
    class U(T):
        def __getattr__(s,nm):
            if nm=='terrain': raise Stop
            return T.__getattr__(s,nm)
    F.E_.__class__=U
    try: F.SCN[r['sc']](t)
    except Stop: pass
    if len(cams)==n: continue
    v=np.array(cams[-1],float)
    if pr is r and prev is not None and len(prev)==len(v):
        d=(v-prev)[:1]
        if pd is not None: out.append((float(np.abs(d-pd).max()),i/30,r['sc'],round(t,2),int(np.abs(d-pd).argmax())))
        pd=d
    else: pd=None
    prev=v;pr=r

import collections
g=collections.defaultdict(list)
for o in out: g[o[2]].append(o)
for k,v in g.items():
    v.sort(reverse=True);print(k,[(round(o[0],1),o[3]) for o in v[:7]])
