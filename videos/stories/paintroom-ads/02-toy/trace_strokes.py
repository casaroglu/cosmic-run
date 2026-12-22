"""ids.png -> strokes.json (page fractions): wobbly outlines + colour hatching inside each part"""
import numpy as np,json; from PIL import Image
A=np.asarray(Image.open('ids.png').convert('RGB').resize((720,720),Image.NEAREST))>127; n=720; rg=np.random.default_rng(3); r,g,b=A[...,0],A[...,1],A[...,2]
def lab(M):  # connected components (flood by label propagation)
    L=np.where(M,np.arange(M.size).reshape(M.shape)+1,0)
    while True:
        N=L.copy()
        for ax,s in((0,1),(0,-1),(1,1),(1,-1)):
            for _ in range(1): R=np.roll(N,s,ax); N=np.where(M,np.maximum(N,R),0)
        for ax in(0,1):   # fast sweeps
            for rev in(0,1):
                X=N if ax==0 else N.T; MM=M if ax==0 else M.T; X=X[::-1] if rev else X; MM=MM[::-1] if rev else MM; X=X.copy()
                for i in range(1,n): X[i]=np.where(MM[i],np.maximum(X[i],X[i-1]),0)
                X=X[::-1] if rev else X; N=X if ax==0 else X.T
        if (N==L).all(): break
        L=N
    return [L==k for k in np.unique(L) if k and (L==k).sum()>120]
def contour(M):
    ys,xs=np.nonzero(M); p=(ys[0],xs[0]); D=[(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1)]; c=[p]; d=0; q=p
    for _ in range(20000):
        for k in range(8):
            e=(d+6+k)%8; y,x=q[0]+D[e][0],q[1]+D[e][1]
            if 0<=y<n and 0<=x<n and M[y,x]: q=(y,x); d=e; break
        if q==p and len(c)>8: break
        c.append(q)
    return np.array(c,float)[:,::-1]
def smooth(P,w=9,step=5,wob=1.5):
    k=np.ones(w)/w; Q=np.stack([np.convolve(np.r_[P[-w:,i],P[:,i],P[:w,i]],k,'same')[w:-w] for i in(0,1)],-1)[::step]; t=np.arange(len(Q)); f=rg.random(4)*6; return Q+wob*np.stack([np.sin(t*.35+f[0])+.6*np.sin(t*.9+f[1]),np.sin(t*.31+f[2])+.6*np.sin(t*.8+f[3])],-1)
def close(Q): return np.concatenate([Q,Q[:4]])
S=[]; add=lambda P,tool,col,size,pr=.6:S.append(dict(p=(np.asarray(P)/n).round(4).tolist(),t=tool,c=col,s=size,pr=pr))
INK='#4a3a36'; sil=A.any(-1); W=r&g&b; red=r&~g&~b; bel=g&~r&~b; eye=b&~r&~g; nose=r&g&~b; sc=g&b&~r; pat=r&b&~g
big=max(lab(sil),key=lambda m:m.sum()); O=smooth(contour(big),11,5,1.7); m=len(O); 
for a,z in((0,.26),(.26,.52),(.52,.78),(.78,1.0)): add(np.concatenate([O,O[:3]])[int(a*m):int(z*m)+3],'line',INK,1.0)
for M in lab(red): add(close(smooth(contour(M),9,4,1.0)),'line',INK,.8)
for M in lab(sc)[:1]+lab(bel)[:1]+lab(pat)[:1]: add(close(smooth(contour(M),9,5,1.1)),'line',INK,.9)
for M in [q for q in lab(red) if np.nonzero(q)[0].mean()>560]:   # feet
    y,x=[v.mean() for v in np.nonzero(M)]; s=-1 if x<360 else 1; an=np.linspace(.1,np.pi*1.0,26) if s<0 else np.linspace(np.pi*1.0,.1,26); add(np.stack([x+44*np.cos(-an),y+40*np.sin(-an)],-1)+rg.normal(size=(26,2))*.4,'line',INK,.9)
for y0,x0 in((390,-1),(390,1)): pass
nO=len(S)
def hatch(M,col,gap,size,ang,pr=.6,over=3):
    ys,xs=np.nonzero(M); cx,cy=xs.mean(),ys.mean(); c,s=np.cos(ang),np.sin(ang); u=(xs-cx)*c+(ys-cy)*s; v=-(xs-cx)*s+(ys-cy)*c; run=[]; fl=0; last=None
    for vv in np.arange(v.min()+gap*.4,v.max(),gap):
        k=np.abs(v-vv)<.8
        if k.sum()<4: continue
        U=np.sort(u[k]); cut=np.nonzero(np.diff(U)>6)[0]; segs=np.split(U,cut+1); segs=[(q[0]-over*rg.random(),q[-1]+over*rg.random()) for q in segs if len(q)>3]
        if len(segs)!=1 or (last is not None and abs(last-vv)>gap*1.5):
            if len(run)>2: add(run,'fill',col,size,pr); run=[]
        for a,z in segs:
            if fl: a,z=z,a
            L=[(cx+q*c-(vv+rg.normal()*.8)*s,cy+q*s+(vv+rg.normal()*.8)*c) for q in np.linspace(a,z,6)]
            if len(segs)>1: add(L,'fill',col,size,pr)
            else: run+=L; last=vv
        fl^=1
    if len(run)>2: add(run,'fill',col,size,pr)
for M in lab(red): hatch(M,'#f28f9a',8,1.0,.5)
hatch(lab(bel)[0],'#fbe3b0',10,1.3,.6); hatch(sc,'#e0423c',8,1.05,-.5); hatch(pat,'#4b8fd6',7,.9,.8)
hatch(W,'#cdbfe0',12,1.5,.9,.45)
for M in lab(eye):
    y,x=[v.mean() for v in np.nonzero(M)]; a=np.linspace(0,22,70); add(np.stack([x+(1+a*.45)*np.cos(a),y+(1+a*.45)*np.sin(a)],-1),'line','#2a2226',.9)
hatch(nose,'#e2566a',4,.6,.2)
mth=[[(347,331),(347,344)],[(326,345),(334,356),(347,345),(360,356),(368,345)]]
for q in mth: q=np.array(q,float)*720/640; t=np.linspace(0,len(q)-1,14); add(np.stack([np.interp(t,range(len(q)),q[:,i]) for i in(0,1)],-1),'line',INK,.8)
for a in np.linspace(0,6.28,7)[:-1]: y,x=[v.mean() for v in np.nonzero(pat)]; add([(x+22*np.cos(a),y+22*np.sin(a)),(x+30*np.cos(a),y+30*np.sin(a)),(x+36*np.cos(a),y+36*np.sin(a))],'line',INK,.5)
json.dump(dict(n_outline=nO,strokes=S),open('strokes.json','w')); print(len(S),nO,sum(len(s['p']) for s in S))
