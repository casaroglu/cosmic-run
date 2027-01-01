import sys;from geo import *
src=open('../../waterloo/work/worlds.py').read();a=src.index('def fbm(');b=src.index('def fld():');exec(src[a:b].replace('pts(curve(P),S,q)','pts(P,S,q)'))
def curve(P,m=14):
    P=np.array([P[0]]+list(P)+[P[-1]],float);o=[]
    for i in range(1,len(P)-2):
        for t in np.linspace(0,1,m,endpoint=False):
            a,b,c,d=P[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(P[-2]);return np.array(o)
DNI=[(30.6,52.1),(30.75,51.3),(30.55,50.45),(31.45,49.8),(32.1,49.45),(33.0,49.15),(33.75,48.85),(34.6,48.52),(35.05,48.47),(35.12,48.1),(35.08,47.85),(35.16,47.59)]+RIVER[1:-2]
DON=[(36.9,50.3),(36.75,49.85),(36.6,49.55),(37.0,49.3),(37.35,49.1),(37.75,49.02),(38.1,48.93),(38.5,48.95),(39.0,48.80),(39.4,48.65),(40.2,48.35),(41.0,47.6)]
OSK=[(37.85,50.25),(37.70,49.95),(37.62,49.70),(37.65,49.45),(37.50,49.17)]
HELD=(196,84,74);PRE=(214,150,138)
def country(name,S,cx,cz,near):
    n=4096;X,Z=grid(n,S);X=X+cx;Z=Z+cz;C=polys();q=lambda P:[(x-cx,z-cz) for x,z in (g(*p) for p in P)]
    land=np.zeros((n,n),np.float32);bd=np.zeros_like(land)
    for k,R in C.items():
        for a in R:
            if a[:,0].max()<-5 or a[:,0].min()>80 or a[:,1].max()<25 or a[:,1].min()>75: continue
            a=np.clip(a,[-30,10],[95,80]);poly(land,q(a),S);cv2.polylines(bd,[pts(q(a),S,n)],True,1.,max(1,int(1.6*n/4096)),cv2.LINE_AA,4)
    u,h,o=[m.astype(np.float32)/255 for m in masks(n,S,cx,cz)];h=o.copy() if name=='ua0' else h;land=np.maximum(land,u);di=dist(land>.5,S);do=dist(land<=.5,S);f=fbm(n,18 if not near else 9,8,11);g_=fbm(n,46,6,12);rr=1-abs(2*fbm(n,34,7,7)-1)
    ht=(1.2+3.2*f*rr) if near else (1.5+7*f*rr)*3.;lat=Z/KZ+LA
    for L,a,w in(([(19,49.3),(22,49),(24.5,47.8),(26,46.3),(25.3,45.5),(23,45.4)],60,95),([(38,44),(42,43.2),(46,42.3)],90,80),([(33.8,44.5),(35,44.8)],24,20)):
        if not near: ht+=a*np.exp(-(ldist(np.array(q(L)),S,n)/w)**2)*(.35+rr*f*1.5)
    ht*=ss(0,40 if not near else 14,di)
    if near: t=fields(n,S,7.5,3);t=mix(t,col(150,150,92),np.full((n,n),.40,np.float32))
    else: t=mix(col(132,144,86)[None,None],col(168,162,104),ss(.35,.65,g_));t=mix(t,col(84,108,64),ss(.50,.60,f)*ss(48.6,50.5,lat)*.85);t=mix(t,col(228,228,222),ss(26,60,ht)*.55)
    t*=(1+.26*(fbm(n,90,5,31)-.5))[...,None]
    r=np.zeros((n,n),np.float32);w=S/900*(1.5 if near else 1.1)
    line(r,curve([(x-cx,z-cz) for x,z in (g(*p) for p in DNI)]),S,w*2.0);[line(r,curve(q(L)),S,w*.8) for L in(DON,OSK)];t=mix(t,col(58,118,146),np.clip(r,0,1)*.9)
    # territory: hatch for the part held since before 2022
    ha=.5+.5*np.sin((X+Z)*2*np.pi/(S/90 if not near else 7));t=mix(t,col(*HELD),h*(1-o)*.52);t=mix(t,col(*PRE),o*(.42+.22*ha))
    grey=t.mean(2,keepdims=True);t=np.where(u[...,None]>.5,t*1.05,(t*.45+grey*.55)*np.array([.66,.62,.58],np.float32))
    e=cv2.GaussianBlur((cv2.morphologyEx((u>.5).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))).astype(np.float32),(0,0),1.0 if near else .8);t=mix(t,col(196,196,190),np.clip(bd,0,1)*.35);t=mix(t,col(250,240,206),np.clip(e*1.6,0,1)*.9)
    if near:
        T=Town(np.ascontiguousarray(t.astype(np.float32)),S);rng=np.random.default_rng(7)
        for k,(lo,la) in PL.items():
            x,z=g(lo,la);x-=cx;z-=cz;b={'Zaporizhzhia':(120,4.6),'Dnipro':(170,5.4),'Donetsk':(150,5.2),'Kharkiv':(200,6)}.get(k,(20,1.5))
            if max(abs(x),abs(z))<S/2-12:
                for _ in range(b[0]): T.box(rng.normal(x,b[1]),rng.normal(z,b[1]),rng.uniform(.7,1.2),rng.uniform(.5,.8),float(rng.uniform(-30,30)),rng.uniform(.4,.9),[(176,112,86),(186,176,160),(150,140,130)][rng.integers(3)])
        t=T.t;ht=ht+cv2.GaussianBlur(T.H,(0,0),1.)
    t*=shade(ht,S,1.3 if not near else 1.5,.5)[...,None]
    sea=mix(col(52,112,132)[None,None],col(20,52,82),ss(0,120,do));sea*=(1+.08*(fbm(n,90,4,9)-.5))[...,None];sea+=(np.exp(-(do/(S/900))**2)*36)[...,None]
    save(name,cv2.resize(ht*land,(2048,2048),interpolation=cv2.INTER_AREA),mix(sea,t,np.clip(land,0,1)))
def ua(): country('ua',3600.,0,0,False)
def ua0(): country('ua0',3600.,0,0,False)
def east(): country('east',900.,*EASTC,True)
EASTC=(120.,-20.)
def zone():
    """a few hundred metres of steppe inside the kill zone: craters, a shredded tree line, a track. Imagined place. metres"""
    n,S=4096,700.;X,Z=grid(n,S);rng=np.random.default_rng(12);f=fbm(n,5,8,21);h=6+(f-.5)*10
    t=mix(col(134,126,82)[None,None],col(112,104,72),ss(.35,.65,fbm(n,12,7,5)));t=mix(t,col(150,142,88),ss(.52,.64,fbm(n,30,6,8))*.6);t=np.ascontiguousarray((t*(1+.30*(fbm(n,120,5,12)-.5))[...,None]).astype(np.float32));t*=(1+.05*np.sin((X*.35+Z)*2*np.pi/6.5))[...,None]
    for dx in(-2.4,2.4):
        k=np.zeros((n,n),np.float32);line(k,curve([(-350,-60+dx),(-150,-20+dx),(20,30+dx),(180,40+dx),(350,90+dx)]),S,1.6);t=mix(t,col(84,70,50),k*.8)
    H=np.zeros((n,n),np.float32)
    for _ in range(420):
        x,z=rng.uniform(-345,345),rng.uniform(-345,345);r=rng.uniform(1.6,5.2);d=np.array(((x/S+.5)*n,(z/S+.5)*n));k=int(r*2.2/S*n)+2;i0,j0=int(d[0])-k,int(d[1])-k
        if i0<0 or j0<0 or i0+2*k>=n or j0+2*k>=n: continue
        yy,xx=np.mgrid[j0:j0+2*k,i0:i0+2*k];rr=np.hypot(xx-d[0],yy-d[1])*S/n/r;nz=1+.25*(f[j0:j0+2*k,i0:i0+2*k]*20%1-.5)
        H[j0:j0+2*k,i0:i0+2*k]+=r*(-.40*np.exp(-(rr/.7)**2)+.20*np.exp(-((rr-1.05)/.25)**2));m=np.exp(-(rr*nz/1.15)**4);t[j0:j0+2*k,i0:i0+2*k]=mix(t[j0:j0+2*k,i0:i0+2*k],col(74,60,44),(m*.85).astype(np.float32))
    T=Town(t,S)
    for row,a in((118,1.),(-190,1.)):
        for x in np.arange(-345,345,5.5):
            if rng.random()<.62:
                z=row+12*np.sin(x/90)+rng.normal(0,2.5)
                if rng.random()<.45: T.tree(x,z,rng.uniform(1.6,3.0),1.5)
                else: T.box(x,z,.7,.7,0,rng.uniform(3,7),(70,58,46))
    h=h+cv2.GaussianBlur(H,(0,0),1.5);HH=h+cv2.GaussianBlur(T.H,(0,0),.8);save('zone',cv2.resize(HH,(2048,2048),interpolation=cv2.INTER_AREA),T.t*shade(h,S,1.5,.45)[...,None])
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
