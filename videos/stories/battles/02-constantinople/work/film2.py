"""full film: scenes timed by timeline.py. usage: film2.py still T [T..] | film2.py F0 F1 out.mp4"""
import film as M
from film import *
import lib,json
from timeline import S as TS,RUNS,TOTAL,at,inv
lib.SG[:]=TS; lib.WD.update(json.load(open('../voice/words.json')))
f_=lambda t:(lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t)))
JA=(.98,.90,.62)
def count(big,small,x,y,a,cl,al='l'):
    if a<=.01: return
    font('Grenze Bold',92);w=width(big);font('Alegreya Sans Bold',36);w=max(w,width(small));bx=x if al=='l' else x-w-44
    c.rectangle(bx,y,w+44,150);c.set_source_rgba(*INK,.84*a);c.fill();c.rectangle(bx if al=='l' else bx+w+37,y,7,150);c.set_source_rgba(*cl,a);c.fill()
    font('Grenze Bold',92);text(big,bx+24,y+84,PA,a);font('Alegreya Sans Bold',36);text(small,bx+24,y+128,cl,a)
def cap2(k,kk):   # smooth pulse
    return ss(k,k+.25,kk)
# ---------- region map: territory overlays through a ground homography
RM={k:v for k,v in np.load('reg_masks.npz').items()}
RS=30.;rq=lambda lo,la:((lo-29.)*.766,la-41.)
CST=rq(28.96,41.02)
_a=((np.arange(2048)+.5)/2048-.5)*RS;_X,_Z=np.meshgrid(_a,_a);RD=np.hypot(_X-CST[0],_Z-CST[1]).astype(np.float32)
def homog(tx,tz):
    o=(F*3)();s=[];d=[]
    for x,z in((-9,-7),(9,-7),(9,7),(-9,7)):
        pass
    q=[(tx-3,tz-2),(tx+3,tz-2),(tx+3,tz+3),(tx-3,tz+3)]
    for x,z in q:
        E_.proj(x,.03,z,o);d.append((o[0],o[1]));s.append(((x/RS+.5)*2048-.5,(z/RS+.5)*2048-.5))
    return cv2.getPerspectiveTransform(np.float32(s),np.float32(d))
def terr(m,Hm,cl,a,edge=(1,1,1),ea=.8):
    """m: 2048 mask 0..255"""
    if a<=0: return
    w=cv2.warpPerspective(m,Hm,(W,H),flags=cv2.INTER_LINEAR).astype(np.float32)/255;e=cv2.morphologyEx(w,cv2.MORPH_GRADIENT,np.ones((5,5),np.uint8));w=(w*a*.56)[...,None];e=np.clip(e*a*ea,0,1)[...,None]
    I=fb[:,:,:3].astype(np.float32);g=I.mean(2,keepdims=True)/150;I=I*(1-w)+np.clip(np.float32(cl[::-1])*255*(.35+.75*g),0,255)*w;I=I*(1-e)+np.float32(edge[::-1])*255*e;fb[:,:,:3]=np.clip(I,0,255)
def regcam(K,t):
    x,z,d,yw,pt=keys(K,t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();return homog(x,z)
RED,BLU=(.70,.15,.15),(.30,.50,.92)
def star(x,z,a,cl=GO,r=18):
    p=P(x,z)
    if not p or a<=0: return
    c.arc(*p,r*.95,0,7);c.set_source_rgba(*INK,.9*a);c.fill();c.arc(*p,r*.66,0,7);c.set_source_rgba(*cl,a);c.fill();return
    for i in range(10): q=r*(1.15 if i%2==0 else .5);an=-math.pi/2+i*math.pi/5;(c.line_to if i else c.move_to)(p[0]+q*math.cos(an),p[1]+q*math.sin(an))
    c.close_path();c.set_source_rgba(*cl,a);c.fill()
def ring(x,z,r,a,cl=GO,w=5):
    p=P(x,z)
    if p and a>0: c.arc(*p,r,0,7);c.set_source_rgba(*cl,a);c.set_line_width(w);c.stroke()
def scene_R(t):
    Hm=regcam([(0,-1.6,-2.6,24,.0,68),(3.2,-2.0,-2.7,21,.0,66),(6.4,-2.2,-2.7,19.5,.03,64)],t);f=f_(t)
    g=ss(.0,1.4,t);terr(RM['1451'],Hm,RED,g);terr(RM['byz'],Hm,BLU,ss(1.0,1.8,t)*(.9+.1*math.sin(t*5)),(.75,.86,1),1);sf.mark_dirty()
    k=(t*.9)%1
    for i in(0,1): ring(*CST,20+90*((k+i*.5)%1),(1-(k+i*.5)%1)*ss(2.6,3.1,t))
    star(*CST,ss(1.4,1.8,t))
    label('Constantinople',*CST,f(1.6,9),BY,70,-120,sub='all that holds the empire together' if 0 else None)
    label('Morea',*rq(22.2,37.4),f(4.2,9),BY,-20,130,sub='still Byzantine',size=36)
    label('Ottoman lands',*rq(31.5,39.4),f(2.2,9),OT,-10,-10,sub='around 1451',dot=False,size=38);label('Ottoman lands',*rq(24.6,42.2),f(2.5,9),OT,-10,-10,dot=False,size=34)
    hud(t,0,(ss(.6,1,t),'Borders are approximate.'))
def scene_M(t):
    """0-2 question, 2-5.2 the empire of the East is gone, 5.2-10.4 a new capital"""
    Hm=regcam([(0,-1.6,-1.9,11.0,.0,60),(2.0,-1.4,-2.2,15.0,.0,62),(3.6,-2.2,-2.7,18.5,.02,64),(5.2,-1.2,-2.4,18,.0,65),(10.4,1.0,-2.6,30.,.0,74)],t);f=f_(t)
    s=lambda a,b:ss(a,b,t)
    old=1-s(6.0,6.8);terr(RM['1451'],Hm,RED,old)
    b=1-s(2.7,4.2);g=(math.sin(t*9)*.5+.5)*(1 if 2.4<t<4.2 else 0);terr(RM['byz'],Hm,BLU,b*(.8+.2*g),(.75,.86,1),1);terr(RM['byz'],Hm,RED,s(3.2,4.4)*old)
    if t>5.5:
        for y,t0,t1 in(('1530',5.5,6.7),('1566',6.7,7.7),('1683',7.7,8.9)):
            r=1.+13.5*s(t0,t1);nx={'1530':6.7,'1566':7.7,'1683':99}[y];a=1-ss(nx+.5,nx+1.3,t)
            if t>t0 and a>0: terr((RM[y]*np.clip((r-RD)*2.2,0,1)).astype(np.uint8),Hm,RED,a)
    sf.mark_dirty()
    k=(t*.8)%1
    for i in(0,1): ring(*CST,20+100*((k+i*.5)%1),(1-(k+i*.5)%1)*s(5.2,5.8))
    star(*CST,1);p=P(*CST)
    if p and t>5.2: crown(p[0],p[1]-62-60*(1-s(5.3,5.9)),34,s(5.3,5.7))
    label('Constantinople',*CST,f(.3,5.2),BY if t<3.6 else PA,70,-120)
    label('Eastern Roman Empire',*rq(22.2,37.4),f(2.1,4.9),BY,-10,95,sub='gone',size=38)
    label('Ottoman capital',*CST,f(6.0,11),GO,-110,-190,sub='for centuries')
    if t>5.6:
        y='1451' if t<5.9 else '1530' if t<7.1 else '1566' if t<8.2 else '1683';font('Grenze Bold',150);c.rectangle(W-64-width('1683')-30,345,width('1683')+60,182);c.set_source_rgba(*INK,.80*s(5.6,6.0));c.fill();text(y,W-64,460,PA,s(5.6,6.0),'r');font('Alegreya Sans Bold',36);text('Ottoman Empire',W-64,505,OT,s(5.6,6.0),'r')
    hud(t,0,(1 if t>2 else ss(.4,.8,t),'Borders are approximate.'))
# ---------- walls
def dmap(t): return t
def grade_night(k,warm=0):
    """k 0 day .. 1 night"""
    if k<=0 and warm<=0: return
    grade(1-.46*k+.06*warm,1-.38*k-.04*warm,1-.10*k-.20*warm,12*k)
def fires(t,k,n=150,sd=300,zr=((-190,-55),(15,37))):
    if k<=0: return
    for i in range(n):
        r=np.random.default_rng(sd+i);x0=r.uniform(-250,250);z0=r.uniform(*zr[0]) if i%3 else r.uniform(*zr[1]);p=P(x0,z0,5)
        if p and -60<p[0]<W+60 and p[1]<1330:
            f=.8+.2*math.sin(t*11+i*2.1);R=min(95,scale(x0,z0,9)*f);gr=cr.RadialGradient(*p,0,*p,R);gr.add_color_stop_rgba(0,1,.80,.42,.85*k);gr.add_color_stop_rgba(.12,1,.62,.22,.55*k);gr.add_color_stop_rgba(1,1,.45,.10,0);c.set_source(gr);c.arc(*p,R,0,7);c.fill()
def wallbase(breach):
    if wallbase.b!=breach: wallscene.h=np.ascontiguousarray((initwall.h0+(M.initwall.h1-M.initwall.h0)*breach).astype(np.float32));E_.patch(wallscene.h.ctypes.data);wallbase.b=breach
    E_.terrain()
wallbase.b=None
def idle(t):
    for nm,i,x,z,q,w in M.initwall.G: E_.movag(i,float(x+.35*math.sin(t*5+q*40)),float(z));E_.agst(i,0,0.,0.)
    E_.agents(t,1.)
def debris(q,n=26,sd=100,cx=-28):
    if not 0<q<2.2: return
    for i in range(n):
        r=np.random.default_rng(sd+i);a,b,e,f0=r.random(4);X=cx+(a-.5)*60*q+(a-.5)*22;Z=8-(b*46)*q;Y=9+26*e*q-22*q*q
        if Y>-3:
            p=P(X,Z,Y)
            if p: s=scale(X,Z,.8+2.0*f0);c.save();c.translate(*p);c.rotate(q*6*f0+i);c.rectangle(-s/2,-s/2,s,s*.8);c.restore();c.set_source_rgba(.74,.66,.52,1);c.fill_preserve();c.set_source_rgba(.25,.2,.15,.8);c.set_line_width(1.5);c.stroke()
SX,SZ=-100,-66
def shot(q,x=SX,z=SZ,hitx=-28,k=1.):
    """cannon at x,z fired q seconds ago"""
    smoke(x+14,z+15,10,q,10,.6,.7,.9*k);flash(x+14,z+15,10,q,11);smoke(hitx,14,5,q-.16,13,0,-.5,k,.55,120,7);debris(q-.18,cx=hitx)
def stockade(g,k=1.):
    """earth, timber and barrels in the breach; g 0..1 height"""
    if g<=0: return
    for i in range(46):
        r=np.random.default_rng(900+i);x=-56+i*1.25;u=min(1,max(0,g*1.6-r.random()*.6));z=13+r.uniform(-1.,1.);h=(5.2+r.random()*2.6)*u
        if u>0: cl=(.50+.10*r.random(),.35+.07*r.random(),.21);poly3([(x-.75,z,0),(x+.75,z,0),(x+.62,z,h),(x,z,h+1.1*u),(x-.62,z,h)],cl,1,(.20,.13,.08),1.5)
    for i in range(9):
        x=-54+i*6.6;u=min(1,max(0,g*2-1-.05*i))
        if u>0: poly3([(x-1.4,11,0),(x+1.4,11,0),(x+1.7,11,1.6*u),(x+1.4,11,3.2*u),(x-1.4,11,3.2*u),(x-1.7,11,1.6*u)],(.62,.42,.24),1,(.22,.14,.09),2)
def scene_W(t):
    x,z,d,yw,pt=keys([(0,-66,-34,262,.50,27),(1.0,-60,-30,240,.46,27),(3.8,-48,-18,212,.38,27)],t);E_.cam(x,z,d,yw,D(pt),D(40));q=t-.40
    wallbase(ss(.55,1.3,t));idle(t);sf.mark_dirty();cannon(SX,SZ,.82,26,math.exp(-max(0,q)*4)*(q>0));shot(q);hud(t,ss(.4,.9,t))
def scene_L(t):
    x,z,d,yw,pt=keys([(0,120,4,190,-.62,17),(5.2,-60,8,215,-.30,21)],t);E_.cam(x,z,d,yw,D(pt),D(40));wallbase(0.);idle(t);sf.mark_dirty();f=f_(t)
    label('Inner wall',50,37,f(.4,2.5),BY,20,-150,up=14,size=38);label('Outer wall',60,15,f(.8,2.5),BY,50,170,up=9,size=38);label('Moat',40,-15,f(1.2,2.5),PA,-40,150,size=38)
    k=ss(2.0,2.4,t);c.rectangle(W/2-390,385,780,220);c.set_source_rgba(*INK,.78*k*(1-ss(4.9,5.2,t)));c.fill();font('Grenze Bold',150);text('1,000 years',W/2,520,GO,k*(1-ss(4.9,5.2,t)),'c');font('Alegreya Sans Bold',44);text('never taken by storm',W/2,575,PA,ss(2.8,3.2,t)*(1-ss(4.9,5.2,t)),'c');hud(t,0)
def person(x,z,h):
    p,q=P(x,z),P(x,z,h)
    if p and q: s=p[1]-q[1];c.set_line_cap(cr.LINE_CAP_ROUND);c.move_to(p[0],p[1]-s*.1);c.line_to(p[0],p[1]-s*.66);c.set_source_rgba(.58,.14,.13,1);c.set_line_width(s*.36);c.stroke();c.arc(p[0],p[1]-s*.88,s*.15,0,7);c.set_source_rgba(.86,.70,.56,1);c.fill()
def dim(a,x0,z0,x1,z1,txt):
    p,q=P(x0,z0,1),P(x1,z1,1)
    if a<=0 or not p or not q: return
    q=(p[0]+(q[0]-p[0])*a,p[1]+(q[1]-p[1])*a);l=math.dist(p,q)+1e-6;nx,ny=-(q[1]-p[1])/l*20,(q[0]-p[0])/l*20
    for w,cl in((13,INK),(6,GO)):
        c.set_line_cap(cr.LINE_CAP_ROUND);c.move_to(*p);c.line_to(*q)
        for r in(p,q): c.move_to(r[0]-nx,r[1]-ny);c.line_to(r[0]+nx,r[1]+ny)
        c.set_source_rgba(*cl,1);c.set_line_width(w);c.stroke()
    font('Grenze Bold',88);w=width(txt);mx,my=max(60,(p[0]+q[0])/2-w-60),(p[1]+q[1])/2-30;c.rectangle(mx-18,my-70,w+36,92);c.set_source_rgba(*INK,.85*a);c.fill();text(txt,mx,my,GO,a)
def offer(a1,a2,a3):
    """card: the gun-maker's first and second customer"""
    if a1<=0: return
    x0,y0=64,390;c.rectangle(x0,y0,W-128,250);c.set_source_rgba(*INK,.88*a1);c.fill();c.rectangle(x0,y0,7,250);c.set_source_rgba(*GO,a1);c.fill()
    def col_(cx,sd,top,nm,a,ok):
        if a<=0: return
        c.save();c.translate(cx,y0+112);z=.7+.3*a;c.scale(z,z);badge(0,0,sd,52);c.restore();font('Alegreya Sans Bold',36);text(top,cx,y0+44,PA,a,'c');font('Grenze SemiBold',46);text(nm,cx,y0+214,BY if sd else OT,a,'c')
    col_(300,1,'1st offer','The emperor',a1,0);col_(780,0,'2nd offer','The sultan',a3,1)
    if a2>0:
        c.set_line_cap(cr.LINE_CAP_ROUND)
        for w,cl in((24,INK),(13,(.93,.30,.26))):
            c.move_to(300-58,y0+112-48);c.line_to(300-58+116*a2,y0+112-48+96*a2);c.set_source_rgba(*cl,1);c.set_line_width(w);c.stroke()
    if a3>0:
        c.move_to(420,y0+112);c.line_to(420+230*a3,y0+112);c.set_source_rgba(*GO,a3);c.set_line_width(8);c.stroke()
        if a3>.95: c.move_to(672,y0+112);c.line_to(640,y0+92);c.line_to(640,y0+132);c.close_path();c.set_source_rgba(*GO,1);c.fill()
def scene_K(t):
    """0-3.2 the cannon, 3.2-6.6 first offer, 6.6-9 hit, 9-14.6 patch and repeat"""
    x,z,d,yw,pt=keys([(0,-92,-60,92,1.02,24),(3.1,-92,-58,86,.86,24),(3.6,-92,-44,112,.74,26),(6.4,-90,-42,116,.62,27),(7.6,-58,-26,225,.44,27),(9.4,-34,2,120,.20,30),(14.6,-32,6,104,-.05,29)],t);E_.cam(x,z,d,yw,D(pt),D(40))
    q=t-6.9;q2=t-12.35;b=ss(7.05,7.8,t);night=ss(9.6,10.4,t)*(1-ss(11.6,12.2,t))+ss(13.2,13.9,t);pk=ss(10.1,11.7,t)*(1-ss(12.5,12.7,t))+ss(13.6,14.6,t)*.9
    wallbase(b);idle(t);grade_night(min(1,night));sf.mark_dirty()
    stockade(pk)
    if t<9.4: cannon(SX,SZ,.82,26,math.exp(-max(0,q)*4)*(q>0));[person(SX+dx,SZ+dz,h) for dx,dz,h in((-17,-13,6.2),(16,-10,6.0),(-22,-4,6.1))] if 0 else None
    shot(q);shot(q2,k=1.);fires(t,min(1,night)*.9)
    f=f_(t);A=.82;co,si=math.cos(A),math.sin(A);e=lambda u,v:(SX+(u*co-v*si)*26,SZ+(u*si+v*co)*26)
    if t<3.4: dim(ss(.9,1.9,t)*(1-ss(3.0,3.3,t)),*e(-.62,.56),*e(.86,.56),'8 metres')
    offer(f(3.35,6.75),ss(4.7,5.1,t)*f(3.3,6.75),ss(5.3,5.8,t)*f(3.3,6.75))
    if t>9: label('Timber, earth, barrels',-46,13,f(10.7,12.4),BY,40,-150,up=6,size=38,dot=False);label('Patched again',-46,13,f(14.0,16),BY,40,-150,up=6,size=38,dot=False)
    if 9.2<t: # sun / moon marker
        k=min(1,night);X,Y=W-110,470;c.arc(X,Y,44,0,7);c.set_source_rgba(1-.12*k,.82+.06*k,.40+.55*k,ss(9.2,9.6,t));c.fill()
        if k>.05: c.arc(X+20*1,Y-10,38,0,7);c.set_source_rgba(.10,.14,.24,k);c.fill()
    hud(t,ss(.4,.9,t) if t>1e9 else 1)
# ---------- night assault
def initnight():
    G=M.initwall.G;r=np.random.default_rng(77);W3=[]
    for nm,i,x,z,q,w in G:
        if nm in('ot','of'): u=r.random();wv=1 if u<.36 else 2 if u<.70 else 0;near=abs(x+28)<210;W3.append((i,nm,x,z,q,w,wv if near else 0,r.random(),r.random()))
    J=[]
    for k in range(560):
        x=-28+((k%28)-13.5)*5.2+r.normal(0,.5);z=-150-(k//28)*6.2+r.normal(0,.5);J.append((E_.addag(float(x),float(z),2,1),x,z,r.random(),r.random(),r.random()))
    for k in range(7): x=-28+(k-3)*22;J.append((E_.addag(float(x),-146.,1,2),x,-146.,.1+.1*k,r.random(),r.random()))
    initnight.W=W3;initnight.J=J
def scene_N(t):
    """0-3 waiting, 3-5.6 wave one, 5.8-8.6 wave two, 9-16 Janissaries, 16.4 dawn, 21-25 the city"""
    x,z,d,yw,pt=keys([(0,-20,-90,330,-.34,30),(3,-24,-44,300,-.18,34),(8.6,-28,-26,250,.02,34),(9.6,-28,-112,235,.10,33),(12.2,-28,-22,225,.14,34),(16.4,-28,40,215,.02,36),(20.8,-20,48,225,-.08,36),(23,-20,120,330,-.05,40),(25,-10,170,390,.02,42)],t)
    E_.cam(x,z,d,yw,D(pt),D(40));wallbase(1.)
    fall=ss(12.4,16.2,t)
    for nm,i,x0,z0,q,w in M.initwall.G:
        if nm in('dw','dp','df'):
            hit=(abs(x0+28)<120) and (q<(.92 if nm!='df' else .6));st=1 if hit and fall>.15+q*.85 else 0;run=0
            if nm=='df' and fall>.5: st=4 if t>14 else 0
            if not hit and fall>.7: st=4 if q<fall*.9 else 0
            E_.agst(i,st,0.,0.);E_.movag(i,float(x0+.35*math.sin(t*5+q*40)*(st==0)),float(z0))
    def go(i,x0,z0,q,w,u,inn,vz,st=0):
        tx=-28+(x0+28)*.24 if inn else -28+(x0+28)*.8;tz=(2+w*20) if inn else -28-w*24;zz=z0+(tz-z0)*u;k=ss(-90,-14,zz);E_.movag(i,float(x0+(tx-x0)*k+.35*math.sin(t*5+q*40)),float(zz));E_.agst(i,st,0.,float(vz))
    for i,nm,x0,z0,q,w,wv,dq,e in initnight.W:
        u=0;st=0;vz=0;late=ss(12.6,15.6,t-q*1.2)
        if wv:
            a=3.0 if wv==1 else 5.8;tt=t-a-q*.5;up=ss(0,1.25,tt);dn=ss(1.55,2.7,tt);dead=dq<.24 and nm=='ot'
            if dead: u=up*(.72+.28*e);st=1 if up>=1 or tt>1.2+e*.3 else 0;late=0
            else: u=up*(1-dn);vz=30*(0<up<1)-30*(0<dn<1)
        if late>0 and st==0 and wv: u=max(u,late);vz=30 if late<1 else 0
        push=0
        go(i,x0,z0,q,w+(e*2.6*ss(14.4,18,t) if late>=1 and dq>.5 else 0),u,abs(x0+28)<150,vz,st)
    for i,x0,z0,q,w,e in initnight.J:
        a=ss(9.0,12.2,t);zf=-z0*0;z1=z0+82*a;b=ss(12.0,14.2,t-q*.9);tx=-28+(x0+28)*.36;tz=6+w*44+e*30*ss(14.5,18,t);k=b;X=x0+(tx-x0)*k;Z=z1+(tz-z1)*k
        E_.movag(i,float(X+.25*math.sin(t*5+q*40)),float(Z));E_.agst(i,0 if t>7.8 else 4,0.,30. if (0<a<1 or 0<b<1) else 0.)
    E_.agents(t,1.)
    dawn=ss(16.2,18.6,t);grade_night(1-dawn,dawn*.9);sf.mark_dirty()
    if t<9 : 
        for a in(4.15,6.95): smoke(-28,4,4,t-a,16,0,-.3,.8,.35,70,int(a*10))
    fires(t,1-dawn)
    # captured flags on the wall
    if t>14.2:
        for k,(X,Z,up) in enumerate(((72,37,14),(-56,35,21),(0,35,21),(28,37,14),(-84,37,14))):
            g=ss(14.4+k*.45,14.9+k*.45,t);p,q=P(X,Z,up),P(X,Z,up+13*g)
            if g>0 and p and q:
                s=abs(p[1]-q[1])*.62;c.move_to(*p);c.line_to(*q);c.set_source_rgba(.2,.15,.12,1);c.set_line_width(max(3,s*.09));c.stroke();wv=math.sin(t*7+k)*s*.10
                c.move_to(*q);c.curve_to(q[0]+s*.4,q[1]-wv,q[0]+s*.8,q[1]+wv,q[0]+s*1.3,q[1]);c.line_to(q[0]+s*1.3,q[1]+s*.72);c.curve_to(q[0]+s*.8,q[1]+s*.72+wv,q[0]+s*.4,q[1]+s*.72-wv,q[0],q[1]+s*.72);c.close_path();c.set_source_rgba(.80,.15,.15,1);c.fill();c.arc(q[0]+s*.62,q[1]+s*.36,s*.19,0,7);c.set_source_rgba(.97,.95,.92,1);c.fill();c.arc(q[0]+s*.69,q[1]+s*.36,s*.15,0,7);c.set_source_rgba(.80,.15,.15,1);c.fill()
    if t>20.4:
        for k,(X,Z) in enumerate(((-62,96),(-18,132),(34,92),(66,150),(-52,176),(12,205),(-95,140))):
            sf.flush();h=E_.hgt(float(X),float(Z))
            for j in range(26):
                r=np.random.default_rng(k*97+j);u=(r.random()+t*.16)%1;a=ss(20.4+k*.15,21.4+k*.15,t)
                E_.puff(float(X+u*24+r.normal(0,3)),float(h+3+u*46),float(Z+u*22),float(5+17*u),float((.95 if u<.10 else .62)*a*(1-u)*min(1,u*14)),*((255,150,60) if u<.10 else (52,46,46)))
            sf.mark_dirty()
    f=f_(t)
    label('First wave',-28,-20,f(3.5,4.98),OT,120,-330,size=42,dot=False);label('Second wave',-28,-20,f(6.0,7.8),OT,120,-330,size=42,dot=False)
    if f(4.9,5.9)>0 or f(7.7,8.9)>0:
        a=max(f(4.9,5.9),f(7.7,8.9));font('Grenze Bold',120);w=width('Thrown back');c.rectangle(W/2-w/2-34,400,w+68,140);c.set_source_rgba(*INK,.8*a);c.fill();text('Thrown back',W/2,505,BY,a,'c')
    label('Janissaries',-28,-92 if t<12 else -60,f(9.3,12.0),JA,90,-240,sub="the sultan's best",dot=False)
    gx,gz=6+26*ss(13.2,15.6,t),27;label('Giustiniani',gx,gz,f(12.1,16.2),BY,60,-130,sub='wounded, carried off' if t>13.1 else "the defenders' commander",up=2)
    if 16.6<t<21.0:
        k=ss(16.9,17.4,t);fl=ss(18.8,20.2,t);p=P(-28,40,14)
        if p: X=p[0]+40;Y=p[1]-190+130*fl;c.save();c.translate(X,Y);c.rotate(.9*fl);crown(0,0,58,k*(1-.55*fl));c.restore()
        label('Constantine XI',-28,40,f(17.2,21.0),BY,-190,-215,sub='the last emperor',up=14,dot=False)
    hud(t,1)
def scene_V(t):
    """three guns, one wall"""
    x,z,d,yw,pt=keys([(0,-60,-40,285,.40,25),(5.4,-34,-10,205,.14,28)],t);E_.cam(x,z,d,yw,D(pt),D(40));wallbase(ss(.75,1.3,t)*.5+ss(1.9,2.6,t)*.5);idle(t);grade_night(0,1.);sf.mark_dirty()
    for x0,z0,a,hx in((SX-36,SZ-4,.62,-40),(SX+4,SZ-10,.82,-28),(SX+44,SZ-6,1.05,-14)):
        t0=.5+(x0-SX+36)*.0145;q=t-t0;q3=t-t0-2.7;cannon(x0,z0,a,24,math.exp(-max(0,q if q3<0 else q3)*4)*(q>0));shot(q,x0,z0,hx,.8);shot(q3,x0,z0,hx,.7)
    font('Grenze Bold',120);a=ss(2.9,3.3,t);text('No guarantee',W/2,500,GO,a,'c');hud(t,0)
# ---------- the city map
def scene_C(t):
    x,z,d,yw,pt=keys([(0,-5.6,-1.6,10.5,.55,40),(4.4,-4.4,-2.0,13.0,.20,50),(5.0,-4.0,-2.2,13.0,.15,51),(7.6,-2.9,-2.9,11.0,-.06,56)],t);E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();sf.mark_dirty();camp();chain()
    for X,Z,i in sorted(FLEET,key=lambda q:-q[1]): ship(X,Z,2.6,.26,0,1,t+i)
    for X,Z,i in sorted(DEF,key=lambda q:-q[1]): ship(X,Z,-.45,.20,1,.9,t+i)
    f=f_(t)
    for i in range(5):   # columns marching in from the west
        Q=[(-10.5,-3.6+i*1.35),(-8.2,-3.0+i*1.1),(ROMANOS[0]-1.35,ROMANOS[1]-2.0+i*.85)];path(cv(Q,14),ss(.2+i*.12,2.2+i*.12,t),(.88,.30,.26),9,f(.1,4.7))
    count('50,000 or more','Ottoman troops, estimates vary',64,400,f(1.6,4.8),OT);count('about 8,000','defenders inside',64,400,f(4.75,9),BY)
    label('Constantinople',*g(28.957,41.013),f(.6,9),BY,40,-150 if t<4.6 else -120,dot=False)
    if t>4.6:
        for i in range(0,len(LANDWALL),2):
            p=P(*LANDWALL[i],.05);a=ss(4.8+i*.008,5.1+i*.008,t)
            if p: c.arc(*p,8,0,7);c.set_source_rgba(*INK,a);c.fill();c.arc(*p,5.5,0,7);c.set_source_rgba(*BY,a);c.fill()
    hud(t,1)
def scene_H(t):
    """0-2 harbour, 2-5.4 chain, 5.4-8 route, 8-13 over the hill, 13-16.4 launch, 16.4-21.4 thin wall, 23-28 finale"""
    x,z,d,yw,pt=keys([(0,1.1,-2.3,7.8,-.62,33),(2.0,.3,-2.5,5.4,-.60,36),(5.0,-.2,-2.5,4.3,-.42,40),(6.6,-.3,-1.5,8.4,-.06,50),(8.0,-.4,-1.25,7.4,-.10,46),(12.8,-1.0,-1.1,5.6,-.16,42),(16.2,-1.7,-1.35,5.6,.05,43),(18.4,-3.0,-2.75,13.2,.0,58),(21.4,-3.0,-2.75,12.6,.05,58),(22.9,-3.0,-2.75,12.6,.05,58),(23.,-.7,-1.5,6.2,-.30,38),(28,-1.6,-1.8,9.5,.10,46)],t)
    E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();sf.mark_dirty()
    if t>17: camp()
    chain();adv=ss(0,2.2,t)
    for X,Z,i in sorted(FLEET,key=lambda q:-q[1]):
        k=adv if t<5.4 else 1-ss(5.4,7.,t);tx,tz=CHAIN[1][0]+.55+.34*(i%4),CHAIN[1][1]-.62+.29*(i//4)-.05*(i%4)
        ship(X+(tx-X)*k,Z+(tz-Z)*k,3.0 if k>.2 else 2.6,.26,0,1 if t<8 else 0,t+i)
    for X,Z,i in sorted(DEF,key=lambda q:-q[1]): ship(X,Z,-.45,.20,1,.9,t+i)
    f=f_(t)
    if t>7.4:
        Q=[P(X,Z,.004) for X,Z in OVER]
        if all(Q):
            for w,cl in((26,(.36,.27,.17)),(18,(.62,.48,.31))): c.move_to(*Q[0]);[c.line_to(*p) for p in Q[1:]];c.set_source_rgba(*cl,.85*ss(7.4,8.4,t));c.set_line_width(w);c.set_line_join(cr.LINE_JOIN_ROUND);c.stroke()
        L=[];v=(t-7.7)*.165 if t<22 else .62+(t-23)*.10
        for i in range(22):
            u=v-i*.066
            if 0<u<1: p,h=overship(u,i,14);L.append((p[1],p[0],h,True,i))
            elif u>=1: k=min(1,(u-1)*2.5);L.append((OVER[-1][1]-.24-.13*(i%3)*k-.05*(i//12)*k,OVER[-1][0]-.05-.25*((i//3)%4)*k+.05*(i%3),-2.5,False,i))
        for Z,X,h,ld,i in sorted(L,reverse=True): ship(X,Z,h,.27,0,1,t+i,ld)
    path(OVER,ss(5.7,7.4,t),OT,11,f(5.5,8.4),True)
    if .8<t<5.4:  # blocked marker
        p=P(*CHAIN[1]);a=ss(1.7,2.0,t)*(1-ss(5.0,5.4,t));s=52*(1+.05*math.sin(t*6))
        if p and a>0:
            for w,cl in((30,INK),(16,(.93,.30,.26))):
                c.set_line_cap(cr.LINE_CAP_ROUND)
                for sx in(-1,1): c.move_to(p[0]+sx*s*.7+0,p[1]-s*.7-150);c.line_to(p[0]-sx*s*.7,p[1]+s*.7-150)
                c.set_source_rgba(*cl,a);c.set_line_width(w);c.stroke()
    label('The harbour',*g(28.9655,41.0245),f(.2,2.6),PA,-60,-170,size=40,sub='the Golden Horn');label('The chain',*CHAIN[0],f(2.3,5.3),GO,60,110,size=46)
    label('Galata',*g(28.9745,41.0262),f(6.6,12.6),PA,90,-40,sub='Genoese town',size=36,dot=False);label('The chain',*CHAIN[2],f(6.2,8.6),GO,120,-10,size=36)
    label('About 70 ships',*OVER[24],f(9.4,12.9),OT,-60,-240,size=44,dot=False,sub='on greased logs')
    label('Inside the harbour',OVER[-1][0]-.3,OVER[-1][1]-.3,f(14.0,16.6),OT,-40,-260,size=42,dot=False);label('The chain',*CHAIN[1],f(14.6,16.4) if 0 else 0,GO,70,-90,size=36)
    if 16.4<t<22.9:
        a=f(16.6,22.9)
        for k,(n,m) in enumerate(((72,12),(50,20),(26,32))):
            A=LANDWALL[min(len(LANDWALL)-1,n+10)];B=SEAWALL[-1-m*2] if len(SEAWALL)>m*2 else SEAWALL[-1];L_=math.dist(A,B);mid=((A[0]+B[0])/2+.05*L_,(A[1]+B[1])/2-.16*L_);path(cv([A,mid,B],14),ss(17.6+k*.3,18.9+k*.3,t),BY,10,a)
        for i in range(0,len(LANDWALL),2):
            p=P(*LANDWALL[i],.05);gone=i%4==2 and t>18.4+i*.008
            if p and not gone: c.arc(*p,8,0,7);c.set_source_rgba(*INK,a);c.fill();c.arc(*p,5.5,0,7);c.set_source_rgba(*BY,a);c.fill()
        J=SEAWALL[len(SEAWALL)//2+8:]
        for i in range(0,len(J),3):
            p=P(*J[i],.05);b=a*ss(18.8+i*.01,19.2+i*.01,t)
            if p and b>0: c.arc(*p,8,0,7);c.set_source_rgba(*INK,b);c.fill();c.arc(*p,5.5,0,7);c.set_source_rgba(*BY,b);c.fill()
        label('Harbour wall',*g(28.957,41.0262),f(17.4,22.9),BY,70,-190,size=40,sub='needs guards too');label('Land wall',*LANDWALL[34],f(19.4,22.9),BY,70,60,size=40,sub='grows thinner')
    hud(t,0 if t<23 else 0)
def scene_Z(t):
    c.rectangle(0,0,W,H);c.set_source_rgba(*INK,1);c.fill();a=ss(0,.25,t);q=np.random.default_rng(5)
    for i in range(120):   # embers
        u,v,w=q.random(3);y=(v*2000-t*(60+160*w))%2000-40;x=(u*W+30*math.sin(t*.9+i))%W;c.arc(x,y,1.5+3.5*w,0,7);c.set_source_rgba(1,.62,.26,(.10+.35*w)*a*(.7+.3*math.sin(t*5+i)));c.fill()
    zz=1+.035*t/4;c.save();c.translate(540,780);c.scale(zz,zz);c.translate(-540,-780);k=1+.012*math.sin(t*2)
    badge(425,570,0,84*k);badge(655,570,1,84*k)
    font('Grenze Bold',132);text('Constantinople',540,830,PA,a,'c');font('Alegreya Sans Medium',50);text('One wall. One chain. One very young sultan.',540,915,PA,a,'c')
    font('Alegreya Sans Bold',46);text('NEXT BATTLE?',540,1070,GO,ss(.5,.9,t),'c')
    for i,(n,y) in enumerate((('Vienna','1683'),('Waterloo','1815'),('Cannae','216 BC'))):
        r=ss(.8+i*.25,1.1+i*.25,t);yy=1100+i*98;c.rectangle(190,yy,700,82);c.set_source_rgba(.12,.16,.23,r);c.fill();c.rectangle(190,yy,7,82);c.set_source_rgba(*GO,r);c.fill();font('Grenze SemiBold',52);text(n,226,yy+58,PA,r);font('Grenze Medium',52);text(y,860,yy+58,GO,r,'r')
    c.restore();lib.subs(VT[1],VT[0],1530,56,64)
SCN=dict(W=scene_W,L=scene_L,K=scene_K,N=scene_N,V=scene_V,C=scene_C,H=scene_H,R=scene_R,M=scene_M,Z=scene_Z)
def setup(s):
    if s in'WLKNV': load_scene('wall');wallbase.b=None;initnight() if s=='N' else None
    if s in'CH': load_scene('city')
    if s in'RM': load('reg',RS,1.6,.05,.04,90,HAZE);E_.setstone(0,0,0);E_.clearag()
def frame(vt):
    r,t=at(vt);sg=next((s for s in TS if s['a']<=vt<s['b']),TS[-1]);VT[:]=[vt,sg]
    if frame.r is not r: setup(r['sc']);frame.r=r
    SCN[r['sc']](t);k=0
    if r is not RUNS[0]: k=1-ss(r['a'],r['a']+.26,vt)
    if r is not RUNS[-1]: k=max(k,ss(r['b']-.18,r['b'],vt))
    if k>0: sf.flush();E_.white(k*.9,11,16,24);sf.mark_dirty()
    sf.flush();assert c.status()==0,('cairo stopped drawing',t,c.status())
frame.r=None
if __name__=='__main__':
    if sys.argv[1]=='still':
        for a in sorted(float(x) for x in sys.argv[2:]): frame(a);cv2.imwrite(f'stills2/{a:06.2f}.jpg',fb[:,:,:3],[1,90])
    else:
        a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -threads 2 {out}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): frame(i/FPS);p.stdin.write(fb.tobytes())
        p.stdin.close();assert p.wait()==0
