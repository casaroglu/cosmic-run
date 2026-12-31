import numpy as np,cv2,sys
from geo import *
def fbm(n,base,oc,seed,p=.5):
    r=np.random.default_rng(seed);o=np.zeros((n,n),np.float32);a=1;s=0
    for k in range(oc):
        m=int(base*2**k)
        if m>n: break
        o+=a*cv2.resize(r.random((m+3,m+3),dtype=np.float32),(n,n),interpolation=cv2.INTER_CUBIC);s+=a;a*=p
    return o/s
def grid(n,S):
    a=((np.arange(n)+.5)/n-.5)*S;return np.meshgrid(a.astype(np.float32),a.astype(np.float32))
def ss(a,b,x):
    x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def shade(h,S,k=1.,amb=.55):
    d=S/h.shape[0];gx=cv2.Sobel(h.astype(np.float32),cv2.CV_32F,1,0,scale=1/8)/d;gz=cv2.Sobel(h.astype(np.float32),cv2.CV_32F,0,1,scale=1/8)/d
    l=np.array([-.62,.62,.48]);l/=np.linalg.norm(l);return amb+(1-amb)*np.clip((-gx*k*l[0]+l[1]-gz*k*l[2])/np.sqrt(1+(gx*k)**2+(gz*k)**2),0,1)/l[1]
def mix(a,b,m): return a+(b-a)*m[...,None]
def col(*c): return np.array(c[::-1],np.float32)
def fc(*c): return tuple(map(float,c[::-1]))
def pts(P,S,n): return np.array([[(x/S+.5)*n*16,(z/S+.5)*n*16] for x,z in P],np.int32)
def line(m,P,S,w,v=1.): cv2.polylines(m,[pts(P,S,m.shape[0])],False,v,max(1,int(w/S*m.shape[0])),cv2.LINE_AA,4)
def poly(m,P,S,v=1.): cv2.fillPoly(m,[pts(P,S,m.shape[0])],v,cv2.LINE_AA,4)
def dist(m,S): return cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)*S/m.shape[0]
def ldist(P,S,n,q=1024):
    k=np.ones((q,q),np.uint8);cv2.polylines(k,[pts(curve(P),S,q)],False,0,1,cv2.LINE_8,4);return cv2.resize(cv2.distanceTransform(k,cv2.DIST_L2,5)*S/q,(n,n),interpolation=cv2.INTER_CUBIC)
def save(name,h,tex): np.save(name+'_h.npy',np.ascontiguousarray(h.astype(np.float32)));np.save(name+'_t.npy',np.clip(tex,0,255).astype(np.uint8))
def fields(n,S,cell,seed):
    """patchwork of rye, wheat, clover and fallow"""
    rng=np.random.default_rng(seed);k=int((S/cell)**2);q=np.ones((n,n),np.uint8);P=rng.integers(0,n,(k,2));q[P[:,1],P[:,0]]=0
    _,lab=cv2.distanceTransformWithLabels(q,cv2.DIST_L1,3,labelType=cv2.DIST_LABEL_PIXEL);C=np.array([col(*c) for c in((176,164,92),(150,152,82),(126,142,74),(106,130,66),(188,172,108),(140,128,84))],np.float32)
    pick=rng.integers(0,6,lab.max()+1);ang=rng.random(lab.max()+1).astype(np.float32)[lab]*3.14;X,Z=grid(n,S);t=C[pick][lab]
    e=(cv2.morphologyEx(lab.astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>0).astype(np.float32);t*=(1+.035*np.sin((X*np.cos(ang)+Z*np.sin(ang))*(2*np.pi/(cell*.05))))[...,None];return mix(t,col(92,108,58),cv2.GaussianBlur(e,(0,0),1)*.7)
class Town:
    """roofs, walls and trees painted into the texture and raised in the height map"""
    def __init__(s,t,S): s.t=t;s.S=S;s.n=t.shape[0];s.px=s.n/S;s.H=np.zeros((s.n,s.n),np.float32)
    def box(s,x,z,L,B,a,ht,roof=(172,92,64)):
        c=pts([(x,z)],s.S,s.n)[0]/16;an=np.radians(a);R=lambda o:(float(c[0]+(o[0]*np.cos(an)-o[1]*np.sin(an))*s.px),float(c[1]+(o[0]*np.sin(an)+o[1]*np.cos(an))*s.px));b=lambda o,w,q:cv2.boxPoints((R(o),(max(1.6,w*s.px),max(1.6,q*s.px)),float(a))).astype(np.int32)
        sh=cv2.boxPoints(((float(c[0]+ht*.8*s.px),float(c[1]-ht*.7*s.px)),(L*s.px,B*s.px),float(a))).astype(np.int32);cv2.fillPoly(s.t,[sh],fc(64,66,42),cv2.LINE_AA)
        cv2.fillPoly(s.t,[b((0,0),L,B)],tuple(float(v)*.74 for v in col(*roof)),cv2.LINE_AA);cv2.fillPoly(s.t,[b((0,B*.25),L,B*.5)],tuple(float(min(255,v*1.12)) for v in col(*roof)),cv2.LINE_AA);cv2.fillPoly(s.H,[b((0,0),L,B)],float(ht))
    def tree(s,x,z,r,k=1.7):
        for dx,dz,q,c0 in((r*.9,-r*.8,1,(52,64,34)),(0,0,1,(66,92,44)),(-r*.3,r*.3,.55,(108,134,66))): cv2.circle(s.t,tuple(map(int,pts([(x+dx,z+dz)],s.S,s.n)[0])),int(r*q*s.px*16),fc(*c0),-1,cv2.LINE_AA,4)
        for q,v in((1,.55),(.75,.85),(.45,1.)): cv2.circle(s.H,tuple(map(int,pts([(x,z)],s.S,s.n)[0])),int(r*q*s.px*16),float(r*k*v),-1,cv2.LINE_AA,4)
    def farm(s,x,z,w,d,a,u,wall=True):
        """walled courtyard; u: width of a wing"""
        an=np.radians(a);R=lambda p,q:(x+p*np.cos(an)-q*np.sin(an),z+p*np.sin(an)+q*np.cos(an))
        cv2.fillPoly(s.t,[pts([R(-w/2,-d/2),R(w/2,-d/2),R(w/2,d/2),R(-w/2,d/2)],s.S,s.n)],fc(192,176,140),cv2.LINE_AA,4)
        s.box(*R(0,d/2),w,u,a,u*.95);s.box(*R(-w/2,0),d*.92,u*.9,a+90,u*.8,(150,84,62));s.box(*R(w/2,-d*.12),d*.6,u*.9,a+90,u*.85,(182,104,74))
        if wall: s.box(*R(0,-d/2),w,u*.22,a,u*.45,(214,204,182))
def road(t,P,S,w):
    m=np.zeros(t.shape[:2],np.float32);line(m,curve(P),S,w);k=np.zeros_like(m);line(k,curve(P),S,w*1.7);return mix(mix(t,col(112,104,68),k*.55),col(212,196,154),m*.95)
def fld():
    n,S=4096,8.;X,Z=grid(n,S);f=fbm(n,6,8,11);dr,df=ldist(RIDGE,S,n),ldist(FR,S,n);c=curve(RIDGE);zr=np.interp(X[0],c[:,0],c[:,1])[None];north=Z>zr
    h=.022+.085*np.where(north,.62+.38*np.exp(-(dr/.45)**2),np.exp(-(dr/.33)**2))+.070*np.exp(-(df/.42)**2)*(1-north)+(f-.5)*.035;h-=.05*np.exp(-(ldist(LASNE,S,n)/.3)**2);h=np.maximum(h,.002)
    t=fields(n,S,.27,3);t*=(1+.22*(fbm(n,60,6,12)-.5))[...,None];mud=ss(.50,.62,fbm(n,14,7,31))*np.exp(-((Z-.15)/.7)**2)*np.exp(-(X/1.9)**2);t=mix(t,col(116,96,64),mud*.75)
    t=road(t,RIDGE,S,.022);t=road(t,NIV,S,.030);t=road(t,BRUX,S,.042);t=road(t,LASNE,S,.020);T=Town(t,S);rng=np.random.default_rng(5)
    T.farm(*LHS,.13,.12,4,.040);T.farm(*HOU,.17,.18,-8,.050);T.box(HOU[0]+.02,HOU[1]+.01,.06,.045,0,.075,(160,166,170));T.farm(*PAP,.12,.11,15,.038);T.farm(*MSJ,.12,.11,0,.038);T.box(*BA,.07,.045,8,.045);T.box(BA[0]+.09,BA[1]-.05,.06,.04,80,.035)
    for (x,z),sx,k in((PLA,.20,95),((-.32,1.95),.16,40),((-2.35,.95),.2,50),((1.95,.62),.13,26)):
        for _ in range(k): T.box(rng.normal(x,sx),rng.normal(z,sx*.75),rng.uniform(.04,.07),rng.uniform(.03,.042),float(rng.uniform(-25,25)),rng.uniform(.022,.034),[(176,98,66),(186,112,80),(150,88,64)][rng.integers(3)])
    T.box(PLA[0],PLA[1]+.03,.10,.05,0,.07,(150,156,162));T.box(PLA[0]-.06,PLA[1]+.03,.035,.035,0,.13,(120,128,136))
    def wood(cx,cz,sx,sz,k):
        for _ in range(k):
            a,q=rng.uniform(0,6.28),rng.random()**.5;x,z=cx+sx*q*np.cos(a),cz+sz*q*np.sin(a)
            if abs(x)<S/2-.05 and abs(z)<S/2-.05: T.tree(x,z,rng.uniform(.028,.045))
    wood(-1.27,-.62,.26,.20,330);wood(3.05,-.12,.62,.55,1500);wood(-1.4,3.7,2.4,.6,2600);wood(1.8,3.8,2.2,.5,2300);wood(-3.3,-2.4,.5,.4,500);wood(2.4,-2.9,.6,.4,600)
    for i in range(420):
        p=curve([RIDGE,NIV,LASNE][i%3],10);q=p[rng.integers(len(p))];x,z=q[0]+rng.normal(0,.03)+.03,q[1]+rng.normal(0,.03)+.03
        if abs(x)<3.9 and abs(z)<3.9 and not(abs(x)<1.3 and .3<z<1.1): T.tree(x,z,rng.uniform(.014,.026))
    for i in range(16): T.tree(LHS[0]+.02+rng.uniform(-.06,.06),LHS[1]-.12-rng.random()*.10,.020)
    H=h+cv2.GaussianBlur(T.H,(0,0),1.);t=T.t*shade(h,S,2.4,.40)[...,None];save('fld',cv2.resize(H,(2048,2048),interpolation=cv2.INTER_AREA),t)
def cls():
    n,S=4096,1400.;X,Z=grid(n,S);f=fbm(n,5,8,21);cr=10*np.sin(X/210);zz=Z-cr
    h=6+30*np.where(zz>0,.60+.40*np.exp(-(zz/150)**2),np.exp(-(zz/215)**2))+(f-.5)*9
    t=fields(n,S,150,8);t=mix(t,col(150,148,84),np.full((n,n),.35,np.float32));t*=(1+.30*(fbm(n,90,6,12)-.5))[...,None];mud=ss(.42,.60,fbm(n,10,8,31))*np.exp(-((Z+60)/190)**2);t=mix(t,col(108,88,60),mud*.85)
    rd=np.exp(-((zz-4)/5.0)**2);t=mix(t,col(196,178,136),rd*.9);T=Town(t,S);rng=np.random.default_rng(6)
    for x in np.arange(-690,690,7.5):
        if rng.random()<.50: T.tree(x,10*np.sin(x/210)+rng.choice([-5,14])+rng.normal(0,1.2),rng.uniform(1.8,3.2),1.0)
    for _ in range(900):
        x,z=rng.uniform(-690,690),rng.uniform(430,695)
        if f[int((z/S+.5)*n),int((x/S+.5)*n)]>.50: T.tree(x,z,rng.uniform(5,9))
    T.farm(430,-190,70,62,8,17)
    for _ in range(26): T.tree(430+rng.uniform(-35,35),-245-rng.random()*50,rng.uniform(4,6))
    H=h+cv2.GaussianBlur(T.H,(0,0),1.);save('cls',cv2.resize(H,(2048,2048),interpolation=cv2.INTER_AREA),T.t*shade(h,S,2.0,.42)[...,None])
def reg():
    n,S=4096,90.;X,Z=grid(n,S);f=fbm(n,9,8,11);h=.3+1.2*f*ss(20,-35,Z)+.7*f
    riv=[[r(4.0,50.33),r(4.25,50.345),r(4.4475,50.408),r(4.62,50.44),r(4.87,50.465),r(5.2,50.51)],[r(4.47,50.56),r(4.53,50.62),r(4.58,50.68),r(4.60,50.72),r(4.65,50.80),r(4.70,50.90),r(4.70,51.05)],[r(4.2,50.62),r(4.24,50.74),r(4.33,50.84),r(4.42,50.95),r(4.45,51.05)]]
    dv=np.minimum(np.minimum(ldist(riv[0],S,n),ldist(riv[1],S,n)*1.5),ldist(riv[2],S,n)*1.5);h*=.35+.65*ss(0,3,dv)
    t=fields(n,S,2.6,3);g_=fbm(n,40,6,12);t=mix(t,col(146,150,88),np.full((n,n),.45,np.float32));t*=(1+.35*(g_-.5))[...,None];T=Town(t,S);rng=np.random.default_rng(7)
    def wood(P,k,rr=(.35,.62)):
        P=np.array(P,np.float32);a,b=P.min(0),P.max(0)
        for _ in range(k):
            x,z=rng.uniform(a[0],b[0]),rng.uniform(a[1],b[1])
            if cv2.pointPolygonTest(P,(float(x),float(z)),False)>0: T.tree(x,z,rng.uniform(*rr),.9)
    wood([r(*p) for p in((4.38,50.80),(4.46,50.82),(4.52,50.78),(4.50,50.72),(4.42,50.705),(4.37,50.73))],1100)
    for _ in range(1700):
        x,z=rng.uniform(-44,44),rng.uniform(-44,44)
        if f[int((z/S+.5)*n),int((x/S+.5)*n)]>.56 and dv[int((z/S+.5)*n),int((x/S+.5)*n)]>1.2: T.tree(x,z,rng.uniform(.3,.6),.9)
    t=T.t
    for P in([BRUS,WAT,QB,CHA],[QB,LIG,GEM,r(4.87,50.465)],[GEM,WAL,WAV,BRUS],[r(4.2,50.6),QB]): t=road(t,P,S,.30)
    T.t=t;m=np.zeros((n,n),np.float32);[line(m,curve(q),S,.55 if i==0 else .32) for i,q in enumerate(riv)];T.t=mix(T.t,col(66,126,150),m)
    for (x,z),k,s in((BRUS,150,1.7),(CHA,60,1.0),(WAV,45,.8),(LIG,18,.5),(QB,8,.35),(GEM,20,.6),(WAT,12,.5)):
        for _ in range(k): T.box(rng.normal(x,s),rng.normal(z,s),rng.uniform(.35,.55),rng.uniform(.26,.36),float(rng.uniform(-30,30)),rng.uniform(.25,.45),[(176,98,66),(186,112,80),(150,88,64)][rng.integers(3)])
    H=h+cv2.GaussianBlur(T.H,(0,0),1.);save('reg',cv2.resize(H,(2048,2048),interpolation=cv2.INTER_AREA),T.t*shade(h,S,1.6,.45)[...,None])
def eur():
    """Europe: x=(lon-14)*.643, z=lat-50 (degrees). Real coastline (Natural Earth 50m), relief sketched by hand."""
    import json,os
    n,S=4096,56.;X,Z=grid(n,S);m=np.zeros((n,n),np.float32);q=lambda lo,la:((lo-14.)*.643,la-50.)
    for f in json.load(open(os.path.expanduser('~/cosmic-run/videos/stories/headlines/_geo/ne_50m_land.geojson')))['features']:
        G=f['geometry']
        for p in (G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]):
            a=np.array(p[0])[:,:2]
            if a[:,0].max()<-32 or a[:,0].min()>60 or a[:,1].max()<18 or a[:,1].min()>80: continue
            a=np.clip(a,[-40,12],[80,84]);poly(m,[q(*k) for k in a],S)
            for h in p[1:]:
                if len(h)>12: poly(m,[q(*k[:2]) for k in h],S,0.)
    di=dist(m>.5,S);do=dist(m<=.5,S);land=np.clip(m,0,1);f=fbm(n,18,8,11);g_=fbm(n,40,6,12);rr=1-abs(2*fbm(n,34,7,7)-1);mt=np.zeros((n,n),np.float32)
    for L,a,wd in(([(6,45),(8,46.3),(11,46.8),(14,47)],1.,1.1),([(14,45.5),(16,44.2),(18.5,43),(20,41.8),(21,40)],.7,.75),([(22.5,43.2),(24.5,42.75),(27,42.8)],.55,.45),([(19,49.3),(22,49),(24.5,47.8),(26,46.3),(25.3,45.5),(23,45.4)],.7,.6),([(38,44),(42,43.2),(46,42.3)],1.,.6),([(-1.5,43),(1,42.6),(2.8,42.4)],.8,.35),([(8,44.4),(11,44.1),(13,43.3),(14,42),(16,40.5)],.5,.45),([(7,60),(9,61.5),(13,64),(16,67)],.8,1.2),([(31,37.3),(33,37),(36,38),(40,38.6)],.8,.7),([(-5,57),(-4,57)],.4,.5),([(12.5,50.4),(15,50.8),(17,50.2)],.35,.35)):
        k=np.ones((n,n),np.uint8);cv2.polylines(k,[pts([tuple(p) for p in curve([q(*x) for x in L])],S,n)],False,0,2,cv2.LINE_8,4);d=cv2.distanceTransform(k,cv2.DIST_L2,5)*S/n;mt=np.maximum(mt,a*np.exp(-(d/wd/.8)**2))
    h=(.02+.08*f*rr+mt*(.05+.30*rr*rr*f*1.6))*ss(0,.5,di);lat=Z+50
    t=mix(col(134,150,86)[None,None],col(166,164,104),ss(.35,.65,g_));t=mix(t,col(84,110,64),ss(.50,.60,f)*ss(42,48,lat)*.9);t=mix(t,col(196,176,126),ss(41,36,lat+(g_-.5)*4)*.8);t=mix(t,col(150,136,104),np.clip(mt*1.1,0,1)*.6);t=mix(t,col(236,236,232),ss(1.0,1.3,mt*(.55+.8*rr))*.8)
    t=mix(t,col(226,208,160),np.exp(-(di/.05)**2)*.6);t*=shade(h,S,3.2,.45)[...,None]
    sea=mix(col(58,128,142)[None,None],col(20,56,86),ss(0,1.0,do)*.65+ss(.6,3,do)*.35);sea*=(1+.08*(fbm(n,90,4,9)-.5))[...,None];sea+=(np.exp(-(do/.03)**2)*46+np.exp(-((do-.13)/.022)**2)*13)[...,None]
    save('eur',cv2.resize(h*land*.55,(2048,2048),interpolation=cv2.INTER_AREA),mix(sea,t,land))
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
