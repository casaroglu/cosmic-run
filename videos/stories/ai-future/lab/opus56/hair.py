from people import *
def scalp(S,n,rg,line,cy=(0,.14,.34)):
    v=rg.normal(size=(int(n*4),3)); v/=np.linalg.norm(v,axis=1,keepdims=True); P=np.array(cy)+v*1.05; P,N=project(P,S['sdf']); y=P[:,1]; zmin=np.interp(y,line[0],line[1]); k=P[:,2]>zmin+.05*vnoise(P,7,5); return P[k][:n],N[k][:n]
def skullpush(P,S,off):
    sh=P.shape; q=P.reshape(-1,3); f=S['sdf'](q); need=f<np.broadcast_to(off,sh[:2]).ravel(); 
    if need.any():
        z,_=project(q[need],S['sdf'],np.broadcast_to(off,sh[:2]).ravel()[need],4); q=q.copy(); q[need]=z
    return q.reshape(sh)
def hair_grandma(p,n=26000,seed=1):
    S=p.S; rg=np.random.default_rng(seed); k=14; t=np.linspace(0,1,k); B=np.array([0,.62,1.36])
    P,N=scalp(S,n,rg,([-1,-.72,-.55,-.2,.05,.3,.6,1.3],[1.02,.92,.60,.16,.02,-.30,-.55,-.7])); n=len(P)
    clump=np.floor((np.arctan2(P[:,0],P[:,2]-.3)*9+vnoise(P,3,2)*1.2)); cr=np.random.default_rng(5).random(400)[(clump.astype(int)+200)%400]
    end=B+np.stack([(P[:,0])*.16,(P[:,1]-.3)*.12,rg.random(n)*.05-.12],-1); mid=(P+end)/2+N*(.16+.10*cr)[:,None]; C=(1-t)[None,:,None]**2*P[:,None]+2*(t*(1-t))[None,:,None]*mid[:,None]+(t**2)[None,:,None]*end[:,None]
    off=(.015+.10*np.sin(np.pi*np.clip(t*1.1,0,1))[None]**.7*(.62+.38*cr[:,None])+.035*rg.random((n,1))); off[:,0]=0; C=skullpush(C,S,off)
    fr=rg.normal(size=(n,1,3))*.012+rg.normal(size=(n,3))[:,None]*(t**1)[None,:,None]*.018; C=C+fr*(t>0)[None,:,None]
    m=hairmat('ghair','#cfc8c0',.36,.22); o=[curves('hair',C,.0046,m,p.root)]
    # bun: strands winding on a squashed ball
    nb=5200; a0=rg.random(nb)*2*np.pi; lat=(rg.random(nb)-.5)*2.6; tt=np.linspace(0,1,16); an=a0[:,None]+tt[None]*2.3; la=lat[:,None]*.5+.35*np.sin(an*1.0+lat[:,None]*2)*1; r=.40*(1+.05*np.sin(lat*9)[:,None]+.03*rg.normal(size=(nb,1)))
    b=np.stack([np.cos(an)*np.cos(la)*r,np.sin(an)*np.cos(la)*r*.95,np.sin(la)*r*.86],-1)+B+np.array([0,.02,.20]); o.append(curves('bun',b,.0055,m,p.root))
    V=[]; u,v=np.meshgrid(np.linspace(0,np.pi,20),np.linspace(0,2*np.pi,32,endpoint=False),indexing='ij'); V=np.stack([np.sin(u)*np.cos(v)*.36,np.sin(u)*np.sin(v)*.34,np.cos(u)*.30],-1).reshape(-1,3)+B+np.array([0,.02,.2]); i=np.arange(19)[:,None]*32; j=np.arange(32)[None]; cap_=mat('cap','#8d857d',.8); mesh('buncore',V,np.stack([i+j,i+j+32,i+(j+1)%32+32,i+(j+1)%32],-1).reshape(-1,4),cap_,p.root)
    # wisps
    w,Nw=scalp(S,300,rg,([-1,-.72,-.55,-.2,.05,.3,.6,1.3],[1.0,.90,.56,.12,.0,-.35,-.6,-.7])); nw=len(w); d=Nw*.7+rg.normal(size=(nw,3))*.45; c=w[:,None]+d[:,None]*(t[None,:,None]*(.12+.18*rg.random((nw,1,1)))); ph=rg.random((nw,1))*6; c+=np.stack([np.sin(t[None]*7+ph),np.cos(t[None]*6+ph),np.sin(t[None]*5+ph*2)],-1)*.022*t[None,:,None]; c[...,2]-=t[None]**2*.10; o.append(curves('wisp',c,.003,m,p.root)); undercoat(p,'#9b938b',([-1,-.72,-.55,-.2,.05,.3,.6,1.3],[1.05,.96,.66,.22,.06,-.26,-.5,-.65])); return o
def undercoat(p,col,line):
    a=p.head.data.color_attributes['Col']; c=np.zeros(len(p.H.P0)*4,np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4); P=p.H.P0; w=ss(-.02,.07,P[:,2]-np.interp(P[:,1],*line))[:,None]*.8; c[:,:3]=c[:,:3]*(1-w)+srgb(col)*w; a.data.foreach_set('color',c.ravel())
def hair_tommy(p,n=9500,seed=2):
    S=p.S; rg=np.random.default_rng(seed); k=22; t=np.linspace(0,1,k); line=([-1,-.72,-.5,-.2,.05,.3,.6,1.3],[.86,.72,.42,.16,.10,-.35,-.55,-.7]); P,N=scalp(S,n,rg,line); n=len(P)
    cs,cn=scalp(S,330,np.random.default_rng(9),line); D2=((P[:,None]-cs[None])**2).sum(-1); ci=D2.argmin(1); r2=np.random.default_rng(4); L=(.36+.26*r2.random(len(cs)))[ci]*np.where(P[:,2]>.55,1.25,np.where(P[:,2]<.1,.5,.9)); ph=(r2.random(len(cs))*6.28)[ci]; tw=(r2.choice([-1,1],len(cs))*(9+5*r2.random(len(cs))))[ci]
    dr=cn[ci]*.75+np.array([0,-.30,.28])+(r2.normal(size=(len(cs),3))*.30)[ci]; dr/=np.linalg.norm(dr,axis=1,keepdims=True); a=np.cross(dr,[0,0,1.]); a/=np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1e-3); b=np.cross(dr,a)
    root=P[:,None]*(1-ss(0,.45,t))[None,:,None]+(cs[ci]+(P-cs[ci])*.45)[:,None]*ss(0,.45,t)[None,:,None]; ax=root+dr[:,None]*(L[:,None]*t[None])[...,None]; ax[...,2]-=.22*t[None]**2*L[:,None]
    ra=.060*ss(0,.4,t)[None]; an=ph[:,None]+tw[:,None]*t[None]; C=ax+a[:,None]*(np.cos(an)*ra)[...,None]+b[:,None]*(np.sin(an)*ra)[...,None]+rg.normal(size=(n,1,3))*.016*t[None,:,None]; C=skullpush(C,S,np.broadcast_to(.02+.05*t[None],C.shape[:2]).copy()*(t>0)); C[:,0]=P
    undercoat(p,'#2e180c',line); return curves('curls',C,.0075,hairmat('thair','#4a2612',.34,.35),p.root)
# ---------- LITE: sculpted locks instead of strands (a few hundred fat tubes, no curves)
def locks(name,C,rad,m,par,col,ns=8,var=.22,seed=0,flat=.55,root=.10):
    """C: n x k x 3 centre lines -> one mesh of tapered tubes with per-lock shade"""
    n,k=C.shape[:2]; t=np.gradient(C,axis=1); t/=np.maximum(np.linalg.norm(t,axis=2,keepdims=True),1e-9); o=C-np.array([0,.14,.34]); o/=np.linalg.norm(o,axis=2,keepdims=True); a=np.cross(t,o); a/=np.maximum(np.linalg.norm(a,axis=2,keepdims=True),1e-6); b=np.cross(a,t)
    u=np.linspace(0,1,k); r=np.broadcast_to(rad,(n,))[:,None]*(np.clip(np.sin(np.pi*(root+(.94-root)*u)),0,1)**.6)[None]; w=np.linspace(0,2*np.pi,ns,endpoint=False)
    V=C[:,:,None]+(a[:,:,None]*np.cos(w)[None,None,:,None]+b[:,:,None]*np.sin(w)[None,None,:,None]*flat)*r[:,:,None,None]
    i=(np.arange(n)[:,None,None]*k+np.arange(k-1)[None,:,None])*ns; j=np.arange(ns)[None,None]; F=np.stack([i+j,i+(j+1)%ns,i+ns+(j+1)%ns,i+ns+j],-1).reshape(-1,4)
    rg=np.random.default_rng(seed); s=(1+var*(rg.random(n)*2-1))[:,None,None]*(.80+.25*np.sin(w))[None,None]; c=np.broadcast_to(srgb(col),(n,k,ns,3))*np.broadcast_to(s,(n,k,ns))[...,None]
    return mesh(name,V.reshape(-1,3),F,m,par,np.clip(c,0,1).reshape(-1,3))
def lite_grandma(p,seed=1):
    S=p.S; rg=np.random.default_rng(seed); k=16; t=np.linspace(0,1,k); B=np.array([0,.62,1.36]); line=([-1,-.72,-.55,-.2,.05,.3,.6,1.3],[1.02,.92,.60,.16,.02,-.30,-.55,-.7]); m=mat('ghair',rough=.42,vcol=True,Sheen_Weight=.3); n=900
    P,N=scalp(S,n,rg,line); z0=np.interp(P[:,1],*line); far=P[:,2]>z0+.22; P,N=P[far],N[far]
    q=np.linspace(-1.02,1.02,150); a_=q*2.3; R0=np.stack([np.sin(a_)*1.2,-np.cos(a_)*1.2+.14,np.zeros(150)],-1)
    for _ in range(6): R0[:,2]=np.interp(R0[:,1],*line)+.01*np.sin(q*60); R0,Nr=project(R0,S['sdf'],0,3)
    P=np.concatenate([R0,P]); N=np.concatenate([Nr,N]); n=len(P); h=rg.random(n); h[:150]*=.4; end=B+np.stack([P[:,0]*.16,(P[:,1]-.3)*.12,rg.random(n)*.05-.12],-1); mid=(P+end)/2+N*(.16+.08*h)[:,None]; C=(1-t)[None,:,None]**2*P[:,None]+2*(t*(1-t))[None,:,None]*mid[:,None]+(t**2)[None,:,None]*end[:,None]
    C=skullpush(C,S,(-.012+.12*np.sin(np.pi*np.clip(t*1.1,0,1))[None]**.7*(.6+.4*h[:,None]))); locks('locks',C,.050+.022*rg.random(n),m,p.root,'#cfc8c0',seed=2,root=.02)
    nb=110; a0=rg.random(nb)*2*np.pi; lat=np.linspace(-1.3,1.3,nb); an=a0[:,None]+t[None]*2.6; la=lat[:,None]*.75+.25*np.sin(an+lat[:,None]*2); r=.40; b=np.stack([np.cos(an)*np.cos(la)*r,np.sin(an)*np.cos(la)*r*.95,np.sin(la)*r*.86],-1)+B+np.array([0,.02,.20]); locks('bunlocks',b,.062,m,p.root,'#cfc8c0',seed=3)
    u,v=np.meshgrid(np.linspace(0,np.pi,20),np.linspace(0,2*np.pi,32,endpoint=False),indexing='ij'); V=np.stack([np.sin(u)*np.cos(v)*.38,np.sin(u)*np.sin(v)*.36,np.cos(u)*.33],-1).reshape(-1,3)+B+np.array([0,.02,.2]); i=np.arange(19)[:,None]*32; j=np.arange(32)[None]; mesh('buncore',V,np.stack([i+j,i+j+32,i+(j+1)%32+32,i+(j+1)%32],-1).reshape(-1,4),mat('cap','#a59d95',.6),p.root)
    undercoat(p,'#aaa29a',([-1,-.72,-.55,-.2,.05,.3,.6,1.3],[1.05,.96,.66,.22,.06,-.26,-.5,-.65]))
def lite_tommy(p,seed=2):
    S=p.S; rg=np.random.default_rng(seed); k=20; t=np.linspace(0,1,k); line=([-1,-.72,-.5,-.2,.05,.3,.6,1.3],[.86,.72,.42,.16,.10,-.35,-.55,-.7]); P,N=scalp(S,420,rg,line); n=len(P); L=(.34+.22*rg.random(n))*np.where(P[:,2]>.55,1.2,np.where(P[:,2]<.1,.5,.9))
    d=N*.75+np.array([0,-.30,.28])+rg.normal(size=(n,3))*.30; d/=np.linalg.norm(d,axis=1,keepdims=True); a=np.cross(d,[0,0,1.]); a/=np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1e-3); b=np.cross(d,a); ax=P[:,None]+d[:,None]*(L[:,None]*t[None])[...,None]; ax[...,2]-=.22*t[None]**2*L[:,None]
    ra=.075*ss(0,.4,t)[None]; an=rg.random(n)[:,None]*6.28+(rg.choice([-1,1],n)*(6+3*rg.random(n)))[:,None]*t[None]; C=ax+a[:,None]*(np.cos(an)*ra)[...,None]+b[:,None]*(np.sin(an)*ra)[...,None]; C=skullpush(C,S,np.broadcast_to(.02+.05*t[None],C.shape[:2]).copy())
    undercoat(p,'#2e180c',line); locks('curls',C,.058+.02*rg.random(n),mat('thair',rough=.36,vcol=True),p.root,'#4a2612',var=.35,seed=5,flat=.8)
