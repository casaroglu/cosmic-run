import numpy as np,ctypes as ct,cv2,cairocffi as cr,subprocess,sys,os,math
from worlds_geo import *
W,H,FPS=1080,1920,30
E_=ct.CDLL('./eng.so');F=ct.c_float
E_.hgt.restype=F;E_.hgt.argtypes=[F,F]
E_.world.argtypes=[ct.c_void_p,ct.c_int,F,F,ct.c_void_p,ct.c_int,ct.c_void_p,F,F,F,F,F,F]
E_.cam.argtypes=[F]*6;E_.proj.argtypes=[F,F,F,ct.c_void_p];E_.addag.argtypes=[F,F,ct.c_int,ct.c_int];E_.setph.argtypes=[F];E_.movag.argtypes=[ct.c_int,F,F]
E_.agents.argtypes=[F,F];E_.simto.argtypes=[F];E_.snow.argtypes=[F,ct.c_int,F,F,F,F];E_.setfb.argtypes=[ct.c_void_p];E_.white.argtypes=[F]*4;E_.puff.argtypes=[F]*8
fb=np.zeros((H,W,4),np.uint8);E_.setfb(fb.ctypes.data)
sf=cr.ImageSurface.create_for_data(memoryview(fb).cast('B') if False else bytearray(1) if False else fb,cr.FORMAT_RGB24,W,H,W*4);c=cr.Context(sf)
def ss(a,b,x):
    x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def P(x,z,up=0):
    o=(F*3)();ok=E_.proj(x,E_.hgt(x,z)+up,z,o);return (o[0],o[1]) if ok else None
YK=(.52,.76,.98);LN=(1.,.52,.48);GO=(.95,.80,.50);PA=(.97,.96,.93);INK=(.045,.065,.095)
def font(f,s,b=False):
    if f.endswith(' Bold'): f=f[:-5];b=True
    c.select_font_face(f,cr.FONT_SLANT_NORMAL,cr.FONT_WEIGHT_BOLD if b else cr.FONT_WEIGHT_NORMAL);c.set_font_size(s)
def width(s): return c.text_extents(s)[4]
def text(s,x,y,col,a=1,al='l'):
    w=width(s);x-=w if al=='r' else w/2 if al=='c' else 0;c.move_to(x,y);c.set_source_rgba(*col,a);c.show_text(s);c.new_path();return w
def wrap(s,mw):
    o=[];l=''
    for w in s.split():
        if width((l+' '+w).strip())>mw: o.append(l);l=w
        else: l=(l+' '+w).strip()
    return o+[l]
def grad(y0,y1,a0,a1):
    g=cr.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,*INK,a0);g.add_color_stop_rgba(1,*INK,a1);c.set_source(g);c.rectangle(0,min(y0,y1),W,abs(y1-y0));c.fill()
def label(name,x,z,a,col=PA,dx=60,dy=-90,up=0,sub=None,dot=True,size=40):
    p=P(x,z,up)
    if not p or a<=.01: return
    X,Y=p;font('Grenze SemiBold',size);w=width(name);
    if sub: font('Alegreya Sans Medium',30);w=max(w,width(sub))
    bw=w+36;bh=(56 if not sub else 92)*size/40
    ex=X+dx;ey=Y+dy;bx=ex if dx>=0 else ex-bw;bx=min(max(bx,44),W-44-bw);by=ey-bh/2
    c.set_line_width(3);c.set_source_rgba(*INK,.75*a);c.move_to(X,Y);c.line_to(X+dx*a,Y+dy*a);c.set_line_width(6);c.stroke_preserve();c.set_source_rgba(*col,a);c.set_line_width(2.5);c.stroke()
    if dot: c.arc(X,Y,9,0,7);c.set_source_rgba(*INK,a);c.fill();c.arc(X,Y,6,0,7);c.set_source_rgba(*col,a);c.fill()
    c.rectangle(bx,by,bw,bh);c.set_source_rgba(*INK,.86*a);c.fill();c.rectangle(bx if dx>=0 else bx+bw-5,by,5,bh);c.set_source_rgba(*col,a);c.fill()
    font('Grenze SemiBold',size);text(name,bx+20,by+40*size/40,PA,a)
    if sub: font('Alegreya Sans Medium',30);text(sub,bx+20,by+77*size/40,col,a)
def path(pts,u,col,w=9,a=1,dash=False):
    """draw the first u of a ground polyline with an arrow head"""
    q=[P(x,z) for x,z in pts];q=[p for p in q if p];d=[0]
    for i in range(1,len(q)): d.append(d[-1]+math.dist(q[i],q[i-1]))
    L=d[-1]*u;o=[q[0]]
    for i in range(1,len(q)):
        if d[i]<=L:o.append(q[i])
        else:
            k=(L-d[i-1])/max(1e-6,d[i]-d[i-1]);o.append((q[i-1][0]+(q[i][0]-q[i-1][0])*k,q[i-1][1]+(q[i][1]-q[i-1][1])*k));break
    if len(o)<2 or L<6: return
    c.set_line_join(cr.LINE_JOIN_ROUND);c.set_line_cap(cr.LINE_CAP_ROUND)
    b=next((p for p in reversed(o) if math.dist(p,o[-1])>14),o[0]);t=math.atan2(o[-1][1]-b[1],o[-1][0]-b[0]);X,Y=o[-1];s=w*2.3
    def head(g,cl,al):
        c.move_to(X+math.cos(t)*(s+g),Y+math.sin(t)*(s+g));c.line_to(X+math.cos(t+2.35)*(s+g),Y+math.sin(t+2.35)*(s+g));c.line_to(X+math.cos(t-2.35)*(s+g),Y+math.sin(t-2.35)*(s+g));c.close_path();c.set_source_rgba(*cl,al);c.fill()
    for ww,cl,al in((w+7,INK,.6*a),(w,col,a)):
        if dash: c.set_dash([w*2,w*1.9])
        c.move_to(*o[0]);[c.line_to(*p) for p in o[1:]];c.set_line_width(ww);c.set_source_rgba(*cl,al);c.stroke();c.set_dash([])
    head(5,INK,.6*a);head(0,col,a)
def shield(x,y,col,r):
    c.arc(x,y,r,0,7);c.set_source_rgba(*INK,1);c.fill()
    for i in range(5):
        a=-math.pi/2+i*2*math.pi/5;c.arc(x+math.cos(a)*r*.44,y+math.sin(a)*r*.44,r*.36,0,7);c.set_source_rgb(*col);c.fill()
    c.arc(x,y,r*.22,0,7);c.set_source_rgb(*GO);c.fill()
def hud(T,cap,armies=0,note=None):
    (grad(0,430,.92,0) if armies<=0 else (grad(0,330,.92,.92-.22*armies),grad(330,480,.92-.22*armies-.33*(1-armies)*0,0)));grad(1240,1500,0,.90);c.rectangle(0,1500,W,200);c.set_source_rgba(*INK,.90);c.fill();grad(1700,1920,.90,.62)
    font('Grenze Bold',92);text('Towton',64,196,PA);w=width('Towton');font('Grenze Medium',92);text('1461',64+w+22,196,GO)
    if armies>0:
        a=armies
        for sd,(nm,num,cl) in enumerate((('York','20–25 bin',YK),('Lancaster','~30 bin',LN))):
            x=64 if sd==0 else W-64;s=1 if sd==0 else -1
            shield(x+s*26,262,(.96,.96,.94) if sd==0 else (.80,.16,.18),24)
            font('Grenze SemiBold',44);text(nm,x+s*64,262,cl,a,'l' if sd==0 else 'r');font('Alegreya Sans Medium',34);text(num+' asker',x+s*64,300,PA,a,'l' if sd==0 else 'r')
    if cap:
        t0,t1,when,ttl,body=cap;a=ss(t0,t0+.28,T)*(1-ss(t1-.22,t1,T));dy=(1-ss(t0,t0+.4,T))*18
        font('Alegreya Sans Bold',36);text(when,64,1392+dy,GO,a)
        font('Grenze SemiBold',74);text(ttl,64,1470+dy,PA,a)
        font('Alegreya Sans Medium',47)
        for i,l in enumerate(wrap(body,900)): text(l,64,1540+dy+i*57,PA,a*.97)
    if note and note[0]>0: font('Alegreya Sans Medium',30);text(note[1],64,1672,(.72,.77,.83),note[0])
def load(n,S,slope,dm,da,fog,fc):
    h=np.load(n+'_h.npy');t=np.load(n+'_t.npy');d=np.load('det.npy');load.k=(h,t,d)
    h=np.ascontiguousarray(h);load.k=(h,t,d)
    E_.world(h.ctypes.data,h.shape[0],S,slope,t.ctypes.data,t.shape[0],d.ctypes.data,dm,da,fog,*fc)
def keys(K,t):
    if t<=K[0][0]: return K[0][1:]
    for a,b in zip(K,K[1:]):
        if t<b[0]:
            u=ss(a[0],b[0],t);return tuple(x+(y-x)*u for x,y in zip(a[1:],b[1:]))
    return K[-1][1:]
def capat(C,t):
    for k in C:
        if k[0]<=t<k[1]: return k
D=math.radians
# ---------- scene A: England
geo=lambda lo,la:((lo+1.5)*66.9,(la-53)*111.2)
LON,YRK,PON,NOT,CAM=geo(-.12,51.51),geo(-1.08,53.96),geo(-1.31,53.69),geo(-1.15,52.95),geo(.12,52.2)
MARCH=curve([LON,CAM,NOT,PON],30)
CA=[(0.,4.0,'Mart 1461','İki kral, tek taht','İngiltere tarihinin en kanlı savaşlarından biri yaklaşıyor.'),
    (4.,8.6,'Mart 1461','Edward kuzeye yürüyor','18 yaşındaki York kralı IV. Edward, Londra’dan ordusuyla yola çıktı.')]
def sceneA(t):
    x,z,d,yw,pt=keys([(0,-20,-20,1250,.10,70),(3.6,0,-15,1010,.03,64),(6.5,18,0,760,-.04,56),(8.6,12,82,300,-.06,50)],t)
    E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();u=ss(4.2,7.9,t);n=len(MARCH)
    hud_t=ss(0,.5,t)
    path(MARCH,u,YK,10,ss(4.1,4.4,t))
    hud(t,capat(CA,t))
    o=1-ss(4.5,5.0,t)
    label('Londra',*LON,ss(.5,.9,t)*o,YK,-70,70,sub='IV. Edward · York')
    label('York şehri',*YRK,ss(1.1,1.5,t),LN,70,-90,sub='VI. Henry · Lancaster')
    label('Pontefract',*PON,ss(7.0,7.4,t),PA,-60,60)
# ---------- scene B: Yorkshire
CB=[(0.2,4.6,'28 Mart 1461','Ferrybridge köprüsü','Lord Clifford yaklaşık 500 adamla York öncülerini nehirde bastırdı.'),
    (4.6,9.6,'28 Mart 1461','Yandan kuşatma','Fauconberg batıdan nehri geçti. Clifford kaçarken Dintingdale’de öldü.')]
FLANK=curve([(-2.6,-11.6),(-5.0,-10.2),(-6.3,-7.8),(-4.6,-5.4),(-1.9,-4.0),(-.2,-3)],20)
RETR=curve([(-.6,-9.3),(-.1,-5),(.3,0),(.1,2.9)],20)
YAD=curve([(-3.2,-12.2),(-1.6,-11),(-.75,-10.45)],10);LAD=curve([(-.1,5.2),(.3,0),(-.2,-6),(-.65,-9.5)],20)
def along(Q,u):
    i=min(max(u,0),1)*(len(Q)-1);k=min(int(i),len(Q)-2);p=Q[k]+(Q[k+1]-Q[k])*(i-k);return p
def initB():
    E_.clearag();E_.seed(3);E_.setph(.30);r=np.random.default_rng(1);G=[]
    for nm,n,s in(('van',70,0),('cl',60,1),('fau',90,0),('host',260,1),('main',220,0)):
        for i in range(n):
            o=r.normal(0,1,2);k=2 if i<(1 if n<100 else 3) else 1;G.append((nm,E_.addag(0,0,s,k),o,r.random()))
    initB.G=G
def sceneB(t):
    x,z,d,yw,pt=keys([(0,0,-2,62,.0,60),(1.8,-.5,-7,33,.05,52),(4.4,-1.0,-8.3,25,.10,48),(6.2,-3,-7,30,.02,52),(9.6,-.4,.8,27,-.05,50)],t)
    E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain()
    pu=1-.35*ss(3.0,4.2,t)*1;uC=ss(1.2,2.6,t);uR=ss(6.3,8.6,t);uF=ss(4.7,6.6,t);uP=ss(6.5,8.8,t)
    for nm,i,o,q in initB.G:
        if nm=='van': p=along(YAD,.96-.25*ss(2.7,4.0,t)-.05*q);s=.28
        elif nm=='cl': p=along(LAD,.62+.36*uC) if uR==0 else along(RETR,uR);s=.24
        elif nm=='fau': p=along(FLANK,uF-.10*q) if uP==0 else along(np.vstack([FLANK,RETR[int(len(RETR)*.62):]]),(len(FLANK)-1)/(len(FLANK)+len(RETR)-int(len(RETR)*.62)-1)+ (uP-.10*q*1)*(1-(len(FLANK)-1)/(len(FLANK)+len(RETR)-int(len(RETR)*.62)-1)));s=.22
        elif nm=='host': p=np.array((-.2,6.2));s=.75
        else: p=np.array((-3.0,-12.6));s=.7
        j=.03*math.sin(t*7+q*40);E_.movag(i,float(p[0]+o[0]*s+j),float(p[1]+o[1]*s*.7))
    E_.agents(t,1.)
    path(FLANK,uF,YK,8,ss(4.7,5,t)*(1-ss(8.6,9.2,t)),True);path(RETR,uR,LN,8,ss(6.3,6.6,t)*(1-ss(8.9,9.4,t)),True)
    E_.snow(t,900,7,.5,1.3,d)
    hud(t,capat(CB,t),0,(ss(5.2,5.5,t)*(1-ss(9.0,9.4,t)),'Kuşatma manevrasını tek kaynak anlatır: Edward Hall, 16. yy.'))
    label('York ordusu',-3.1,-12.8,ss(.8,1.2,t)*(1-ss(6.0,6.6,t)),YK,-70,-120,sub='Pontefract')
    label('Clifford',*[float(v) for v in(along(LAD,.62+.36*uC) if uR==0 else along(RETR,uR))],ss(1.3,1.7,t)*(1-ss(9.2,9.5,t)),LN,90,-60)
    label('Ferrybridge',-.7,-10,ss(2.2,2.6,t)*(1-ss(5.8,6.4,t)),PA,80,80)
    label('Fauconberg',*map(float,along(FLANK,uF)),ss(4.9,5.2,t)*(1-ss(6.5,6.9,t)),YK,-60,-80)
    label('Castleford',-6.3,-8.7,ss(5.0,5.4,t)*(1-ss(7.0,7.4,t)),PA,-30,95)
    label('Dintingdale',.1,2.9,ss(7.9,8.3,t),PA,-90,70);label('Towton',-.3,5.3,ss(7.4,7.8,t),LN,-80,-80,sub='Lancaster ordusu')
# ---------- scene C: battle
PZ='29 Mart 1461, Palmiye Pazarı'
CC=[(0.2,4.8,PZ,'Kar altında iki ordu','Lancaster kuzey sırtında bekliyor. Aralarında sığ bir vadi var.'),
    (4.8,8.8,PZ,'Eksik bir ordu','Norfolk Dükü ve birlikleri hâlâ yolda. York sayıca geride.'),
    (8.8,12.8,PZ,'Rüzgâr dönüyor','Güneyden esen tipi, karı Lancaster askerlerinin yüzüne savuruyor.'),
    (12.8,17.6,PZ,'İlk yaylım York’tan','Rüzgârı arkasına alan oklar her zamankinden uzağa düşüyor.'),
    (17.6,21.5,PZ,'Cevap kısa kalıyor','Kardan önünü göremeyen Lancaster’ın okları boşa gidiyor.'),
    (21.5,26.4,PZ,'Düşmanın oklarıyla','York okçuları yere saplanan okları toplayıp geri atıyor.'),
    (26.4,31.2,PZ,'Lancaster hücumda','Ok yağmuruna dayanamayan ordu platodan aşağı saldırıyor.'),
    (31.2,37.6,'Saatler sonra','York hattı eğiliyor','Kalabalık Lancaster safları York’u adım adım geri itiyor.'),
    (37.6,43.0,'Dönüm noktası','Norfolk geldi','Taze birlikler Londra yolundan Lancaster’ın sol kanadına vuruyor.'),
    (43.0,47.6,'Bozgun','Hat çözülüyor','Bozgun başladı. Kaçış yolu dik yamaçtan Cock Deresi’ne iniyor.'),
    (47.6,52.6,'Bozgun','Derede son','Kaçanların birçoğu buz gibi suda ya da kıyısında can verdi.'),
    (52.6,58.8,'Savaştan sonra','Taç Edward’ın','Haberciler 28.000 ölü yazdı; bugünkü tahminler çok daha düşük. VI. Henry İskoçya’ya kaçtı.')]
KC=[(0,0,20,2500,.12,58),(4.6,0,0,2060,.0,54),(6.4,150,-420,2750,-.08,54),(8.0,150,-420,2700,-.08,54),(9.8,20,-60,1900,-.0,48),(12.6,-20,-20,1500,.10,42),(15,-10,40,1650,.12,40),(17.6,0,60,1300,.06,42),(19.5,0,20,1350,-.06,42),(21.5,-20,-60,1000,-.10,44),(23.4,-10,-60,1050,-.04,44),(26.4,0,20,1700,.0,46),(29.5,-20,-20,1500,.14,40),(31.4,-40,-40,900,.2,40),(34,0,-70,1250,.1,48),(37.6,120,-120,1900,-.05,52),(40.6,300,-90,1750,-.28,46),(43,170,0,1500,-.34,46),(46,-130,130,1950,-.2,52),(48.6,-470,330,1350,-.35,46),(52.6,-480,380,1050,-.1,44),(59.5,-150,150,2700,.12,62)]
def compass(a):
    if a<=0: return
    X,Y=930,470;c.arc(X,Y,62,0,7);c.set_source_rgba(*INK,.8*a);c.fill();y,_=0,0
    t=compass.t;c.set_line_width(7);c.set_line_cap(cr.LINE_CAP_ROUND);c.set_source_rgba(*GO,a);b=4*math.sin(t*6);c.move_to(X,Y+36-b);c.line_to(X,Y-34-b);c.move_to(X-20,Y-14-b);c.line_to(X,Y-36-b);c.line_to(X+20,Y-14-b);c.stroke()
    font('Alegreya Sans Bold',34);w=width('rüzgâr');c.rectangle(X-w/2-14,Y+72,w+28,44);c.set_source_rgba(*INK,.8*a);c.fill();text('rüzgâr',X,Y+104,PA,a,'c')
def sceneC(t):
    k=keys(KC,t);E_.cam(k[0],k[1],k[2],k[3],D(k[4]),D(40));E_.simto(t);E_.terrain();E_.agents(t,1.);E_.arrows()
    if 28<t<45:
        r=np.random.default_rng(int(4))
        for i in range(26):
            x=r.uniform(-320,320);ph=(t*.6+r.random())%1;z=-60-70*ss(33,37.5,t)*(1-.5*abs(x)/330);E_.puff(x,E_.hgt(x,z)+6+ph*22,z+r.uniform(-14,14)+ph*30,26+30*ph,.26*(1-ph)*min(1,ph*5)*ss(29,30.5,t)*(1-ss(43,45,t)),225,230,236)
    g=ss(8.8,10.8,t)*(1-.55*ss(36,46,t))*(1-.7*ss(52,56,t));E_.snow(t,int(1500+3600*g),k[2]*(.10+.22*g),.55+.3*g,1.5,k[2])
    note=None
    if t<4.8: note=(ss(1.2,1.6,t)*(1-ss(4.3,4.7,t)),'Sayılar tahminîdir. Bir figür yaklaşık beş asker.')
    hud(t,capat(CC,t),ss(.4,.9,t)*(1-ss(52.2,52.8,t)),note)
    f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t))
    label('Lancaster',-190,235,f(1.0,5.2),LN,-40,-120,sub='Somerset Dükü',dot=False);label('York',-190,-235,f(1.6,5.2),YK,-60,130,sub='IV. Edward',dot=False)
    label('Towton köyü',330,1250,f(1.4,4.6),PA,30,-70,size=34)
    path(curve([(572,-800),(566,-640),(560,-470)],20),ss(5.6,7.6,t),YK,9,f(5.4,8.8),True)
    label('Norfolk',575,-640,f(5.8,8.8),YK,-90,-120,sub='henüz yolda')
    compass.t=t;compass(f(9.3,26.2))
    label('Kısa düşen oklar',90,-55,f(19.6,21.6),LN,50,150,dot=False);label('Toplanan oklar',90,-62,f(22.0,24.4),YK,50,150,dot=False)
    q=ss(38.0,42.0,t);nz=min(20,-545+max(0,t-37.6)*165);nx=575-ss(39.3,41.6,t)*180
    label('Norfolk',nx,nz,f(38.0,43.0),YK,40,-120,sub='sol kanada vuruyor',dot=False)
    fr=max(-1,0);
    path(curve([(250,40),(-50,150),(-330,240),(beckx(300)+20,300)],20),ss(43.6,46.4,t),LN,11,f(43.5,47.6),True)
    label('Cock Deresi',beckx(330),330,f(46.0,52.4),PA,-30,-150,size=38);label('Kanlı Çayır',-400,270,f(48.2,52.4),LN,60,130)
def initC(): E_.setph(7.5);E_.simreset()
SC={'A':(sceneA,8.6,None),'B':(sceneB,9.6,initB),'C':(sceneC,62.,initC)}
def frame(s,t):
    SC[s][0](t);d=SC[s][1];k=0
    if s!='A': k=max(k,1-ss(0,.45,t))
    if s!='C': k=max(k,ss(d-.45,d,t))
    if k>0: E_.white(k,206,214,224)
    if s=='C' and t>58.4:
        a=ss(58.4,59.0,t);c.rectangle(0,0,W,H);c.set_source_rgba(*INK,.985*a);c.fill();shield(540,740,(.96,.96,.94),64) if a>.5 else None
        font('Grenze Bold',150);text('Towton',540,960,PA,a,'c');font('Alegreya Sans Medium',50);text('İki ordu, bir kar fırtınası, tek taç.',540,1040,PA,a,'c')
        font('Alegreya Sans Bold',44);text('Sırada: Konstantinopolis, 1453',540,1150,GO,a*ss(59.3,59.8,t),'c')
    sf.flush()
def setup(s):
    fc=(196,204,214)
    if s=='A': load('eng',1000.,1.6,.6,.10,4200,(40,56,70))
    if s=='B': load('reg',70.,.9,.05,.10,110,fc)
    if s=='C': load('bat',5200.,.9,1.1,.09,5200,fc)
    if SC[s][2]: SC[s][2]()
if __name__=='__main__':
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:
            s,t=a.split(':');setup(s);frame(s,float(t));cv2.imwrite(f'st_{s}_{float(t):05.1f}.jpg',fb[:,:,:3])
    else:
        s,a,b,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4];setup(s)
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 19 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -threads 1 tmp_{out}.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(round(a*FPS),round(b*FPS)): frame(s,i/FPS);p.stdin.write(cv2.cvtColor(fb,cv2.COLOR_BGRA2RGB).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(f'tmp_{out}.mp4',f'{out}.mp4')
