"""Procedural human head. Fixed topology: confocal-ellipse grid whose slit IS the mouth. Units: 1 = 10 cm, face looks -Y, +X = screen right."""
import numpy as np
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def ell(p,c,r):
    q=(p-np.array(c))/np.array(r); k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/np.array(r),axis=-1); return k0*(k0-1)/np.maximum(k1,1e-6)
def sph(p,c,r): return np.linalg.norm(p-np.array(c),axis=-1)-r
def cap(p,a,b,r1,r2):
    a=np.array(a,float); b=np.array(b,float); ba=b-a; h=np.clip(((p-a)@ba)/(ba@ba),0,1); return np.linalg.norm(p-a-h[...,None]*ba,axis=-1)-(r1+(r2-r1)*h)
def vnoise(p,f,seed=0):
    q=p*f+seed*17.3; i=np.floor(q).astype(np.int64); w=q-i; w=w*w*(3-2*w); r=0
    for dx in (0,1):
        for dy in (0,1):
            for dz in (0,1):
                h=(i[...,0]+dx)*374761393+(i[...,1]+dy)*668265263+(i[...,2]+dz)*2147483647; h=(h^(h>>13))*1274126177&0x7fffffff; h=((h^(h>>16))&0xffff)/65535.
                r=r+h*(w[...,0] if dx else 1-w[...,0])*(w[...,1] if dy else 1-w[...,1])*(w[...,2] if dz else 1-w[...,2])
    return r*2-1
def G(p,c,r):
    d=(p-np.array(c))/np.array(r); return np.exp(-(d**2).sum(-1))
def polyfield(p,pts,w):
    """distance in front projection to a polyline -> gaussian groove"""
    q=p[:,[0,2]]; d=np.full(len(p),9.); s=np.zeros(len(p)); pts=np.array(pts,float); n=len(pts)-1
    for i in range(n):
        a,b=pts[i],pts[i+1]; ba=b-a; h=np.clip(((q-a)@ba)/(ba@ba),0,1); e=np.linalg.norm(q-a-h[:,None]*ba,axis=1); m=e<d; d[m]=e[m]; s[m]=(i+h[m])/n
    return np.exp(-(d/w)**2)*np.clip(np.sin(np.pi*np.clip(s,.02,.98))*1.6,0,1)

class Head:
    def __init__(s,S,nr=230,nphi=440):
        s.S=S; a=S['mouth_w']; NI=16
        rho=np.concatenate([np.linspace(0,1.45,int(nr*.75))**1.0, np.linspace(1.45,np.pi,nr-int(nr*.75)+1)[1:]])
        rho[1:40]*=np.linspace(.55,1,39)
        phi=np.linspace(0,2*np.pi,nphi,endpoint=False)
        mu=np.arcsinh(rho/a); MU,PH=np.meshgrid(mu,phi,indexing='ij')
        U=a*np.cosh(MU)*np.cos(PH); V=a*np.sinh(MU)*np.sin(PH)
        V=V+S.get('mouth_curve',0)*(U/a)**2*np.exp(-(rho[:,None]/.25)**2)
        R=np.hypot(U,V); k=np.minimum(1,np.pi/np.maximum(R,1e-9)); sc=np.where(R>1.45,(1.45+(R-1.45)*(np.pi-1.45)/max(1e-6,(np.pi-1.45))),R); R2=np.minimum(sc,np.pi)
        dirn=np.stack([np.sin(R2)*U/np.maximum(R,1e-9),-np.cos(R2),np.sin(R2)*V/np.maximum(R,1e-9)],-1)
        C=np.array(S['centre']); m=np.array(S['mouth'])-C; t=np.arctan2(m[2],-m[1]); ct,st=np.cos(t),np.sin(t)
        d=dirn.copy(); d[...,1]=dirn[...,1]*ct+dirn[...,2]*st; d[...,2]=-dirn[...,1]*st+dirn[...,2]*ct
        D=d.reshape(-1,3); T=np.full(len(D),2.6)
        for _ in range(90): T-=S['sdf'](C+D*T[:,None])*.8
        P=C+D*T[:,None]; s.nr,s.nphi=len(rho),nphi; s.MU=MU.ravel(); s.PH=PH.ravel(); s.R=np.minimum(R,np.pi).ravel(); s.rho=np.repeat(rho,nphi)
        grid=P.reshape(s.nr,nphi,3); grid[-1]=grid[-1].mean(0)
        # relax tangentially (evens out stretched nose/ear areas), keep lips
        for _ in range(S.get('relax',10)):
            L=(np.roll(grid,1,1)+np.roll(grid,-1,1)); L=L.copy(); L[1:-1]+=grid[2:]+grid[:-2]; L[1:-1]/=4; w=ss(.2,.4,rho)[:,None,None]; g2=grid.copy(); g2[1:-1]=grid[1:-1]+(L[1:-1]-grid[1:-1])*.5*w[1:-1]; q=g2.reshape(-1,3)
            e=.004; f=S['sdf'](q); n=np.stack([S['sdf'](q+np.eye(3)[i]*e)-f for i in range(3)],-1)/e; q=q-f[:,None]*n/np.maximum((n**2).sum(-1,keepdims=True),.3); grid=q.reshape(s.nr,nphi,3)
        P=grid.reshape(-1,3)
        N=s.normals(P)
        # lips: a plump roll around the slit
        up=np.sin(s.PH)>=0; x=np.cos(s.PH); wl=S['lip']; lw=np.where(up,wl[0],wl[1])*np.maximum(np.abs(np.sin(s.PH)),1e-3)**.55; r=np.where(s.rho<1.4,np.abs(P[:,2]-np.array(S['mouth'])[2]),9)
        q=np.clip(s.rho/np.maximum(lw,.012),0,1.0); roll=np.sin(np.pi*np.clip(q,0,1)**.8)*np.sqrt(np.maximum(np.abs(np.sin(s.PH)),0))
        s.lipmask=(1-ss(.75,1.08,s.rho/np.maximum(lw,.012)))*ss(0,.35,np.abs(np.sin(s.PH)))
        cup=np.where(up,1-.35*np.exp(-(x/.16)**2),1+.12*np.exp(-(x/.5)**2))
        P=P+np.array([0,-1,0])*(roll*S['lip_out']*cup)[:,None]; P[:,1]+=np.exp(-(s.rho/.018)**2)*.035*np.abs(np.sin(s.PH))**.3
        # wrinkles and bespoke sculpting
        N=s.normals(P)
        if 'detail' in S: P=P+N*S['detail'](P,s)[:,None]
        # mouth bag
        g=P.reshape(s.nr,nphi,3); first=g[0]; bag=[]
        for i in range(NI,0,-1):
            f=i/NI; c=first.mean(0); b=first.copy(); b[:,0]=c[0]+(first[:,0]-c[0])*(1-.12*f); b[:,1]+=.62*f; b[:,2]+=np.sin(phi)*.22*np.sin(np.pi*min(1,f*1.1)/1.1)*0; bag.append(b)
        s.ni=NI; s.P0=np.concatenate([np.array(bag).reshape(-1,3),P]); s.PHa=np.concatenate([np.tile(phi,NI),s.PH]); s.bagf=np.concatenate([np.repeat(np.arange(NI,0,-1)/NI,nphi),np.zeros(len(P))]); s.rhoa=np.concatenate([np.zeros(NI*nphi),s.rho]); s.lipm=np.concatenate([np.zeros(NI*nphi),s.lipmask])
        n=nphi; rows=s.nr+NI; i=np.arange(rows-1)[:,None]*n; j=np.arange(n)[None]; j2=(j+1)%n; s.F=np.stack([i+j,i+j2,i+n+j2,i+n+j],-1).reshape(-1,4)
        s.N0=s.normals(P); s.N0=np.concatenate([np.zeros((NI*nphi,3)),s.N0])
    def normals(s,P):
        g=P.reshape(-1,s.nphi,3); a=np.roll(g,-1,1)-np.roll(g,1,1); b=np.gradient(g,axis=0); n=np.cross(a,b).reshape(-1,3); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); s_=np.sign((n*(P-np.array(s.S['centre']))).sum(1).mean()); return n*s_

def deform(P,S,e,low=None,N=None):
    """FACS-like controls; pure function of rest position, so brows, lashes, glasses pads can ride the skin."""
    g=lambda k:e.get(k,0.); M=np.array(S['mouth']); w=S['mw']; Q=np.zeros_like(P); X=P[:,0]; Z=P[:,2]; Y=P[:,1]; front=ss(.25,-.35,Y); Ex,Ey,Ez=S['eye']
    if low is None: low=ss(.03,-.10,Z-M[2])
    # jaw: rotate lower face around hinge
    jaw=g('jaw')
    if jaw:
        W=low*ss(.55,-.1,Y)*ss(1.05,.35,np.abs(X))*ss(-1.75,-1.2,Z)
        W=np.maximum(W,0); an=jaw*.42; hy,hz=.25,-.25; dy,dz=Y-hy,Z-hz; c,s_=np.cos(an*W),np.sin(an*W)
        Q[:,1]+=dy*c-dz*s_-dy; Q[:,2]+=dy*s_+dz*c-dz; Q[:,0]-=X*W*jaw*.10
    ndz=Z-M[2]
    for sd,sn in ((-1,'L'),(1,'R')):
        c=(sd*w,M[1]+.12,M[2]); corner=G(P,c,(.24,.5,.20)); side=ss(-.05,.12,sd*X)
        sm=g('smile')+g('smile'+sn); sa=g('sad')+g('sad'+sn); st=g('stretch'); pu=g('pucker')
        Q[:,0]+=sd*corner*(sm*.13+sa*.03+st*.13-pu*.20); Q[:,2]+=corner*(sm*.125-sa*.13-st*.05-jaw*.24*(1-min(1,sm))); Q[:,1]+=corner*(sm*.09+st*.08-pu*.06)
        ck=G(P,(sd*.46,-.66,-.20),(.24,.45,.19)); Q[:,2]+=ck*(sm*.10+g('squint')*.05)*1; Q[:,1]-=ck*sm*.085; Q[:,0]+=sd*ck*sm*.05
        fold=np.exp(-((sd*X-(.30+.25*(-.30-Z)))/.045)**2)*ss(-.72,-.55,Z)*ss(-.18,-.32,Z)*front; Q[:,1]+=fold*(sm*.05+sa*.03+st*.03)
        # brows
        bi=G(P,(sd*.15,Ey-.1,Ez+.34),(.17,.4,.22)); bo=G(P,(sd*.50,Ey,Ez+.33),(.22,.5,.22)); b_=G(P,(sd*.32,Ey,Ez+.33),(.36,.5,.22))
        Q[:,2]+=bi*(g('browIn')*.17-g('furrow')*.10)+bo*(g('browOut')*.15-g('browIn')*.045)-b_*g('furrow')*.03; Q[:,0]-=sd*bi*g('furrow')*.07; Q[:,1]-=bi*g('furrow')*.04
        Q[:,2]+=G(P,(sd*Ex,Ey,Ez-.30),(.26,.4,.10))*g('squint')*.05
    if g('lipUp'): Q[:,2]+=G(P,(0,M[1],M[2]+.05),(w*1.0,.4,.13))*(1-low)*g('lipUp')*.085
    if g('lipDn'): Q[:,2]-=G(P,(0,M[1],M[2]-.05),(w*.75,.4,.12))*low*g('lipDn')*.09
    if g('pucker'): Q[:,1]-=G(P,(0,M[1],M[2]),(.2,.4,.17))*g('pucker')*.13
    if g('press'): m=G(P,(0,M[1],M[2]),(w*1.2,.4,.09)); Q[:,1]+=m*g('press')*.05; Q[:,2]-=ndz*m*g('press')*.35
    if g('chin'): c=G(P,(0,M[1]+.05,M[2]-.27),(.2,.4,.13)); Q[:,2]+=c*g('chin')*.07; Q[:,1]-=c*g('chin')*.05; Q[:,1]+=c*g('chin')*.012*np.sin(X*70)*np.sin(Z*64)
    if g('sneer'): Q[:,2]+=(G(P,(-.17,-1.,-.2),(.12,.3,.14))+G(P,(.17,-1.,-.2),(.12,.3,.14)))*g('sneer')*.06
    fh=G(P,(0,Ey-.05,Ez+.62),(.52,.7,.24)); br=np.clip(max(g('browIn'),g('browOut')),0,1.5)
    if br: Q[:,1]+=fh*br*.020*np.sin((Z+.06*np.cos(X*4)+.02*X)*50)*S.get('wrinkle',1)
    if g('furrow') or g('browIn'): Q[:,1]+=(np.exp(-((np.abs(X)-.055)/.022)**2)*G(P,(0,Ey-.1,Ez+.28),(.2,.5,.16)))*(g('furrow')+.4*g('browIn'))*.04
    return P+Q

# ------------------------------------------------ two people
def grandma():
    E=(.375,-.60,.10)
    def sdf(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0])
        d=ell(q,(0,.16,.36),(.90,1.02,.92)); d=smin(d,ell(q,(0,-.12,-.38),(.70,.74,.80)),.22)
        d=smin(d,sph(q,(.45,-.50,-.27),.29),.16); d=smin(d,ell(q,(0,-.64,-.94),(.30,.19,.19)),.30); d=smin(d,ell(q,(.42,-.32,-.76),(.22,.30,.22)),.20)
        d=smin(d,ell(q,(0,-.70,-.60),(.34,.30,.26)),.14); d=smin(d,cap(q,(.10,-.80,.40),(.55,-.62,.40),.10,.09),.13)
        d=smax(d,-ell(q,(E[0],-.97,E[2]-.01),(.24,.22,.19)),.10); d=smin(d,ell(q,(E[0],E[1],E[2]),(.250,.236,.236)),.07)
        d=smin(d,cap(q,(0,-.80,.22),(0,-1.12,-.20),.075,.12),.10); d=smin(d,ell(q,(0,-1.16,-.25),(.175,.17,.155)),.08); d=smin(d,ell(q,(.150,-1.02,-.275),(.095,.13,.09)),.06)
        d=smax(d,-ell(q,(.075,-1.13,-.40),(.045,.06,.05)),.03)
        return d
    S=dict(sdf=sdf,centre=(0,-.05,-.12),mouth=(0,-1.0,-.64),mw=.27,mouth_w=.285,mouth_curve=.006,lip=(.062,.075),lip_out=.040,eye=E,R=.265,wrinkle=1.0)
    L=[]
    for sd in (-1,1):
        L+= [([(sd*.20,-.27),(sd*.33,-.42),(sd*.40,-.60),(sd*.41,-.74)],.036,.026),([(sd*.33,-.74),(sd*.36,-.88),(sd*.31,-1.0)],.030,.018),
             ([(sd*.14,-.13),(sd*.30,-.225),(sd*.48,-.20),(sd*.58,-.10)],.024,.030),([(sd*.20,-.22),(sd*.36,-.315),(sd*.52,-.27)],.020,.016),
             ([(sd*.66,.10),(sd*.80,.20)],.016,.022),([(sd*.67,.05),(sd*.83,.06)],.016,.022),([(sd*.65,0),(sd*.79,-.09)],.016,.020),
             ([(sd*.55,-.45),(sd*.58,-.62),(sd*.53,-.78)],.030,.010),([(sd*.055,.28),(sd*.06,.46)],.018,.018)]
    for i,x in enumerate(np.linspace(-.17,.17,7)): L+=[([(x*1.12,-.44),(x,-.565)],.012,.006)]
    for z in (.62,.74,.86): L+=[([(-.5,z-.05),(-.2,z+.02),(.05,z-.015),(.3,z+.02),(.52,z-.06)],.020,.015)]
    def detail(P,h):
        f=P[:,1]<-.1; o=np.zeros(len(P))
        for pts,w,dp in L: o[f]-=polyfield(P[f],pts,w)*dp
        o+=G(P,(-.36,-.8,-.14),(.2,.5,.07))*.018+G(P,(.36,-.8,-.14),(.2,.5,.07))*.018   # eye bags
        o+=G(P,(.50,-.72,-.47),(.035,.2,.035))*.045                                             # mole
        m=ss(.12,.3,h.rho); return o+(vnoise(P,9,1)*.006+vnoise(P,26,2)*.0025)*m
    S['detail']=detail; return S
def tommy():
    E=(.335,-.62,.06)
    def sdf(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0])
        d=ell(q,(0,.14,.34),(.86,.98,.92)); d=smin(d,ell(q,(0,-.16,-.40),(.58,.70,.84)),.24)
        d=smin(d,sph(q,(.36,-.52,-.24),.27),.20); d=smin(d,ell(q,(0,-.60,-1.02),(.27,.19,.20)),.30)
        d=smin(d,ell(q,(0,-.70,-.62),(.27,.27,.25)),.14); d=smin(d,cap(q,(.12,-.80,.36),(.46,-.66,.36),.07,.06),.12)
        d=smax(d,-ell(q,(E[0],-.96,E[2]),(.22,.21,.18)),.10); d=smin(d,ell(q,E,(.236,.224,.224)),.07)
        d=smin(d,cap(q,(0,-.78,.14),(0,-1.08,-.16),.055,.085),.09); d=smin(d,ell(q,(0,-1.13,-.17),(.115,.12,.105)),.07); d=smin(d,ell(q,(.10,-1.0,-.21),(.07,.10,.065)),.05)
        d=smax(d,-ell(q,(.052,-1.08,-.285),(.032,.05,.035)),.025)
        return d
    S=dict(sdf=sdf,centre=(0,-.05,-.12),mouth=(0,-.97,-.62),mw=.25,mouth_w=.265,mouth_curve=-.004,lip=(.072,.090),lip_out=.055,eye=E,R=.25,wrinkle=.35)
    S['detail']=lambda P,h:(vnoise(P,8,3)*.004-(polyfield(P,[(0,-.42),(0,-.54)],.03)*.012))*ss(.1,.3,h.rho)
    return S
def ear(scale,seed=0,nr=40,nt=110):
    """ear as a relief over an outline; local x = away from head, y = depth, z = up"""
    r=np.linspace(0,1,nr); t=np.linspace(0,2*np.pi,nt,endpoint=False); R,T=np.meshgrid(r,t,indexing='ij')
    ox=np.cos(T)*(.30+.05*np.sin(T)); oz=np.sin(T)*np.where(np.sin(T)>0,.42,.44)
    ox=np.where(np.sin(T)<-.4,ox*(1-.35*ss(-.4,-1,np.sin(T))),ox); out=ss(-.75,.1,np.cos(T))
    h=.085*np.exp(-((R-.90)/.085)**2)*ss(-.95,-.3,np.sin(T))*(.35+.65*out)
    h+=.060*np.exp(-((R-.56)/.11)**2)*ss(-.6,.3,np.cos(T))*ss(-1,-.2,np.sin(T))
    h-=.10*np.exp(-((R)/.36)**2); h+=.075*np.exp(-(((ox*R+.21)/.055)**2+((oz*R+.03)/.075)**2)); h+=.05*np.exp(-(((ox*R+.02)/.13)**2+((oz*R+.34)/.09)**2))
    F_=np.stack([ox*R,-h-.02*(1-R**6),oz*R],-1); B_=np.stack([ox*R,(.15*(1-R**3)),oz*R],-1)
    P=np.concatenate([F_.reshape(-1,3),B_[::-1][1:].reshape(-1,3)])*scale; rows=len(P)//nt; i=np.arange(rows-1)[:,None]*nt; j=np.arange(nt)[None]; j2=(j+1)%nt
    return P,np.stack([i+j,i+j2,i+nt+j2,i+nt+j],-1).reshape(-1,4),np.concatenate([R.ravel(),R[::-1][1:].ravel()])
