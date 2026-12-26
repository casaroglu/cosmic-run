from lib import *
import lib
from geo import *
from geo import curve as cv
def _cap(L): return [tuple(p) for p in L]
def grade(r,gg,b,l=0): sf.flush();E_.grade(r,gg,b,l);sf.mark_dirty()
def poly3(Q,cl,a=1,edge=None,lw=1.5):
    q=[P(x,z,u) for x,z,u in Q]
    if not all(q): return
    c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.close_path();c.set_source_rgba(*cl,a);c.fill_preserve() if edge else c.fill()
    if edge: c.set_source_rgba(*edge,a);c.set_line_width(lw);c.stroke()
def scale(x,z,L):
    p,q=P(x,z),P(x+L,z);return math.dist(p,q) if p and q else 0
# ---------- props
def ship(x,z,hd,L,kind=0,sail=1.,T=0,land=False,a=1):
    """hd: heading, radians from +x; kind 0 Ottoman galley, 1 Christian round ship"""
    co,si=math.cos(hd),math.sin(hd);f=lambda u,v,h:(x+(u*co-v*si)*L,z+(u*si+v*co)*L,h*L)
    bob=0 if land else .012*math.sin(T*2.2+x*9);B=.13 if kind==0 else .20;H0=.10 if kind==0 else .20
    out=[(-.5,-.5),(-.42,-1),(.1,-1),(.34,-.7),(.54,0),(.34,.7),(.1,1),(-.42,1),(-.5,.5)]
    if land:
        for u in(-.36,-.12,.12,.36): q=[P(*f(u,s*.24,.0)) for s in(-1,1)];(all(q) and (c.move_to(*q[0]),c.line_to(*q[1]),c.set_source_rgba(.35,.24,.15,a),c.set_line_width(max(1.5,scale(x,z,L)*.03)),c.stroke()))
    else: poly3([f(u*1.12,v*B*1.5,0) for u,v in out],(.86,.94,.96),.30*a)
    lo=[f(u*.92,v*B*.7,0+bob) for u,v in out];hi=[f(u,v*B,H0+bob) for u,v in out]
    wood=(.42,.27,.17) if kind==0 else (.34,.24,.18)
    for i in range(len(out)):
        j=(i+1)%len(out);k=.75+.35*abs(math.sin(i*1.1));poly3([lo[i],lo[j],hi[j],hi[i]],tuple(v*k for v in wood),a)
    poly3(hi,(.66,.48,.31),a,(.24,.15,.10),max(1,scale(x,z,L)*.012))
    if not land and kind==0:
        for u in np.linspace(-.34,.26,9):
            for s in(-1,1):
                w=.05*math.sin(T*5+u*2);q=[P(*f(u,s*B,H0*.8)),P(*f(u-.06+w,s*(B+.17),0))]
                if all(q): c.move_to(*q[0]);c.line_to(*q[1]);c.set_source_rgba(.80,.66,.46,a);c.set_line_width(max(1,scale(x,z,L)*.012));c.stroke()
    m0,m1=P(*f(.02,0,H0)),P(*f(.02,0,.74))
    if m0 and m1: c.move_to(*m0);c.line_to(*m1);c.set_source_rgba(.25,.16,.10,a);c.set_line_width(max(1.5,scale(x,z,L)*.022));c.stroke()
    if sail>0:
        w=.26;b=.07+.015*math.sin(T*1.7+x*5);cl=(.95,.91,.82) if kind==1 else (.93,.87,.78)
        S0=[f(.02,-w,.70),f(.02+b,-w*.5,.70),f(.02+b,w*.5,.70),f(.02,w,.70),f(.02+b*1.4,w*.9,.70-.44*sail),f(.02+b*1.7,0,.70-.48*sail),f(.02+b*1.4,-w*.9,.70-.44*sail)]
        poly3(S0,cl,a,(.45,.36,.27),max(1,scale(x,z,L)*.01))
        s0=[f(.02+b*1.3,-w*.95,.58),f(.02+b*1.3,w*.95,.58),f(.02+b*1.4,w*.93,.47),f(.02+b*1.4,-w*.93,.47)]
        if sail>.6: poly3(s0,(.76,.17,.16) if kind==0 else (.24,.36,.66),.92*a)
    p=P(*f(.02,0,.74));q=P(*f(-.17,0,.80));r=P(*f(.02,0,.86))
    if p and q and r: c.move_to(*p);c.line_to(*q);c.line_to(*r);c.close_path();c.set_source_rgba(*((.80,.14,.14) if kind==0 else (.95,.80,.50)),a);c.fill()
def tent(x,z,r,cl,a=1):
    n=9;ring=[(x+r*math.cos(i*2*math.pi/n),z+r*math.sin(i*2*math.pi/n)) for i in range(n)];top=(x,z,r*1.75)
    s=P(x,z);t=P(x+r*1.5,z-r*1.1)
    poly3([(x-r*.9,z-r*.4,0),(x+r*1.9,z-r*1.6,0),(x+r*.9,z+r*.4,0)],(.10,.10,.06),.28*a)
    od=sorted(range(n),key=lambda i:-(math.sin((i+.5)*2*math.pi/n)))
    for i in od:
        j=(i+1)%n;an=(i+.5)*2*math.pi/n;l=.72+.34*max(0,-.75*math.cos(an)+.3);k=1 if i%2 else .90
        poly3([(*ring[i],0),(*ring[j],0),(*ring[j],r*.45),(*ring[i],r*.45)],tuple(min(1,v*l*k*.94) for v in cl),a);poly3([(*ring[i],r*.45),(*ring[j],r*.45),top],tuple(min(1,v*l*k) for v in cl),a)
    p=P(*top)
    if p: c.arc(*p,max(1.2,scale(x,z,r)*.10),0,7);c.set_source_rgba(*GO,a);c.fill()
def cannon(x,z,aim,L,rec=0,a=1):
    """bronze bombard on a timber bed; aim: heading of the muzzle, rec: recoil 0..1"""
    co,si=math.cos(aim),math.sin(aim);x-=co*rec*L*.12;z-=si*rec*L*.12;f=lambda u,v,h:(x+(u*co-v*si)*L,z+(u*si+v*co)*L,h*L)
    poly3([f(-.75,-.30,0),f(.75,-.30,0),f(.95,-.02,0),f(.95,.45,0),f(-.6,.45,0)],(.08,.07,.05),.35*a)
    for v in(-.17,.17): poly3([f(-.72,v-.06,.10),f(.42,v-.06,.10),f(.42,v+.06,.10),f(-.72,v+.06,.10)],(.44,.30,.18),a,(.20,.13,.08),2)
    for u in(-.62,-.2,.25): poly3([f(u-.05,-.30,.13),f(u+.05,-.30,.13),f(u+.05,.30,.13),f(u-.05,.30,.13)],(.52,.36,.22),a,(.20,.13,.08),2)
    q0,q1=P(*f(-.62,0,.27)),P(*f(.72,0,.36))
    if not(q0 and q1): return
    w=scale(x,z,L);dx,dy=q1[0]-q0[0],q1[1]-q0[1];l=math.hypot(dx,dy);nx,ny=-dy/l,dx/l
    if ny>0: nx,ny=-nx,-ny
    prof=[(0,.105),(.05,.125),(.34,.125),(.36,.165),(.40,.165),(.42,.175),(.90,.175),(.92,.205),(1.,.205)]
    pt=lambda u,s,r:(q0[0]+dx*u+nx*s*r*w,q0[1]+dy*u+ny*s*r*w)
    gr=cr.LinearGradient(*pt(.5,1,.19),*pt(.5,-1,.19))
    for k,cl in((0,(.93,.74,.42)),(.28,(.80,.56,.27)),(.65,(.48,.31,.15)),(1,(.24,.15,.08))): gr.add_color_stop_rgba(k,*cl,a)
    c.move_to(*pt(prof[0][0],1,prof[0][1]));[c.line_to(*pt(u,1,r)) for u,r in prof[1:]];[c.line_to(*pt(u,-1,r)) for u,r in prof[::-1]];c.close_path();c.set_source(gr);c.fill_preserve();c.set_source_rgba(.12,.08,.05,a);c.set_line_width(3);c.stroke()
    for u in(.36,.40,.62,.92): c.move_to(*pt(u,1,.17));c.line_to(*pt(u,-1,.17));c.set_source_rgba(.20,.12,.06,.55*a);c.set_line_width(max(2,w*.012));c.stroke()
    m=pt(1.,0,0);an=math.atan2(dy,dx);c.save();c.translate(*m);c.rotate(an);c.scale(max(.12,abs(si)*.0+.34),1);c.arc(0,0,.2*w,0,7);c.restore();c.set_source_rgba(.62,.42,.20,a);c.fill()
    c.save();c.translate(*m);c.rotate(an);c.scale(.34,1);c.arc(0,0,.125*w,0,7);c.restore();c.set_source_rgba(.05,.04,.04,a);c.fill()
def smoke(x,z,up,t,R,dirx=0,dirz=1,k=1,dark=.0,n=110,seed=1):
    """burst of powder smoke t seconds after a shot"""
    if t<0 or t>6: return
    sf.flush();r=np.random.default_rng(seed)
    for i in range(n):
        a,b,e,g=r.random(4);u=1-math.exp(-t*2.4*(.5+b));d=R*(.4+3.2*b)*u;X=x+dirx*d+(a-.5)*R*1.7*u;Z=z+dirz*d+(e-.5)*R*1.5*u;Y=E_.hgt(X,Z)*0+E_.hgt(x,z)+up+(g*.9+.2)*R*u*(1+.35*t);al=.30*k*math.exp(-t*.8)*min(1,t*14)*(1-.5*b);v=242-110*dark-70*a*(1-.5*g)
        E_.puff(X,Y,Z,R*(.20+.42*u*(.5+e)+.12*t),al,v,v-4,v-10)
    sf.mark_dirty()
def flash(x,z,up,t,R):
    if not 0<=t<.16: return
    sf.flush();k=1-t/.16
    for q,cl in((2.6,(255,150,50)),(1.5,(255,205,110)),(.8,(255,248,220))): E_.puff(x,E_.hgt(x,z)+up,z,R*q*(.7+.5*k),.95*k,*cl)
    sf.mark_dirty()
# ---------- the city map
HAZE=(160,182,192)
def initcity(): E_.clearag();E_.setph(.055)
_r=np.random.default_rng(4)
TENTS=[]
for q in range(150):
    i=_r.integers(6,len(LANDWALL)-14);wx,wz=LANDWALL[i];d=.62+abs(_r.normal(0,.40));TENTS.append((wx-d*(.96)+_r.normal(0,.08),wz+d*.25+_r.normal(0,.2),_r.uniform(.050,.075),[(.95,.92,.84),(.95,.92,.84),(.82,.24,.20),(.90,.78,.50)][_r.integers(4)]))
TENTS=sorted([t for t in TENTS if t[1]<3.0],key=lambda t:-t[1])
def camp(a=1):
    for x,z,r,cl in TENTS: tent(x,z,r,cl,a)
    x,z=ROMANOS;tent(x-.95,z+.30,.15,(.86,.20,.18),a)
FLEET=[(COLUMNS[0]+.30+.34*(i%4)+.1*(i//4%2),COLUMNS[1]-.85+.30*(i//4),i) for i in range(20)]
_dm=[(28.9762,41.0203),(28.9728,41.0207),(28.9698,41.0222),(28.9672,41.0243),(28.9646,41.0263)]
DEF=[(g(*_dm[i//2])[0]+.06*(i%2),g(*_dm[i//2])[1]+(.10 if i%2 else -.10),i) for i in range(10)]
def chain(a=1):
    q=[P(x,z,.004) for x,z in cv(CHAIN,16)]
    if not all(q): return
    for w,cl in((13,INK),(8,GO)):
        c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.set_source_rgba(*cl,a*(.6 if cl is INK else 1));c.set_line_width(w);c.set_line_cap(cr.LINE_CAP_ROUND);c.set_dash([] if cl is INK else [15,9]);c.stroke();c.set_dash([])
def overship(u,i,n):
    """position and heading of ship i along the overland route"""
    Q=np.array(OVER);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];s=min(max(u,0),1)*d[-1];f=lambda a:np.array([np.interp(a,d,Q[:,0]),np.interp(a,d,Q[:,1])]);p,q=f(s-.02),f(s+.02);return f(s),math.atan2(q[1]-p[1],q[0]-p[0])
def scene_city(t):
    """0-10 overview, 10-22 ships over the hill"""
    x,z,d,yw,pt=keys([(0,-2.6,-2.3,20,.0,58),(5,-3.1,-2.5,16.5,.04,54),(9,-4.2,-2.6,12.0,.12,48),(12,-.5,-1.55,8.6,-.04,48),(16,-.6,-1.30,7.6,-.12,45),(22,-1.2,-1.45,7.0,.02,46)],t)
    E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();sf.mark_dirty()
    camp();chain()
    for X,Z,i in sorted(FLEET,key=lambda q:-q[1]): ship(X,Z,2.6,.26,0,0 if t>10 else 1,t+i)
    for X,Z,i in sorted(DEF,key=lambda q:-q[1]): ship(X,Z,-.45,.20,1,.9,t+i)
    if t>9.5:
        Q=[P(X,Z,.004) for X,Z in OVER];
        if all(Q):
            for w,cl in((26,(.36,.27,.17)),(18,(.62,.48,.31))): c.move_to(*Q[0]);[c.line_to(*p) for p in Q[1:]];c.set_source_rgba(*cl,.85*ss(9.5,10.5,t));c.set_line_width(w);c.set_line_join(cr.LINE_JOIN_ROUND);c.stroke()
        S=[]
        for i in range(18):
            u=(t-10.6)*.115-i*.082
            if u>0: S.append((u,i))
        L=[]
        for u,i in S:
            if u<1: p,h=overship(u,i,14);L.append((p[1],p[0],h,True,i))
            else: k=min(1,(u-1)*2.5);L.append((OVER[-1][1]-.24-.11*(i%3)*k,OVER[-1][0]-.05-.27*(i%4)*k+.05*(i%3),-2.5,False,i))
        for Z,X,h,ld,i in sorted(L,reverse=True): ship(X,Z,h,.27,0,1,t+i,ld)
    hud(t,ss(.4,.9,t)*(1-ss(9,9.8,t)))
    f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t))
    label('Constantinople',*g(28.957,41.013),f(.6,9),BY,-30,-70,sub='the last Roman capital',dot=False)
    label('Ottoman camp',ROMANOS[0]-.9,ROMANOS[1]+.2,f(1.4,9),OT,-10,-150,dot=False)
    label('Golden Horn',*g(28.953,41.0345),f(2.4,9),PA,60,-120,size=36)
    label('The chain',*CHAIN[1],f(3.4,9),GO,70,-110)
    label('Galata',*g(28.9745,41.0262),f(10.2,21),PA,90,-40,sub='Genoese town',size=36,dot=False)
    label('Overland, on greased logs',*OVER[20],f(11.6,17),OT,-60,-190,size=38,dot=False)
    label('The chain',*CHAIN[2],f(10.2,21),GO,120,-10,size=36)
# ---------- the wall
BR=(-28.,3.)   # breach centre x, half factor
def initwall():
    E_.clearag();E_.cleararrows();E_.setph(3.1);r=np.random.default_rng(2);G=[]
    top=np.load('wall_top.npy');gr=np.load('wall_g.npy');h0=load.k[0].copy();N=h0.shape[0];a=((np.arange(N)+.5)/N-.5)*WS;X,Z=np.meshgrid(a,a);n1=cv2.GaussianBlur(r.random((N,N)).astype(np.float32),(0,0),2.2);n1=(n1-n1.mean())/n1.std()
    m=np.clip(1.25-np.abs(X+28+n1*2.4)/27.,0,1);m=np.where((Z>-6)&(Z<19),m*m*(3-2*m),0)
    rub=gr+np.clip(4.2*np.exp(-((Z-12)/9)**2)+1.0+n1*.8,0,None);initwall.h0=h0;initwall.h1=np.where(top>0,h0+(np.minimum(h0,rub)-h0)*m,np.where((Z>-6)&(Z<OUT[0])|(Z>OUT[1])&(Z<30),h0+np.clip(3.4*np.exp(-((Z-11)/8)**2)+n1*.5,0,None)*m,h0)).astype(np.float32)
    # moat filled with earth and brushwood in front of the breach
    mf=np.clip(1.4-np.abs(X+28+n1*3)/24.,0,1)*((Z>MOAT[0]-3)&(Z<MOAT[1]+3));initwall.h1=np.where(mf>0,h0+(np.maximum(h0,gr-1.2+n1*.35)-h0)*np.clip(mf,0,1),initwall.h1).astype(np.float32)
    def add(nm,x,z,sd,k): G.append([nm,E_.addag(float(x),float(z),sd,k),x,z,r.random(),r.random()])
    for i in range(150): add('dw',r.uniform(-260,260),r.uniform(OUT[0]+.9,OUT[1]-.3),0,1 if i%3 else 0)
    for i in range(60): add('dw',r.uniform(-260,260),r.uniform(INN[0]+1.4,INN[1]-.5),0,0)
    for i in range(170): add('dp',-28+r.normal(0,30),r.uniform(20,33),0,1)
    for i in range(7): add('df',-180+i*56,INN[0]-3,0,2)
    for i in range(2300): add('ot',r.uniform(-330,330)+0,-62-abs(r.normal(0,1))*70-r.random()*60,1,1 if i%4 else 0)
    for i in range(16): add('of',r.uniform(-240,240),-75-r.random()*110,1,2)
    initwall.G=G
def wallscene(t,breach,charge,night):
    h=initwall.h0+(initwall.h1-initwall.h0)*breach;wallscene.h=np.ascontiguousarray(h.astype(np.float32));E_.patch(wallscene.h.ctypes.data)
    E_.terrain()
    for nm,i,x,z,q,w in initwall.G:
        X,Z=x,z;st=0;vx=vz=0
        if nm in('ot','of') and charge>0:
            u=min(1,max(0,charge*1.5-q*.5-(-62-z)/500));inn=abs(x+28)<130;tx=-28+(x+28)*(.13 if inn else .80);tz=(4+w*26) if inn else (-27-w*26)
            zz=z+(tz-z)*u;k=ss(-90,-14,zz);X=x+(tx-x)*k;Z=zz;vx,vz=0,30 if 0<u<1 else 0
        X+=.35*math.sin(t*5+q*40);E_.movag(i,float(X),float(Z));E_.agst(i,0,float(vx),float(vz))
    E_.agents(t,1.)
def scene_wall(t):
    """0-6 bombardment by day, 6-14 night assault"""
    day=t<6
    if day: x,z,d,yw,pt=keys([(0,-66,-34,262,.50,27),(1.0,-60,-30,240,.46,27),(6,-46,-16,205,.36,27)],t)
    else: x,z,d,yw,pt=keys([(6,-24,-34,300,-.16,36),(14,-28,-6,205,.12,34)],t)
    E_.cam(x,z,d,yw,D(pt),D(40));shot=t-.55
    wallscene(t,ss(.70,1.5,t) if day else 1.,0 if day else ss(6.5,13.5,t),not day);sf.mark_dirty()
    if day:
        sx,sz=-100,-66;cannon(sx,sz,.82,26,math.exp(-max(0,shot)*4)*(shot>0));smoke(sx+14,sz+15,10,shot,10,.6,.7,.9);flash(sx+14,sz+15,10,shot,11);smoke(-28,14,5,shot-.16,13,0,-.5,1,.55,120,7)
        for i in range(26):
            r=np.random.default_rng(100+i);a,b,e,f0=r.random(4);q=shot-.18
            if 0<q<2.2:
                X=-28+(a-.5)*60*q*1.0+(a-.5)*22;Z=8-(b*46)*q;Y=9+26*e*q-22*q*q
                if Y>-3:
                    p=P(X,Z,Y);
                    if p: s=scale(X,Z,.8+2.0*f0);c.save();c.translate(*p);c.rotate(q*6*f0+i);c.rectangle(-s/2,-s/2,s,s*.8);c.restore();c.set_source_rgba(.74,.66,.52,1);c.fill_preserve();c.set_source_rgba(.25,.2,.15,.8);c.set_line_width(1.5);c.stroke()
    else:
        grade(.56,.64,.92,12)
        for i in range(150):
            r=np.random.default_rng(300+i);x0=r.uniform(-250,250);z0=r.uniform(-190,-55) if i%3 else r.uniform(15,37);p=P(x0,z0,5)
            if p:
                f=.8+.2*math.sin(t*11+i*2.1);R=scale(x0,z0,9)*f;gr=cr.RadialGradient(*p,0,*p,R);gr.add_color_stop_rgba(0,1,.80,.42,.85);gr.add_color_stop_rgba(.12,1,.62,.22,.55);gr.add_color_stop_rgba(1,1,.45,.10,0);c.set_source(gr);c.arc(*p,R,0,7);c.fill()
    hud(t,ss(.4,.9,t))
def load_scene(s):
    if s=='city': load('cty',16.,1.2,.02,.06,42,HAZE);E_.setstone(0,0,0);initcity()
    if s=='wall': load('wall',WS,3.,.6,.10,1500,(176,190,196));E_.setstone(1.,-30,60);initwall()
if __name__=='__main__':
    from lib import VT
    o=[];cur=None
    from script import SEG as Q;Q={q['id']:q['say'] for q in Q};SAY={'city:4':Q['b1'],'city:17':Q['d2'],'wall:0.62':Q['c1'],'wall:1.7':Q['c2'],'wall:12.5':Q['e2'],'wall:0.7':Q['h1']}
    demo={'city':dict(id='x',a=0,b=99,when='April 1453',ttl='The sultan arrives'),'wall':dict(id='x',a=0,b=99,when='April 1453',ttl='The great cannon')}
    def still_sub(sg,vt,y,size,step,al='l',mx=2):
        font('Alegreya Sans Bold',size);[text(l,64,y+i*step,PA) for i,l in enumerate(wrap(sg['say'],930)[:4])]
    lib.subs=still_sub
    for k in sys.argv[1:]:
        s,t=k.split(':');t=float(t)
        if s!=cur: load_scene(s);cur=s
        sg=dict(demo[s],say=SAY.get(k,''));
        if s=='city' and t>10: sg.update(when='22 April 1453',ttl='Ships over the hill')
        if k=='wall:0.7': sg.update(hook=True)
        if s=='wall' and 1<t<6: sg.update(ttl='Smash, patch, repeat')
        if s=='wall' and t>6: sg.update(when='29 May 1453',ttl='The Janissaries')
        lib.SG[:]=[sg];VT[:]=[t,sg];{'city':scene_city,'wall':scene_wall}[s](t);sf.flush();cv2.imwrite(f'stills/{s}_{t:05.2f}.jpg',fb[:,:,:3],[1,93]);o.append(cv2.resize(fb[:,:,:3],(540,960),interpolation=cv2.INTER_AREA))
    cv2.imwrite('sheet.jpg',np.hstack(o))
