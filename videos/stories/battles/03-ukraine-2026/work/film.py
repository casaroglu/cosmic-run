"""Ukraine 2026, sample frames. Every scene is a function of scene time t; samples are taken near its end state."""
from lib import *
import lib,json
from geo import *
from worlds import EASTC
HAZE=(120,134,142);RUS=(.93,.45,.40);OFF=[0.,0.]
def gp(lo,la): x,z=g(lo,la);return x-OFF[0],z-OFF[1]
def lp(n): return gp(*PL[n])
def ln(p,col,w,a=1,close=False,dash=None):
    p=[q for q in p if q]
    if len(p)<2: return
    c.set_line_join(cr.LINE_JOIN_ROUND);c.set_line_cap(cr.LINE_CAP_ROUND)
    if dash: c.set_dash(dash)
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];close and c.close_path();c.set_line_width(w);c.set_source_rgba(*col,a);c.stroke();c.set_dash([])
def fill(p,col,a):
    if not all(p): return
    c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path();c.set_source_rgba(*col,a);c.fill()
def front(t,k=1.,river=True):
    F=[gp(*q) for q in FRONT+(RIVER if river else [])];p=[]
    for a,b in zip(F,F[1:]): p+=[P(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u) for u in np.linspace(0,1,6)]
    g_=1+.15*math.sin(t*4)
    for w,a,cl in((34*g_,.10,GO),(20*g_,.18,GO),(11,.75,INK),(6,1,(1.,.93,.74))): ln(p,cl,w*k,a)
def veil(a): c.rectangle(0,0,W,H);c.set_source_rgba(*INK,a);c.fill()
def drone(x,y,s,a=1,t=0,seed=0):
    """quadcopter seen from a little above"""
    c.save();c.translate(x,y);c.rotate(.10*math.sin(t*2+seed));c.scale(1,.62)
    for i in range(4):
        an=math.pi/4+i*math.pi/2;X,Y=math.cos(an)*s,math.sin(an)*s;c.move_to(0,0);c.line_to(X,Y);c.set_line_width(s*.16);c.set_source_rgba(.10,.12,.15,a);c.stroke()
        c.arc(X,Y,s*.50,0,7);c.set_source_rgba(.86,.90,.94,.38*a);c.fill();c.arc(X,Y,s*.50,0,7);c.set_source_rgba(.95,.97,1,.75*a);c.set_line_width(s*.05);c.stroke();c.arc(X,Y,s*.11,0,7);c.set_source_rgba(.10,.12,.15,a);c.fill()
    c.arc(0,0,s*.34,0,7);c.set_source_rgba(.17,.20,.24,a);c.fill();c.arc(0,s*.12,s*.11,0,7);c.set_source_rgba(1,.36,.28,a);c.fill();c.restore()
def cam(*k): x,z,d,yw,pt=k;E_.cam(float(x),float(z),float(d),float(yw),D(pt),D(40));E_.terrain();sf.mark_dirty()
def disc(x,z,R,n=60): return [P(x+R*math.cos(i*6.2832/n),z+R*math.sin(i*6.2832/n)) for i in range(n)]
SK='Front line: approximate, own sketch from public reports, late Dec 2026.'
def scene_H(t):
    x,z=gp(35.7,47.95);cam(x,z,1560,.0,57);front(t,1.25)
    x,z=gp(36.02,49.05);R=math.sqrt(105.4/math.pi);p=disc(x,z,R);q=P(x,z);u=(t*.7)%1;c.arc(*q,16+70*u,0,7);c.set_source_rgba(*GO,(1-u)*.9);c.set_line_width(5);c.stroke();fill(p,GO,1);ln(p,INK,2,1,True)
    label('Paris',x,z,1,GO,-130,-140,sub='drawn to the same scale',dot=False,size=54)
    hud(t,'Net gain in 2026: about 106 sq km (ISW estimate). City of Paris: 105.',SK)
def scene_M(t):
    x,z=gp(31.35,47.7);cam(x,z,3260,.0,62);front(t,.75)
    for n,lo,la in(('Russia',38.6,52.0),('Black Sea',32.2,44.0)): p=P(*gp(lo,la));font('Grenze Medium',44);p and text(n,*p,PA,.55,'c')
    hud(t,'AFP analysis of ISW data, December 2026.',SK+' Small border strips not shown.')
    label('Kyiv',*gp(30.523,50.45),1,PA,-60,-80,size=38)
    y=300;X=64
    for cl,a,b in((RUS,'Held by Russia now: about 19%','of Ukraine, Crimea included'),((.90,.70,.64),'About 7 points of that','already held before February 2022')):
        c.rectangle(X,y-34,40,40);c.set_source_rgba(*cl,1);c.fill_preserve();c.set_source_rgba(*INK,1);c.set_line_width(3);c.stroke();font('Alegreya Sans Bold',42);text(a,X+58,y,PA);font('Alegreya Sans Medium',34);text(b,X+58,y+38,(.80,.84,.88));y+=96
def scene_N(t):
    x,z=gp(33.4,49.0);cam(x,z,765,.0,64);veil(.60);hud(t,'ISW to 25 Dec 2026; DeepState, Dec 2026; Russia’s defence minister, 17 Dec.');z0=z-22;X=x-137
    for i,(A,n,s,cl,dy) in enumerate(((4831,'4,831','2025, ISW',PA,60),(106,'106','2026, ISW',GO,60),(970,'891 to 1,048','2026, DeepState',BY,300),(8352,'8,352','2026, Moscow’s claim',RUS,60))):
        L=math.sqrt(A);p=[P(X,z0),P(X+L,z0),P(X+L,z0+L),P(X,z0+L)];fill(p,cl,.92 if i<3 else .16);ln(p,INK if i<3 else cl,3 if i<3 else 6,1,True,None if i<3 else [22,18])
        cx=(p[2][0]+p[3][0])/2;top=p[2][1];font('Grenze Bold',74 if i!=2 else 58);yy=top-dy
        if i in(1,2): ln([(cx,top-8),(cx,yy+44)],cl,3,.9)
        text(n,cx,yy-10,cl,1,'c');font('Alegreya Sans Bold',32);text(s,cx,yy+28,PA,1,'c')
        if i==3: font('Grenze Bold',46);m=(p[0][1]+p[2][1])/2;[text(w_,cx,m+k*46,RUS,1,'c') for k,w_ in enumerate(('not backed by','independent maps'))] if False else None;font('Alegreya Sans Bold',36);[text(w_,cx,m-22+k*42,PA,1,'c') for k,w_ in enumerate(('Independent','maps do not','support this'))]
        X+=L+(25 if i!=1 else 30)
    font('Alegreya Sans Bold',40);text('Net gain in square kilometres, all to one scale',64,300,PA)
def band(R):
    """outline of everything within R km of the front, as ground polygons"""
    if R not in band.m:
        n,S=1100,1100.;m=np.ones((n,n),np.uint8);F=np.array([[(a-EASTC[0])/S*n+n/2,(b-EASTC[1])/S*n+n/2] for a,b in (g(*q) for q in FRONT)],np.int32);cv2.polylines(m,[F],False,0,1);d=cv2.GaussianBlur(cv2.distanceTransform(m,cv2.DIST_L2,5)*S/n,(0,0),4)
        k,_=cv2.findContours((d<R).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);band.m[R]=[((q[:,0,:]-n/2)*S/n)[::3] for q in k]
    return band.m[R]
band.m={}
def scene_K(t):
    x,z=gp(37.05,48.45);cam(x,z,330,.12,54)
    for R,a in((32,.20),(16,.26)):
        for q in band(R):
            p=[P(float(a_),float(b)) for a_,b in q];p=[k for k in p if k and -4000<k[0]<5000 and -4000<k[1]<6000];fill(p,(1.,.55,.20),a);ln(p,(1.,.72,.38),4,.85,True,[18,14])
    front(t,1.5,False)
    for i,(lo,la) in enumerate(((37.02,48.72),(37.18,48.84),(36.55,48.52),(37.38,48.18),(36.62,48.12),(37.62,48.30),(37.05,48.05),(36.66,48.33))):
        a=t*.8+i*1.7;X,Z=gp(lo,la);X+=5*math.cos(a);Z+=5*math.sin(a);s,q=P(X,Z),P(X,Z,9)
        if s and q: c.save();c.translate(*s);c.scale(1,.5);c.arc(0,0,30,0,7);c.restore();c.set_source_rgba(0,0,0,.30);c.fill();drone(*q,30,1,t,i)
    for n,dx,dy,cl in(('Pokrovsk',70,70,RUS),('Dobropillia',-60,-70,BY),('Kramatorsk',40,-90,BY),('Kostiantynivka',-60,-55,PA)): label(n,*lp(n),1,cl,dx,dy,size=36)
    A,B=np.array(gp(37.14,48.42)),np.array(gp(37.14,48.42))+np.array([-.30,.954])*32;p,q=P(*A),P(*B)
    hud(t,'NPR, October 2026. Zone drawn to scale (16 to 32 km), drones are not.',SK)
    font('Grenze Bold',56);text('10 to 20 miles',64,300,(1.,.76,.44));font('Alegreya Sans Bold',36);text('watched by drones, on each side',64,344,PA)
SOL=[(-6,-17),(3,-9),(-8,-1),(1,8),(-6,17),(4,26)]
def initZ():
    E_.clearag();E_.setph(4.8);initZ.G=[(E_.addag(float(x),float(z),0,0),x,z) for x,z in SOL]
def scene_Z(t):
    cam(-1,3,98,.26,39)
    for i,x,z in initZ.G: E_.movag(i,float(x),float(z+t*2.2));E_.agst(i,0,.4,5.)
    E_.agents(t,1.);E_.grade(.93,.95,1.04,4);sf.mark_dirty()
    for i,(X,Z,up,s) in enumerate(((-13,20,14,70),(14,17,13,62),(20,70,20,42),(-26,84,24,36))):
        X+=2*math.sin(t+i);q=P(X,Z,up);tx,tz=[(-8,-1+t*2.2),(1,8+t*2.2),(12,52),(-20,60)][i];g_=disc(tx,tz,5.5,40)
        if q and all(g_):
            l=min(g_,key=lambda k:k[0]);r=max(g_,key=lambda k:k[0]);fill([q,l]+[k for k in g_ if k[1]>min(l[1],r[1])][:0]+[r],(1.,.80,.48),.16 if i<2 else .08);fill(g_,(1.,.80,.48),.20 if i<2 else .10);ln(g_,(1.,.80,.48),3,.7 if i<2 else .3,True)
        q and drone(*q,s,1,t,i)
    hud(t,'Group size: Reuters, July 2025. Drones: NPR, October 2026.','Illustration. Not a real place; figures and drones are not to scale.')
def lights(t,names,k=1):
    for i,n in enumerate(names):
        x,z=lp(n);R=(34 if n in('Kyiv','Kharkiv','Odesa','Dnipro','Lviv') else 22)*k;f=.9+.1*math.sin(t*3+i*2.1)
        for q,a in((2.6,.20),(1.2,.45),(.42,.95)): E_.puff(x,E_.hgt(x,z)+2,z,R*q,a*f,255,196+30*(q<1),110+80*(q<1))
CIT=['Kyiv','Kharkiv','Odesa','Dnipro','Lviv','Zaporizhzhia','Kryvyi Rih','Mykolaiv','Kherson','Sumy','Poltava','Vinnytsia','Zhytomyr','Chernihiv','Cherkasy','Kramatorsk']
def scene_C(t):
    x,z=gp(31.35,47.55);cam(x,z,3260,.0,62);E_.grade(.30,.36,.52,10);lights(t,CIT);sf.mark_dirty();front(t,.55)
    hud(t,'Verified by the UN in Ukraine; a minimum. January to November 2026.','Russia reports 427 civilians killed there, June to November (not verified).')
    font('Grenze Bold',150);text('3,305',64,372,PA);font('Alegreya Sans Bold',42);text('civilians killed',64,424,GO);font('Grenze Bold',104);text('18,654',W-64,372,PA,.95,'r');font('Alegreya Sans Bold',42);text('injured',W-64,424,GO,1,'r')
KOM=(35.525,47.719)
def scene_S(t):
    x,z=gp(35.50,47.66);cam(x,z,210,-.08,55);E_.grade(.34,.38,.52,8);X,Z=gp(*KOM)
    for q,a in((7,.22),(3.2,.45),(1.1,.95)): E_.puff(X,E_.hgt(X,Z)+1,Z,q,a,255,214,150)
    sf.mark_dirty();front(t,1.0);label('Komyshuvakha',X,Z,1,GO,70,-150,sub='2 November 2026',size=50);label('Zaporizhzhia',*lp('Zaporizhzhia'),.9,PA,-30,-80,size=36);label('Orikhiv',*lp('Orikhiv'),.9,PA,40,-90,size=36)
    hud(t,'Verified by the UN: at least 67 civilians killed, in an attack by Russian forces.',SK)
SC={'H':('ua',3600.,8.,2.,.05,9000.,scene_H,0),'M':('ua',3600.,8.,2.,.05,9000.,scene_M,0),'N':('ua',3600.,8.,2.,.05,9000.,scene_N,0),'C':('ua',3600.,8.,2.,.05,9000.,scene_C,0),'K':('east',900.,3.,.4,.08,1500.,scene_K,EASTC),'S':('east',900.,3.,.4,.08,1500.,scene_S,EASTC),'Z':('zone',700.,3.,.35,.14,420.,scene_Z,0)}
SEG={'H':dict(hook=1,say='A whole year of war, and Russia gained about one Paris. Why?'),'M':dict(ttl='About 19% held',when='December 2026',say='Today it holds about nineteen percent of Ukraine.'),'N':dict(ttl='Counts differ',when='2025 and 2026',say='Russia claims over eight thousand. Independent maps don’t support that.'),'K':dict(ttl='The kill zone',say='Because on each side, drones watch a zone ten to twenty miles wide.'),'Z':dict(ttl='Five or six',say='So soldiers attack in groups of five or six.'),'C':dict(ttl='The civilian toll',when='January to November 2026',say='…the UN had verified over thirty-three hundred killed this year.'),'S':dict(ttl='A school shelter',when='2 November 2026',say='Russian glide bombs killed sixty-seven civilians at a school shelter.')}
def use(k):
    n,S,sl,dm,da,fog,_,o=SC[k];OFF[:]=o or (0.,0.)
    if use.n!=n: load(n,S,sl,dm,da,fog,HAZE);use.n=n
    E_.setstone(0,0,0);E_.clearag();k=='Z' and initZ()
use.n=None
if __name__=='__main__':
    def still(sg,vt,y,size,step,al='l',mx=2): font('Alegreya Sans Bold',size);[text(l,64,y+i*step,PA) for i,l in enumerate(wrap(sg['say'],950)[:mx])]
    lib.subs=still
    for k in sys.argv[1:]: use(k);VT[:]=[2.,SEG[k]];SC[k][6](2.);assert c.status()==0,(k,c.status());sf.flush();cv2.imwrite(f's_{k}.png',fb[:,:,:3])
