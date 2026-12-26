"""Episode 1: Daenerys, her road. Every picture is a pure function of the video time.
film.py still t1 t2 ...   |   film.py F0 F1 out.mp4   (frames F0..F1-1)"""
import numpy as np,math,sys,subprocess,cv2,os
from scipy.interpolate import PchipInterpolator
import look as K
from look import E_,c,sf,fb,F,P,INK,PA,GO,HER,FOE,ICE,font,width,text,grad,curve,W,H,D,cr
from geo import *
import timeline as T
from timeline import S as SG,BY,WD,TOTAL,w,at
FPS=30
E_.setag.argtypes=[__import__('ctypes').c_int]*3+[F]*2;E_.seed.argtypes=[__import__('ctypes').c_int]
def ss(a,b,x):
    x=min(1,max(0,(x-a)/(b-a+1e-9)));return x*x*(3-2*x)
def pop(t0,t): u=min(1,max(0,(t-t0)/.35));return 0 if u<=0 else 1+1.9*(u-1)**3+.9*(u-1)**2   # small overshoot
def vis(t,a,b,f=.25): return ss(a,a+f,t)*(1-ss(b-f,b,t))
A=lambda i:BY[i]['a']; B=lambda i:BY[i]['b']
# ---------------------------------------------------------------- the road
SEA_N=curve([DRAGONSTONE,(-112,90),(-150,190),WHITEHARBOR]); NLAND=curve([WHITEHARBOR,(-296,240),WINTERFELL])
R=[dict(n='pentos_vaes',p=K.R1,m='land',a=w('s03','rides')-.15,b=B('s03')-.1),
   dict(n='pyre',p=K.R2,m='land',a=A('s04')-.1,b=w('s04','walks')+.2),
   dict(n='qarth',p=K.R3,m='land',a=A('s05'),b=w('s05','Qarth')+.15),
   dict(n='astapor',p=K.R4,m='sea',a=A('s06')+.15,b=w('s07','Astapor')+.25),
   dict(n='yunkai',p=K.R5,m='land',a=A('s09')-.05,b=w('s09','Yunkai')+.25),
   dict(n='meereen',p=K.R6,m='land',a=w('s09','Yunkai')+.4,b=w('s09','Meereen')+.3),
   dict(n='flight',p=K.R7,m='air',a=w('s11','flees'),b=w('s11','horse')+.1),
   dict(n='return',p=K.R8,m='land',a=w('s12','riders')-.1,b=B('s12')+.25),
   dict(n='west',p=K.R9,m='sea',a=w('s13','sails')-.5,b=B('s13')-.15),
   dict(n='north',p=K.R10,m='air',a=w('s15','flies')-.3,b=w('s15','him')+.35),
   dict(n='sea_n',p=SEA_N,m='sea',a=A('s17')-.35,b=A('s17')+.45),
   dict(n='winterfell',p=NLAND,m='land',a=A('s17')+.4,b=w('s17','helps')+.1),
   dict(n='kings',p=K.R14,m='air',a=A('s19')-.1,b=w('s19','surrenders')+.1)]
for r in R: r['L']=len(r['p'])-1
DEATH=w('s20','kills');OVER=A('s22')
def ru(r,t): return ss(r['a'],r['b'],t)
def rpos(r,u,back=0.):
    k=max(0,u*r['L']-back);i=min(int(k),r['L']-1);x,z=r['p'][i]+(r['p'][i+1]-r['p'][i])*(k-i);return float(x),float(z),60*math.sin(math.pi*u)*(.5 if r['n']=='kings' else 1) if r['m']=='air' else 0
def her(t,back=0.):
    if A('s18')<=t<R[-1]['a']: u=1-.80*ss(A('s18')-.2,w('s18','sea')+.4,t);r=R[10];return rpos(r,u)
    cur=R[0]
    for r in R:
        if t>=r['a']: cur=r
    return rpos(cur,ru(cur,t),back)
# ---------------------------------------------------------------- camera: one unbroken flight
OV=(18,-2,2450,0,63)
CAM=[(0,-214,-16,640,-4,55),(1.2,-206,-10,820,-3,56),(w('s01','on'),*OV),
 (w('s02','Pentos'),-150,16,980,0,56),(B('s02')-.1,-140,16,900,0,55),(w('s03','rides'),-40,60,900,-2,55),(B('s03'),180,96,880,-4,54),
 (w('s04','walks'),216,14,560,-5,52),(B('s04')-.1,224,6,400,-6,50),(w('s05','desert'),296,-70,760,-3,53),(B('s05')-.2,366,-150,800,-2,53),
 (B('s06')-.2,300,-250,1000,0,55),(w('s07','Astapor')+.2,170,-224,560,-4,53),(B('s07')-.3,180,-216,350,-8,48),(w('s08','seller'),166,-216,320,-2,48),(B('s08')-.1,180,-214,340,-6,48),
 (w('s09','Yunkai')+.2,184,-178,480,-4,52),(B('s09'),178,-150,520,-5,52),(w('s10','first'),172,-184,560,-4,53),(B('s10')-.1,152,-112,430,-2,50),
 (w('s11','Rebels')+.5,150,-106,350,0,49),(w('s11','dragon')+.2,186,-10,840,-3,54),(B('s11')-.1,234,112,480,-6,51),(w('s12','chiefs'),236,118,410,-3,50),(B('s12')-.1,190,-10,760,-3,54),
 (w('s13','armies'),110,-190,900,0,54),(w('s13','west')+.1,-20,-206,1250,2,57),(B('s13')-.1,-172,-26,640,2,53),
 (B('s14')-.1,-202,-14,430,1,50),(w('s15','north')+.1,-250,210,1350,3,55),(w('s15','trapped'),-312,420,420,2,49),(w('s15','him'),-300,418,470,4,50),(B('s15')-.1,-290,404,400,3,49),
 (B('s16')-.1,-268,376,370,-4,49),(A('s17')+.25,-292,318,680,-1,52),(w('s17','helps',end=True)+.1,-316,262,430,2,50),(B('s17')-.1,-318,258,350,4,49),
 (w('s18','south',end=True)+.12,-222,142,860,0,54),(w('s18','sea')+.2,-132,66,430,-2,50),(B('s18')-.1,-128,62,350,-4,49),
 (w('s19','surrenders')+.25,-218,-28,430,0,50),(B('s19')-.1,-226,-24,270,2,48),(B('s20')-.1,-228,-22,225,3,47),(B('s21')-.1,-228,-22,270,-2,48),
 (B('s22')-.3,*OV),(w('s23','freed'),150,-196,640,-4,53),(w('s23','Astapor')+.1,150,-200,540,-4,52),((w('s23','Astapor')+w('s23','burned',end=True)+.55)/2,-32,-108,900,-1,55),(w('s23','burned',end=True)+.45,-214,-16,560,2,53),(B('s23')-.2,-222,-22,420,3,50),(w('s24','liberator')-.1,*OV),(TOTAL,OV[0]-34,OV[1]+3,OV[2]*.86,*OV[3:])]
_x=np.array([k[0] for k in CAM]);assert (np.diff(_x)>0).all(),[(CAM[i],CAM[i+1]) for i in np.nonzero(np.diff(_x)<=0)[0]]
_Y=np.array([k[1:] for k in CAM],float);_Y[:,2]=np.log(_Y[:,2]);_c=PchipInterpolator(_x,_Y)
_s=np.arange(0,TOTAL+1/120,1/120);_k=np.exp(-.5*(np.arange(-60,61)/17)**2);_k/=_k.sum();_q=_c(np.minimum(_s,TOTAL));_q=np.stack([np.convolve(np.pad(v,60,'edge'),_k,'valid') for v in _q.T],1)   # soft starts and stops
def CF(t): t=np.asarray(t,float);return np.stack([np.interp(t,_s,v) for v in _q.T],-1)
def cam(t):
    x,z,d,y,p=CF(min(max(t,0),TOTAL));d=math.exp(d)
    if cam.y is None:      # height of the look point: ground under the path, smoothed over about a second, same for both worlds (no bumps over hills or at the Wall)
        n0=world.n;world('got');n=int(TOTAL*30)+2;q=CF(np.arange(n)/30);g=np.array([E_.hgt(a,b) for a,b in q[:,:2]]);k=np.exp(-.5*(np.arange(-90,91)/24)**2);cam.y=np.convolve(np.pad(g,90,'edge'),k/k.sum(),'valid')
        if n0: world(n0)
    E_.camy(x,float(np.interp(t*30,np.arange(len(cam.y)),cam.y)),z,d,D(y),D(p),D(40));return d
cam.y=None;E_.camy.argtypes=[__import__('ctypes').c_float]*7
# ---------------------------------------------------------------- people on the ground (rebuilt every frame, no state)
rng=np.random.default_rng
def crowd(seed,n,sx,sz,ring=0):
    q=rng(seed);a=q.uniform(0,6.283,n);r=(ring+(1-ring)*q.random(n))**.5;return np.c_[np.cos(a)*r*sx,np.sin(a)*r*sz],q.random(n)
def ranks(cols,rows,g=2.3,seed=1):
    q=rng(seed);return np.array([((i-(cols-1)/2)*g,(j-(rows-1)/2)*g*.95) for i in range(cols) for j in range(rows)])+q.normal(0,.16,(cols*rows,2)),q.random(cols*rows)
def put(t,O,x,z,side,seed,move=0.,scale=1.,dead=None,flags=2,alive=None,fight=0.):
    o,q=O;E_.seed(seed);n=len(o)
    for i in range(n):
        if alive is not None and q[i]>alive: continue
        jx=.35*fight*math.sin(t*9+q[i]*50);jz=.35*fight*math.cos(t*8+q[i]*40)
        k=E_.addag(float(x+o[i,0]*scale+jx),float(z+o[i,1]*scale+jz),side,2 if i%max(1,n//flags)==n//flags//2 else 1)
        E_.setag(k,side,1 if dead is not None and q[i]<dead else 0,move*8,0.)
BLOCK=ranks(9,12);RIDE=crowd(4,46,7,4);SLAVES=crowd(8,90,7,5);MOB=crowd(11,190,15,9,.25);KHAL=crowd(5,200,17,11,.35);DEADR=crowd(6,420,24,15,.22);JONP=crowd(7,16,2.4,1.8)
DLINE=ranks(34,9,2.0,3);HLINE=ranks(16,7,2.2,4);GUARD=ranks(20,4,2.2,6)
def people(t,d):
    E_.clearag();E_.setph(max(3.0,d*.0112))
    if A('s03')<=t<A('s05')+.4:                                                # the horse lord's riders
        x,z,_=her(t,2);put(t,RIDE,x,z,1 if t<w('s04','funeral') else 3,21,1,max(1.5,2.3*d/700),alive=1 if t<w('s04','walks',1) else 1-.75*ss(w('s04','walks',1),B('s04'),t),flags=3)
    if w('s07','one')<=t<A('s10'):                                             # eight thousand, first not free, then hers
        free=t>w('s08','free')-.05
        g=ss(w('s07','eight')-.1,w('s07','slave')+.3,t);u=ss(A('s09')-.1,B('s09')-.2,t)
        for k in range(4):
            if g*4>k: x0,z0=190+(k%2)*27,-222+(k//2)*17+(1-min(1,g*4-k))*-4;x1,z1=176+(k%2)*27,-128+(k//2)*17;put(t,BLOCK,x0+(x1-x0)*u+14*math.sin(math.pi*u),z0+(z1-z0)*u,0 if free else 3,30+k,1 if 0<u<1 else 0,.95,flags=1)
    if A('s09')<=t<w('s11','flees')+1.2 and t>=w('s09','Three')-.2: put(t,SLAVES,152,-94,0,41,0,1,alive=ss(w('s09','Three')-.2,B('s09')-.2,t),flags=2)
    if A('s10')<=t<w('s11','flees')+1.2: put(t,BLOCK,178,-112,0,30,0,.9,flags=1)
    if A('s11')-.1<=t<w('s11','horse')+.3: k=ss(A('s11')-.1,w('s11','attack')+.4,t);put(t,MOB,146,-101,1,42,1,2.2-1.35*k,fight=k,flags=3)
    if w('s11','flees')<=t<B('s12')+.9:                                        # Dothraki
        k=ss(w('s11','horse')-.2,w('s11','capture')+.2,t);j=w('s12','riders');u=ru(R[7],t);x,z,_=rpos(R[7],max(0,u-.05));mine=t>j-.1;put(t,KHAL,x,z,0 if mine else 1,43,1 if u>0 else 0,(2.4-1.4*k)*(1+.5*ss(0,.3,u)),fight=.4,flags=5)
    if w('s15','far')<=t<B('s16')+.3:                                          # the dead around Jon
        k=ss(w('s15','dead')-.4,w('s15','trapped')+.3,t);b=ss(w('s16','break')+.35,B('s16')+.2,t);x0,z0=BEYOND
        put(t,DEADR,x0+(-262-x0)*b,z0+(362-z0)*b,2,51,1,(1.5-.6*k)*(1-.45*math.sin(math.pi*b)),flags=1,fight=1)
        if t<w('s15','loses'): put(t,JONP,x0,z0,4,52,0,1,flags=1)
    if A('s17')<=t<B('s17')+.9:                                                # Winterfell
        s0=w('s17','stop');k=ss(A('s17'),w('s17','helps')+.3,t);h=w('s17','half')
        put(t,DLINE,-322,286-10*k,2,53,1,1,dead=ss(s0,s0+.9,t),alive=1-ss(s0+1.0,s0+1.9,t),flags=1,fight=1)
        for q in(-1,1): put(t,HLINE,-322+q*20,259,0,54+q,0,1,dead=.5*ss(h-.1,h+.8,t),flags=1,fight=1-ss(s0,s0+.9,t))
        put(t,JONP,-322,257,4,57,0,1.4,flags=1)
    if A('s18')+1<=t<w('s19','burns')+.6: put(t,GUARD,-236,-25,1,58,0,1,flags=3,alive=1-ss(w('s19','burns'),w('s19','burns')+.5,t))
    E_.agents(t,1.)
# ---------------------------------------------------------------- fire, smoke, splashes
def fire(p,s,a,t,seed=3,ice=False,smoke=True):
    if a<=.01: return
    r=rng(seed);n=34
    if smoke:
        for i in range(22): ph=(t*.28+r.random())%1;E_.puff(p[0]+r.normal(0,s*.4)+ph*s*1.5,5+ph*s*3.2,p[1]+r.normal(0,s*.3),s*(.6+1.4*ph),.34*a*(1-ph)*min(1,ph*6),58,52,52)
    for i in range(n):
        ph=(t*(1.0+.5*r.random())+r.random())%1;x,z=p[0]+r.normal(0,s*.55),p[1]+r.normal(0,s*.4);g=.62*a*(1-ph)*min(1,ph*7)
        if ice: E_.puff(x,2+ph*s*1.2,z,s*(.6-.3*ph),g,170,225,255)
        else: E_.puff(x,2+ph*s*1.2,z,s*(.58-.34*ph),g,255,120+90*(1-ph),40+60*(1-ph))
def splash(p,s,t0,t,col=(205,232,245)):
    u=(t-t0)/1.1
    if not 0<u<1: return
    r=rng(9)
    for i in range(26): a=r.uniform(0,6.28);q=s*u**.5*(.4+.8*r.random());E_.puff(p[0]+math.cos(a)*q,1+s*1.6*math.sin(math.pi*u)*r.random(),p[1]+math.sin(a)*q,s*(.3+.3*u),.5*(1-u),*col)
def jet(p0,h0,p1,s,t,a,ice=False):
    """fire (or ice) from a dragon at height h0 down to a point"""
    if a<=.01: return
    for i in range(26):
        ph=(t*2.6+i/26)%1;x=p0[0]+(p1[0]-p0[0])*ph;z=p0[1]+(p1[1]-p0[1])*ph;y=h0*(1-ph)+2;col=(170,225,255) if ice else (255,190-70*ph,80-30*ph)
        E_.puff(x,y,z,s*(.25+.75*ph),.55*a*(1-.5*ph),*col)
BA,BK=w('s08','burns')-.15,w('s19','burns')-.1
def fires(t,d):
    f=[(LHAZAR,17,vis(t,w('s04','funeral')-.3,B('s05'),.5),1),(ASTAPOR,12,vis(t,BA+.2,B('s09'),.5),2),(ASTAPOR,16,vis(t,w('s23','fire')-.1,B('s23')+.8,.4),2),
       (VAES,15,vis(t,w('s12','burns')-.1,B('s12')+.4,.4),4),(KINGS,30 if t<2.6 else 26 if t>OVER else 15,max(1-ss(B('s01')-.1,B('s01')+.3,t),ss(BK,BK+.5,t)*(1-ss(B('s21')-.4,B('s21')+.3,t)),ss(w('s23','burned')-.15,w('s23','burned')+.3,t)),5)]
    if t<B('s01')+.4: f[4]=(KINGS,24+14*ss(1.0,w('s01','on'),t),f[4][2],5)
    for p,s,a,sd in f: fire(p,s,a,t,sd)
    jet((ASTAPOR[0]+12,ASTAPOR[1]+4),26,ASTAPOR,8,t,vis(t,BA,w('s08','seller',end=True)+.1,.15))
    jet((KINGS[0]+16,KINGS[1]+6),28,KINGS,9,t,vis(t,BK,B('s19'),.2))
    b=w('s16','break');g=(-262,392);jet((-262,412),24,g,8,t,vis(t,b-.35,b+.8,.15),True);fire(g,9,vis(t,b-.05,B('s16')+.2,.25),t,8,True,False)
    splash((BEYOND[0]+22,BEYOND[1]-10),13,FALL1+.75,t);splash(SEA2,11,FALL2+.75,t)
SEA2=(-108,70);FALL1=w('s15','loses')-.1;FALL2=w('s18','falls')-.35
# ---------------------------------------------------------------- symbols
def dragon(x,y,r,col,ang=0,flap=0.,a=1.):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(1-.20*(.5+.5*math.sin(flap)),1);K.dragon(0,0,r,col,a);c.restore()
def crown(x,y,r,a=1,melt=0.):
    c.save();c.translate(x,y+r*.62);c.scale(1+.35*melt,1-.78*melt);c.translate(0,-r*.62);col=tuple(g+(o-g)*melt for g,o in zip(GO,(1.,.45,.15)))
    def body():
        c.move_to(-r,r*.62);[c.line_to(px*r,py*r) for px,py in((-1.08,-.45),(-.5,.1),(0,-.78),(.5,.1),(1.08,-.45),(1,.62))];c.close_path()
    body();c.set_line_join(cr.LINE_JOIN_ROUND);c.set_source_rgba(*INK,a);c.set_line_width(r*.28);c.stroke_preserve();c.set_source_rgba(*col,a);c.fill()
    for px,py in((-1.08,-.52),(0,-.86),(1.08,-.52)): c.arc(px*r,py*r,r*.15,0,7);c.set_source_rgba(*col,a);c.fill()
    c.restore()
    if melt>0:
        for i,q in enumerate((-.7,-.15,.4,.85)): c.arc(x+q*r,y+r*.62+r*.5*max(0,melt-.15*i),r*.13*melt,0,7);c.set_source_rgba(*col,a);c.fill()
def alpha(a,fn):
    """draw a symbol that has no alpha of its own by scaling it in"""
    if a>.02: fn(a)
def flag(p,col,a,dx=0,s=1.):
    if a<=.02: return
    X,Y=P(*p);X+=dx;h=92*s*a
    for lw,cl in((9,INK),(4,(.80,.74,.62))): c.move_to(X,Y-8);c.line_to(X,Y-8-h);c.set_line_width(lw);c.set_source_rgba(*cl,1);c.stroke()
    v=5*math.sin(flag.t*4+X)*s;c.move_to(X+2,Y-8-h);c.line_to(X+58*s*a,Y-8-h+10*s+v);c.line_to(X+2,Y-8-h+38*s);c.close_path();c.set_source_rgba(*INK,1);c.set_line_width(6);c.stroke_preserve();c.set_source_rgba(*col,1);c.fill()
def lab(name,p,a,col=PA,dx=60,dy=-90,sub=None,size=42,up=0):
    if a<=.02: return
    q=P(*p,up)
    if not q: return
    X,Y=q;font('Grenze SemiBold',size);wd=width(name)
    if sub: font('Alegreya Sans Medium',32);wd=max(wd,width(sub))
    bw=wd+38;bh=58 if not sub else 98;ex=X+dx;ey=Y+dy;bx=min(max(ex if dx>=0 else ex-bw,30),W-30-bw);by=min(max(ey-bh/2,352),1186-bh);ey=by+bh/2;tx=min(max(ex,bx),bx+bw)
    for lw,cl,al in((6,INK,.75*a),(2.5,col,a)): c.move_to(X,Y);c.line_to(X+(tx-X)*a,Y+(ey-Y)*a);c.set_line_width(lw);c.set_source_rgba(*cl,al);c.stroke()
    for r,cl in((10,INK),(6.5,col)): c.arc(X,Y,r,0,7);c.set_source_rgba(*cl,a);c.fill()
    c.rectangle(bx,by,bw,bh);c.set_source_rgba(*INK,.88*a);c.fill();c.rectangle(bx if dx>=0 else bx+bw-6,by,6,bh);c.set_source_rgba(*col,a);c.fill()
    font('Grenze SemiBold',size);text(name,bx+20,by+42,PA,a)
    if sub: font('Alegreya Sans Medium',32);text(sub,bx+20,by+82,col,a)
def ship(x,z,s,col,a=1.,sink=0.):
    q=P(x,z)
    if not q or a<=.02: return
    X,Y=q;c.save();c.translate(X,Y+4*math.sin(flag.t*2.2+x));c.rotate(.05*math.sin(flag.t*1.7+z)+.9*sink);s*=a*(1-.6*sink)
    def poly(q,cl):
        c.move_to(q[0][0]*s,q[0][1]*s);[c.line_to(u*s,v*s) for u,v in q[1:]];c.close_path();c.set_source_rgba(*INK,.9);c.set_line_width(5);c.set_line_join(cr.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgba(*cl,1);c.fill()
    sail=PA if col is HER else (.26,.28,.34)
    poly([(-1,-.1),(1,-.1),(.72,.34),(-.72,.34)],(.46,.31,.20));poly([(-.62,-.24),(.62,-.24),(.46,-1.25),(-.46,-1.25)],sail);poly([(-.55,-.62),(.55,-.62),(.51,-.92),(-.51,-.92)],col);c.restore()
def pin(t,d): return 62*ss(1000,620,d)*(1-vis(t,w('s11','flees')-.2,w('s11','capture'),.4))*(1-vis(t,A('s18')-.2,A('s19')+.4,.3))   # close up, her mark floats above the town
def token(t,d):
    a=ss(B('s01')+.1,B('s01')+.5,t)*(1-ss(FALL1+.6,FALL1+1.2,t)*(1-ss(A('s17')-.4,A('s17')-.1,t)))*(1-ss(OVER-.2,OVER+.2,t))
    x,z,up=her(t);q=P(x,z,up*min(1,d/700))
    if a<=.02 or not q: return
    X,Y=q;k=ss(DEATH,DEATH+.7,t);r=(34+16*ss(A('s20')-.3,A('s20')+.3,t))*a*(1-.15*k);v=pin(t,d)
    if v>4: c.move_to(X,Y);c.line_to(X,Y-v);c.set_line_width(5);c.set_source_rgba(*PA,.9);c.stroke();Y-=v
    if t>=A('s20')-.2: X+=110*ss(A('s20')-.2,A('s20')+.4,t);Y-=0
    c.arc(X,Y-26,r*1.16,0,7);c.set_source_rgba(*PA,.9);c.fill();K.flame(X,Y-26,r,tuple(h+(.42-h)*k for h in HER))
    if k>0: c.arc(X,Y-26,r*.93,0,7);c.set_source_rgba(.10,.11,.14,.82*k);c.fill()
def jon(x,y,r,a):
    """Jon's mark in this series: a plain grey shield with a white bar (our own)"""
    if a<=.02: return
    r*=a;q=[(-.8,-.85),(.8,-.85),(.78,.1),(.45,.65),(0,1.),(-.45,.65),(-.78,.1)];c.move_to(x+q[0][0]*r,y+q[0][1]*r);[c.line_to(x+u*r,y+v*r) for u,v in q[1:]];c.close_path()
    c.set_line_join(cr.LINE_JOIN_ROUND);c.set_source_rgba(*INK,1);c.set_line_width(r*.3);c.stroke_preserve();c.set_source_rgba(.42,.50,.56,1);c.fill();c.rectangle(x-r*.62,y-r*.35,r*1.24,r*.3);c.set_source_rgba(*PA,1);c.fill()
# ---------------------------------------------------------------- roads, towns, dragons, labels
def roads(t,d):
    wd=min(13,max(8,8+(1300-d)/170));out=1-ss(B('s01')-.15,B('s01')+.3,t)
    for r in R:
        full=t<B('s01')+.35;u=1. if full else ru(r,t)
        if u<=.02: continue
        a=out if full else (1. if t<r['b']+.6 or t>=OVER else 1-.45*ss(r['b']+.6,r['b']+1.4,t))
        if a<=.02: continue
        mid=(.55,) if d>1500 and r['n'] in('pentos_vaes','qarth','astapor','west','meereen') else ()
        K.route(r['p'],w=wd,mode=r['m'],head=False,u=u,a=a,lift=(30 if r['n']=='kings' else 60)*min(1,d/700),mid=mid)
def towns(t,d):
    s=lambda k:max(10,min(62,k*2637/d*(1 if d>420 else 420/d)**.4))
    dark=ss(w('s10','first'),w('s10','back')+.2,t)*(1-ss(OVER-.3,OVER,t));g=lambda col:tuple(v*(1-.62*dark) for v in col)
    f=lambda a:ss(a,a+.3,t)
    L=[(PENTOS,5,(.88,.84,.76),5,2,1),(VAES,4,(.72,.60,.42),4,3,1),(QARTH,5.5,(.92,.86,.74),6,4,f(A('s05'))),(ASTAPOR,5,g((.86,.66,.48)),7,3,f(A('s06'))),(YUNKAI,4.6,g((.90,.80,.56)),6,4,f(A('s06'))),(MEEREEN,5.4,(.84,.78,.68),8,5,f(A('s06'))),
       (KINGS,5.4,(.84,.62,.46) if not BK+.6<t<OVER else (.38,.30,.27),9,2,1),(DRAGONSTONE,3.6,(.44,.42,.47),4,8,1),(WINTERFELL,4.8,(.62,.64,.68),6,6,1)]
    for p,k,col,n,sd,a in L:
        if a>.3 and P(*p): K.town(p,s(k)*a,col,n,sd)
    fl=lambda a:pop(a,t)*(1-ss(A('s13'),A('s13')+.5,t))
    G=(.45,.47,.52);z=min(1.,480/d)
    for p,on,off in((ASTAPOR,w('s08','free'),w('s10','first')+.1),(YUNKAI,w('s09','Yunkai')+.35,w('s10','two')+.25),(MEEREEN,w('s09','Meereen')+.4,1e9)):
        k=ss(off,off+.4,t);flag(p,tuple(h+(q-h)*k for h,q in zip(HER,G)),fl(on)*z,46*z)
    if t>w('s19','surrenders')-.2:
        for i,dx in enumerate((-60,0,60)): flag((KINGS[0],KINGS[1]+2),PA,pop(w('s19','surrenders')-.1+i*.12,t)*(1-ss(BK,BK+.4,t))*.8,dx)
def dragons(t,d):
    """three: 0 = the one that stays, 1 = falls past the Wall, 2 = falls at sea"""
    f=lambda i:t*7+i*2.1
    if t<B('s01')+.3:
        q=P(*KINGS);a=t*1.1;r=150-70*ss(1,B('s01'),t);dragon(q[0]+math.cos(a+2.6)*r*1.3,q[1]-150+math.sin(a+2.6)*r*.55+60*ss(1,B('s01'),t),(92-44*ss(.8,B('s01'),t))*(1-ss(B('s01')-.1,B('s01')+.3,t)*.98),HER,a+2.6+math.pi+.2,f(0));return
    hatch=w('s04','three')-.1
    if t<hatch or t>=OVER: return
    x,z,up=her(t);q=P(x,z,up*min(1,d/700));q=(q[0],q[1]-pin(t,d));size=26+4*ss(A('s07'),A('s09'),t)+12*ss(A('s11'),A('s13'),t)+16*vis(t,hatch,B('s04')+.2,.4)
    prev=her(t-.12);q0=P(prev[0],prev[1],prev[2]*min(1,d/700));q0=(q0[0],q0[1]-pin(t,d));mv=math.dist(q,q0);ang=math.atan2(q[1]-q0[1],q[0]-q0[0])+math.pi/2 if mv>3 else 0
    off=[(-86,-84),(0,-140),(86,-84)]
    for i in(0,1,2):
        a=pop(hatch+.14*i,t);X,Y=q[0]+off[i][0]+6*math.sin(t*2+i),q[1]+off[i][1]+7*math.sin(t*2.4+i*2);r=size*a;an=.25*(i-1)+ang*.8;col=HER;al=1
        if i==0:
            g=ss(w('s07','trades'),w('s07','trades')+.6,t)*(1-ss(B('s08')-.2,B('s08')+.3,t))             # handed over in Astapor
            if g>0: s=P(ASTAPOR[0]+12,ASTAPOR[1]+4,26);X+=(s[0]-X)*g;Y+=(s[1]-Y)*g;an=an*(1-g)-2.2*g;r=size*a*(1+.7*g)
            if A('s11')<=t<w('s12','riders'): r=size*1.15
            g=ss(BK-.6,BK-.1,t)*(1-ss(B('s19'),B('s19')+.5,t))+ss(w('s21','last'),w('s21','melts')-.3,t)*(1-ss(w('s21','lords')-.1,w('s21','choose')+.3,t))
            if g>0: s=P(KINGS[0]+16,KINGS[1]+6,28);X+=(s[0]-X)*g;Y+=(s[1]-Y)*g;an=an*(1-g)-2.2*g;r*=1+.6*g
            if A('s20')<=t: X-=230*ss(A('s20'),A('s20')+.4,t)*(1-ss(w('s21','Her'),w('s21','last')+.2,t));Y-=60*ss(A('s20'),A('s20')+.4,t)*(1-ss(w('s21','Her'),w('s21','last')+.2,t))
            g3=ss(w('s21','last'),w('s21','melts')-.25,t)*(1-ss(w('s21','lords')-.1,w('s21','lords')+.4,t))
            if g3>0: s=P(*KINGS);X+=(s[0]+250-X)*g3;Y+=(s[1]-470-Y)*g3;an=an*(1-g3)-2.0*g3   # above the crown, head towards it
            if t>DEATH: 
                if t>w('s21','lords'): u=ss(w('s21','lords'),B('s21')+.2,t);X+=700*u;Y-=160*u;an=1.4
        elif w('s11','flees')-.1<=t<w('s13','Now')+.2: r*=1-ss(w('s11','flees')-.1,w('s11','flees')+.3,t)*(1-ss(w('s13','Now'),w('s13','Now')+.2,t))   # only one carries her off
        if i==1 and t>=FALL1:
            s=P(BEYOND[0]+22,BEYOND[1]-10);g=ss(FALL1,FALL1+.8,t);X+=(s[0]-X)*g;Y+=(s[1]-Y)*g;an+=5*g;rise=w('s16','raise');k=ss(rise-.1,rise+.5,t);col=tuple(h+(e-h)*g for h,e in zip(HER,(.35,.40,.46)));col=tuple(h+(e-h)*k for h,e in zip(col,ICE))
            if t>rise: g2=ss(rise+.2,w('s16','break')-.1,t);v=P(-262,412,24*g2);X+=(v[0]-X)*g2;Y+=(v[1]-Y)*g2;an=5*(1-g2)+math.pi*g2;r=size*(1+.7*g2)
            al=1-ss(B('s16')-.1,B('s16')+.3,t)
        if i==2 and t>=FALL2: s=P(*SEA2);g=ss(FALL2,FALL2+.8,t);X+=(s[0]-X)*g;Y+=(s[1]-Y)*g;an+=5*g;r*=1-.35*g;col=tuple(h+(e-h)*g for h,e in zip(HER,(.35,.40,.46)));al=1-ss(FALL2+.75,FALL2+1.0,t)
        if A('s16')<=t<A('s17')-.4 and i!=1: al*=1-ss(A('s16')-.1,A('s16')+.2,t)
        if r>2 and al>.02: dragon(X,Y,r,col,an,f(i),al)
def ships(t,d):
    s=max(16,min(44,17000/d))
    if A('s06')<=t<w('s07','trades'):
        x,z,_=her(t);ship(x,z,s,HER,ss(A('s06'),A('s06')+.3,t)*(1-ss(w('s07','Astapor')+.2,w('s07','trades'),t)))
    if w('s13','ships')-.1<=t<A('s15'):
        r=R[8];u=ru(r,t);fade=1-ss(B('s14')-.3,B('s14'),t)
        for i in range(5): x,z,_=rpos(r,max(u,.02),i*6.5);n=pop(w('s13','ships')-.1+.07*i,t);ship(x+(-9 if i%2 else 7)*(i>0),z+(6 if i%2 else -6)*(i>0),s*(.95 if i==0 else .75),HER,n*fade)
    if A('s18')<=t<A('s19')+.3:
        x,z,_=her(t);amb=w('s18','ambushed');fade=1-ss(B('s18')-.1,A('s19')+.3,t)
        for i,(dx,dz) in enumerate(((0,-6),(-15,3),(14,6),(-5,14))): ship(x+dx,z+dz,s*.8,HER,ss(A('s18'),A('s18')+.4,t)*fade,ss(amb+.5+.3*i,amb+1.3+.3*i,t) if i in(1,2) else 0)
        for i,(dx,dz) in enumerate(((-34,-26),(-16,-34),(6,-36),(26,-28))): k=ss(amb-.3,amb+.5,t);ship(x+dx*(1.8-.8*k),z+dz*(1.8-.8*k),s*.85,(.62,.66,.74),k*fade)
def extras(t,d):
    ax=vis(t,B('s01')-.2,B('s02')+.1,.3)
    if ax>0 or t<B('s01'): q=P(*KINGS);crown(q[0],q[1]-62-70*(1-ss(.9,w('s01','on'),t)),40+18*(1-ss(.9,w('s01','on'),t)),max(ax,1 if t<B('s01')-.1 else 0))
    a=vis(t,w('s03','rides')-.2,B('s03')+.1)                                   # which way the throne lies
    if a>0:
        X,Y=64,560;c.rectangle(30,Y-46,262,92);c.set_source_rgba(*INK,.88*a);c.fill();c.move_to(48,Y);c.line_to(82,Y-24);c.line_to(82,Y+24);c.close_path();c.set_source_rgba(*GO,a);c.fill();crown(122,Y,20,a);font('Grenze SemiBold',42);text('Throne',158,Y+14,PA,a)
    if A('s14')-.1<=t<A('s15')+.3: a=vis(t,A('s14')-.1,A('s15')+.3);q=P(*KINGS);crown(q[0],q[1]-78+5*math.sin(t*5),44*(1+.06*math.sin(t*5)),a)
    if w('s15','Jon')-.2<=t<FALL1+.2: q=P(*BEYOND);jon(q[0],q[1]-52,34,pop(w('s15','Jon')-.2,t)*(1-ss(FALL1-.1,FALL1+.2,t)))
    if A('s17')+.6<=t<B('s17')+.3: q=P(-322,257);jon(q[0]-84,q[1]-26,24,pop(A('s17')+.8,t)*(1-ss(B('s17')-.1,B('s17')+.3,t)))
    if t>=A('s20')-.2 and t<OVER+.2:
        q=P(*KINGS);m=ss(w('s21','melts')-.1,w('s21','throne')+.5,t);fo=1-ss(w('s21','lords')+.2,w('s21','choose'),t);crown(q[0],q[1]-300,88*pop(A('s20')-.2,t),fo,m)
        b=ss(w('s21','melts')-.2,w('s21','melts'),t)*(1-ss(w('s21','lords')-.3,w('s21','lords'),t))
        if b>.01:                                                             # the breath that melts it
            x0,y0,x1,y1=q[0]+190,q[1]-430,q[0]+20,q[1]-325
            for i in range(26): u=(i/26+t*2.3)%1;z=u*b;c.arc(x0+(x1-x0)*z+9*math.sin(i*2.7+t*9)*u,y0+(y1-y0)*z+8*math.cos(i*1.9+t*8)*u,8+34*u,0,7);c.set_source_rgba(1,.80-.38*u,.38-.26*u,.42*b*(1-u*.55));c.fill()
        g=ss(w('s20','Jon')-.1,w('s20','saved')+.1,t);k=ss(DEATH-.15,DEATH+.05,t)*(1-ss(DEATH+.1,DEATH+.5,t));al=1-ss(w('s21','last'),w('s21','dragon')+.2,t);jon(q[0]-330*(1-g)-70+95*k,q[1]-70,54,al*ss(w('s20','Jon')-.1,w('s20','Jon')+.1,t))
        L=[(.86,.40,.34),(.40,.62,.86),(.52,.74,.44),(.84,.70,.36),(.68,.52,.82),(.44,.74,.72),(.78,.78,.80)]
        for i,cl in enumerate(L):
            n=pop(w('s21','lords')-.1+.08*i,t)*(1-ss(B('s21'),OVER+.2,t));an=-math.pi*(.02+.96*i/6)
            if n<=.03: continue
            X,Y=q[0]+math.cos(an)*330,q[1]-90+math.sin(an)*290;r=48*n
            if i==4: h=ss(w('s21','rules')-.1,w('s21','rules')+.2,t);c.arc(X,Y,r*(1+.45*h),0,7);c.set_source_rgba(*GO,.9*h);c.fill()
            c.arc(X,Y,r*1.12,0,7);c.set_source_rgba(*INK,1);c.fill();c.arc(X,Y,r,0,7);c.set_source_rgba(*cl,1);c.fill();c.arc(X,Y,r*.4,0,7);c.set_source_rgba(*PA,1);c.fill()
def labels(t):
    e=lambda i,x,o=0:w(i,x)+o
    lab('The throne',KINGS,vis(t,1.5,B('s02')-.1),GO,-60,110);lab('Pentos',PENTOS,vis(t,e('s02','Pentos',-.15),B('s03')-.5),HER,40,96,sub='she starts here')
    lab('Vaes Dothrak',VAES,vis(t,e('s03','wrong',-.2),e('s04','funeral')),PA,-60,-90);lab('Red Waste',REDWASTE,vis(t,e('s05','red',-.1),B('s05')-.4),PA,-120,50);lab('Qarth',QARTH,vis(t,e('s05','Qarth',-.1),A('s06')+.7),HER,-80,-120)
    lab('Astapor',ASTAPOR,vis(t,e('s07','Astapor',-.1),e('s09','Yunkai')),HER,-60,-90);lab('Yunkai',YUNKAI,vis(t,e('s09','Yunkai',-.1),e('s10','stays')),HER,-90,-60,sub='freed' if t<w('s10','two') else 'back to slavery');lab('Meereen',MEEREEN,vis(t,e('s09','Meereen',-.1),e('s11','flees',.3)),GO,-100,-70,sub='freed' if t<w('s10','stays') else 'she rules here')
    lab('Astapor',ASTAPOR,vis(t,e('s10','once',-.1),e('s10','stays')),FOE,-70,70,sub='freed' if t<w('s10','first') else 'back to slavery')
    lab('Vaes Dothrak',VAES,vis(t,e('s11','horse',-.1),e('s12','riders',.2)),PA,-90,-130,sub='Dothraki capital')
    lab('Dragonstone',DRAGONSTONE,vis(t,e('s13','Dragonstone',-.2),A('s15')+.2),HER,70,-130);lab("King's Landing",KINGS,vis(t,A('s14'),A('s15')+.2),GO,-60,120,sub='the throne')
    lab('Jon Snow',BEYOND,vis(t,e('s15','Jon',-.1),e('s15','loses',-.2)),PA,-90,-140);lab('The Wall',(-330,391),vis(t,e('s16','raise'),B('s16')+.1),ICE,-50,120)
    lab('Winterfell',WINTERFELL,vis(t,e('s17','Winterfell',-.1),B('s17')),PA,-110,90);lab('Dragonstone',DRAGONSTONE,vis(t,A('s18')+.85,e('s18','second',-.1)),PA,-120,40)
    lab("King's Landing",KINGS,vis(t,e('s19','capital',-.1),B('s19')),GO,-110,110,sub='white flags' if t<BK else 'burned anyway')
    lab('Astapor',ASTAPOR,vis(t,e('s23','freed',-.1),e('s23','burned')),HER,-70,96,sub='fire freed it');lab("King's Landing",KINGS,vis(t,e('s23','burned',-.1),B('s23')+.1),GO,-70,120,sub='fire destroyed it')
    for n,wd,x,cl in(('Liberator','liberator',64,HER),('Tyrant','tyrant',556,FOE)):
        a=pop(w('s24',wd)-.12,t)
        if a>.03: Y=1010;c.rectangle(x,Y,460*min(1,a),104);c.set_source_rgba(.10,.13,.19,.96);c.fill();c.rectangle(x,Y,10,104);c.set_source_rgba(*cl,1);c.fill();font('Grenze SemiBold',72);text(n+'?',x+40,Y+76,cl,min(1,a))
# ---------------------------------------------------------------- headline, captions, counter
def cards(sg,size,mw=930,mx=2):
    k=sg['id'],size
    if k in cards.m: return cards.m[k]
    font('Alegreya Sans Bold',size);sp=width(' a')-width('a');C=[];L=[[]];x=0
    for q in WD[sg['id']]:
        ww=width(q[0])
        if L[-1] and x+sp+ww>mw:
            if len(L)==mx: C.append(L);L=[[]]
            else: L.append([])
            x=0
        L[-1].append(q);x+=ww+(sp if x else 0)
        if q[0][-1] in '.?!' and not sg.get('hook') and sum(len(l) for l in L)>3: C.append(L);L=[[]];x=0
    if L[0]: C.append(L)
    o=[[x[0][0][1] if i else -9,1e9,x] for i,x in enumerate(C)]
    for i in range(len(o)-1): o[i][1]=o[i+1][0]
    cards.m[k]=o;return o
cards.m={}
def subs(sg,vt,y,size,step,mx=2):
    lt=vt-sg['va']
    for a,b,L in cards(sg,size,mx=mx):
        if not a-.02<=lt<b-.02: continue
        font('Alegreya Sans Bold',size);sp=width(' a')-width('a')
        for i,l in enumerate(L):
            x=64
            for q,t0,t1 in l:
                on=t0-.03<=lt<t1+.06;c.move_to(x+2,y+i*step+3);c.set_source_rgba(*INK,.8);c.show_text(q);c.new_path();x+=text(q,x,y+i*step,GO if on else PA,1 if lt>=t0-.03 else .62)+sp
        return
def tally(t):
    h=w('s04','three')-.1;a=ss(h-.1,h+.2,t)*(1-ss(DEATH+.2,DEATH+.8,t))
    if a<=.02: return
    n=3-(t>FALL1+.5)-(t>FALL2+.5);x=64
    for i in range(3):
        k=pop(h+.14*i,t);fl=[FALL2,FALL1][i-1]+.5 if i else 1e9;K.dragon(x+36+i*80,268,27*k*(1+.5*vis(t,fl-.3,fl+.6,.3)),HER,a,0,lost=i>=n)
    x+=250;half=t>w('s17','half')-.05
    I=[('No army',w('s05','no')-.1,w('s07','eight')-.1),('Unsullied: half' if half else '8,000 Unsullied',w('s07','eight')-.1,1e9),('Dothraki',w('s12','follow')-.1,1e9),('Ships',w('s13','ships')-.1,1e9)]
    for s,t0,t1 in I:
        if not t0<=t<t1: continue
        k=min(1,pop(t0,t));font('Alegreya Sans Bold',36);wd=width(s)+34;hot=max(vis(t,t0,t0+.9,.25),vis(t,w('s17','half')-.05,w('s17','half')+1,.25) if 'half' in s else 0)
        c.rectangle(x,242,wd,54);c.set_source_rgba(*(i+(h-i)*.55*hot for i,h in zip(INK,HER)),.88*a*k);c.fill();c.rectangle(x,242,5,54);c.set_source_rgba(*HER,a*k);c.fill();text(s,x+20,281,PA,a*k);x+=wd+14
def hud(t,sg):
    K.flame(104,158,44);font('Grenze Bold',88);text('Daenerys',168,188,PA);wd=width('Daenerys');font('Grenze Medium',60);text('Her road',168+wd+24,188,GO);tally(t)
    if sg.get('hook'): subs(sg,t,1270,96,100,mx=3)
    else:
        i=SG.index(sg);s0=SG[i-1].get('ttl')==sg['ttl'];a=(1 if s0 else ss(sg['a'],sg['a']+.22,t))*(1 if sg is SG[-1] else 1-ss(sg['b']-.14,sg['b'],t))
        font('Alegreya Sans Bold',38);text(sg['when'],64,1246,GO,a);font('Grenze SemiBold',84);text(sg['ttl'],64,1330,PA,a);subs(sg,t,1412,58,66)
    font('Alegreya Sans Medium',31);text('Unofficial. Our own map, not to scale.',64,1570 if sg.get('hook') else 1556,(.72,.77,.83))
# ---------------------------------------------------------------- frame
WLD={}
def world(name):
    if world.n==name: return
    if name not in WLD: WLD[name]=(np.ascontiguousarray(np.load(name+'_h.npy')),np.load(name+'_t.npy'),np.load('det.npy'))
    h,x,dd=WLD[name];E_.world(h.ctypes.data,h.shape[0],K.SW,1.7,x.ctypes.data,x.shape[0],dd.ctypes.data,.55,.10,5200.,38,58,76);world.n=name
world.n=None
def frame(t):
    sg=at(t);flag.t=t;world('gap' if w('s16','break')+.1<=t<OVER else 'got');d=cam(t);E_.terrain();people(t,d);fires(t,d);sf.mark_dirty()
    roads(t,d);towns(t,d);ships(t,d);token(t,d);extras(t,d);dragons(t,d);K.veil();labels(t);hud(t,sg);sf.flush();assert c.status()==0,('cairo stopped drawing',t,c.status())
if __name__=='__main__':
    if sys.argv[1]=='still':
        os.makedirs('stills',exist_ok=True)
        for v in sys.argv[2:]: frame(float(v));cv2.imwrite(f'stills/{float(v):06.2f}.jpg',fb[:,:,:3],[1,90])
    else:
        a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -threads 2 {out}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): frame(i/FPS);p.stdin.write(fb.tobytes())
        p.stdin.close();assert p.wait()==0
