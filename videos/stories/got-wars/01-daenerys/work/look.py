"""Look test: four stills of our own map with the route. look.py [1 2 3 4]"""
import numpy as np,ctypes as ct,cv2,cairocffi as cr,sys,math
from geo import *
from worlds import closed
W,H=1080,1920
E_=ct.CDLL('./eng.so');F=ct.c_float
E_.hgt.restype=F;E_.hgt.argtypes=[F,F]
E_.world.argtypes=[ct.c_void_p,ct.c_int,F,F,ct.c_void_p,ct.c_int,ct.c_void_p,F,F,F,F,F,F]
E_.cam.argtypes=[F]*6;E_.proj.argtypes=[F,F,F,ct.c_void_p];E_.addag.argtypes=[F,F,ct.c_int,ct.c_int];E_.setph.argtypes=[F]
E_.agents.argtypes=[F,F];E_.setfb.argtypes=[ct.c_void_p];E_.puff.argtypes=[F]*8;E_.tint.argtypes=[F]*9
fb=np.zeros((H,W,4),np.uint8);E_.setfb(fb.ctypes.data)
sf=cr.ImageSurface.create_for_data(fb,cr.FORMAT_RGB24,W,H,W*4);c=cr.Context(sf)
D=math.radians;SW=1100.
HER=(1.,.56,.30);FOE=(.62,.74,.90);ICE=(.66,.90,1.);GO=(.95,.80,.50);PA=(.97,.96,.93);INK=(.045,.065,.095)
def P(x,z,up=0):
    o=(F*3)();return (o[0],o[1]) if E_.proj(x,max(0,E_.hgt(x,z))+up,z,o) else None
def font(f,s):
    b=f.endswith(' Bold');f=f[:-5] if b else f
    c.select_font_face(f,cr.FONT_SLANT_NORMAL,cr.FONT_WEIGHT_BOLD if b else cr.FONT_WEIGHT_NORMAL);c.set_font_size(s)
def width(s): return c.text_extents(s)[4]
def text(s,x,y,col,a=1,al='l'):
    w=width(s);x-=w if al=='r' else w/2 if al=='c' else 0;c.move_to(x,y);c.set_source_rgba(*col,a);c.show_text(s);c.new_path();return w
def grad(y0,y1,a0,a1):
    g=cr.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,*INK,a0);g.add_color_stop_rgba(1,*INK,a1);c.set_source(g);c.rectangle(0,min(y0,y1),W,abs(y1-y0));c.fill()
def label(name,p,col=PA,dx=60,dy=-90,sub=None,size=42):
    q=P(*p)
    if not q: return
    X,Y=q;font('Grenze SemiBold',size);w=width(name)
    if sub: font('Alegreya Sans Medium',32);w=max(w,width(sub))
    bw=w+38;bh=58 if not sub else 98;ex=X+dx;ey=Y+dy;bx=min(max(ex if dx>=0 else ex-bw,30),W-30-bw);by=ey-bh/2
    for lw,cl,a in((6,INK,.75),(2.5,col,1)): c.move_to(X,Y);c.line_to(min(max(ex,bx),bx+bw),ey);c.set_line_width(lw);c.set_source_rgba(*cl,a);c.stroke()
    for r,cl in((10,INK),(6.5,col)): c.arc(X,Y,r,0,7);c.set_source_rgba(*cl,1);c.fill()
    c.rectangle(bx,by,bw,bh);c.set_source_rgba(*INK,.88);c.fill();c.rectangle(bx if dx>=0 else bx+bw-6,by,6,bh);c.set_source_rgba(*col,1);c.fill()
    font('Grenze SemiBold',size);text(name,bx+20,by+42,PA)
    if sub: font('Alegreya Sans Medium',32);text(sub,bx+20,by+82,col)
def curve(Q,m=30):
    Q=np.array([Q[0]]+list(Q)+[Q[-1]],float);o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,m,endpoint=False):
            a,b,k,d=Q[i-1:i+3];o.append(.5*((2*b)+(-a+k)*t+(2*a-5*b+4*k-d)*t*t+(-a+3*b-3*k+d)*t**3))
    o.append(Q[-2]);return np.array(o)
def route(pts,col=HER,w=9,mode='land',head=True,u=1.,a=1.,lift=60,mid=()):
    """land = solid line, sea = dashes, air = raised arc of dots with a shadow on the ground"""
    n=len(pts);k=max(2,int(n*u));G=[P(x,z) for x,z in pts[:k]]
    q=[P(x,z,lift*math.sin(math.pi*i/(n-1))) for i,(x,z) in enumerate(pts[:k])] if mode=='air' else G
    c.set_line_join(cr.LINE_JOIN_ROUND);c.set_line_cap(cr.LINE_CAP_ROUND)
    def st(q,ww,cl,al,d=None):
        c.set_dash(d or []);on=False
        for p in q:   # points behind the camera break the line
            if p is None: on=False;continue
            (c.line_to if on else c.move_to)(*p);on=True
        c.set_line_width(ww);c.set_source_rgba(*cl,al);c.stroke();c.set_dash([])
    d={'land':None,'sea':[w*1.8,w*2.2],'air':[.1,w*2.0]}[mode]
    if mode=='air': st(G,w*.9,INK,.38)
    st(q,w+7,INK,.62*a,d);st(q,w,col,a,d)
    q=[p for p in q if p]
    if len(q)<2: return
    L=[0]
    for i in range(1,len(q)): L.append(L[-1]+math.dist(q[i],q[i-1]))
    for f in ([1.] if head else [])+list(mid):   # arrow heads: at the end, or part-way along the line
        i=min(range(len(L)),key=lambda j:abs(L[j]-f*L[-1]));X,Y=q[i];b=next((p for p in reversed(q[:i]) if math.dist(p,q[i])>16),q[0]);t=math.atan2(Y-b[1],X-b[0])
        for g,cl,al in((5,INK,.65),(0,col,a)):
            s=w*2.3+g;c.move_to(X+math.cos(t)*s,Y+math.sin(t)*s)
            for z in(2.35,math.pi,-2.35): r=s*(.35 if z==math.pi else 1);c.line_to(X+math.cos(t+z)*r,Y+math.sin(t+z)*r)
            c.close_path();c.set_source_rgba(*cl,al);c.fill()
def dragon(x,y,r,col,a=1,ang=0,lost=False):
    """our own flying shape seen from above: two scalloped wings, long tail"""
    if r<.5: return        # a zero scale locks cairo for the rest of the run
    c.save();c.translate(x,y);c.rotate(ang);c.scale(r,r)
    R=[(0,-1.12),(.10,-1.0),(.12,-.86),(.06,-.72),(.09,-.40),(.34,-.52),(.62,-.74),(.95,-.70),(1.42,-.30),(1.10,-.30),(1.02,.02),(.80,-.14),(.62,.18),(.44,.0),(.26,.22),(.12,.16),(.09,.46),(.045,.86)]
    c.move_to(0,-1.12);[c.line_to(*p) for p in R];c.line_to(.14,1.08);c.line_to(0,1.32);c.line_to(-.14,1.08);[c.line_to(-p[0],p[1]) for p in R[::-1]];c.close_path()
    c.set_line_join(cr.LINE_JOIN_ROUND);c.set_source_rgba(*INK,.9*a);c.set_line_width(.15);c.stroke_preserve()
    if lost: c.set_source_rgba(.20,.24,.30,a);c.fill_preserve();c.set_source_rgba(.50,.56,.64,a);c.set_line_width(.06);c.stroke()
    else: c.set_source_rgba(*col,a);c.fill()
    c.restore()
def flame(x,y,r,col=HER):
    """her mark in this series: a plain single flame on a round shield (not the show's sigil)"""
    c.arc(x,y,r,0,7);c.set_source_rgba(*INK,1);c.fill();c.arc(x,y,r*.93,0,7);c.set_source_rgba(.30,.10,.07,1);c.fill()
    for k,cl in((1,col),(.52,(1.,.86,.55))):
        s=r*.66*k;y0=y+r*.50;q=curve([(x,y0-2.15*s),(x+.30*s,y0-1.35*s),(x+.82*s,y0-.80*s),(x+.62*s,y0-.12*s),(x,y0+.06*s),(x-.62*s,y0-.12*s),(x-.80*s,y0-.78*s),(x-.38*s,y0-1.18*s),(x,y0-2.15*s)],10)
        c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.close_path();c.set_source_rgba(*cl,1);c.fill()
def ship(p,s,col=HER,flip=1):
    X,Y=P(*p)
    def poly(q,cl,o=0):
        c.move_to(X+q[0][0]*s*flip,Y+q[0][1]*s);[c.line_to(X+u*s*flip,Y+v*s) for u,v in q[1:]];c.close_path();c.set_source_rgba(*INK,.9);c.set_line_width(5);c.set_line_join(cr.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgba(*cl,1);c.fill()
    poly([(-1,-.1),(1,-.1),(.72,.34),(-.72,.34)],(.46,.31,.20));poly([(-.62,-.24),(.62,-.24),(.46,-1.25),(-.46,-1.25)],PA);poly([(-.55,-.62),(.55,-.62),(.51,-.92),(-.51,-.92)],col)
def town(p,s,col=(.80,.74,.64),n=5,seed=1):
    X,Y=P(*p);r=np.random.default_rng(seed)
    for i in range(n):
        x=X+(i-(n-1)/2)*s*.62;h=s*(.8+.9*r.random())*(1.35 if i==n//2 else 1);w=s*.5
        c.rectangle(x-w/2-2,Y-h-2,w+4,h+4);c.set_source_rgba(*INK,.9);c.fill();c.rectangle(x-w/2,Y-h,w,h);c.set_source_rgba(*col,1);c.fill();c.rectangle(x+w*.08,Y-h,w*.42,h);c.set_source_rgba(0,0,0,.24);c.fill()
        c.move_to(x-w*.66,Y-h);c.line_to(x,Y-h-w*.8);c.line_to(x+w*.66,Y-h);c.close_path();c.set_source_rgba(col[0]*.62,col[1]*.42,col[2]*.36,1);c.fill()
def fire(p,s,seed=3,smoke=True):
    r=np.random.default_rng(seed);sf.flush()
    if smoke:
        for i in range(26): u=r.random();E_.puff(p[0]+r.normal(0,s*.4)+u*s*1.5,6+u*s*3.2,p[1]+r.normal(0,s*.3),s*(.7+1.3*u),.34*(1-u*.8),58,52,52)
    for i in range(34): u=r.random();E_.puff(p[0]+r.normal(0,s*.55),2+u*s*1.1,p[1]+r.normal(0,s*.4),s*(.55-.32*u),.60*(1-u*.5),255,120+90*u,40+60*u)
    sf.mark_dirty()
def tally(dr,items):
    """running count of what she has: dragons left, then armies"""
    x=64
    for i in range(3): dragon(x+36+i*80,268,27,HER,1,0,lost=i>=dr)
    x+=3*80+10
    for t in items:
        font('Alegreya Sans Bold',36);w=width(t)+34;c.rectangle(x,242,w,54);c.set_source_rgba(*INK,.85);c.fill();c.rectangle(x,242,5,54);c.set_source_rgba(*HER,1);c.fill();text(t,x+20,281,PA);x+=w+14
def veil():
    grad(0,330,.94,.58);grad(330,450,.58,0);grad(1070,1290,0,.92);c.rectangle(0,1290,W,260);c.set_source_rgba(*INK,.92);c.fill();grad(1550,1920,.92,.5)
def hud(when,ttl,lines,hi=(),tl=None,hook=False,note='Unofficial. Our own map, not to scale.'):
    flame(104,158,44);font('Grenze Bold',88);text('Daenerys',168,188,PA);w=width('Daenerys');font('Grenze Medium',60);text('Her road',168+w+24,188,GO)
    if tl: tally(*tl)
    if not hook: font('Alegreya Sans Bold',38);text(when,64,1246,GO);font('Grenze SemiBold',84);text(ttl,64,1330,PA)
    y,s,st=(1270,96,100) if hook else (1412,58,66)
    font('Alegreya Sans Bold',s);sp=width(' a')-width('a')
    for l in lines:
        x=64
        for q in l.split():
            cl=GO if q.strip('.,?!') in hi else PA;c.move_to(x+2,y+3);c.set_source_rgba(*INK,.8);c.show_text(q);c.new_path();x+=text(q,x,y,cl)+sp
        y+=st
    font('Alegreya Sans Medium',31);text(note,64,1570 if hook else 1556 if len(lines)<3 else 1606,(.72,.77,.83))
def view(x,z,d,yaw,pitch): E_.cam(x,z,d,D(yaw),D(pitch),D(40));E_.terrain()
# --- the road (order from facts.md)
R1=curve([PENTOS,(-20,84),(90,104),VAES]);R2=curve([VAES,(250,60),LHAZAR]);R3=curve([LHAZAR,(276,-66),REDWASTE,(372,-150),QARTH])
R4=curve([QARTH,(388,-262),(300,-306),(196,-300),(120,-262),ASTAPOR]);R5=curve([ASTAPOR,(176,-196),YUNKAI]);R6=curve([YUNKAI,(172,-134),MEEREEN])
R7=curve([MEEREEN,(186,6),VAES]);R8=curve([VAES,(196,20),(158,-60),MEEREEN])
R9=curve([(128,-112),(112,-170),(108,-262),(40,-318),(-70,-300),(-140,-210),(-150,-70),DRAGONSTONE])
R10=curve([DRAGONSTONE,(-120,150),(-160,320),BEYOND]);R11=curve([DRAGONSTONE,(-110,90),(-150,190),WHITEHARBOR]);R12=curve([WHITEHARBOR,(-296,240),WINTERFELL])
R13=curve([WINTERFELL,(-250,190),(-140,150),DRAGONSTONE]);R14=curve([DRAGONSTONE,(-196,-24),KINGS]);RG=curve([DRAGONSTONE,(-230,-70),GOLDROAD])
def f1():
    view(18,-2,2450,0,63)
    fire(KINGS,34)
    for r,m in((R1,(.6,)),(R2,()),(R3,(.55,))): route(r,w=8,head=False,mid=m)
    route(R4,w=8,mode='sea',head=False,mid=(.45,));route(R5,w=8,head=False);route(R6,w=8,head=False,mid=(.6,));route(R9,w=8,mode='sea',head=False,mid=(.5,));route(R10,w=8,mode='air');route(R11,w=8,mode='sea',head=False);route(R12,w=8);route(R14,w=8,mode='air',lift=30,head=False)
    dragon(*[v+d for v,d in zip(P(*KINGS),(-96,-84))],56,HER,1,2.2)
    veil()
    label('Start',PENTOS,HER,40,-104);label('The throne',KINGS,GO,-50,128)
    hud('','',['Daenerys won the war,','but she never sat','on the throne. Why?'],('never','throne'),hook=True)
def f2():
    view(170,-104,1450,-3,57)
    route(R1,w=11,head=False,mid=(.55,));route(R2,w=11,head=False);route(R3,w=11,head=False,mid=(.72,))
    for p,s in((PENTOS,17),(VAES,15),(QARTH,20)): town(p,s,seed=int(p[0])%9)
    fire(LHAZAR,15)
    q=P(*LHAZAR)
    for i,(dx,dy,a) in enumerate(((-64,-64,-.5),(4,-104,0),(72,-66,.5))): dragon(q[0]+dx,q[1]+dy,30,HER,1,a)
    veil()
    label('Pentos',PENTOS,HER,30,112,sub='she starts here');label('Vaes Dothrak',VAES,PA,-60,-84);label('Red Waste',REDWASTE,PA,-120,30);label('Qarth',QARTH,HER,-70,74,sub='she turns back here')
    hud('Season 1 to 2','No army',['Across a red desert, she reaches','Qarth. Three dragons, no army.'],('Qarth','army'),tl=(3,['No army']))
def f3():
    E_.clearag();E_.seed(5);E_.setph(5.2);r=np.random.default_rng(2)
    def block(x,z,cols,rows,side,g=2.3):
        for i in range(cols):
            for j in range(rows): E_.addag(x+(i-cols/2)*g+r.normal(0,.18),z+(j-rows/2)*g*.95+r.normal(0,.18),side,2 if (j==0 and i%9==4) else 1)
    for k in range(4): block(192+k*25.5,-129-k*.5,9,12,0)
    for i in range(220): a=r.uniform(0,6.28);q=abs(r.normal(0,1));E_.addag(146+13*math.cos(a)*q**.5,-92+7*math.sin(a)*q**.5,1,1)
    view(182,-180,455,-4,52);E_.agents(0,1.)
    route(R4[-22:],w=12,mode='sea',head=False);route(R5,w=13,head=False,mid=(.55,));route(R6,w=13,head=False,mid=(.55,))
    town(ASTAPOR,30,(.86,.66,.48),7,3);town(YUNKAI,28,(.90,.80,.56),6,4);town(MEEREEN,34,(.84,.78,.68),8,5)
    fire(ASTAPOR,5.5,smoke=True)
    veil()
    label('Astapor',ASTAPOR,HER,-60,-66,sub='1. army freed');label('Yunkai',YUNKAI,HER,-70,-40,sub='2. falls');label('Meereen',MEEREEN,GO,-120,-40,sub='3. she rules here')
    hud('Season 3 to 4','Three cities, set free',['Next, Yunkai. Then Meereen.','Three slave cities, all freed.'],('Meereen','freed'),tl=(3,['8,000 Unsullied']))
def f4():
    view(-232,92,1680,4,52)
    sf.flush();E_.tint(-300,470,70,46,.5,150,214,250,.2);sf.mark_dirty()
    route(curve([(-40,-250),(-130,-190),(-146,-80),DRAGONSTONE]),w=11,mode='sea',head=False);route(R10,w=11,mode='air',lift=70)
    town(KINGS,20,(.84,.62,.46),7,2);town(WINTERFELL,19,(.62,.64,.68),6,6);town(DRAGONSTONE,13,(.42,.40,.44),4,8)
    ship((-150,-62),36,flip=-1);ship((-100,-112),30,flip=-1);ship((-150,-150),30,flip=-1)
    q=P(*BEYOND);dragon(q[0]+30,q[1]-4,44,ICE,1,-.4)
    veil()
    label('Beyond the Wall',BEYOND,ICE,110,-12,sub='one dragon lost');label('Winterfell',WINTERFELL,PA,-40,-70);label('Dragonstone',DRAGONSTONE,HER,70,-46,sub='she lands here');label("King's Landing",KINGS,GO,-70,-96,sub='the throne')
    hud('Season 7','The detour north',['No. Far north, the dead have Jon','Snow trapped. She flies to save','him, and loses a dragon.'],('dead','loses','dragon'),tl=(2,['Unsullied','Dothraki']))
h=np.ascontiguousarray(np.load('got_h.npy'));t=np.load('got_t.npy');d=np.load('det.npy')
E_.world(h.ctypes.data,h.shape[0],SW,1.7,t.ctypes.data,t.shape[0],d.ctypes.data,.55,.10,5200.,38,58,76)
if __name__=='__main__':
    for k in sys.argv[1:] or '1234':
        globals()['f'+k]();sf.flush();cv2.imwrite(f'stills/f{k}.png',fb[:,:,:3])
    cv2.imwrite('stills/sheet.jpg',np.hstack([cv2.resize(cv2.imread(f'stills/f{k}.png'),(540,960),interpolation=cv2.INTER_AREA) for k in '1234']))
