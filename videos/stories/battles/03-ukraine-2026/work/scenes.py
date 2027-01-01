"""Ukraine 2026: all scenes. Each one is a pure function of scene time t."""
from lib import *
import lib,json
from geo import *
from worlds import EASTC
HAZE=(120,134,142);RUS=(.93,.45,.40);OFF=[0.,0.];AM=(1.,.76,.44)
def gp(lo,la): x,z=g(lo,la);return x-OFF[0],z-OFF[1]
def lp(n): return gp(*PL[n])
def fa(t,a,b=1e9,d=.35): return ss(a,a+d,t)*(1-ss(b-.3,b,t))
def ln(p,col,w,a=1,close=False,dash=None):
    p=[q for q in p if q]
    if len(p)<2 or a<=.01: return
    c.set_line_join(cr.LINE_JOIN_ROUND);c.set_line_cap(cr.LINE_CAP_ROUND)
    if dash: c.set_dash(dash)
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];close and c.close_path();c.set_line_width(w);c.set_source_rgba(*col,a);c.stroke();c.set_dash([])
def fill(p,col,a):
    if not p or not all(p) or a<=.005: return
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path();c.set_source_rgba(*col,a);c.fill()
def front(t,k=1.,river=True,al=1.,run=None):
    if al<=.01: return
    F=[gp(*q) for q in FRONT+(RIVER if river else [])];p=[]
    for a,b in zip(F,F[1:]): p+=[P(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u) for u in np.linspace(0,1,6)]
    g_=1+.15*math.sin(t*4)
    for w,a,cl in((34*g_,.10,GO),(20*g_,.18,GO),(11,.75,INK),(6,1,(1.,.93,.74))): ln(p,cl,w*k,a*al)
    if run is not None:      # a glow that travels along the line
        i=int((run%1)*(len(p)-1));q=p[i]
        if q:
            m=math.sin(math.pi*(run%1))
            for R,a in((46,.10),(26,.22),(11,.8)): c.arc(*q,R*k,0,7);c.set_source_rgba(1.,.95,.78,a*al*m);c.fill()
def veil(a): c.rectangle(0,0,W,H);c.set_source_rgba(*INK,a);c.fill()
def drone(x,y,s,a=1,t=0,seed=0):
    """quadcopter seen from a little above"""
    if a<=.01: return
    c.save();c.translate(x,y);c.rotate(.10*math.sin(t*2+seed));c.scale(1,.62)
    for i in range(4):
        an=math.pi/4+i*math.pi/2;X,Y=math.cos(an)*s,math.sin(an)*s;c.move_to(0,0);c.line_to(X,Y);c.set_line_width(s*.16);c.set_source_rgba(.10,.12,.15,a);c.stroke()
        c.arc(X,Y,s*.50,0,7);c.set_source_rgba(.86,.90,.94,.38*a);c.fill();c.arc(X,Y,s*.50,0,7);c.set_source_rgba(.95,.97,1,.75*a);c.set_line_width(s*.05);c.stroke()
        b=t*21+i;c.move_to(X-math.cos(b)*s*.46,Y-math.sin(b)*s*.46);c.line_to(X+math.cos(b)*s*.46,Y+math.sin(b)*s*.46);c.set_line_width(s*.07);c.set_source_rgba(.95,.97,1,.55*a);c.stroke();c.arc(X,Y,s*.11,0,7);c.set_source_rgba(.10,.12,.15,a);c.fill()
    c.arc(0,0,s*.34,0,7);c.set_source_rgba(.17,.20,.24,a);c.fill();c.arc(0,s*.12,s*.11,0,7);c.set_source_rgba(1,.36,.28,a*(.6+.4*math.sin(t*5+seed)));c.fill();c.restore()
def cam(x,z,d,yw,pt): E_.cam(float(x),float(z),float(d),float(yw),D(pt),D(40));E_.terrain();sf.mark_dirty();grad(0,400,.92,0)
def disc(x,z,R,n=60): return [P(x+R*math.cos(i*6.2832/n),z+R*math.sin(i*6.2832/n)) for i in range(n)]
def ck(K,t):
    """camera keys given as (t, lon, lat, dist, yaw, pitch)"""
    lo,la,d,yw,pt=keys(K,t);x,z=gp(lo,la);return x,z,d,yw,pt
SK='Front line: approximate, own sketch from public reports, late Dec 2026.'
HK0=(35.7,47.95,1560,.0,57)
def scene_H(t):
    tt=t if t<9 else t-16.6
    cam(*ck([(0,)+HK0,(4.4,35.9,48.05,1330,.05,55),(4.5,33.2,48.2,2900,-.05,62),(10,33.2,48.2,2900,-.05,62),(15.6,)+HK0,(16.6,)+HK0],t));front(tt,1.25,run=tt*.22)
    x,z=gp(36.02,49.05);R=math.sqrt(105.4/math.pi);p=disc(x,z,R);q=P(x,z)
    for o in(0,.5): u=(tt*.7+o)%1;c.arc(*q,16+80*u,0,7);c.set_source_rgba(*GO,(1-u)*.9);c.set_line_width(5);c.stroke()
    fill(p,GO,1);ln(p,INK,2,1,True)
    label('Paris',x,z,1,GO,-130,-140,sub='drawn to the same scale',dot=False,size=54)
    hud(t,'Net gain in 2026: about 106 sq km (ISW estimate). City of Paris: 105.',SK)
ARW=[[(30.1,52.4),(29.9,51.4),(30.25,50.72)],[(34.4,52.2),(33.2,51.3),(31.3,50.72)],[(37.2,51.2),(36.8,50.6),(36.35,50.10)],[(40.6,49.7),(39.4,49.35),(38.3,49.05)],[(33.9,45.5),(33.5,46.25),(32.75,46.62)],[(34.5,45.6),(34.8,46.5),(35.7,46.95),(37.2,47.0)]]
def smooth(p,n=8):
    p=np.array([p[0]]+list(p)+[p[-1]],float);o=[]
    for i in range(1,len(p)-2):
        for u in np.linspace(0,1,n,endpoint=False): a,b,d,e=p[i-1:i+3];o.append(.5*((2*b)+(-a+d)*u+(2*a-5*b+4*d-e)*u*u+(-a+3*b-3*d+e)*u**3))
    return [tuple(q) for q in o+[p[-2]]]
def legend(y,cl,a_,b_,al):
    if al<=.01: return
    X=64;c.rectangle(X,y-34,40,40);c.set_source_rgba(*cl,al);c.fill_preserve();c.set_source_rgba(*INK,al);c.set_line_width(3);c.stroke();font('Alegreya Sans Bold',42);text(a_,X+58,y,PA,al);font('Alegreya Sans Medium',34);text(b_,X+58,y+38,(.80,.84,.88),al)
def scene_M(t):
    x,z,d,yw,pt=ck([(0,32.4,48.4,3700,.06,60),(3.6,31.35,47.7,3260,.0,62),(8,31.6,47.75,3080,-.03,62)],t);k=ss(4.5,5.6,t)
    if k<1: swap('ua0');cam(x,z,d,yw,pt)
    if 0<k<1: a=fb.copy()
    if k>0: swap('ua');cam(x,z,d,yw,pt)
    if 0<k<1: cv2.addWeighted(a,1-k,fb,k,0,fb);sf.mark_dirty()
    front(t,.75,al=ss(5.0,5.8,t))
    for n,lo,la in(('Russia',38.6,52.0),('Belarus',28.0,52.9),('Black Sea',32.2,44.0)): p=P(*gp(lo,la));font('Grenze Medium',44);p and text(n,*p,PA,.55*(1 if n!='Belarus' else 1-k),'c')
    for i,q in enumerate(ARW): u=ss(.5+i*.22,2.3+i*.25,t);u>0 and path([gp(*w) for w in smooth(q)],u,RUS,10,1-ss(4.2,4.7,t))
    if t<4.8: legend(300,(.90,.70,.64),'Already held since 2014','Crimea and part of Donbas',1-ss(4.3,4.7,t))
    else: legend(300,RUS,'Held by Russia now: about 19%','of Ukraine, Crimea included',ss(4.9,5.3,t));legend(396,(.90,.70,.64),'About 7 points of that','already held before February 2022',ss(5.8,6.2,t))
    label('Kyiv',*gp(30.523,50.45),1,PA,-70,70,size=38)
    if t<4.6: hud(t,'Arrows: main directions of the attack, simplified.')
    else: hud(t,'AFP analysis of ISW data, December 2026.',SK+' Small border strips not shown.')
def scene_N(t):
    x,z=gp(33.4,49.0);cam(x,z,765+40*(1-ss(0,17,t)),.03*math.sin(t*.25),64);veil(.60);z0=z-22;X=x-137
    for i,(A,n,s,cl,dy,t0) in enumerate(((4866,'4,866','2025, ISW',PA,60,1.0),(106,'106','2026, ISW',GO,60,6.9),(950,'845 to 1,050','2026, DeepState',BY,300,9.9),(8352,'8,352','2026, Moscow’s claim',RUS,60,12.4))):
        L0=math.sqrt(A);k=ss(t0,t0+(1.2 if i in(0,3) else .7),t);L=L0*max(k,.001);al=ss(t0,t0+.25,t)
        if al>0:
            p=[P(X,z0),P(X+L,z0),P(X+L,z0+L),P(X,z0+L)];fill(p,cl,(.92 if i<3 else .16)*al);ln(p,INK if i<3 else cl,3 if i<3 else 6,al,True,None if i<3 else [22,18])
            q=[P(X,z0+L0),P(X+L0,z0+L0)];cx=(q[0][0]+q[1][0])/2;top=q[0][1];tx=ss(t0+.5,t0+.9,t);font('Grenze Bold',74 if i!=2 else 58);yy=top-dy
            if i in(1,2): ln([(cx,top-8),(cx,yy+44)],cl,3,.9*tx)
            text(n,cx,yy-10,cl,tx,'c');font('Alegreya Sans Bold',32);text(s,cx,yy+28,PA,tx,'c')
            if i==1 and t<9.2:      # tiny block: a ring points at it
                b=P(X+L0/2,z0+L0/2);u=(t*.9)%1;c.arc(*b,24+60*u,0,7);c.set_source_rgba(*GO,(1-u)*.9*al*(1-ss(8.8,9.2,t)));c.set_line_width(5);c.stroke()
            if i==3: m=(P(X,z0)[1]+q[0][1])/2;font('Alegreya Sans Bold',36);[text(w_,cx,m-22+j*42,PA,ss(14.4,14.9,t),'c') for j,w_ in enumerate(('Independent','maps do not','support this'))]
        X+=L0+(25 if i!=1 else 30)
    font('Alegreya Sans Bold',40);text('Net gain in square kilometres, all to one scale',64,300,PA,ss(.4,.9,t))
    hud(t,'ISW, 2026 figure to 25 Dec; DeepState map counts, Nov and Dec 2026; Russian claim, Dec 2026.')
def band(R):
    """outline of everything within R km of the front, as ground polygons"""
    n,S=1100,1100.
    if band.d is None: m=np.ones((n,n),np.uint8);F_=np.array([[(a-EASTC[0])/S*n+n/2,(b-EASTC[1])/S*n+n/2] for a,b in (g(*q) for q in FRONT)],np.int32);cv2.polylines(m,[F_],False,0,1);band.d=cv2.GaussianBlur(cv2.distanceTransform(m,cv2.DIST_L2,5)*S/n,(0,0),4)
    k,_=cv2.findContours((band.d<R).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);return [((q[:,0,:]-n/2)*S/n)[::3] for q in k if len(q)>40]
band.d=None
KD=((36.80,48.80),(37.18,48.84),(36.55,48.52),(37.38,48.18),(36.62,48.12),(37.62,48.30),(37.05,48.05),(36.66,48.33))
def scene_K(t):
    cam(*ck([(0,36.6,48.2,820,-.10,62),(2.8,37.05,48.42,360,.10,52),(8,37.12,48.47,318,.17,54)],t))
    for R,a,t0 in((32,.20,4.5),(16,.26,2.9)):
        k=ss(t0,t0+1.5,t);r=16+16*k if R==32 else 16*k
        if k>0 and r>3:
            for q in band(r):
                p=[P(float(a_),float(b)) for a_,b in q];p=[w for w in p if w and -4000<w[0]<5000 and -4000<w[1]<6000];fill(p,(1.,.55,.20),a*k);ln(p,(1.,.72,.38),4,.85*k,True,[18,14])
    front(t,1.5,False,run=t*.2+.3)
    for i,(lo,la) in enumerate(KD):
        k=ss(3.1+i*.16,3.6+i*.16,t);a=t*.8+i*1.7;X,Z=gp(lo,la);X+=5*math.cos(a);Z+=5*math.sin(a);s,q=P(X,Z),P(X,Z,9+30*(1-k))
        if k>0 and s and q: c.save();c.translate(*s);c.scale(1,.5);c.arc(0,0,30,0,7);c.restore();c.set_source_rgba(0,0,0,.30*k);c.fill();drone(*q,30,k,t,i)
    for n,dx,dy,cl in(('Pokrovsk',70,70,RUS),('Dobropillia',-60,-70,BY),('Kramatorsk',40,-90,BY),('Kostiantynivka',-60,-55,PA)): label(n,*lp(n),ss(1.8,2.4,t),cl,dx,dy,size=36)
    if t<2.8: hud(t,SK)
    else: hud(t,'NPR, October 2026. Zone drawn to scale (16 to 32 km), drones are not.',SK)
    a=ss(5.0,5.5,t);font('Grenze Bold',56);text('10 to 20 miles',64,300,AM,a);font('Alegreya Sans Bold',36);text('watched by drones, on each side',64,344,PA,a)
# ---------- the imaginary field
SOL=[(-6,-17),(3,-9),(-8,-1),(1,8),(-6,17),(4,26)]
def mv(i,p,q,kv=20):
    """move agent i to p; q = where it is 1/kv s later (gives heading and stride)"""
    E_.movag(i,float(p[0]),float(p[1]));vx,vz=(q[0]-p[0])*kv,(q[1]-p[1])*kv;E_.agst(i,0,float(vx),float(vz) if abs(vx)+abs(vz)>1e-3 else 1e-4)
def initZ():
    E_.clearag();E_.setph(4.8);r=np.random.default_rng(4);initZ.G=[]
    for i in range(84):
        a,b=i%6,i//6;m=(-3+(b%7-3)*7.4+(a%2)*3.4+r.normal(0,.5),12+(b//7-.5)*26+(a//2-1)*6.6+r.normal(0,.5))      # 14 squads of six, massed
        if b==3: e=SOL[a]
        else: an=(b-3)*2*math.pi/14+.35;R=150+30*r.random();e=(m[0]+R*math.sin(an)+(a%2)*8,m[1]+R*math.cos(an)+(a//2)*9)
        s=(m[0]*1.5+r.normal(0,3),m[1]*1.45-6+r.normal(0,3));initZ.G.append((E_.addag(m[0],m[1],0,0),s,m,e,b==3,r.random()))
def cone(q,tx,tz,R,a):
    g_=disc(tx,tz,R,40)
    if q and all(g_) and a>.01: l=min(g_,key=lambda k:k[0]);r=max(g_,key=lambda k:k[0]);i,j=g_.index(l),g_.index(r);n=len(g_);A_=[g_[(i+k)%n] for k in range((j-i)%n+1)];B_=[g_[(i-k)%n] for k in range((i-j)%n+1)];lo=max(A_,B_,key=lambda v:sum(p[1] for p in v)/len(v));fill([q]+lo,AM,.17*a);fill(g_,AM,.10*a);ln(g_,AM,3,.75*a,True)
def dial(cx,cy,R,h,a):
    """clock face, h = hours past twelve"""
    if a<=.01: return
    c.arc(cx,cy,R,0,7);c.set_source_rgba(*INK,.88*a);c.fill_preserve();c.set_source_rgba(*PA,a);c.set_line_width(5);c.stroke()
    c.move_to(cx,cy);c.arc(cx,cy,R*.86,-math.pi/2,-math.pi/2+h/12*2*math.pi);c.close_path();c.set_source_rgba(*GO,.42*a);c.fill()
    for i in range(12): n=i*math.pi/6;ln([(cx+math.cos(n)*R*.80,cy+math.sin(n)*R*.80),(cx+math.cos(n)*R*.90,cy+math.sin(n)*R*.90)],PA,4,a)
    for v,l,w,cl in((h/12,.52,9,GO),(h%1,.76,5,PA)): n=v*2*math.pi-math.pi/2;ln([(cx,cy),(cx+math.cos(n)*R*l,cy+math.sin(n)*R*l)],cl,w,a)
def scene_Z(t):
    x,z,d,yw,pt=keys([(0,-2,8,262,.10,46),(4.5,-3,10,226,.18,46),(6.9,-1,3,104,.26,39),(8.2,-1,6,100,.26,39),(12,-1,13,94,.32,38)],t);cam(x,z,d,yw,pt)
    w=lambda T:max(0,T-5.6)*2.0
    def pos(G_,T):
        i,s,m,e,own,q=G_;u=ss(0,1.8,T);k=ss(4.5+q*.3,7.0+q*.3,T);x_,z_=[s[j]+(m[j]-s[j])*u+(e[j]-m[j])*k for j in(0,1)];return x_,z_+(w(T) if own else 0)
    for G_ in initZ.G: mv(G_[0],pos(G_,t),pos(G_,t+.05))
    E_.agents(t,1.);E_.grade(.93,.95,1.04,4);sf.mark_dirty();zz=w(t)
    if t<5.6:      # the mass is seen at once
        for i,(sx,sz,ox,oz) in enumerate(((-70,60,-14,10),(64,70,14,20),(-58,-26,-12,-8),(60,-14,12,2),(4,104,0,28))):
            k=ss(.9+i*.3,2.0+i*.3,t);v=1-ss(4.7,5.5,t);X=sx*(1.9-1.15*k);Z=12+(sz-12)*(1.9-1.05*k);Q=P(X+2*math.sin(t*1.3+i),Z,30);l=ss(1.6+i*.3,2.2+i*.3,t)*v
            cone(Q,ox+7*math.sin(t*1.1+i*2),oz+6*math.cos(t*.9+i),15,l)
        for i,(sx,sz,ox,oz) in enumerate(((-70,60,-14,10),(64,70,14,20),(-58,-26,-12,-8),(60,-14,12,2),(4,104,0,28))):
            k=ss(.9+i*.3,2.0+i*.3,t);v=1-ss(4.7,5.5,t);Q=P(sx*(1.9-1.15*k)+2*math.sin(t*1.3+i),12+(sz-12)*(1.9-1.05*k),30);Q and drone(*Q,48,v*ss(.6,1.,t),t,i)
    if t>5.6:
        v=ss(6.2,7.0,t)
        for i,(X,Z,up,s,sw) in enumerate(((-13,20,14,70,0),(14,17,13,62,1))):
            X+=5*math.sin(t*.7+i*2);b=ss(7.7,8.7,t);Z+=zz+3*math.sin(t*.9+i)-9*b;X-=7*b*i;q=P(X,Z,up-4*b);tx,tz=[(-8,-1+zz),(1,8+zz)][i];cone(q,tx+7*math.sin(t*.8+i*2.2),tz+6*math.cos(t*.7+i),5.5,v);q and drone(*q,s,v,t,i)
    if t>8.2:
        a=ss(8.4,8.8,t);u=ss(8.6,11.4,t);font('Grenze Bold',92);text(f'{int(round(u*100))*10:,} m',64,352,PA,a);font('Alegreya Sans Bold',38);text('one kilometre on foot',64,402,GO,a)
        dial(W-150,372,88,4*u,a);font('Alegreya Sans Bold',38);text(f'{min(4,int(u*4+.02))} h',W-262,386,GO,a,'r')
        hud(t,'A Ukrainian brigade spokesman, NPR, October 2026.','Illustration. Not a real place; figures and drones are not to scale.')
    elif t<4.6: hud(t,'Rob Lee, Foreign Policy Research Institute, via NPR, October 2026.','Illustration. Not a real place; figures and drones are not to scale.')
    else: hud(t,'Group size: Reuters, July 2025. Drones: NPR, October 2026.','Illustration. Not a real place; figures and drones are not to scale.')
def P3(x,y,z): o=(F*3)();return (o[0],o[1],o[2]) if E_.proj(x,y,z,o) else None
def box(x,z,y0,w,l,h,hd,col,ox=0,oz=0):
    """shaded box on the ground: ox along its heading, oz across"""
    u=(math.cos(hd),math.sin(hd));v=(-u[1],u[0]);G_=E_.hgt(x,z)+y0;K=[P3(x+u[0]*(ox+a*l/2)+v[0]*(oz+b*w/2),G_+e*h,z+u[1]*(ox+a*l/2)+v[1]*(oz+b*w/2)) for e in(0,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    if not all(K): return
    fs=[((4,5,6,7),1.18),((0,1,5,4),.72),((1,2,6,5),.88),((2,3,7,6),.80),((3,0,4,7),.62)];o=[]
    for f_,s in fs:
        q=[K[i] for i in f_];o.append((-sum(i[2] for i in q),[(i[0],i[1]) for i in q],s))
    for _,q,s in sorted(o,key=lambda k:k[0]): fill(q,tuple(min(1,k*s) for k in col),1);ln(q,INK,2,.55,True)
def robot(x,z,hd,t,load,t_=0):
    s=[P(x+math.cos(a)*5.9,z+math.sin(a)*4.4) for a in np.linspace(0,6.28,30)];fill(s,(0,0,0),.30);b=.10*math.sin(t*17)
    far=1 if math.cos(hd)>0 else -1
    for sd in(far,-far):
        if sd==-far: box(x,z,1.4+b,5.0,8.6,1.7,hd,(.36,.40,.28))
        box(x,z,0,1.7,9.6,2.3,hd,(.17,.18,.18),oz=sd*3.0)
        for i in range(5):      # wheels on the near side
            if sd==-far: u=(math.cos(hd),math.sin(hd));o=-3.7+i*1.85;q=P(x+u[0]*o+u[1]*3.95*far,z+u[1]*o-u[0]*3.95*far,1.05);q and (c.arc(*q,8.2,0,7),c.set_source_rgba(.42,.44,.42,1),c.fill(),c.arc(*q,3.2,0,7),c.set_source_rgba(.12,.13,.13,1),c.fill())
    if load=='food':
        for ox,oz,h,cl in((-2.3,1.1,2.2,(.62,.47,.28)),(-2.3,-1.2,2.0,(.68,.53,.33)),(.3,1.1,1.9,(.66,.50,.30)),(.3,-1.2,2.3,(.58,.44,.26))): box(x,z,3.1+b,2.1,2.4,h,hd,cl,ox,oz)
        box(x,z,3.1+b,3.2,1.5,2.6,hd,(.52,.66,.78),2.7,0)
    else:
        box(x,z,3.5+b,3.6,9.4,.35,hd,(.78,.74,.62));box(x,z,3.9+b,2.5,5.6,.8,hd,(.44,.52,.44),-1.0,0);box(x,z,3.9+b,2.3,1.7,.8,hd,(.93,.92,.88),3.3,0)
def initB():
    E_.clearag();E_.setph(4.8);initB.G=[(E_.addag(0.,0.,0,0),dx,dz) for dx,dz in((0,0),(5.5,-3.2),(8,3.5))]
def road(x): return np.interp(x,[-350,-150,20,180,350],[-60,-20,30,40,90])
def scene_B(t):
    x,z,d,yw,pt=keys([(0,88,34,112,.10,34),(4.4,98,33,96,-.06,32)],t);cam(x,z,d,yw,pt)
    for i,dx,dz in initB.G: p=(110+dx,42.5+dz);mv(i,p,p)
    E_.agents(t,1.);E_.grade(.95,.96,1.03,3);sf.mark_dirty()
    a=74+25*ss(-.8,2.6,t);robot(a,float(road(a))+4.5,.06,t,'food') if a<200 else None
    if t>1.3: b=126-16*max(0,t-1.3);robot(b,float(road(b))-9.5,.06+math.pi,t,'st')
    Q=P(66+4*math.sin(t),70,24);Q and drone(*Q,40,.9,t,2)
    label('Food',a-1,float(road(a))+4.5,fa(t,.5,4.2),GO,-50,-120,up=6,size=40,dot=False)
    if t>1.3: label('Wounded',b,float(road(b))-9.5,fa(t,2.4),PA,70,150,up=1,size=40,dot=False)
    hud(t,'NPR, October 2026.','Illustration. Not a real place; robots are not a real model.')
# ---------- night maps
CIT=['Kyiv','Kharkiv','Odesa','Dnipro','Lviv','Zaporizhzhia','Kryvyi Rih','Mykolaiv','Kherson','Sumy','Poltava','Vinnytsia','Zhytomyr','Chernihiv','Cherkasy','Kramatorsk']
def lights(t,names,k=1,on=lambda i:1.):
    for i,n in enumerate(names):
        x,z=lp(n);R=(34 if n in('Kyiv','Kharkiv','Odesa','Dnipro','Lviv') else 22)*k;f=(.9+.1*math.sin(t*3+i*2.1))*on(i)
        for q,a in((2.6,.20),(1.2,.45),(.42,.95)): f>.01 and E_.puff(x,E_.hgt(x,z)+2,z,R*q,a*f,255,196+30*(q<1),110+80*(q<1))
def scene_C(t):
    cam(*ck([(0,36.6,47.9,1250,.10,55),(4.0,31.35,47.55,3260,.0,62),(13.6,31.6,47.6,3020,-.05,62)],t));E_.grade(.30,.36,.52,10);lights(t,CIT,on=lambda i:ss(.5+i*.17,1.1+i*.17,t));sf.mark_dirty();front(t,.55+.5*(1-ss(0,3.5,t)))
    a=fa(t,5.6,10.2,.6);b=fa(t,7.6,10.2,.6)
    if t<10.3: font('Grenze Bold',150);text('3,305',64,372,PA,a);font('Alegreya Sans Bold',42);text('civilians killed',64,424,GO,a);font('Grenze Bold',104);text('18,654',W-64,372,PA,.95*b,'r');font('Alegreya Sans Bold',42);text('injured',W-64,424,GO,b,'r')
    if t>10:
        for i,(y,v,s,cl) in enumerate(((13629,'2025',PA,0),(21959,'2026',GO,0))):
            k=ss(10.3+i*.6,11.3+i*.6,t);Y=282+i*92;al=ss(10.2+i*.5,10.5+i*.5,t);font('Grenze Bold',58);text(v,64,Y+46,s,al);L=(W-64-210-190)*y/21959*k;c.rectangle(210,Y,max(L,1),60);c.set_source_rgba(*s,.92*al);c.fill();font('Grenze Bold',52);text(f'{y:,}',210+L+18,Y+46,s,al*ss(.6,1,k))
        font('Alegreya Sans Bold',36);text('civilians killed or injured, January to November',64,484,PA,ss(10.4,10.8,t))
    if t<4.2: hud(t,SK)
    elif t<10: hud(t,'Verified by the UN in Ukraine; a minimum. January to November 2026.','Inside Russia, Moscow reports 427 civilians killed, June to November (not verified).')
    else: hud(t,'Verified by the UN in Ukraine, January to November of each year.')
KOM=(35.525,47.719)
def scene_S(t):
    cam(*ck([(0,35.46,47.64,262,-.12,56),(6.4,35.50,47.68,196,-.05,54)],t));E_.grade(.34,.38,.52,8);X,Z=gp(*KOM);k=ss(.5,1.6,t)*(1-.72*ss(3.0,4.6,t))
    for q,a in((7,.22),(3.2,.45),(1.1,.95)): E_.puff(X,E_.hgt(X,Z)+1,Z,q,a*k,255,214,150)
    sf.mark_dirty();front(t,1.0);label('Komyshuvakha',X,Z,ss(.7,1.2,t),GO,70,-150,sub='2 November 2026',size=50);label('Zaporizhzhia',*lp('Zaporizhzhia'),.9,PA,-30,-80,size=36);label('Orikhiv',*lp('Orikhiv'),.9,PA,40,-90,size=36)
    hud(t,'Verified by the UN: at least 67 civilians killed, in an attack by Russian forces.',SK)
# ---------- why it matters
def flag(x,y,w,k,a,t):
    """small waving table flag: 0 Ukraine, 1 United States, 2 Russia"""
    if a<=.01: return
    h=w*.62;n=24;c.rectangle(x-6,y-6,6,h+92);c.set_source_rgba(.80,.80,.78,a);c.fill()
    ST=[((0.,.34,.72),(1.,.84,0.)),[(.70,.13,.20) if i%2==0 else (.97,.97,.96) for i in range(13)],((.97,.97,.96),(.0,.22,.65),(.84,.17,.12))][k]
    for i in range(n):
        dy=math.sin(t*4-i*.32+k)*w*.022*i/n*2;s=1+.10*math.sin(t*4-i*.32+k+1.2)
        for j,cl in enumerate(ST): c.rectangle(x+w*i/n,y+dy+h*j/len(ST),w/n+.8,h/len(ST)+.6);c.set_source_rgba(*[min(1,q*s) for q in cl],a);c.fill()
        if k==1 and i<n*.42: c.rectangle(x+w*i/n,y+dy,w/n+.8,h*7/13);c.set_source_rgba(.16,.18,.40,a);c.fill();i%2==0 and [(c.arc(x+w*(i+.5)/n,y+dy+h*(q+.5)/9.6,w*.011,0,7),c.set_source_rgba(1,1,1,a),c.fill()) for q in range(5)]
def donbas():
    """[outline rings], [parts Russia does not hold], as km points; region borders from OpenStreetMap"""
    if donbas.v: return donbas.v
    n,S=3000,600.;cx,cz=g(38.3,48.4);q=lambda P_:np.array([[((x-cx)/S+.5)*n,((z-cz)/S+.5)*n] for x,z in P_],np.int32);m=np.zeros((n,n),np.uint8)
    for k in('Donetsk','Luhansk'):
        G=json.load(open(f'reg_{k}.json'))[0]['geojson'];R=G['coordinates'][0] if G['type']=='Polygon' else max((r[0] for r in G['coordinates']),key=len);cv2.fillPoly(m,[q([g(*p[:2]) for p in R])],255)
    u,h,_=masks(n,S,cx,cz);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));m[u<128]=0;rest=((m>0)&(h<128)).astype(np.uint8);rest=cv2.morphologyEx(rest,cv2.MORPH_OPEN,np.ones((15,15),np.uint8));un=lambda k:[((a-n/2)*S/n+cx,(b-n/2)*S/n+cz) for a,b in cv2.approxPolyDP(k,2,True)[:,0,:]]
    f=lambda M,A:[k for k in cv2.findContours(M,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0] if cv2.contourArea(k)*(S/n)**2>A];rr=f(rest,0);donbas.areas=sorted((round(cv2.contourArea(k)*(S/n)**2) for k in rr),reverse=True);donbas.tot=(m>0).sum()*(S/n)**2;donbas.v=([un(k) for k in f(m,3000)],[un(k) for k in f(rest,1000)]);return donbas.v
donbas.v=None
def scene_D(t):
    cam(*ck([(0,34.6,47.7,2000,-.06,58),(2.6,35.0,47.75,1720,.0,57),(5.6,35.4,47.8,1600,.03,57),(7.2,37.75,48.15,860,.05,58),(10,37.8,48.2,790,.0,58)],t));k=ss(5.6,7.0,t);E_.grade(.42+.42*k,.47+.38*k,.60+.28*k,6);sf.mark_dirty()
    if k>0:
        O,R=donbas()
        for r in R:
            p=[P(*q) for q in r]
            if all(p):
                a=ss(6.6,7.2,t);fill(p,GO,.30*a);c.save();c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path();c.clip();s=(t*14)%36
                for j in range(-30,90): c.move_to(j*36+s,0);c.line_to(j*36+s-1300,1300)
                c.set_source_rgba(*GO,.55*a);c.set_line_width(7);c.stroke();c.restore();ln(p,GO,5,a,True)
        for r in O: ln([P(*q) for q in r],INK,11,.6*k,True);ln([P(*q) for q in r],PA,5,.95*k,True,[20,14])
    front(t,1.5-.2*k,run=t*.24)
    a=fa(t,2.8,5.9)
    if a>0:
        for i,q in enumerate((0,1,2)): flag(196+i*262,292+20*(1-ss(2.7+i*.2,3.2+i*.2,t)),170,q,a*ss(2.7+i*.2,3.1+i*.2,t),t)
        c.rectangle(130,470,820,20);c.set_source_rgba(.44,.31,.21,a);c.fill();c.rectangle(130,490,820,12);c.set_source_rgba(.28,.19,.13,a);c.fill();[(c.rectangle(xx,502,22,52),c.set_source_rgba(.28,.19,.13,a),c.fill()) for xx in(170,888)]
        font('Alegreya Sans Bold',36);c.rectangle(170,558,740,54);c.set_source_rgba(*INK,.80*a*ss(3.6,4.0,t));c.fill();text('Last round: Abu Dhabi, 10 to 11 November',540,596,PA,a*ss(3.6,4.0,t),'c')
    label('Donbas',*gp(38.75,48.02),ss(6.4,6.9,t),PA,60,130,sub='Donetsk and Luhansk regions',dot=False,size=44)
    font('Grenze Bold',56)
    for s_,y,cl,a in(('Russia demands this part',300,GO,ss(7.0,7.4,t)),('Ukraine refuses',382,BY,ss(8.75,9.1,t))): c.rectangle(44,y-52,width(s_)+40,74);c.set_source_rgba(*INK,.84*a);c.fill();text(s_,64,y,cl,a)
    if t<2.6: hud(t,SK)
    elif t<5.8: hud(t,'Al Jazeera, 11 November 2026. The United States mediates.',SK)
    else: hud(t,SK,'Region borders © OpenStreetMap contributors.')
def initW():
    E_.clearag();E_.setph(4.8);r=np.random.default_rng(9);initW.G=[(E_.addag(0.,0.,0,5),sd,i*8.5+r.normal(0,.7),r.normal(0,.6)) for sd in(-1,1) for i in range(22)]
def scene_W(t):
    x,z,d,yw,pt=keys([(0,-92,-90,150,-.34,38),(3.6,-92,-84,130,-.20,36)],t);cam(x,z,d,yw,pt)
    for i,sd,o,j in initW.G:
        f=lambda T:(-96+sd*7+j,-84+sd*(o-110+T*13));mv(i,f(t),f(t+.05))
    E_.agents(t,1.);E_.grade(.97,.96,.98,2);sf.mark_dirty()
    a=ss(.9,1.3,t);font('Grenze Bold',92);text('1,002 each',64,340,PA,a);font('Alegreya Sans Bold',38);text('prisoners freed,',64,390,GO,a);text('15 and 16 December',64,434,GO,a)
    hud(t,'Al Jazeera and Anadolu, December 2026: the largest swap of the war.','Illustration. Not a real place.')
def scene_T(t):
    cam(*ck([(0,33.0,48.4,2700,.04,60),(3.3,32.6,48.7,2450,.0,60),(5.0,31.4,49.6,1700,-.04,57),(7,31.2,49.75,1540,-.06,57)],t));hit=5.15;E_.grade(.30,.36,.52,10);lights(t,CIT,on=lambda i:1. if i or t<hit else .55+.45*math.exp(-(t-hit)*2));K_=lp('Kyiv')
    if t>hit:
        u=t-hit
        for q,a in((120,.30),(52,.55),(20,.9)): E_.puff(K_[0],E_.hgt(*K_)+2,K_[1],q,a*math.exp(-u*1.1),255,120,80)
    sf.mark_dirty();front(t,.7,al=.55+.45*ss(3.3,3.9,t))
    if t>3.7:      # path is a sketch: no launch place is claimed
        A=gp(40.2,51.6);u=ss(3.7,hit,t);al=1-ss(hit+.5,hit+1.2,t);S_=[P(A[0]+(K_[0]-A[0])*v,A[1]+(K_[1]-A[1])*v,190*4*v*(1-v)) for v in np.linspace(max(0,u-.75),u,40)]
        for i in range(1,40): S_[i-1] and S_[i] and ln([S_[i-1],S_[i]],RUS,2+7*i/40,al*i/40)
        if S_[-1] and u<1: c.arc(*S_[-1],9,0,7);c.set_source_rgba(1,.92,.80,al);c.fill()
        if t>hit:
            for o in(0,.45): v=(t-hit-o)*.8;p=P(*K_);0<v<1 and (c.arc(*p,14+110*v,0,7),c.set_source_rgba(*RUS,(1-v)),c.set_line_width(6),c.stroke())
    label('Kyiv',*K_,1,PA,-70,-90,size=42)
    a=1-ss(3.4,3.8,t)
    if a>0: h=48*(1-ss(.5,3.2,t));font('Grenze Bold',130);text(f'{int(math.ceil(h-1e-6))} h',64,366,PA,a*ss(.1,.5,t));font('Alegreya Sans Bold',40);text('of truce left',64,418,GO,a*ss(.1,.5,t))
    a=ss(5.2,5.5,t);font('Grenze Bold',84);text('One hour later',64,336,RUS,a);font('Alegreya Sans Bold',40);text('one killed, 13 in hospital',64,392,PA,ss(5.9,6.3,t))
    hud(t,'AP, 26 December 2026. A second two-day truce began on 31 December.','Missile path is a sketch; its launch place is not known to us.')
def scene_X(t):
    cam(*ck([(0,31.6,48.4,3000,.0,62),(3.6,29.5,48.4,4000,.05,64)],t));E_.grade(.40,.45,.58,6);sf.mark_dirty();front(t,.6);veil(.34);a=ss(0,.3,t);font('Grenze Bold',118);text('What should',540,520,PA,a,'c');text('we map next?',540,640,GO,ss(.3,.6,t),'c')
    k=ss(1.3,1.7,t);y=800+8*math.sin(t*3);w,h=300,170;x=540-w/2
    if k>0:
        c.new_path();r=44
        for ax,ay,s in((x+w-r,y+r,-.5),(x+w-r,y+h-r,0),(x+r,y+h-r,.5),(x+r,y+r,1)): c.arc(ax,ay,r,s*math.pi,(s+.5)*math.pi)
        c.close_path();c.set_source_rgba(*PA,k);c.fill();fill([(x+70,y+h-6),(x+70,y+h+58),(x+136,y+h-6)],PA,k)
        for i in range(3): c.arc(x+w/2+(i-1)*70,y+h/2+9*math.sin(t*6-i*.8),17,0,7);c.set_source_rgba(*INK,k);c.fill()
    font('Grenze Bold',76);text('Tell us below',540,1130,PA,k,'c')
