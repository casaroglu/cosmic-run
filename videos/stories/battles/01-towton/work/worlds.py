import numpy as np,cv2,json,os
def fbm(n,base,oc,seed,p=.5):
    r=np.random.default_rng(seed);o=np.zeros((n,n),np.float32);a=1;s=0
    for k in range(oc):
        m=base*2**k
        if m>n: break
        g=r.random((m+3,m+3),dtype=np.float32);o+=a*cv2.resize(g,(n+3*n//m if False else n,n),interpolation=cv2.INTER_CUBIC);s+=a;a*=p
    return o/s
def grid(n,S):
    a=((np.arange(n)+.5)/n-.5)*S;return np.meshgrid(a.astype(np.float32),a.astype(np.float32))
def ss(a,b,x):
    x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def shade(h,S,k=1.,amb=.55):
    h=h.astype(np.float32)
    n=h.shape[0];d=S/n;gx=cv2.Sobel(h,cv2.CV_32F,1,0,scale=1/8)/d;gz=cv2.Sobel(h,cv2.CV_32F,0,1,scale=1/8)/d
    l=np.array([-.62,.62,.48]);l/=np.linalg.norm(l)
    s=(-gx*k*l[0]+l[1]-gz*k*l[2])/np.sqrt(1+(gx*k)**2+(gz*k)**2)
    ao=np.clip(1+(h-cv2.GaussianBlur(cv2.resize(h,(n//8,n//8),interpolation=cv2.INTER_AREA),(0,0),6).repeat(8,0).repeat(8,1))/(S*.012),.75,1.12)
    return (amb+(1-amb)*np.clip(s,0,1)/l[1])*ao
def mix(a,b,m): return a+(b-a)*m[...,None]
def col(*c): return np.array(c[::-1],np.float32)
def pts(P,S,n): return np.array([[(x/S+.5)*n*16,(z/S+.5)*n*16] for x,z in P],np.int32)
def curve(P,m=40):
    P=np.array([P[0]]+list(P)+[P[-1]],float);o=[]
    for i in range(1,len(P)-2):
        for t in np.linspace(0,1,m,endpoint=False):
            a,b,c,d=P[i-1:i+3];o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    o.append(P[-2]);return np.array(o)
def line(mask,P,S,w): cv2.polylines(mask,[pts(P,S,mask.shape[0])],False,1.,max(1,int(w/S*mask.shape[0])),cv2.LINE_AA,4)
def save(name,h,tex):
    np.save(name+'_h.npy',h.astype(np.float32));np.save(name+'_t.npy',np.clip(tex,0,255).astype(np.uint8))
# ---- England (km)
def england_wide(): england(1700.,'engw')
def england(S=1000.,name='eng'):
    n=4096;K=S/1000;j=json.load(open('wa/package/land-10m.json'));T=j['transform'];arcs=[]
    for a in j['arcs']:
        p=np.cumsum(np.array(a),0)*T['scale']+T['translate'];arcs.append(p)
    m=np.zeros((n,n),np.float32)
    polys=[]
    def walk(g):
        if g['type']=='GeometryCollection': [walk(x) for x in g['geometries']]
        elif g['type']=='Polygon': polys.append(g['arcs'])
        elif g['type']=='MultiPolygon': polys.extend(g['arcs'])
    walk(j['objects']['land'])
    for poly in polys:
        rs=[]
        for ring in poly:
            q=np.concatenate([arcs[i] if i>=0 else arcs[~i][::-1] for i in ring]);rs.append(q)
        q=rs[0]
        if q[:,0].max()<-12 or q[:,0].min()>9 or q[:,1].max()<45 or q[:,1].min()>62: continue
        P=[pts(np.c_[(np.clip(q[:,0],-25,25)+1.5)*66.9,(np.clip(q[:,1],40,66)-53)*111.2],S,n) for q in rs]
        cv2.fillPoly(m,P,1.,cv2.LINE_AA,4)
    X,Z=grid(n,S);lon=X/66.9-1.5;lat=Z/111.2+53
    b=lambda lo,la,a,c,k,t=0:k*np.exp(-(((lon-lo+t*(lat-la))*66.9/a)**2+((lat-la)*111.2/c)**2))
    e=b(-2.15,54.3,26,95,1,.12)+b(-3.6,52.6,42,75,1.1)+b(-3.1,54.5,20,20,1.3)+b(-4.6,57,90,90,1.6)+b(-3.4,55.4,70,35,.9)+b(-3.9,50.6,22,16,.6)+b(-1.0,54.38,20,13,.55)+b(-6.2,54.6,60,60,.5)+b(-1.8,51.8,40,20,.2)
    r=1-abs(2*fbm(n,int(24*K),7,1)-1);f=fbm(n,int(10*K),8,2)
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)*S/n
    h=(e*(.35+1.1*r**2)*17+f*2.2)*ss(0,14,d)+ss(0,1.5,d)*1.2
    g=fbm(n,int(60*K),6,3);t=mix(col(74,80,66)[None,None],col(104,100,78),ss(.35,.65,g));t=mix(t,col(62,72,60),ss(.48,.64,fbm(n,int(90*K),5,4)))
    sn=ss(7,16,h+(g-.5)*5+(lat-53)*1.4);t=mix(t,col(214,222,232),sn*.92)
    t=t*shade(h,S,1.6,.35)[...,None]
    sd=cv2.distanceTransform((m<=.5).astype(np.uint8),cv2.DIST_L2,5)*S/n
    sea=mix(col(44,74,92)[None,None],col(16,32,46),ss(0,55,sd))*(1+.10*(fbm(n,int(128*K),4,9)-.5))[...,None]
    sea+= (np.exp(-(sd/1.6)**2)*46+np.exp(-((sd-5)/1.)**2)*12)[...,None]
    save(name,cv2.resize(h,(2048,2048),interpolation=cv2.INTER_AREA),mix(sea,t,m))
AIRE=[(-40,-1),(-25,-4),(-14,-7),(-6.3,-7.7),(-3.5,-8.6),(-.7,-10),(3,-8.6),(8,-9.6),(14,-11),(24,-10),(40,-9)]
WHARFE=[(-40,14),(-26,12),(-12,12.6),(-4,10.6),(-.2,9.8),(3.5,7),(6,6.2),(8.5,4.7)]
OUSE=[(-6,30),(4,23),(11.6,17.8),(10,12),(9,8),(8.5,4.7),(10,1),(12.4,-2),(17,-4),(22,-8),(40,-12)]
COCK=[(-13,-1),(-7,1.6),(-3.4,3),(-1.9,4.4),(-1.5,6),(-.9,7.4),(-.3,9.4)]
ROAD=[(-3.3,-12.2),(-.8,-10.2),(-.2,-6),(.3,0),(.3,3),(-.1,5.4),(-.2,9.6),(4,13),(11.6,17.6)]
def region():
    n=4096;S=70.;X,Z=grid(n,S);f=fbm(n,8,8,11);g=fbm(n,40,6,12)
    h=(f-.5)*1.7+1.2+ss(-3,-26,X)*2.6*(.4+f)+.5*np.exp(-((X+1)/3.5)**2-((Z-4)/5)**2)
    w=np.zeros((n,n),np.float32)
    for P,k in((AIRE,.36),(WHARFE,.32),(OUSE,.46),(COCK,.12)): line(w,curve(P),S,k)
    dd=cv2.distanceTransform((w<.5).astype(np.uint8),cv2.DIST_L2,5)*S/n
    h=h*(.25+.75*ss(.1,3.2,dd));h-=.10*(w)
    # field patchwork by voronoi
    rng=np.random.default_rng(5);sd=np.zeros((n,n),np.uint8)+1;P=rng.integers(0,n,(9000,2));sd[P[:,1],P[:,0]]=0
    vd,lab=cv2.distanceTransformWithLabels(sd,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);tn=rng.random(lab.max()+1).astype(np.float32)[lab]
    edge=(cv2.morphologyEx(lab.astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>0).astype(np.float32);edge=cv2.GaussianBlur(edge,(0,0),.8)
    t=mix(col(148,154,158)[None,None],col(196,204,212),ss(.3,.7,tn*.4+g*.6));t=mix(t,col(118,116,104),ss(.8,.86,tn)*.7)
    t=mix(t,col(78,84,82),np.clip(edge*.42,0,1))
    fo=ss(.56,.6,fbm(n,26,7,14));t=mix(t,col(56,66,64),fo*.9);h+=fo*.05*(.5+fbm(n,512,3,15))
    rd=np.zeros((n,n),np.float32);line(rd,curve(ROAD),S,.13);t=mix(t,col(126,104,80),rd*.9)
    t*=shade(h,S,1.5,.45)[...,None]
    t=mix(t,col(34,54,70),np.clip(w,0,1));bank=np.exp(-(dd/.12)**2)*(1-w);t=mix(t,col(70,80,82),bank*.6)
    # settlements
    for (x,z,r) in((-3.3,-12.2,.7),(-.7,-10.5,.35),(-6.3,-8.7,.4),(-1.3,2.6,.28),(-.3,5.3,.28),(-.2,9.2,.45),(11.8,17.8,1.3)):
        for k in range(int(70*r)+10):
            a=rng.random()*6.28;q=rng.random()**.6*r;c=pts([(x+np.cos(a)*q,z+np.sin(a)*q)],S,n)[0]/16
            box=cv2.boxPoints(((float(c[0]),float(c[1])),(float(rng.uniform(4,8)),float(rng.uniform(3,5))),float(rng.uniform(0,90)))).astype(np.int32)
            cv2.fillPoly(t,[box+[2,-1]],tuple(map(float,col(60,64,66))));cv2.fillPoly(t,[box],tuple(map(float,col(*rng.choice([[176,168,156],[120,92,74],[210,214,218]])))))
    save('reg',cv2.resize(h,(2048,2048),interpolation=cv2.INTER_AREA),t)
def becknp(z): return -600+62*np.sin(z/170)+32*np.sin(z/71+1)+np.where(z>500,(z-500)**2/1500,0)
def battle():
    n=4096;S=5200.;X,Z=grid(n,S);f=fbm(n,8,9,21);g=fbm(n,30,7,22);bx=becknp(Z);db=X-bx
    base=78+(f-.5)*46
    dale=30*np.exp(-((Z-10+X*.06)/85)**2)*(.35+.65*ss(380,-450,X))
    val=70*(1-ss(20,330,np.abs(db)))*np.where(db>0,1,.75)
    h=np.maximum(base-dale-val,2+(f-.3)*4)
    ad=np.abs(db);w=1-ss(6.5,9,ad);h-=w*2
    # strips of ridge-and-furrow fields
    P=np.random.default_rng(8).integers(0,n,(260,2));sd=np.ones((n,n),np.uint8);sd[P[:,1],P[:,0]]=0
    vd,lab=cv2.distanceTransformWithLabels(sd,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);R=np.random.default_rng(9).random((lab.max()+1,2)).astype(np.float32);an=R[lab,0]*3.14;tn=R[lab,1]
    fur=np.sin((X*np.cos(an)+Z*np.sin(an))/2.6);edge=(cv2.morphologyEx(lab.astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>0).astype(np.float32);edge=cv2.GaussianBlur(edge,(0,0),1.1)
    core=ss(420,250,np.abs(X))*ss(560,400,np.abs(Z)) # open field in the middle
    t=mix(col(168,178,190)[None,None],col(202,210,220),ss(.3,.7,g*.7+tn*.3));t*=(1+fur*.012*(1-core*.5))[...,None]
    t=mix(t,col(128,124,112),ss(.56,.7,fbm(n,60,6,24))*.45)
    t=mix(t,col(92,96,94),np.clip(edge*1.2,0,1)*(1-core)*.8)
    rd=np.zeros((n,n),np.float32);line(rd,curve([(560,-2600),(575,-1200),(560,-400),(500,200),(380,800),(330,1500),(300,2600)]),S,13);line(rd,curve([(-150,-2600),(-120,-1500),(-40,-700),(-20,0),(60,600),(200,1200),(320,1700)]),S,8)
    rut=.75+.5*fbm(n,700,2,31);t=mix(t,col(122,104,84),np.clip(rd*rut,0,1)*.85)
    t*=shade(h,S,1.7,.5)[...,None]
    t=mix(t,col(84,92,92),np.exp(-((ad-12)/9)**2)*.7);t=mix(t,col(36,56,70),w)
    # trees: canopy blobs with cast shadow
    rng=np.random.default_rng(3);tr=[]
    for k in range(5200):
        z=rng.uniform(-2500,2500);c=float(becknp(np.array(z)));s=rng.choice([-1,1],p=[.6,.4]);tr.append((c+s*(20+abs(rng.normal(0,34))),z,rng.uniform(4,8)))
    for cx_,cz_,sx,sz_,m in((-430,-480,70,110,650),(900,420,130,200,900),(-1100,300,190,300,1500),(980,-900,160,200,900),(-1150,-900,220,260,1500),(1500,-100,200,400,1500)):
        for k in range(m): tr.append((rng.normal(cx_,sx),rng.normal(cz_,sz_),rng.uniform(5,9)))
    dn=lambda i:0
    for x,z,r in tr:
        if abs(x-575)<26: continue
        c=((pts([(x+r*.9,z-r*.7)],S,n)[0]));cv2.circle(t,tuple(map(int,c)),int(r/S*n*16),tuple(map(float,col(104,114,126))),-1,cv2.LINE_AA,4)
    for x,z,r in tr:
        if abs(x-575)<26: continue
        k=rng.uniform(.8,1.2);c=pts([(x,z)],S,n)[0];cv2.circle(t,tuple(map(int,c)),int(r/S*n*16),tuple(map(float,col(58,62,60)*k)),-1,cv2.LINE_AA,4)
        c=pts([(x-r*.3,z+r*.3)],S,n)[0];cv2.circle(t,tuple(map(int,c)),int(r*.5/S*n*16),tuple(map(float,col(150,158,164)*k)),-1,cv2.LINE_AA,4)
    # Towton village
    for k in range(46):
        x=rng.normal(330,60);z=rng.uniform(1150,1750);x=x+(26 if x>330 else -26);a=float(rng.uniform(-12,12));c=pts([(x,z)],S,n)[0]/16;L=float(rng.uniform(12,20));b=lambda o,w_:cv2.boxPoints(((float(c[0]+o[0]),float(c[1]+o[1])),(w_,L*.55),a)).astype(np.int32)
        cv2.fillPoly(t,[b((4,-3),L)],tuple(map(float,col(86,94,104))));cv2.fillPoly(t,[b((0,0),L)],tuple(map(float,col(128,104,84))));cv2.fillPoly(t,[b((0,1.8),L*.96)],tuple(map(float,col(206,212,220))))
    save('bat',cv2.resize(h,(2048,2048),interpolation=cv2.INTER_AREA),t)
def village():
    """modern Towton, green fields, for the 1996 scene (schematic, not a survey)"""
    n=4096;S=1100.;X,Z=grid(n,S);f=fbm(n,5,8,51);g=fbm(n,60,7,52);h=(f-.5)*16+10
    rng=np.random.default_rng(12);P=rng.integers(0,n,(46,2));sd=np.ones((n,n),np.uint8);sd[P[:,1],P[:,0]]=0
    vd,lab=cv2.distanceTransformWithLabels(sd,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);R=rng.random((lab.max()+1,3)).astype(np.float32);tn=R[lab,1];an=R[lab,0]*3.14
    edge=(cv2.morphologyEx(lab.astype(np.float32),cv2.MORPH_GRADIENT,np.ones((3,3)))>0).astype(np.float32);edge=np.clip(cv2.GaussianBlur(edge,(0,0),4)*4,0,1)
    t=mix(col(92,112,64)[None,None],col(126,138,78),ss(.3,.7,g));t=mix(t,col(168,152,92),ss(.72,.76,tn)*.8);t*=(1+.045*np.sin((X*np.cos(an)+Z*np.sin(an))*1.5))[...,None]
    t=mix(t,col(52,68,40),edge*.9)
    rd=np.zeros((n,n),np.float32);RD=curve([(40,-560),(62,-200),(70,60),(95,300),(90,560)]);line(rd,RD,S,9);rd=cv2.GaussianBlur(rd,(0,0),1.2)
    t*=shade(h,S,1.5,.55)[...,None];t=mix(t,col(104,104,106),rd)
    sh=[];ob=[]
    for k in range(64):
        z=rng.uniform(-420,470);x=float(np.interp(z,RD[:,1],RD[:,0]))+rng.choice([-1,1])*rng.uniform(17,34)
        if abs(x)<62 and abs(z)<44: continue
        c=pts([(x,z)],S,n)[0]/16;L=float(rng.uniform(12,19));k=n/S;a=float(rng.uniform(-14,14));b=lambda o,w,q:cv2.boxPoints(((float(c[0]+o[0]*k),float(c[1]+o[1]*k)),(w*k,q*k),a)).astype(np.int32)
        cv2.fillPoly(t,[b((3,-2.4),L,L*.6)],tuple(map(float,col(48,58,40))),cv2.LINE_AA);r=col(*[(150,84,62),(132,76,58),(112,104,98)][int(rng.integers(3))])
        cv2.fillPoly(t,[b((0,0),L,L*.6)],tuple(map(float,r*.72)),cv2.LINE_AA);cv2.fillPoly(t,[b((0,L*.15),L,L*.3)],tuple(map(float,r*1.12)),cv2.LINE_AA)
    ys,xs=np.nonzero(edge>.8);q=rng.integers(0,len(ys),1500)
    tr=[((xs[i]/n-.5)*S+rng.normal(0,3),(ys[i]/n-.5)*S+rng.normal(0,3),rng.uniform(3,6)) for i in q]+[(rng.normal(-190,45),rng.normal(150,50),rng.uniform(4,8)) for i in range(420)]
    for m in(0,1,2):
        for x,z,r in tr:
            if (abs(x)<60 and abs(z)<42) or abs(x-np.interp(z,RD[:,1],RD[:,0]))<12: continue
            dx,dz,rr,cl=((r*.8,-r*.7,r,(44,54,36)),(0,0,r,(58,80,42)),(-r*.25,r*.28,r*.55,(98,122,64)))[m];c=pts([(x+dx,z+dz)],S,n)[0];cv2.circle(t,tuple(map(int,c)),int(rr/S*n*16),tuple(map(float,col(*cl))),-1,cv2.LINE_AA,4)
    save('vil',cv2.resize(h,(2048,2048),interpolation=cv2.INTER_AREA),t)
d=fbm(512,32,5,77,.75);d=(d-d.mean())/d.std();np.save('det.npy',np.clip(128+d*48,0,255).astype(np.uint8))
import sys
for k in sys.argv[1:] or['england','region','battle','village']: globals()[k]()
