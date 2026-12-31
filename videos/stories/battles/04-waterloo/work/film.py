from lib import *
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
        if m: c.save();c.translate(*m);c.scale(max(.35,abs(math.sin(aim))),1);c.arc(0,0,w*.27,0,7);c.restore();c.set_source_rgba(.20,.17,.12,1);c.set_line_width(max(1.2,w*.07));c.stroke()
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
def scene_R(t):
    x,z,d,yw,pt=keys([(0,1,-1.,92,.0,62),(5.0,1,-1.5,88,.0,61),(8.4,3.5,-3.,80,.0,60),(12.,3.5,-3.,78,.0,60),(15.4,1.0,4,60,.0,57),(34,3,4,58,.0,57)],t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();sf.mark_dirty();f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t));s=lambda a,b:ss(a,b,t)
    N0=[rg(4.40,50.31),CHA,rg(4.50,50.45),(LIG[0]-2.2,LIG[1]-2.0)];N1=[(LIG[0]-2.2,LIG[1]-2.0),QB,rg(4.44,50.62),(WAT[0]+.3,WAT[1]-2.5)]
    path(cv(N0),s(1.5,5.6),(.40,.60,.98),11);path(cv(N1),s(12.0,15),(.40,.60,.98),11)
    path(cv([(LIG[0]+.5,LIG[1]+1),rg(4.60,50.60),(WAV[0]+.5,WAV[1]-1.5)]),s(8.4,9.8),WH,8,1,True)
    path(cv([(LIG[0]-1.2,LIG[1]-2.2),(GEM[0]-1,GEM[1]-1),WAL]),s(9.2,11.4),(.40,.60,.98),11)
    if t>16: path(cv([(WAV[0]-1,WAV[1]-.4),rg(4.52,50.695),(WAT[0]+4,WAT[1]-.6)]),s(16.4,25),WH,10)
    def mv(P,u): Q=cv(P);d_=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];return np.interp(u*d_[-1],d_,Q[:,0]),np.interp(u*d_[-1],d_,Q[:,1])
    tag(1,*((WAT[0]+.2,WAT[1]+2.2)),s(.8,1.2),40);tag(2,*(mv([(LIG[0]+.5,LIG[1]+1),rg(4.60,50.60),WAV],s(8.4,9.8))),s(1.1,1.5),40);n=mv(N0,s(1.5,5.6)) if t<12 else mv(N1,s(12,15));tag(0,*n,s(.3,.7),46)
    if t>9: tag(3,*mv([(LIG[0]-1.2,LIG[1]-2.2),(GEM[0]-1,GEM[1]-1),WAL],s(9.2,11.4)),s(9.0,9.3),38)
    label('Brussels',*BRUS,f(.6,7),PA,60,70,size=36);label('Wellington',WAT[0]-.6,WAT[1]+.6,f(1.2,12),OT,-50,70,dot=False,size=38);label('Blücher',LIG[0]+.5,LIG[1]+1,f(1.4,7),WH,70,-50,sub='the Prussians',dot=False,size=38)
    label('Ligny',*LIG,f(5.4,9),GO,80,50,sub='16 June: the French win',size=38);label('33,000 men',WAL[0]-1.6,WAL[1]+.4,f(9.6,12.4),BY,-70,-60,sub='with Marshal Grouchy',dot=False);label('Prussians' if t<34 else '',WAV[0]+1.6,WAV[1]+1,f(9.8,15.4),WH,40,-70,sub='at Wavre',size=38,dot=False)
    hud(t,0)
# ---------- field
def initfld():
    E_.clearag();E_.setph(.046);A=dep([(p[0],p[1]+.045) for p in cv(RIDGE) if -1.5<p[0]<1.9],210,3,1,1,seed=1)+dep([(p[0],p[1]+.27) for p in cv(RIDGE) if -1.2<p[0]<1.3],130,2,1,1,seed=2)+dep([(p[0],p[1]+.50) for p in cv(RIDGE) if -.7<p[0]<1.1],52,2,1,3,seed=3,flag=9,gap=.08)
    B=dep([(p[0],p[1]+.02) for p in cv(FR) if -1.7<p[0]<-.10],110,4,0,1,-.10,4)+dep([(p[0],p[1]+.02) for p in cv(FR) if .16<p[0]<1.75],110,4,0,1,-.10,5)+dep([(p[0],p[1]-.36) for p in cv(FR) if -1.4<p[0]<-.2],52,2,0,3,0,6,9,.08)+dep([(p[0],p[1]-.36) for p in cv(FR) if .3<p[0]<1.6],52,2,0,3,0,7,9,.08)+dep([(-.75,-1.45),(-.1,-1.42)],44,5,0,1,-.1,8)+dep([(.28,-1.42),(.82,-1.36)],36,5,0,1,-.1,9)
    r=np.random.default_rng(4)
    for x,z,n in((*HOU,46),(*LHS,24),(*PAP,18)): A+=[(x+r.normal(0,.075),z-.03+r.normal(0,.06),1,1) for _ in range(n)]
    for x,z,s,k in A+B: put(x,z,s,k)
GB=[(x,float(np.interp(x,cv(FR)[:,0],cv(FR)[:,1]))+.10) for x in np.linspace(.16,1.25,16)]
def scene_F(t):
    x,z,d,yw,pt=keys([(0,.05,-.20,9.2,.0,60),(5.0,.05,-.02,7.4,.04,54),(9,.05,.0,5.6,.10,50),(34,.2,-.1,5.8,.10,50)],t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();E_.agents(t,1.);sf.mark_dirty();[gun(X,Z,1.6,.085) for X,Z in sorted(GB,key=lambda q:-q[1])];f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t))
    label('Hougoumont',*HOU,f(1.6,5),PA,30,-70,sub='fortified farm',size=36);label('La Haye Sainte',*LHS,f(2.0,5),PA,120,30,size=36);label('Plancenoit',*PLA,f(2.6,5),PA,10,-70,size=36)
    hud(t,ss(.4,.9,t),(ss(1,1.4,t),'Map simplified. Hills and soldiers are not to scale.'))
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
    x,z,d,yw,pt=keys([(0,-10,34,300,.42,27),(3.4,4,44,250,.34,26),(4,-60,20,430,.30,32),(12.4,-40,60,330,.16,30),(17.4,-60,50,380,.4,28)],t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();u=t if t<4 else (t-4)*.7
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
    sf.mark_dirty();f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t));label('Infantry squares',SQ[2][0],SQ[2][1],f(8.4,12.4),OT,60,-190,up=5,size=38,dot=False);hud(t,ss(.4,.9,t))
def initG():
    E_.clearag();E_.setph(5.2);r=np.random.default_rng(5);initG.G=[]
    for b in range(5):
        for i in range(12):
            for m in range(15): X,Z=-190+b*92+i*4.6+r.normal(0,.4),-190-m*5.2-(b%2)*34+r.normal(0,.4);initG.G.append((put(X,Z,0,2 if (i,m)==(6,1) else 1),X,Z,r.random(),r.random()))
    for i in range(150):
        for m in range(3): x=-330+i*4.4;put(x+r.normal(0,.3),10*math.sin(x/210)+14+m*4.6+(x+30)**2/2600+r.normal(0,.3),1,2 if i%31==9 and m==2 else 1)
def scene_G(t):
    x,z,d,yw,pt=keys([(0,10,-150,340,.50,31),(4,-6,-62,330,.30,30),(8.4,-20,-70,390,.2,33)],t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain()
    for i,X,Z,q,w in initG.G:
        adv=min(t,4.6)*30;bk=max(0,t-4.8-q*.9);E_.movag(i,float(X+(w-.5)*bk*26),float(Z+adv-bk*46));E_.agst(i,0,float((w-.5)*26 if bk>0 else 0),-46. if bk>0 else 30. if t<4.6 else 1e-4)
    E_.agents(t,1.)
    for k in range(34):
        q=(t-3.9-(k%5)*.10)%1.9 if t>3.9 else -1;X=-250+k*14.5;Zz=10*math.sin(X/210)+(X+30)**2/2600+8;flash(X,Zz,4.4,q,5);smoke(X,Zz-3,4.4,q,13,0,-1,1.5,16,k)
    grade_(1.03,.95,.84);sf.mark_dirty();f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t));label('Imperial Guard',-10,-190+min(t,4.6)*30,f(.4,6),BY,-20,-90,up=5,dot=False);label('British Guards',-60,18,f(1.2,6),OT,20,-90,up=5,dot=False,size=38);hud(t,ss(.4,.9,t))
def grade_(a,b,d): E_.grade(a,b,d,0)
SC={'R':('reg',90.,1.3,.10,.05,170.,scene_R,lambda:E_.clearag()),'F':('fld',8.,1.4,.012,.06,18.,scene_F,initfld),'S':('cls',1400.,2.,.7,.10,1500.,scene_S,initS),'G':('cls',1400.,2.,.7,.10,1500.,scene_G,initG)}
def use(k):
    n,S,sl,dm,da,fog,_,ini=SC[k];load(n,S,sl,dm,da,fog,HAZE);E_.setstone(0,0,0);ini()
if __name__=='__main__':
    from script import SEG
    def still(sg,vt,y,size,step,al='l',mx=2): font('Alegreya Sans Bold',size);[text(l,64,y+i*step,PA) for i,l in enumerate(wrap(sg['say'],930)[:4])]
    lib.subs=still;o=[]
    for a in sys.argv[1:]:
        k,t=a.split(':');t=float(t);use(k);sg=[s for s in SEG if s['sc']==k and s['t'][0]<=t<=s['t'][1]][0];sg=dict(sg,a=-9,b=99,va=0);lib.SG[:]=[sg];VT[:]=[t,sg];SC[k][6](t);assert c.status()==0,(a,c.status());sf.flush();os.makedirs('stills',exist_ok=True);cv2.imwrite(f'stills/{k}_{t:05.2f}.jpg',fb[:,:,:3],[1,93]);o.append(cv2.resize(fb[:,:,:3],(540,960),interpolation=cv2.INTER_AREA))
    cv2.imwrite('sheet.jpg',np.hstack(o),[1,90])
