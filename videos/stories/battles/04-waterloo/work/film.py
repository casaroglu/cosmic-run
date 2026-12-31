from lib import *
import json
import lib
from geo import *
from geo import curve as cv,r as rg,g as fg
HAZE=(168,184,186)
def sh(t): sf.flush();return t
def smoke(x,z,up,t,R,dx=0,dz=1,k=1,n=60,seed=1):
    if t<0 or t>7: return
    r=np.random.default_rng(seed)
    for i in range(n):
        a,b,e,g_=r.random(4);u=1-math.exp(-t*2.2*(.5+b));d=R*(.4+2.6*b)*u;X=x+dx*d+(a-.5)*R*1.8*u;Z=z+dz*d+(e-.5)*R*1.4*u;v=240-60*a*(1-.5*g_);E_.puff(X,E_.hgt(x,z)+up+(g_*.8+.2)*R*u*(1+.3*t),Z,R*(.20+.42*u*(.5+e)+.10*t),.26*k*math.exp(-t*.6)*min(1,t*12),v,v-3,v-9)
def flash(x,z,up,t,R):
    if 0<=t<.14:
        for q,cl in((2.4,(255,150,50)),(1.3,(255,205,110)),(.7,(255,248,220))): E_.puff(x,E_.hgt(x,z)+up,z,R*q,.9*(1-t/.14),*cl)
def poly3(Q,cl,a=1,edge=None,lw=1.5):
    q=[P(x,z,u) for x,z,u in Q]
    if not all(q): return
    c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.close_path();c.set_source_rgba(*cl,a);c.fill_preserve() if edge else c.fill()
    if edge: c.set_source_rgba(*edge,a);c.set_line_width(lw);c.stroke()
def scale(x,z,L):
    p,q=P(x,z),P(x+L,z);return math.dist(p,q) if p and q else 0
def gun(x,z,aim,L,cl=(.30,.36,.28)):
    co,si=math.cos(aim),math.sin(aim);f=lambda u,v,h:(x+(u*co-v*si)*L,z+(u*si+v*co)*L,h*L);w=scale(x,z,L)
    p,q=P(*f(-1.1,0,.05)),P(*f(0,0,.32))
    if not(p and q): return
    def ln(a,b,wd,cc): c.move_to(*a);c.line_to(*b);c.set_line_cap(cr.LINE_CAP_ROUND);c.set_line_width(max(1.2,wd));c.set_source_rgba(*cc,1);c.stroke()
    ln(p,q,w*.13,cl)
    for s in(-1,1):
        m=P(*f(0,s*.24,.27))
        if m: c.save();c.translate(*m);c.scale(max(.30,abs(math.cos(aim))),1);c.arc(0,0,w*.27,0,7);c.restore();c.set_source_rgba(.20,.17,.12,1);c.set_line_width(max(1.2,w*.07));c.stroke()
    a,b=P(*f(-.25,0,.36)),P(*f(.62,0,.46));(a and b) and (ln(a,b,w*.17,(.24,.17,.08)),ln(a,b,w*.11,(.86,.66,.34)))
def put(x,z,sd,k,vx=0.,vz=1e-4):
    i=E_.addag(float(x),float(z),sd,k);E_.agst(i,0,float(vx),float(vz));return i
def tag(sd,x,z,a,rr=30,up=0):
    p=P(x,z,up)
    if p and a>0: c.save();c.translate(*p);c.scale(max(.01,a),max(.01,a));badge(0,0,sd,rr);c.restore()
def dep(P,n,depth,sd,k,off=0,seed=0,flag=7,gap=.04):
    """battalions in line along a polyline"""
    r=np.random.default_rng(seed);P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];o=[]
    for i in range(n):
        s=(i+.5)/n*d[-1];j=(i%11)/11
        if j>.86: continue
        x,z=np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1]);q=min(len(d)-2,max(0,np.searchsorted(d,s)-1));t=P[q+1]-P[q];t/=np.hypot(*t);nx=(-t[1],t[0])
        for m in range(depth): v=off+m*gap+r.normal(0,.003);o.append((x+nx[0]*v,z+nx[1]*v,sd,2 if i%(11*flag//3)==5 and m==0 else k))
    return o
# ---------- region
EN=(WAT[0]+4,WAT[1]-.6)
def mv(P,u): Q=cv(P);d_=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];return np.interp(u*d_[-1],d_,Q[:,0]),np.interp(u*d_[-1],d_,Q[:,1])
def scene_R(t):
    x,z,d,yw,pt=keys([(0,.5,-10.,112,.0,64),(5.0,.5,-9.5,104,.0,62),(8.4,3.5,-4.,84,.0,60),(12.,3.5,-3.,78,.0,60),(15.4,.5,5,64,.0,57),(16,.5,7.5,60,.0,57),(25,.8,7.5,54,.0,56),(26,4,4.5,68,.0,58),(34,4,5,62,.0,57)],t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();sf.mark_dirty();f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t));s=lambda a,b:ss(a,b,t);L8=(.40,.60,.98)
    N0=[rg(4.40,50.31),CHA,rg(4.50,50.45),(LIG[0]-2.2,LIG[1]-2.0)];N1=[(LIG[0]-2.2,LIG[1]-2.0),QB,rg(4.44,50.62),(WAT[0]+.3,WAT[1]-2.5)]
    B0=[(LIG[0]+.5,LIG[1]+1),rg(4.60,50.60),(WAV[0]+.2,WAV[1]-1.0)];G0=[(LIG[0]-1.2,LIG[1]-2.2),(GEM[0]-1,GEM[1]-1),WAL];B1=[(WAV[0]-1.6,WAV[1]-.5),rg(4.52,50.695),EN];G1=[WAL,rg(4.67,50.67),(WAV[0]+1.2,WAV[1]-1.6)]
    path(cv(N0),s(1.5,5.6),L8,11);path(cv(N1),s(12.0,15),L8,11)
    path(cv(B0),s(8.4,9.8),WH,8,1,True);path(cv(G0),s(9.2,11.4),L8,11)
    if t>16: path(cv(B1),s(16.4,24.6),WH,11)
    if t>28:
        a=s(28.3,29.2)*(1-.65*s(31.5,32.2));path([WAL,(WAL[0]*.5+EN[0]*.5,WAL[1]*.5+EN[1]*.5),(EN[0]-1.5,EN[1]-1.2)],s(28.3,29.4),GO,7,a,True)
        for k in range(3):      # sound of the guns, spreading over the ground
            u=(t-29.6-k*.55)/1.9
            if 0<u<1: q=[P(WAT[0]+22*u*math.cos(i*.13),WAT[1]+22*u*math.sin(i*.13)) for i in range(49)];q=[p for p in q if p];c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.set_source_rgba(1,.80,.45,.75*(1-u));c.set_line_width(7);c.stroke()
        path(cv(G1),s(31.9,33.6),L8,11)
    tag(1,WAT[0]+.2,WAT[1]+2.2,s(.25,.5),40);tag(2,*(mv(B0,s(8.4,9.8)) if t<16 else mv(B1,s(16.4,24.6))),s(.4,.65),40);tag(0,*(mv(N0,s(1.5,5.6)) if t<12 else mv(N1,s(12,15))),s(.3,.7),46 if t<12 else 40)
    if t>9:
        g_=mv(G0,s(9.2,11.4)) if t<31 else mv(G1,s(31.9,33.6))
        if 26<t<28.4: p=P(*g_);u=(t*1.3)%1;c.arc(*p,40+46*u,0,7);c.set_source_rgba(*GO,(1-u)*.9*f(26.1,28.4));c.set_line_width(7);c.stroke()
        tag(3,*g_,s(9.0,9.3),38)
    t<8.4 and grad(1500,1920,0,.93*(1-ss(5,8.4,t)));label('Wellington',WAT[0]-.6,WAT[1]+.6,f(.6,12),OT,-50,70,dot=False,size=38);label('Blücher',LIG[0]+.5,LIG[1]+1,f(.8,5.6),WH,70,-50,sub='the Prussians',dot=False,size=38)
    label('Napoleon',*mv(N0,s(1.5,5.6)),f(2.7,5.4),BY,-90,-40,dot=False,size=38)
    label('Ligny',*LIG,f(5.4,9),GO,80,50,sub='16 June: the French win',size=38);t<13 and label('33,000 men',*mv(G0,s(9.2,11.4)),f(9.4,12.4),BY,-60,-105,sub='with Marshal Grouchy',dot=False);label('Prussians',WAV[0]+1.6,WAV[1]+1,f(9.8,15.4),WH,40,-70,sub='at Wavre',size=38,dot=False)
    label('Waterloo',*WAT,f(13.6,18.6),PA,-50,60,size=38);label('Prussians',*mv(B1,s(16.4,24.6)),f(17,25.4),WH,50,-110,sub='marching west',size=38,dot=False)
    label('33,000 men',WAL[0]-.6,WAL[1]-1.2,f(26.3,28.6),BY,-60,90,sub='with Marshal Grouchy',dot=False);label('The battle',*WAT,f(26.3,34.5),GO,-10,205,size=38,dot=False);label('Hours away',WAL[0]*.5+EN[0]*.5,WAL[1]*.5+EN[1]*.5,f(28.9,32.2),GO,-20,110,dot=False);label('To Wavre',WAV[0]+1.4,WAV[1]-1,f(32.6,34.5),BY,40,-90,sub='as ordered',dot=False,size=38)
    hud(t,0)
# ---------- field
RZ=cv(RIDGE);FZ=cv(FR);rz=lambda x:float(np.interp(x,RZ[:,0],RZ[:,1]));fz=lambda x:float(np.interp(x,FZ[:,0],FZ[:,1]))
GB=[(x,fz(x)+.10) for x in np.linspace(.18,1.25,11)]
def initfld():
    E_.clearag();E_.setph(.046);r=np.random.default_rng(4);G={}
    line_=lambda C,a,b,o:[(p[0],p[1]+o) for p in C if a<p[0]<b]
    G['al']=dep(line_(RZ,-1.5,1.9,.045),210,3,1,1,seed=1)+dep(line_(RZ,-1.2,1.3,.27),130,2,1,1,seed=2)
    G['ac']=dep(line_(RZ,-.7,1.1,.50),52,2,1,3,seed=3,flag=9,gap=.08)
    G['fl']=dep(line_(FZ,-1.7,-.10,.02),110,4,0,1,-.10,4);G['fr']=dep(line_(FZ,.16,1.75,.02),110,4,0,1,-.10,5)
    G['fc']=dep(line_(FZ,-1.4,-.2,-.36),52,2,0,3,0,6,9,.08)+dep(line_(FZ,.3,1.6,-.36),52,2,0,3,0,7,9,.08)
    G['gu']=dep([(-.75,-1.45),(-.1,-1.42)],44,5,0,1,-.1,8);G['lo']=dep([(.28,-1.42),(.82,-1.36)],36,5,0,1,-.1,9)
    G['gh']=[(HOU[0]+r.normal(0,.075),HOU[1]-.03+r.normal(0,.06),1,1) for _ in range(46)]+[(PAP[0]+r.normal(0,.075),PAP[1]-.03+r.normal(0,.06),1,1) for _ in range(18)]
    G['gl']=[(LHS[0]+r.normal(0,.05),LHS[1]-.02+r.normal(0,.05),1,1) for _ in range(24)]
    G['ho']=[(-1.62+(i%16)*.036+r.normal(0,.004),-.86-(i//16)*.045+r.normal(0,.004),0,2 if i==8 else 1) for i in range(112)]
    G['lh']=[(-.17+(i%14)*.026+r.normal(0,.004),-.32-(i//14)*.04+r.normal(0,.004),0,2 if i==7 else 1) for i in range(126)]
    G['pr']=[(2.75+.30*(b%2)+(i%5)*.045+.55*(b//4)+r.normal(0,.004),-.42-.23*(b%4)+(i//5)*.026+r.normal(0,.004)-.25*(b//4),2,2 if i==17 else 1) for b in range(8) for i in range(35)]+[(3.05+(i%4)*.09,-.25-(i//4)*.05,2,3) for i in range(28)]
    initfld.G={k:[(put(*a),a[0],a[1],r.random(),r.random()) for a in v] for k,v in G.items()}
def fpos(k,x,z,q,w,t):
    """(x, z, state) of one soldier at scene time t; a pure function of time"""
    if k=='fr':       # d'Erlon's infantry: up in four columns, thrown back
        u=ss(14.2,16.7,t-q*.25);b=ss(16.75,18.3,t-q*.3);cx=.36+.40*min(3,int((x-.16)/.40));tx=cx+(x-cx)*.5;tz=rz(tx)-.09+(z-fz(x))*1.25
        if q<.22 and t>16.9+w*.9: return x+(tx-x)*u,z+(tz-z)*u*(1-.35*w),1
        return x+(tx-x)*u*(1-b),z+(tz-z)*u*(1-b),0
    if k=='ac' and x>.05:
        u=ss(16.75,18.7,t-q*.25);b=ss(18.6,20,t-q*.2);zt=rz(x)-.52-w*.25;return x,z+(zt-z)*u*(1-b),4 if q<.3 and t>=20 else 0
    if k=='ho':
        u=ss(10.4,12.6,t-q*.4);a=2.5+w*3.6;return x+(HOU[0]+.17*math.cos(a)*(1+.5*q)-x)*u,z+(HOU[1]+.20*math.sin(a)*(1+.5*q)-.02-z)*u,1 if q<.3 and t>12.8+w*3 else 0
    if k=='fc' and t>=20: return x,z,4 if q<.4 else 0
    if k=='lh':
        if t<24.6: return x,z,4
        u=ss(25.1,26.9,t-q*.4);v=ss(27.2,28.0,t);a=w*6.28;R=.105-.06*v*q;return x+(LHS[0]+R*math.cos(a)-x)*u,z+(LHS[1]+R*math.sin(a)-z)*u,1 if q<.15 and t>26.2+w else 0
    if k=='gl': return x,z,(1 if q<.5 else 4) if t>26.7+q*.5 else 0
    if k=='al' and t>=27.6 and abs(x)<.42: return x,z,1 if q<.5*ss(27.6,29.8,t) else 0
    if k=='lo':
        u=ss(20.6,23.4,t-q*.3);return x+(1.50+(z+1.45)*.75-x)*u,z+(-1.02-(x-.28)*1.0-z)*u,1 if q<.2 and t>25+w*5 else 0
    if k=='gu' and w<.5:
        u=ss(30.2,33.2,t-q*.3);return x+(1.18+(z+1.6)*.6-x)*u,z+(-1.12-(x+.75)*.75-z)*u,0
    if k=='pr':
        if t<19.5: return x,z,4
        u=ss(19.4,23.6,t-q*.35)*.86+.14*ss(25,33,t);return x-1.05*u,z-.38*u,1 if q<.12 and t>24.5+w*7 else 0
    return x,z,0
def scene_F(t):
    x,z,d,yw,pt=keys([(0,.05,-.20,9.2,.0,60),(5.0,.05,-.02,7.4,.04,54),(9,.0,-.0,6.4,.08,50),(10,-.80,-.20,5.6,.0,52),(13.8,-.78,-.10,4.6,.0,48),(15.4,.62,.18,4.4,.10,46),(19,.70,.26,3.9,.14,43),(20,1.35,-.62,6.0,.0,54),(24.4,1.45,-.72,5.2,-.06,52),(25,.0,.22,3.6,.08,46),(29.6,.02,.34,2.7,.02,40),(30.8,1.02,-.80,5.6,.0,54),(34,1.12,-.92,5.2,.0,53)],t)
    E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain()
    for k,L_ in initfld.G.items():
        for i,x0,z0,q,w in L_:
            a=fpos(k,x0,z0,q,w,t);st=a[2]
            if st!=4:
                b=fpos(k,x0,z0,q,w,t+.04);vx,vz=(b[0]-a[0])*25*350,(b[1]-a[1])*25*350
                if vx*vx+vz*vz<9: vx,vz=(0.,1e-4) if k!='pr' else (-1e-4,0.)
                E_.movag(i,float(a[0]),float(a[1]));E_.agst(i,st,float(vx),float(vz))
            else: E_.agst(i,4,0.,0.)
    E_.agents(t,1.)
    nt=ss(5.0,5.7,t)*(1-ss(7.3,8.7,t))
    if nt>0: E_.grade(1-.52*nt,1-.44*nt,1-.20*nt,8*nt)
    for j,(X,Z) in enumerate(GB):      # the French guns
        if 10.7<t<16.6: q=(t-10.7-(j*7%11)*.15)%2.1;flash(X,Z+.05,.02,q,.05);smoke(X,Z+.06,.02,q,.085,0,1,1.,9,j)
    def burst(t0,t1,L_,R,k=1.,per=1.7,sd=0):
        if t0<t<t1+2:
            for j,(X,Z,dx,dz) in enumerate(L_):
                q=(t-t0-(j*5%7)*.22)%per
                if t-q<t1: flash(X,Z,.03,q,R*.5);smoke(X,Z,.03,q,R,dx,dz,k,9,sd+j)
    burst(11.6,19,[(HOU[0]+.15*math.cos(a),HOU[1]+.16*math.sin(a),0,.3) for a in(2.6,3.4,4.2,5.0,5.8)],.05,1.,1.9,20)
    burst(16.0,17.4,[(X,rz(X)-.02,0,-1) for X in np.linspace(.2,1.6,10)],.05,1.,1.5,40)
    burst(21.3,24.4,[(2.02+.05*(j%2),-.62-.13*j,-1,-.2) for j in range(6)],.07,1.2,1.5,60)
    burst(22.6,24.4,[(1.58,-.95-.11*j,1,.1) for j in range(5)],.05,1.,1.6,80)
    burst(25.6,28.6,[(LHS[0]+.12*math.cos(a),LHS[1]+.12*math.sin(a),0,.2) for a in(.4,1.5,2.7,3.8,4.7,5.6)],.045,1.1,1.5,100)
    burst(27.4,29.8,[(X,rz(X)-.02,0,-1) for X in np.linspace(-.5,.5,9)],.045,1.,1.6,120)
    burst(27.6,29.8,[(X,LHS[1]+.10,0,1) for X in np.linspace(-.35,.35,6)],.045,1.,1.7,140)
    burst(29.9,34,[(1.62-.10*(j%2),-.85-.12*j,(-1 if j%2 else 1)*.8,.1) for j in range(8)],.06,1.1,1.5,160)
    sf.mark_dirty()
    if nt>.02:       # rain
        r=np.random.default_rng(9);c.set_line_width(2.4)
        for i in range(210): u,v,w=r.random(3);y=(v*2100+t*(2300+900*w))%2100-90;xx=(u*1300-y*.12)%1240-60;c.move_to(xx,y);c.line_to(xx-7*(1+w),y+58*(1+w));c.set_source_rgba(.80,.88,1.,(.16+.22*w)*nt);c.stroke()
    if t<20 or t>24.7: [gun(X,Z,1.45,.075) for X,Z in sorted(GB,key=lambda q:-q[1])]
    f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t))
    if t>21: path([(2.55,-.45),(2.2,-.62),(1.86,-.80)],ss(21.0,22.4,t),WH,9,1-ss(24,24.4,t)) if t<24.5 else None
    if t>30: path([(-.35,-1.30),(.3,-1.16),(.98,-1.10)],ss(30.4,32.2,t),(.40,.60,.98),9)
    if 27.9<t<30.3:      # the French flag over the farm
        g_=ss(27.9,28.3,t);p,q=P(*LHS,.04),P(*LHS,.04+.17*g_)
        if p and q:
            s=abs(p[1]-q[1])*.55;c.move_to(*p);c.line_to(*q);c.set_source_rgba(.2,.15,.12,1);c.set_line_width(5);c.stroke();n=14
            for j in range(3):
                for m in range(n//2): u=(j*n/2+m)/(1.5*n);xx=q[0]+u*s*1.5;c.rectangle(xx,q[1]+math.sin(t*7-u*5)*s*.07*u,s*1.5/(1.5*n)+1,s);c.set_source_rgba(*((.16,.33,.70),(.96,.96,.94),(.80,.17,.18))[j],1);c.fill()
    label('Hougoumont',*HOU,f(1.6,5)+f(10.6,13.8),PA,30,-70 if t<9 else -120,sub='fortified farm',size=36);label('La Haye Sainte',*LHS,f(2.0,5),PA,120,30,size=36);label('Plancenoit',*PLA,f(2.6,5)+f(20.6,24.4)+f(31,34.5),PA,10 if t<9 else -60,-70 if t<9 else 80,size=36)
    label('Napoleon waits',BA[0],BA[1]-.55,f(6.6,9.4),BY,60,-60,dot=False,size=38)
    label('French infantry',.76,rz(.76)-.35,f(14.7,16.6),BY,30,150,dot=False,size=38);label('British cavalry',.55,rz(.55)-.10,f(17.0,19.4),OT,-40,-190,dot=False,size=38)
    label('Prussians',2.25,-.55,f(21.4,24.5),WH,-60,-120,dot=False,size=42);label('La Haye Sainte',*LHS,f(25.3,29.9),GO,110,120,sub='held since morning' if t<27.4 else 'taken by the French',size=38)
    label('Reserves',.3,-1.16,f(30.7,34.5),BY,-60,-100,sub='sent to Plancenoit',dot=False,size=38)
    hud(t,ss(.4,.9,t),(ss(1,1.4,t)*(1-ss(8.6,9,t)),'Map simplified. Hills and soldiers are not to scale.'))
# ---------- squares and guard, metres
SQ=[(-310+155*k,52) for k in range(5)]+[(-232+155*k,150) for k in range(4)]
def initS():
    E_.clearag();E_.setph(5.2);r=np.random.default_rng(3);initS.G=[]
    for x,z in SQ:
        for a in range(4):
            for i in range(13):
                for m in range(2):
                    u=-24+i*4;v=24-m*4.2;dx,dz=[(u,-v),(v,u),(u,v),(-v,u)][a];put(x+dx+r.normal(0,.3),z+dz+r.normal(0,.3),1,1)
        put(x,z,1,2);[put(x+r.normal(0,8),z+r.normal(0,8),1,0) for _ in range(5)]
    for i in range(900): X,Z=r.uniform(-330,330),-330+r.random()*300;initS.G.append((put(X,Z,0,2 if i%130==7 else 3),X,Z,r.random(),r.random()))
def scene_S(t):
    x,z,d,yw,pt=keys([(0,-10,34,300,.42,27),(3.4,4,44,250,.34,26),(4,-60,20,430,.30,32),(12.4,-40,60,330,.16,30),(12.9,-40,40,400,.62,30),(17.4,-10,34,300,.42,27)],t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();u=t if t<4 else (t-4)*.7 if t<12.7 else (t-17.4)*.62
    for i,X,Z,q,w in initS.G:
        def pos(tt):
            z_=Z+46*(tt+2.6)*(.85+.3*q);x_=X+8*math.sin(tt*.9+q*9)
            for sx,sz in SQ:
                ddx,ddz=x_-sx,z_-sz;dd=max(abs(ddx),abs(ddz))
                if dd<46: k=(46+w*10)/(dd+1e-6);x_=sx+(ddx if abs(ddx)>4 else math.copysign(4,ddx+q-.5))*k*1.0 if abs(ddx)>=abs(ddz)*.55 else x_;z_=sz+ddz*k if abs(ddz)>abs(ddx) else z_
            return x_,z_
        a,b=pos(u),pos(u+.05);E_.movag(i,float(a[0]),float(a[1]));E_.agst(i,0,float((b[0]-a[0])*20),float((b[1]-a[1])*20) or 1e-4)
    E_.agents(t,1.)
    for k,(sx,sz) in enumerate(SQ):
        for j in range(3):
            q=(t*1.0+k*.37+j*.61)%2.4;e=(k*7+j*5)%9/9*44-22;flash(sx+e,sz-28,4,q,4);smoke(sx+e,sz-30,4,q,9,0,-1,.9,14,k*9+j)
    sf.mark_dirty();f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t));label('Infantry squares',SQ[2][0],SQ[2][1],f(8.4,12.4),OT,60,-190,up=5,size=38,dot=False);label('9,000 horsemen',-55,-22,f(4.6,7.8),BY,40,-150,up=5,size=40,dot=False) if t<8 else None;hud(t,1)
def pz(x,z,sd,k): return put(x,z,sd,k),x,z
def initG():
    E_.clearag();E_.setph(5.2);r=np.random.default_rng(5);initG.G=[]
    for b in range(5):
        for i in range(12):
            for m in range(15): X,Z=-190+b*92+i*4.6+r.normal(0,.4),-190-m*5.2-(b%2)*34+r.normal(0,.4);initG.G.append((put(X,Z,0,2 if (i,m)==(6,1) else 1),X,Z,r.random(),r.random()))
    for i in range(620): X,Z=r.uniform(-330,330),-255-240*r.random();initG.G.append((put(X,Z,0,2 if i%90==7 else 3 if i%9==0 else 1),X,Z,-1.,r.random()))
    initG.R=[]
    for i in range(150):
        for m in range(3): x=-330+i*4.4;initG.R.append(pz(x+r.normal(0,.3),10*math.sin(x/210)+14+m*4.6+(x+30)**2/2600+r.normal(0,.3),1,2 if i%31==9 and m==2 else 1))
def scene_G(t):
    x,z,d,yw,pt=keys([(0,10,-150,340,.50,31),(4,-6,-62,330,.30,30),(5.6,-6,-74,345,.25,30),(8.4,-10,-178,420,.16,35)],t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain()
    for i,X,Z,q,w in initG.G:
        if q<0:      # the rest of the army: waits, then runs
            bk=max(0,t-5.7-w*.8);E_.movag(i,float(X+(w-.5)*bk*14),float(Z-bk*30));E_.agst(i,0,0.,-30. if bk>0 else 1e-4);continue
        adv=min(t,4.6)*30;bk=max(0,t-4.8-q*.9);E_.movag(i,float(X+(w-.5)*bk*22),float(Z+adv-bk*40));E_.agst(i,1 if w<.12 and t>4.4+q else 0,float((w-.5)*22 if bk>0 else 0),-40. if bk>0 else 30. if t<4.6 else 1e-4)
        if w<.12 and t>4.4+q: E_.movag(i,float(X),float(Z+min(4.4+q,4.6)*30))
    ad=ss(6.2,7.2,t)*max(0,t-6.2)*17
    for i,X,Z in initG.R: E_.movag(i,float(X),float(Z-ad));E_.agst(i,0,0.,-17. if ad>0 else -1e-4)
    E_.agents(t,1.)
    for k in range(34):
        q=(t-3.9-(k%5)*.10)%1.9 if 3.9<t<6.0+(t-3.9-(k%5)*.10)%1.9 else -1;X=-250+k*14.5;Zz=10*math.sin(X/210)+(X+30)**2/2600+8;flash(X,Zz,4.4,q,5);smoke(X,Zz-3,4.4,q,13,0,-1,1.5,16,k)
    grade_(1.03,.95,.84);sf.mark_dirty();f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t));label('Imperial Guard',-10,-190+min(t,4.6)*30,f(.4,6),BY,-20,-90,up=5,dot=False);label('British Guards',-60,18,f(1.2,6),OT,20,-90,up=5,dot=False,size=38);hud(t,ss(.4,.9,t))
def grade_(a,b,d): E_.grade(a,b,d,0)
# ---------- why it matters: Europe
eg=lambda lo,la:((lo-14.)*.643,la-50.)
CAP=[('London',eg(-.12,51.5),-60,-70),('Paris',eg(2.35,48.86),-50,80),('Berlin',eg(13.4,52.52),20,-90),('Vienna',eg(16.37,48.2),40,90),('St Petersburg',eg(30.3,59.93),-60,-80)];WL=eg(4.41,50.68);PAR=eg(2.35,48.86)
def scene_E(t):
    x,z,d,yw,pt=keys([(0,-5.4,.6,13,.0,60),(2.0,-6.4,-.4,12,.0,58),(3.4,-7.4,-1.8,13,.0,58),(5.4,-8.6,-2.8,14,.0,58),(6.7,1.1,2.4,55,.0,66),(9.2,1.6,1.4,57,.0,66),(10.6,1.9,-1.6,58,.0,66)],t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();sf.mark_dirty();f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t));s=lambda a,b:ss(a,b,t)
    label('Waterloo',*WL,f(.2,5.4),GO,60,-80,sub='18 June 1815')
    if t<6.2:
        P0=[WL,eg(3.5,49.9),PAR];path(cv(P0),s(2.0,3.0),(.40,.60,.98),11,1-s(5.6,6.1));path(cv([PAR,eg(0,47.2),eg(-4,45.4),eg(-9,42.5)]),s(4.3,5.6),PA,8,1-s(5.7,6.2),True)
        p=mv(P0,s(2.0,3.0));a=s(1.7,2.0)*(1-s(5.6,6.0));k=s(3.4,3.9);tag(0,*p,a,46);q=P(*p)
        if a>0 and q: crown(q[0]-80*k,q[1]-72+130*k*k-60*math.sin(3.14*k)*(k<1),28,a*(1-s(4.6,5.0)))
        label('Paris',*PAR,f(3.0,5.6),BY,30,115,sub='22 June: gives up the throne',dot=False,size=38);label('Exile',*eg(-2,46.3),f(4.6,5.8),PA,60,60,sub='on Saint Helena',dot=False,size=38)
    if t>5.6:
        for i,(n,g_,dx,dy) in enumerate(CAP):
            a=ss(6.2+i*.13,6.6+i*.13,t);p=P(*g_);u=(t*.8+i*.2)%1
            if a>0: c.arc(*p,12+30*u,0,7);c.set_source_rgba(*GO,(1-u)*.7*a);c.set_line_width(4);c.stroke()
            label(n,*g_,a,GO,dx,dy,size=38)
        y=1815+38*ss(6.9,9.7,t);a=s(6.4,6.8);font('Grenze Bold',150);text(str(int(y+.01)),64,372,GO if y<1852.9 else (1.,.55,.45),a);font('Alegreya Sans Medium',36);text('no war between the great powers' if y<1852.9 else 'the Crimean War begins',64,424,PA,a)
        if t>9.7: p=P(*eg(34.1,45.1));u=((t-9.7)*1.2)%1;b=s(9.7,9.9);c.arc(*p,14+50*u,0,7);c.set_source_rgba(1,.45,.35,(1-u)*b);c.set_line_width(7);c.stroke();label('Crimea',*eg(34.1,45.1),b,OT,-40,90,size=38)
    hud(t,0)
def scene_Z(t):
    c.rectangle(0,0,W,H);c.set_source_rgba(*INK,1);c.fill();a=ss(0,.25,t);q=np.random.default_rng(5)
    for i in range(120):
        u,v,w=q.random(3);y=(v*2000-t*(60+160*w))%2000-40;x=(u*W+30*math.sin(t*.9+i))%W;c.arc(x,y,1.5+3.5*w,0,7);c.set_source_rgba(1,.62,.26,(.10+.35*w)*a*(.7+.3*math.sin(t*5+i)));c.fill()
    zz=1+.035*t/4;c.save();c.translate(540,780);c.scale(zz,zz);c.translate(-540,-780);k=1+.012*math.sin(t*2)
    badge(330,570,0,78*k);badge(540,570,1,78*k);badge(750,570,2,78*k)
    font('Grenze Bold',132);text('Waterloo',540,830,PA,a,'c');font('Alegreya Sans Medium',50);text('Three armies. One ridge. One day.',540,915,PA,a,'c')
    font('Alegreya Sans Bold',46);text('NEXT BATTLE?',540,1070,GO,ss(.5,.9,t),'c')
    for i,(n,y) in enumerate((('Cannae','216 BC'),('Alesia','52 BC'),('Gallipoli','1915'))):
        r=ss(.8+i*.25,1.1+i*.25,t);yy=1100+i*98;c.rectangle(190,yy,700,82);c.set_source_rgba(.12,.16,.23,r);c.fill();c.rectangle(190,yy,7,82);c.set_source_rgba(*GO,r);c.fill();font('Grenze SemiBold',52);text(n,226,yy+58,PA,r);font('Grenze Medium',52);text(y,860,yy+58,GO,r,'r')
    c.restore();lib.subs(VT[1],VT[0],1530,56,64)
SC={'R':('reg',90.,1.3,.10,.05,170.,scene_R,lambda:E_.clearag()),'F':('fld',8.,1.4,.012,.06,18.,scene_F,initfld),'S':('cls',1400.,2.,.7,.10,1500.,scene_S,initS),'G':('cls',1400.,2.,.7,.10,1500.,scene_G,initG),'E':('eur',56.,1.6,.05,.04,200.,scene_E,lambda:E_.clearag()),'Z':(None,0,0,0,0,0,scene_Z,lambda:None)}
def use(k):
    n,S,sl,dm,da,fog,_,ini=SC[k]
    if n and use.n!=n: load(n,S,sl,dm,da,fog,HAZE);use.n=n
    E_.setstone(0,0,0);ini()
use.n=None
def frame(vt):
    r,t=TL.at(vt);sg=next((s for s in TL.S if s['a']<=vt<s['b']),TL.S[-1]);VT[:]=[vt,sg]
    if frame.r is not r: use(r['sc']);frame.r=r
    SC[r['sc']][6](t);k=0
    if r is not TL.RUNS[0]: k=1-ss(r['a'],r['a']+.26,vt)
    if r is not TL.RUNS[-1]: k=max(k,ss(r['b']-.18,r['b'],vt))
    if k>0: sf.flush();E_.white(k*.9,11,16,24);sf.mark_dirty()
    sf.flush();assert c.status()==0,('cairo stopped drawing',t,c.status())
frame.r=None
def real():
    """use the recorded voice: words, durations, timeline"""
    global TL
    import timeline as TL
    lib.SG[:]=TL.S;lib.WD.update(json.load(open('../voice/words.json')))
if __name__=='__main__':
    if sys.argv[1]=='demo':      # scene:seconds, before the voice exists
        from script import SEG
        def still(sg,vt,y,size,step,al='l',mx=2): font('Alegreya Sans Bold',size);[text(l,64,y+i*step,PA) for i,l in enumerate(wrap(sg['say'],930)[:4])]
        lib.subs=still;o=[];last=None
        for a in sys.argv[2:]:
            k,t=a.split(':');t=float(t);last==k or use(k);last=k;sg=[s for s in SEG if s['sc']==k and s['t'][0]<=t<=s['t'][1]][0];sg=dict(sg,a=-9,b=99,va=0);lib.SG[:]=[sg];VT[:]=[t,sg];SC[k][6](t);assert c.status()==0,(a,c.status());sf.flush();o.append(cv2.resize(fb[:,:,:3],(432,768),interpolation=cv2.INTER_AREA))
        o+=[o[0]*0]*(-len(o)%6);cv2.imwrite('sheet.jpg',np.vstack([np.hstack(o[i:i+6]) for i in range(0,len(o),6)]),[1,88])
    elif sys.argv[1]=='still':
        real();o=[]
        for a in sorted(float(x) for x in sys.argv[2:]): frame(a);o.append(cv2.resize(fb[:,:,:3],(432,768),interpolation=cv2.INTER_AREA))
        o+=[o[0]*0]*(-len(o)%6);cv2.imwrite('sheet.jpg',np.vstack([np.hstack(o[i:i+6]) for i in range(0,len(o),6)]),[1,88])
    else:
        real();a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -threads 2 {out}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): frame(i/FPS);p.stdin.write(fb.tobytes())
        p.stdin.close();assert p.wait()==0
