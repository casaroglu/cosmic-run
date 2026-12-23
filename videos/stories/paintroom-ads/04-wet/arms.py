"""Shoulder-elbow-wrist arms, rebuilt every frame so they always join the body. exec'd by anim.py after story.py"""
NR,NS=72,30; _an=np.linspace(0,2*np.pi,NS+1)
def arm_new(n,m,ru,rv):
    i=np.arange(NR-1)[:,None]*(NS+1); j=np.arange(NS)[None]; F=np.stack([i+j,i+j+1,i+NS+1+j+1,i+NS+1+j],-1).reshape(-1,4); V=np.stack([np.cos(_an)[None].repeat(NR,0),np.sin(_an)[None].repeat(NR,0),np.linspace(0,1,NR)[:,None].repeat(NS+1,1)],-1).reshape(-1,3)
    o=mesh(n,V,F,m,None); uv=np.stack([np.tile(_an/(2*np.pi)*ru,NR),np.repeat(np.linspace(0,1,NR)*rv,NS+1)],-1); L=o.data.uv_layers.new(name='UVMap'); L.data.foreach_set('uv',uv[F.ravel()].astype(np.float32).ravel()); o.hide_render=True; return o
def arm_ik(S,W,pole,L1=1.75,L2=1.55):
    S,W=np.array(S,float),np.array(W,float); d=W-S; D_=np.linalg.norm(d); k=max(1,D_/(L1+L2)*1.02); L1*=k; L2*=k; u=d/D_; a=(L1*L1-L2*L2+D_*D_)/(2*D_); h=math.sqrt(max(0,L1*L1-a*a)); p=np.array(pole,float); p-=u*(p@u); p/=np.linalg.norm(p); return S+u*a+p*h
def arm_set(o,S,E,W,dirW=None,r=(.10,.54,.54,.47,.40,.29),B=None):
    S,E,W=(np.array(q,float) for q in(S,E,W)); I_=np.array(((tb if o.name[4]=='b' else gb).matrix_basis@Vector((0,.28,-2.75)))); K=[S*.35+I_*.65,S,S*.5+E*.5,E]; K+=[E*.45+(W+dirW*.55)*.55,W+dirW*.40,W] if dirW is not None else [E*.5+W*.5,W]
    P=spline(K,400); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); s/=s[-1]; t=np.linspace(0,1,NR); P=np.stack([np.interp(t,s,P[:,i]) for i in range(3)],-1)
    for _ in range(14): P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; n=np.cross(T[0],(0,1,.2)); n/=np.linalg.norm(n); N=[n]
    for q in T[1:]: n=n-q*(n@q); n/=np.linalg.norm(n); N.append(n)
    N=np.array(N); B=np.cross(T,N); R_=np.interp(t,[0,.17,.30,.55,.84,1],r); c=np.clip((t-.945)/.055,0,1); R_=R_+.075*np.sin(np.pi*np.clip(c*1.05,0,1))**.6*(c>0); R_[-1]=r[-1]*.80
    w=1+.030*np.sin(t[:,None]*46+2*np.cos(_an)[None])*np.exp(-((t[:,None]-.60)/.13)**2)+.018*np.sin(t[:,None]*70+_an[None]*2)*np.exp(-((t[:,None]-.86)/.07)**2)
    V=P[:,None]+(R_[:,None]*w)[...,None]*(np.cos(_an)[None,:,None]*N[:,None]+np.sin(_an)[None,:,None]*B[:,None]); setv(o,V.reshape(-1,3)); o.data.update(); o.hide_render=False
def shoulder(B,sd,x=1.24,y=.28,z=-2.42): return np.array(B.matrix_basis@Vector((sd*x,y,z)))
WL=Vector((.33,.41,-.70)); D0=Vector((.18,.14,-.55)).normalized()
def nosleeve(o):
    for q in o.children:
        if q.name.split('.')[0]=='tube': q.hide_render=True
def hand_arm(A,H,S,W,pole,mir=False,twist=0,**k):   # fist H turned so that its forearm points at the elbow
    E=arm_ik(S,W,pole,**k); f=(Vector(E)-Vector(W)).normalized(); sx=-1 if mir else 1; d=Vector((sx*D0.x,D0.y,D0.z)); R=(MX.Rotation(twist,3,f)@d.rotation_difference(f).to_matrix()); H.rotation_mode='XYZ'; H.rotation_euler=R.to_euler(); H.scale=(sx,1,1); vis(H,True); nosleeve(H)
    H.location=Vector(W)-R@Vector((sx*WL.x,WL.y,WL.z)); arm_set(A,S,E,W,np.array(f)); return R,E
def tab_arm(A,sd,S,pole,**k):   # hand sd is glued to the tablet
    bpy.context.view_layer.update(); M=TB.matrix_world; W=np.array(M@Vector((sd*1.15,.10,-1.0))); f=np.array((M.to_3x3()@Vector((sd*.18,-.05,-.55))).normalized())
    for o in TSF[sd]+TSB[sd]: o.hide_render=True
    E=arm_ik(S,W,pole,**k); arm_set(A,S,E,W,f); return E
ARM={n:arm_new('arm_'+n,m,*u) for n,m,u in(('bL',hood,(2,3)),('bR',hood,(2,3)),('gL',card,(3,4)),('gR',card,(3,4)))}
FG2=mkfist('fg2',g.skin,g.base*np.array([.98,.80,.76]),card,True); ALL+=[FG2]
