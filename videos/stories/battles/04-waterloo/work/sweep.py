# fast pass over every STEP-th frame without the terrain, to find frames where cairo stops drawing
import sys,film as F
class T:
    def __init__(s,l): s.l=l
    def __getattr__(s,n): return (lambda *a:0) if n=='terrain' else getattr(s.l,n)
F.E_=T(F.E_)
from timeline import TOTAL
F.real();S=int(sys.argv[1]);n=round(TOTAL*30)
for i in range(0,n,S): F.frame(i/30)
print('SWEEP_OK',n)
