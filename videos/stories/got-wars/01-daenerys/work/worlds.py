"""One world: our own two schematic continents. Helpers copied from the Towton engine."""
import numpy as np,cv2
from geo import *
def fbm(n,base,oc,seed,p=.5):
    r=np.random.default_rng(seed);o=np.zeros((n,n),np.float32);a=1;s=0
    for k in range(oc):
        m=base*2**k
        if m>n: break
        o+=a*cv2.resize(r.random((m+3,m+3),dtype=np.float32),(n,n),interpolation=cv2.INTER_CUBIC);s+=a;a*=p
    return o/s
def grid(n,S):
    a=((np.arange(n)+.5)/n-.5)*S;return np.meshgrid(a.astype(np.float32),a.astype(np.float32))
def ss(a,b,x):
    x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def shade(h,S,k=1.,amb=.55):
    h=h.astype(np.float32);n=h.shape[0];d=S/n;gx=cv2.Sobel(h,cv2.CV_32F,1,0,scale=1/8)/d;gz=cv2.Sobel(h,cv2.CV_32F,0,1,scale=1/8)/d
    l=np.array([-.62,.62,.48]);l/=np.linalg.norm(l);s=(-gx*k*l[0]+l[1]-gz*k*l[2])/np.sqrt(1+(gx*k)**2+(gz*k)**2)
    ao=np.clip(1+(h-cv2.GaussianBlur(cv2.resize(h,(n//8,n//8),interpolation=cv2.INTER_AREA),(0,0),6).repeat(8,0).repeat(8,1))/(S*.012),.75,1.12)
    return (amb+(1-amb)*np.clip(s,0,1)/l[1])*ao
def mix(a,b,m): return a+(b-a)*m[...,None]
def col(*c): return np.array(c[::-1],np.float32)
def pts(P,S,n): return np.array([[(x/S+.5)*n*16,(z/S+.5)*n*16] for x,z in P],np.int32)
def closed(P,m=14):
    P=np.array(P,float);k=len(P);o=[]
    for i in range(k):
        a,b,c,d=P[i-1],P[i],P[(i+1)%k],P[(i+2)%k]
        for t in np.linspace(0,1,m,endpoint=False): o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o)
def world(S=1100.,n=4096,name='got',gap=False):
    m=np.zeros((n,n),np.float32)
    for P in(WEST,EAST): cv2.fillPoly(m,[pts(closed(P),S,n)],1.,cv2.LINE_AA,4)
    for (x,z),a,b in ISLES: cv2.fillPoly(m,[pts([(x+a*np.cos(t),z+b*np.sin(t)) for t in np.linspace(0,6.28,40)],S,n)],1.,cv2.LINE_AA,4)
    # random bays and headlands: push the hand-typed outline around with noise
    j,i=np.meshgrid(np.arange(n,dtype=np.float32),np.arange(n,dtype=np.float32));k=n/S
    dx=(fbm(n,26,6,71,.6)-.5)*44*k;dz=(fbm(n,26,6,72,.6)-.5)*44*k
    m=cv2.remap(m,j+dx,i+dz,cv2.INTER_LINEAR);X,Z=grid(n,S)
    land=(m>.5).astype(np.uint8);d=cv2.distanceTransform(land,cv2.DIST_L2,5)/k;sd=cv2.distanceTransform(1-land,cv2.DIST_L2,5)/k
    e=np.zeros((n//4,n//4),np.float32);xx,zz=grid(n//4,S)
    for P,w,h0 in MOUNT:
        P=np.array(P,float);q=np.concatenate([np.linspace(P[a],P[a+1],14) for a in range(len(P)-1)]);b=np.zeros_like(e)
        for x,z in q: b=np.maximum(b,np.exp(-((xx-x)**2+(zz-z)**2)/w**2))
        e=np.maximum(e,b*h0)
    e=cv2.GaussianBlur(cv2.resize(e,(n,n),interpolation=cv2.INTER_CUBIC),(0,0),12)
    r=1-abs(2*fbm(n,30,7,1)-1);f=cv2.GaussianBlur(fbm(n,12,7,2),(0,0),n/2048*7);g=fbm(n,70,6,3)
    h=(e*(.25+1.15*r**2)*30+f*2.6)*ss(0,12,d)+ss(0,1.6,d)*1.6
    # climate, by our own rules: cold north, dry south-east, grass in the middle of the east
    w=Z+(fbm(n,10,5,41)-.5)*70;v=X+(fbm(n,10,5,42)-.5)*90
    t=mix(col(78,92,58)[None,None],col(112,118,72),ss(.35,.65,g))
    t=mix(t,col(56,74,48),ss(.5,.62,fbm(n,46,6,4))*.75)
    steppe=ss(20,90,v)*ss(-60,-10,w);t=mix(t,mix(col(150,140,78)[None,None],col(176,160,94),g),steppe*.92)
    dry=ss(60,130,v)*ss(-30,-90,w);t=mix(t,mix(col(176,142,92)[None,None],col(200,168,112),g),dry)
    red=np.exp(-(((v-318)/84)**2+((w+92)/64)**2)**1.5);t=mix(t,mix(col(150,72,46)[None,None],col(182,96,60),ss(.35,.65,g)),np.clip(red*1.15,0,1))
    dorne=ss(-196,-232,w)*(X<-150);t=mix(t,col(186,152,100),dorne*.9)
    t=mix(t,col(118,104,92),ss(8,17,h+(g-.5)*7)*.8)
    cold=ss(170,330,w)*(X<-120);t=mix(t,mix(col(150,160,160)[None,None],col(222,230,238),ss(.3,.62,g+.25*cold)),cold)
    t=mix(t,col(226,232,238),ss(24,36,h+(g-.5)*8)*.9)
    # the Wall: a plain bright ridge of ice (our own simple line, coast to coast)
    wl=np.exp(-((Z-392-5*np.sin(X/24))/2.0)**2)*(X<-150)*ss(0,2,d)
    if gap: wl=wl*np.clip(np.abs(X+262+3*np.sin(Z*1.7))/5-3.0,0,1)  # the hole in the Wall, for scenes 16+
    h+=wl*7;t=mix(t,col(196,228,246),np.clip(wl*1.6,0,1))
    h=cv2.GaussianBlur(h,(0,0),n/2048*1.1);t=t*shade(h,S,1.5,.40)[...,None]*1.04
    sea=mix(col(48,86,104)[None,None],col(15,32,48),ss(0,46,sd))*(1+.12*(fbm(n,140,4,9)-.5))[...,None]
    sea+=(np.exp(-(sd/1.3)**2)*52+np.exp(-((sd-4.4)/.8)**2)*13)[...,None]
    np.save(name+'_h.npy',cv2.resize(h,(2048,2048),interpolation=cv2.INTER_AREA).astype(np.float32));np.save(name+'_t.npy',np.clip(mix(sea,t,np.clip(m*1.,0,1)),0,255).astype(np.uint8))
    cv2.imwrite('map_flat.jpg',cv2.resize(np.clip(mix(sea,t,m),0,255).astype(np.uint8)[::-1],(1400,1400),interpolation=cv2.INTER_AREA))
if __name__=='__main__':
    import sys;n=int(sys.argv[1]) if len(sys.argv)>1 else 2048  # 2048 = draft, 4096 = final
    world(n=n);world(n=n,name='gap',gap=True)
