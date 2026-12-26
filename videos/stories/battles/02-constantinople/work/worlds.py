"""1453 maps. city(): Constantinople and the Bosphorus, km, hand-drawn 15th-century shoreline (schematic).
wall(): a stretch of the triple land wall, metres. Outside (Ottoman side) is -z, the city is +z."""
import numpy as np,cv2,sys
from geo import *
def fbm(n,base,oc,seed,p=.5):
    r=np.random.default_rng(seed);o=np.zeros((n,n),np.float32);a=1;s=0
    for k in range(oc):
        m=int(base*2**k)
        if m>n: break
        g=r.random((m+3,m+3),dtype=np.float32);o+=a*cv2.resize(g,(n,n),interpolation=cv2.INTER_CUBIC);s+=a;a*=p
    return o/s
def grid(n,S):
    a=((np.arange(n)+.5)/n-.5)*S;return np.meshgrid(a.astype(np.float32),a.astype(np.float32))
def ss(a,b,x):
    x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def shade(h,S,k=1.,amb=.55):
    h=h.astype(np.float32);n=h.shape[0];d=S/n;gx=cv2.Sobel(h,cv2.CV_32F,1,0,scale=1/8)/d;gz=cv2.Sobel(h,cv2.CV_32F,0,1,scale=1/8)/d
    l=np.array([-.62,.62,.48]);l/=np.linalg.norm(l);s=(-gx*k*l[0]+l[1]-gz*k*l[2])/np.sqrt(1+(gx*k)**2+(gz*k)**2)
    return amb+(1-amb)*np.clip(s,0,1)/l[1]
def mix(a,b,m): return a+(b-a)*m[...,None]
def col(*c): return np.array(c[::-1],np.float32)
def fc(*c): return tuple(map(float,c[::-1]))
def pts(P,S,n): return np.array([[(x/S+.5)*n*16,(z/S+.5)*n*16] for x,z in P],np.int32)
def line(m,P,S,w,v=1.): cv2.polylines(m,[pts(P,S,m.shape[0])],False,v,max(1,int(w/S*m.shape[0])),cv2.LINE_AA,4)
def poly(m,P,S,v=1.): cv2.fillPoly(m,[pts(P,S,m.shape[0])],v,cv2.LINE_AA,4)
def dist(m,S): return cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)*S/m.shape[0]
def save(name,h,tex):
    np.save(name+'_h.npy',np.ascontiguousarray(h.astype(np.float32)));np.save(name+'_t.npy',np.clip(tex,0,255).astype(np.uint8))
def city(name,S,n=4096):
    X,Z=grid(n,S);m=np.zeros((n,n),np.float32);poly(m,EUR,S);poly(m,ASIA,S)
    wob=(fbm(n,S*3,5,3)-.5);d_in=dist(m>.5,S);d_out=dist(m<=.5,S);sd=d_in-d_out+wob*.10;land=ss(-.012,.012,sd)
    di=np.clip(sd,0,None);do=np.clip(-sd,0,None)
    f=fbm(n,S*.45,8,11);g=fbm(n,S*1.6,6,12);r=1-abs(2*fbm(n,S*.35,7,7)-1)
    inside=np.zeros((n,n),np.float32);poly(inside,CITY,S)
    hills=np.zeros((n,n),np.float32)
    for (x,z),a,w in HILLS: hills+=a*np.exp(-((X-x)**2+(Z-z)**2)/w**2)
    h=(.030+.16*f*r*ss(0,2.6,di)+.05*g*ss(0,.8,di))*(1-inside*.75)+hills*inside
    ly=np.zeros((n,n),np.float32);line(ly,LYCUS,S,.02);dl=dist(ly<.5,S);h=h*(1-.55*np.exp(-(dl/.22)**2))
    h=h*ss(0,.35,di)+ss(0,.05,di)*.012
    t=mix(col(118,128,74)[None,None],col(152,148,92),ss(.35,.65,g));t=mix(t,col(70,92,54),ss(.52,.62,f)*(1-inside))
    # fields outside, orchards and thin housing inside
    rng=np.random.default_rng(5);k=int(26*S);P=rng.integers(0,n,(k*8,2));q=np.ones((n,n),np.uint8);q[P[:,1],P[:,0]]=0
    _,lab=cv2.distanceTransformWithLabels(q,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);tn=rng.random(lab.max()+1).astype(np.float32)[lab]
    t=mix(t,col(176,160,104),ss(.72,.76,tn)*(1-ss(.5,.6,f))*.7);t=mix(t,col(104,120,66),ss(.30,.26,tn)*.5)
    t=mix(t,col(150,142,104),inside*.55)
    t=mix(t,col(196,180,132),np.exp(-(di/.035)**2)*.8)
    t*=shade(h,S,2.4,.42)[...,None]
    sea=mix(col(52,122,134)[None,None],col(20,58,86),ss(0,.9,do)*.6+ss(.4,5,do)*.4);sea*=(1+.10*(fbm(n,S*5,4,9)-.5))[...,None]
    sea+=(np.exp(-(do/.018)**2)*52+np.exp(-((do-.075)/.014)**2)*14)[...,None]
    t=mix(sea,t,land);h=h*land
    # houses
    px=n/S
    def house(x,z,L,a,c0):
        c=pts([(x,z)],S,n)[0]/16;b=lambda o,w,q:cv2.boxPoints(((float(c[0]+o[0]*px),float(c[1]+o[1]*px)),(max(1.6,w*px),max(1.4,q*px)),a)).astype(np.int32)
        cv2.fillPoly(t,[b((.006,-.005),L,L*.7)],fc(58,56,44),cv2.LINE_AA);cv2.fillPoly(t,[b((0,0),L,L*.7)],tuple(float(v) for v in col(*c0)*.78),cv2.LINE_AA);cv2.fillPoly(t,[b((0,L*.17),L,L*.34)],tuple(float(v) for v in np.minimum(255,col(*c0)*1.12)),cv2.LINE_AA)
    ins=lambda x,z:inside[min(n-1,max(0,int((z/S+.5)*n))),min(n-1,max(0,int((x/S+.5)*n)))]>.5 and di[int((z/S+.5)*n),int((x/S+.5)*n)]>.05
    RC=[(172,96,66),(186,112,76),(150,88,64),(196,172,132)]
    for (cx,cz,s,k) in QUARTERS:
        for _ in range(k):
            x=rng.normal(cx,s);z=rng.normal(cz,s*.7)
            if abs(x)<S/2-.1 and abs(z)<S/2-.1 and ins(x,z): house(x,z,rng.uniform(.018,.034),float(rng.uniform(0,90)),RC[rng.integers(4)])
    for _ in range(900):
        x=rng.normal(*GAL_C[0]);z=rng.normal(*GAL_C[1])
        if abs(x)<S/2-.1 and cv2.pointPolygonTest(np.array(GALATA,np.float32),(float(x),float(z)),False)>0: house(x,z,rng.uniform(.018,.03),float(rng.uniform(0,90)),RC[rng.integers(4)])
    # trees
    for _ in range(int(9000*(S/16)**.5)):
        x,z=rng.uniform(-S/2+.1,S/2-.1,2);i,j=int((z/S+.5)*n),int((x/S+.5)*n)
        if di[i,j]<.06 or (f[i,j]<.47 and rng.random()<.8): continue
        rr=rng.uniform(.012,.026)
        for dx,dz,q,c0 in((rr*.8,-rr*.7,1,(52,62,36)),(0,0,1,(70,92,48)),(-rr*.3,rr*.3,.5,(112,134,70))): cv2.circle(t,tuple(map(int,pts([(x+dx,z+dz)],S,n)[0])),int(rr*q/S*n*16),fc(*c0),-1,cv2.LINE_AA,4)
    # walls, drawn thicker and taller than life so they read from the air
    H=cv2.resize(h,(2048,2048),interpolation=cv2.INTER_AREA);W=np.zeros((2048,2048),np.float32);T=np.zeros((n,n),np.float32);Tw=T.copy()
    w=.055 if S<20 else .10;up=.045 if S<20 else .09
    line(W,LANDWALL,S,w,1.);line(W,SEAWALL,S,w*.55,.45);line(W,GALATA+[GALATA[0]],S,w*.55,.5);line(T,LANDWALL,S,w);line(T,SEAWALL,S,w*.55);line(T,GALATA+[GALATA[0]],S,w*.55)
    def tow(x,z,r,a): cv2.circle(W,tuple(map(int,pts([(x,z)],S,2048)[0])),max(16,int(r/S*2048*16)),a,-1,cv2.LINE_AA,4);cv2.circle(Tw,tuple(map(int,pts([(x,z)],S,n)[0])),int(r/S*n*16),1.,-1,cv2.LINE_AA,4)
    for x,z in along_every(LANDWALL,.16 if S<20 else .5): tow(x,z,w*.62,1.7)
    for x,z in along_every(SEAWALL,.30 if S<20 else .8): tow(x,z,w*.40,.8)
    for x,z in HISAR: tow(x,z,w*.9,2.1)
    line(W,HISAR+[HISAR[0]],S,w*.5,.9);line(T,HISAR+[HISAR[0]],S,w*.5)
    tow(*GTOWER,w*.75,2.2)
    H=H+cv2.GaussianBlur(W,(0,0),.7)*up
    t=mix(t,col(206,188,150),np.clip(T,0,1)*.95);t=mix(t,col(232,216,180),np.clip(Tw,0,1))
    # Hagia Sophia: body, half domes, dome
    x,z=SOPHIA;k=1. if S<20 else 1.7
    for dx,dz,r,a,cc in((0,0,.062,.035,(186,120,92)),(-.045,0,.036,.052,(150,156,160)),(.045,0,.036,.052,(150,156,160)),(0,0,.036,.080,(172,180,184)),(0,0,.010,.092,(236,196,96))):
        cv2.circle(t,tuple(map(int,pts([(x+dx*k,z+dz*k)],S,n)[0])),int(r*k/S*n*16),fc(*cc),-1,cv2.LINE_AA,4)
        M=np.zeros((2048,2048),np.float32);R=np.hypot(cv2.resize(X,(2048,2048))-x-dx*k,cv2.resize(Z,(2048,2048))-z-dz*k)/(r*k);H=np.where(R<1,np.maximum(H,hills.max()*.55+a*k*np.sqrt(np.clip(1-R*R,0,1))**.7),H)
    save(name,H,t)
# ------------------------------------------------------------ wall close-up (m)
def wall():
    n=4096;N=2048;S=WS;X,Z=grid(n,S);f=fbm(n,5,8,21);g=fbm(n,50,7,22)
    val=1-np.exp(-(X/150)**2);base=6+val*13+(f-.5)*5+ss(60,420,Z)*val*8      # Lycus valley dips at x=0
    lin=lambda y:base
    out=ss(-30,-70,Z);base=base+out*(fbm(n,9,6,23)-.45)*5
    # textures
    t=mix(col(124,134,74)[None,None],col(158,150,92),ss(.35,.65,g));t=mix(t,col(146,120,84),ss(-95,-45,Z)*ss(4,-10,Z)*(.45+.5*g));t=mix(t,col(150,128,92),ss(.55,.7,fbm(n,24,6,26))*ss(-60,-140,Z)*.7)
    t=mix(t,col(112,126,66),ss(60,80,Z)*.4)
    h=base.copy()
    moat=ss(MOAT[0]-2,MOAT[0],Z)*ss(MOAT[1]+2,MOAT[1],Z);h-=moat*7;t=mix(t,col(92,84,60),moat*.8)
    fur=np.sin((X*.8+Z*.6)/1.6);t*=(1+fur*.02*ss(70,120,Z))[...,None]
    t*=shade(h,S,1.3,.5)[...,None]
    rng=np.random.default_rng(6);px=n/S
    # buildings and trees inside the city
    Hh=np.zeros((n,n),np.float32)
    def box(x,z,L,B,a,ht,roof):
        c=pts([(x,z)],S,n)[0]/16;b=lambda o,w,q:cv2.boxPoints(((float(c[0]+o[0]*px),float(c[1]+o[1]*px)),(w*px,q*px),a)).astype(np.int32)
        cv2.fillPoly(t,[b((ht*.6,-ht*.5),L,B)],fc(74,76,48),cv2.LINE_AA);cv2.fillPoly(t,[b((0,0),L,B)],tuple(float(v) for v in col(*roof)*.74),cv2.LINE_AA)
        q=b((0,B*.25),L,B*.5) if abs(a)<45 else b((0,0),L*.5,B);cv2.fillPoly(t,[q],tuple(float(v) for v in np.minimum(255,col(*roof)*1.1)),cv2.LINE_AA);cv2.fillPoly(Hh,[b((0,0),L,B)],float(ht))
    RC=[(176,98,66),(190,116,80),(152,90,66),(166,104,74)]
    for cx,cz,s,k in((-250,200,80,110),(230,220,85,120),(20,330,130,110),(-420,300,80,80),(430,330,80,80),(-90,130,40,18),(110,120,40,14),(0,470,260,120)):
        for _ in range(k):
            x,z=rng.normal(cx,s),rng.normal(cz,s*.6)
            if z>85 and abs(x)<S/2-20 and z<S/2-20 and abs(x-lyc(z))>16: box(x,z,rng.uniform(9,17),rng.uniform(7,11),float(rng.uniform(-18,18)),rng.uniform(5,8),RC[rng.integers(4)])
    x,z=-40,235;box(x,z,30,18,0,11,(186,120,92));cv2.circle(t,tuple(map(int,pts([(x,z)],S,n)[0])),int(8*px*16),fc(160,170,174),-1,cv2.LINE_AA,4);cv2.circle(Hh,tuple(map(int,pts([(x,z)],S,n)[0])),int(7*px*16),19.,-1,cv2.LINE_AA,4)
    TR=[]
    for _ in range(3400):
        x,z=rng.uniform(-S/2,S/2),rng.uniform(75,S/2)
        if rng.random()<.35: x,z=rng.uniform(-S/2,S/2),rng.uniform(-S/2,-250)
        i,j=min(n-1,int((z/S+.5)*n)),min(n-1,int((x/S+.5)*n))
        if Hh[i,j]>0 or f[i,j]<.44 or abs(x-lyc(z))<8: continue
        r=rng.uniform(2.2,4.6);TR.append((x,z,r))
        for dx,dz,q,c0 in((r*.9,-r*.8,1,(58,70,38)),(0,0,1,(74,98,48)),(-r*.3,r*.3,.55,(120,144,74))): cv2.circle(t,tuple(map(int,pts([(x+dx,z+dz)],S,n)[0])),int(r*q*px*16),fc(*c0),-1,cv2.LINE_AA,4)
    lc=np.abs(X-lyc(Z));st=ss(2.6,1.4,lc)*ss(58,64,Z);h-=st*1.2;t=mix(t,col(70,120,128),st)
    st=ss(2.6,1.4,lc)*ss(MOAT[0]+2,MOAT[0]-2,Z);h-=st*1.2;t=mix(t,col(70,120,128),st)
    # the triple wall
    xs=X[0];gz=Z[:,0];Wm=np.zeros((n,n),np.float32);stone=np.zeros((n,n),np.float32)
    def band(z0,z1,ht):
        m=(Z>=z0)&(Z<=z1);Wm[m]=np.maximum(Wm[m],ht)
    def crenel(z0,z1,ht):
        m=(Z>=z0)&(Z<=z1)&(np.mod(X,4.2)<2.4);Wm[m]=np.maximum(Wm[m],ht)
    band(*LOW,3.0);crenel(LOW[0],LOW[0]+.8,4.4)
    band(*OUT,9.0);crenel(OUT[0],OUT[0]+.9,10.8)
    band(*INN,14.0);crenel(INN[0],INN[0]+1.1,16.2);
    def tower(x,z0,z1,w,ht):
        m=(np.abs(X-x)<w/2)&(Z>=z0)&(Z<=z1);Wm[m]=ht
        e=m&((np.abs(X-x)>w/2-1.1)|(Z<z0+1.1)|(Z>z1-1.1))&((np.mod(X+Z,4.)<2.3));Wm[e]=ht+2.2
    for k in range(-12,13):
        tower(k*TS,INN[0]-7,INN[1]+1,11.5,21.5);tower((k+.5)*TS,OUT[0]-4.5,OUT[1],7.5,12.8)
    terr=(Z>LOW[1])&(Z<OUT[0])|(Z>OUT[1])&(Z<INN[0]);t[terr]=t[terr]*.35+col(168,150,112)*.65*(.85+.3*g[terr][:,None])
    top=Wm>0;c=mix(col(206,192,160)[None,None],col(184,166,132),ss(.4,.6,fbm(n,220,4,25)));t=np.where(top[...,None],c,t)
    Ht=np.zeros((n,n),np.float32)
    for x,z,r in TR:
        for q,v in((1,.55),(.8,.85),(.5,1.)): cv2.circle(Ht,tuple(map(int,pts([(x,z)],S,n)[0])),int(r*q*px*16),float(r*1.7*v),-1,cv2.LINE_AA,4)
    h=h+np.maximum(Hh,cv2.GaussianBlur(Ht,(0,0),1.5))
    ground=cv2.GaussianBlur(base,(0,0),20);h=np.where(top,ground+Wm,h)
    # cast shadows
    H=cv2.resize(h.astype(np.float32),(N,N),interpolation=cv2.INTER_AREA);d=S/N;sh=np.zeros((N,N),np.float32)
    lx,lz,ly=.62,-.48,.62
    for i in range(1,46):
        q=i*1.0;M=np.float32([[1,0,lx*q/d],[0,1,lz*q/d]]);sh=np.maximum(sh,np.clip((cv2.warpAffine(H,M,(N,N),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-H-ly*q)/1.2,0,1))
    sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),.8),(n,n));t=t*(1-.46*sh)[...,None]
    save('wall',H,t);np.save('wall_top.npy',cv2.resize(Wm,(N,N),interpolation=cv2.INTER_NEAREST));np.save('wall_g.npy',cv2.resize(ground,(N,N)))
if __name__=='__main__':
    for k in sys.argv[1:] or ['bos','cty','wall']: city('bos',44.) if k=='bos' else city('cty',16.) if k=='cty' else wall()
