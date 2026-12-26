import numpy as np,ctypes as ct,cv2,cairocffi as cr,subprocess,sys,os,math
from worlds_geo import *
W,H,FPS=1080,1920,30
E_=ct.CDLL('./eng.so');F=ct.c_float
E_.hgt.restype=F;E_.hgt.argtypes=[F,F]
E_.world.argtypes=[ct.c_void_p,ct.c_int,F,F,ct.c_void_p,ct.c_int,ct.c_void_p,F,F,F,F,F,F]
E_.cam.argtypes=[F]*6;E_.proj.argtypes=[F,F,F,ct.c_void_p];E_.addag.argtypes=[F,F,ct.c_int,ct.c_int];E_.setph.argtypes=[F];E_.movag.argtypes=[ct.c_int,F,F]
E_.agents.argtypes=[F,F];E_.simto.argtypes=[F];E_.snow.argtypes=[F,ct.c_int,F,F,F,F];E_.setfb.argtypes=[ct.c_void_p];E_.white.argtypes=[F]*4;E_.puff.argtypes=[F]*8
fb=np.zeros((H,W,4),np.uint8);E_.setfb(fb.ctypes.data)
sf=cr.ImageSurface.create_for_data(fb,cr.FORMAT_RGB24,W,H,W*4);c=cr.Context(sf)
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

from timeline import S as SG,RUNS,TOTAL,at
import json
WD=json.load(open('../voice/words.json')); VT=[0.,None]
E_.tint.argtypes=[F]*9
def crown(x,y,r,a=1):
    c.move_to(x-r,y+r*.62)
    for px,py in((-1.08,-.45),(-.5,.1),(0,-.78),(.5,.1),(1.08,-.45),(1,.62)): c.line_to(x+px*r,y+py*r)
    c.close_path();c.set_source_rgba(*INK,a);c.set_line_width(r*.28);c.set_line_join(cr.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgba(*GO,a);c.fill()
    for px,py in((-1.08,-.52),(0,-.86),(1.08,-.52)): c.arc(x+px*r,y+py*r,r*.15,0,7);c.set_source_rgba(*GO,a);c.fill()
def chunks(sg,size,mw=930,mx=2):
    """split a spoken line into cards of at most mx lines; returns [(t0,t1,[[ (word,t0,t1) ]])]"""
    k=sg['id'],size
    if k in chunks.m: return chunks.m[k]
    font('Alegreya Sans Bold',size);sp=width(' a')-width('a');cards=[];L=[[]];w=0
    for q in WD[sg['id']]:
        ww=width(q[0])
        if L[-1] and w+sp+ww>mw:
            if len(L)==mx: cards.append(L);L=[[]]
            else: L.append([])
            w=0
        L[-1].append(q);w+=ww+(sp if w else 0)
        if q[0][-1] in '.?!' : cards.append(L);L=[[]];w=0
    if L[0]: cards.append(L)
    o=[]
    for i,x in enumerate(cards): o.append([x[0][0][1] if i else 0,None,x])
    for i in range(len(o)): o[i][1]=o[i+1][0] if i+1<len(o) else 1e9
    chunks.m[k]=o;return o
chunks.m={}
def subs(sg,vt,y,size,step,al='l',mx=2):
    lt=vt-sg['va'];cs=chunks(sg,size,mx=mx);x0=64
    for a,b,L in cs:
        if not(a-.02<=lt<b) and not(a==0 and lt<0): continue
        font('Alegreya Sans Bold',size);sp=width(' a')-width('a')
        for i,l in enumerate(L):
            x=x0
            for w,t0,t1 in l:
                on=t0-.03<=lt<t1+.06; col=GO if on else PA; A=1 if lt>=t0-.03 else .62
                c.move_to(x+2,y+i*step+3);c.set_source_rgba(*INK,.8);c.show_text(w);c.new_path();x+=text(w,x,y+i*step,col,A)+sp
        return
def hud(T,armies=0,note=None):
    vt,sg=VT; hk=sg.get('hook')
    if armies<=0: grad(0,430,.92,0)
    else: grad(0,330,.92,.92-.22*armies);grad(330,480,.92-.22*armies-.33*(1-armies)*0,0)
    grad(1060,1300,0,.90);c.rectangle(0,1300,W,240);c.set_source_rgba(*INK,.90);c.fill();grad(1540,1920,.90,.45)
    font('Grenze Bold',92);text('Towton',64,196,PA);w=width('Towton');font('Grenze Medium',92);text('1461',64+w+22,196,GO)
    if armies>0:
        a=armies
        for sd,(nm,num,cl) in enumerate((('York','King Edward IV',YK),('Lancaster','King Henry VI',LN))):
            x=64 if sd==0 else W-64;s=1 if sd==0 else -1
            shield(x+s*26,262,(.96,.96,.94) if sd==0 else (.80,.16,.18),24)
            font('Grenze SemiBold',44);text(nm,x+s*64,262,cl,a,'l' if sd==0 else 'r');font('Alegreya Sans Medium',34);text(num,x+s*64,300,PA,a,'l' if sd==0 else 'r')
    if hk: subs(sg,vt,1300,96,100,mx=3)
    elif 'ttl' in sg:
        i=SG.index(sg);same0=i and SG[i-1].get('ttl')==sg['ttl'];same1=i+1<len(SG) and SG[i+1].get('ttl')==sg['ttl']
        a=(1 if same0 else ss(sg['a'],sg['a']+.22,vt))*(1 if same1 or sg is SG[-1] else 1-ss(sg['b']-.16,sg['b'],vt))
        font('Alegreya Sans Bold',38);text(sg['when'],64,1262,GO,a);font('Grenze SemiBold',84);text(sg['ttl'],64,1346,PA,a)
        subs(sg,vt,1424,56,64)
    if note and note[0]>0: font('Alegreya Sans Medium',31);text(note[1],64,1546,(.72,.77,.83),note[0])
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
    hud(t)
    o=1-ss(4.5,5.0,t)
    label('London',*LON,ss(.5,.9,t)*o,YK,-70,-110,sub='Edward IV · York')
    label('City of York',*YRK,ss(1.1,1.5,t),LN,70,-90,sub='Henry VI · Lancaster')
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
    hud(t,0,(ss(5.2,5.5,t)*(1-ss(9.0,9.4,t)),'The flanking move comes from one source: Edward Hall, 16th c.'))
    label('Yorkist army',-3.1,-12.8,ss(.8,1.2,t)*(1-ss(6.0,6.6,t)),YK,-70,-120,sub='Pontefract')
    label('Clifford',*[float(v) for v in(along(LAD,.62+.36*uC) if uR==0 else along(RETR,uR))],ss(1.3,1.7,t)*(1-ss(9.2,9.5,t)),LN,90,-60)
    label('Ferrybridge',-.7,-10,ss(2.2,2.6,t)*(1-ss(5.8,6.4,t)),PA,80,80)
    label('Fauconberg',*map(float,along(FLANK,uF)),ss(4.9,5.2,t)*(1-ss(6.5,6.9,t)),YK,-60,-80)
    label('Castleford',-6.3,-8.7,ss(5.0,5.4,t)*(1-ss(7.0,7.4,t)),PA,-30,-80)
    label('Dintingdale',.1,2.9,ss(7.9,8.3,t),PA,-90,70);label('Towton',-.3,5.3,ss(7.4,7.8,t),LN,-80,-80,sub='Lancastrian army')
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
    font('Alegreya Sans Bold',34);w=width('wind');c.rectangle(X-w/2-14,Y+72,w+28,44);c.set_source_rgba(*INK,.8*a);c.fill();text('wind',X,Y+104,PA,a,'c')
def sceneC(t):
    k=keys(KC,t);E_.cam(k[0],k[1],k[2],k[3],D(k[4]),D(40));E_.simto(t);E_.terrain();E_.agents(t,1.);E_.arrows()
    if 28<t<45:
        r=np.random.default_rng(int(4))
        for i in range(26):
            x=r.uniform(-320,320);ph=(t*.6+r.random())%1;z=-60-70*ss(33,37.5,t)*(1-.5*abs(x)/330);E_.puff(x,E_.hgt(x,z)+6+ph*22,z+r.uniform(-14,14)+ph*30,26+30*ph,.26*(1-ph)*min(1,ph*5)*ss(29,30.5,t)*(1-ss(43,45,t)),225,230,236)
    g=ss(8.8,10.8,t)*(1-.55*ss(36,46,t))*(1-.7*ss(52,56,t));E_.snow(t,int(1500+3600*g),k[2]*(.10+.22*g),.55+.3*g,1.5,k[2])
    note=None
    if 10.4<t<26: note=(ss(10.4,10.8,t)*(1-ss(25.6,26,t)),'The wind and arrows: mainly from one chronicler, Edward Hall, 1548.')
    if 38<t<43: note=(ss(38.4,38.8,t)*(1-ss(42.4,42.8,t)),'Norfolk’s arrival: also from Edward Hall.')
    if t<4.8: note=(ss(1.2,1.6,t)*(1-ss(4.3,4.7,t)),'Army sizes are disputed. Figures are illustrative.')
    hud(t,ss(.4,.9,t),note)
    f=lambda a,b:ss(a,a+.35,t)*(1-ss(b-.3,b,t))
    label('Lancaster',-190,235,f(1.0,5.2),LN,-40,-120,sub='Duke of Somerset',dot=False);label('York',-190,-112,f(1.6,5.2),YK,-40,-62,sub='Edward IV',dot=False)
    label('Towton village',330,1250,f(1.4,4.6),PA,30,-70,size=34)
    path(curve([(572,-800),(566,-640),(560,-470)],20),ss(5.6,7.6,t),YK,9,f(5.4,8.8),True)
    label('Norfolk',575,-640,f(5.8,8.8),YK,-90,-120,sub='still on the road')
    compass.t=t;compass(f(9.3,26.2))
    label('Arrows fall short',90,-55,f(19.6,21.6),LN,50,150,dot=False);label('Arrows picked up',90,-62,f(22.0,24.4),YK,50,150,dot=False)
    q=ss(38.0,42.0,t);nz=min(20,-545+max(0,t-37.6)*165);nx=575-ss(39.3,41.6,t)*180
    label('Norfolk',nx,nz,f(38.0,43.0),YK,40,-120,sub='hits the flank',dot=False)
    fr=max(-1,0);
    path(curve([(250,40),(-50,150),(-330,240),(beckx(300)+20,300)],20),ss(43.6,46.4,t),LN,11,f(43.5,47.6),True)
    label('Cock Beck',beckx(330),330,f(46.0,52.4),PA,-30,-150,size=38);label('Bloody Meadow',-400,270,f(48.2,52.4),LN,60,130)
def initC(): E_.setph(7.5);E_.simreset()
def initE(): E_.clearag();E_.setph(7.5)
EDI=geo(-3.19,55.95);NEW=geo(-1.61,54.97);TOW=geo(-1.27,53.85)
FLEE=curve([YRK,geo(-1.45,54.5),NEW,geo(-2.2,55.6),EDI],20)
def sceneD(t):
    x,z,d,yw,pt=keys([(0,0,-10,1460,.0,66),(3,0,5,1540,.03,64),(8,0,5,1500,.0,64),(13,5,0,1400,-.04,62)],t)
    E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();u=ss(2.4,7.2,t)
    if u>0: E_.tint(*TOW,20+640*u,60,.62,84,140,214,.2)
    path(FLEE,ss(2.8,5.0,t),LN,10,ss(2.7,3.0,t)*(1-ss(7.6,8.2,t)),True)
    hud(t)
    label('Towton',*TOW,ss(.3,.7,t)*(1-ss(7.6,8.0,t)),PA,90,60)
    label('Henry VI',*EDI,ss(4.0,4.4,t)*(1-ss(7.6,8.0,t)),LN,80,50,sub='flees to Scotland')
    a=ss(5.4,5.9,t)*(1-ss(7.6,8.0,t));p=P(*LON)
    if p and a>0: crown(p[0],p[1]-34-(1-a)*60,40,a);label('Edward IV',*LON,ss(5.8,6.2,t)*(1-ss(7.6,8.0,t)),YK,-70,-120,sub='crowned, June 1461',dot=False)
    a=ss(8.2,8.6,t)
    if a>0:
        X0,X1,Y=110,900,1090;f=lambda y:X0+(X1-X0)*(y-1461)/(1485-1461);y=1461+24*ss(8.5,11.6,t)
        c.rectangle(44,Y-104,W-88,196);c.set_source_rgba(*INK,.90*a);c.fill()
        font('Alegreya Sans Bold',36);text('Who sat on the throne',X0,Y-52,PA,a)
        def bar(a0,a1,col):
            a1=min(a1,y)
            if a1>a0: c.rectangle(f(a0),Y-26,f(a1)-f(a0),44);c.set_source_rgba(*col,a);c.fill()
        bar(1461,1470.75,YK);bar(1470.75,1471.3,LN);bar(1471.3,1485,YK)
        if y>=1484.9: c.rectangle(f(1485),Y-26,W-60-f(1485),44);c.set_source_rgba(*GO,a*ss(11.5,11.9,t));c.fill()
        for yr,al,lim in((1461,'l',1461),(1470.75,'c',1471.2),(1485,'c',1484.8)):
            if y>=lim: font('Alegreya Sans Bold',38);text({1461:'1461',1470.75:'1470–71 Henry',1485:'1485'}[yr],f(yr),Y+64,(LN if yr==1470.75 else PA),a,al)
        if y>1463: font('Alegreya Sans Bold',32);text('York',f(1461)+14,Y+7,INK,a)
        if t>11.6: font('Alegreya Sans Bold',30);text('Tudor',f(1485)+12,Y+6,INK,a*ss(11.6,12,t))
def skull(x,y,r,a,cut,ang):
    if a<=0: return
    r*=.6+.4*a;B=(.93,.90,.82)
    for g,cl in((r*.16,INK),(0,B)):
        c.arc(x,y-r*.12,r*.72+g,0,7);c.set_source_rgba(*cl,a);c.fill();c.rectangle(x-r*.40-g,y+r*.30,r*.80+2*g,r*.46+g);c.fill()
    for s in(-1,1): c.arc(x+s*r*.29,y-r*.02,r*.19,0,7);c.set_source_rgba(*INK,a);c.fill()
    c.arc(x,y+r*.30,r*.07,0,7);c.fill()
    for q in(-.2,0,.2): c.move_to(x+q*r,y+r*.52);c.line_to(x+q*r,y+r*.76);c.set_line_width(r*.05);c.stroke()
    if cut>0:
        dx,dy=math.cos(ang)*r*.55*cut,math.sin(ang)*r*.55*cut;X,Y=x+math.sin(ang)*r*.2,y-r*.45
        c.move_to(X-dx,Y-dy);c.line_to(X+dx,Y+dy);c.set_line_cap(cr.LINE_CAP_ROUND);c.set_source_rgba(.80,.12,.12,a);c.set_line_width(r*.17);c.stroke()
_r=np.random.default_rng(9);SK=[((i%8-3.5)*9+_r.normal(0,.9),(2-i//8)*10.5+_r.normal(0,.9),_r.random(),_r.uniform(-.9,.9),_r.random()) for i in range(40)]
def sceneE(t):
    x,z,d,yw,pt=keys([(0,30,-10,900,.15,54),(2.2,0,-6,520,.05,58),(5,0,-4,410,.0,62),(9,0,-2,330,-.06,64)],t)
    E_.cam(x,z,d,yw,D(pt),D(40));E_.terrain();a=ss(1.3,2.0,t)
    if a>0:
        q=[P(u*43*a,v*31*a) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]
        if all(q):
            c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.close_path();c.set_source_rgba(.17,.12,.09,.96*a);c.fill_preserve();c.set_source_rgba(.42,.31,.22,a);c.set_line_width(7);c.stroke()
    for dx,dz,h,an,h2 in SK:
        p=P(dx,dz)
        if p: skull(p[0],p[1],3.7*2637/d,ss(1.9+h*2.2,2.2+h*2.2,t),ss(5.3+h2*1.8,5.45+h2*1.8,t),an)
    hud(t)
    label('Towton Hall',0,33,ss(2.3,2.7,t),GO,-150,-110,sub='mass grave found 1996',dot=False)
def sceneZ(t):
    c.rectangle(0,0,W,H);c.set_source_rgba(*INK,1);c.fill();a=ss(0,.25,t);k=1+.012*math.sin(t*2)
    q=np.random.default_rng(5)
    for i in range(260):
        u,v,w=q.random(3);y=(v*2000+t*(260+420*w))%2000-40;x=(u*W+t*150*(.5+w)+24*math.sin(t*1.1+i))%(W+40)-20
        c.arc(x,y,2+5*w,0,7);c.set_source_rgba(.86,.90,.96,(.16+.34*w)*a);c.fill()
    zz=1+.035*t/4;c.save();c.translate(540,780);c.scale(zz,zz);c.translate(-540,-780)
    shield(425,610,(.96,.96,.94),78*k);shield(655,610,(.80,.16,.18),78*k);crown(540,455,58*k,a)
    font('Grenze Bold',170);text('Towton',540,870,PA,a,'c');font('Alegreya Sans Medium',52);text('Two armies. One snowy field. One crown.',540,955,PA,a,'c')
    b=ss(.5,.9,t);font('Alegreya Sans Bold',46);text('NEXT BATTLE?',540,1110,GO,b,'c')
    for i,(n,y) in enumerate((('Constantinople','1453'),('Vienna','1683'),('Waterloo','1815'))):
        q=ss(.8+i*.25,1.1+i*.25,t);yy=1140+i*98;c.rectangle(190,yy,700,82);c.set_source_rgba(.12,.16,.23,q);c.fill();c.rectangle(190,yy,7,82);c.set_source_rgba(*GO,q);c.fill()
        font('Grenze SemiBold',52);text(n,226,yy+58,PA,q);font('Grenze Medium',52);text(y,860,yy+58,GO,q,'r')
    c.restore();sg=VT[1];subs(sg,VT[0],1530,56,64)
SC={'A':(sceneA,None),'B':(sceneB,initB),'C':(sceneC,initC),'D':(sceneD,None),'E':(sceneE,initE),'Z':(sceneZ,None)}
def setup(s):
    fc=(196,204,214)
    if s=='A': load('eng',1000.,1.6,.6,.10,4200,(40,56,70))
    if s=='D': load('engw',1700.,1.6,.6,.10,4200,(40,56,70))
    if s=='B': load('reg',70.,.9,.05,.10,110,fc)
    if s=='E': load('vil',1100.,.7,.5,.10,3000,(150,170,178))
    if s=='C': load('bat',5200.,.9,1.1,.09,5200,fc)
    if SC[s][1]: SC[s][1]()
def frame(vt):
    r,t=at(vt);sg=next((s for s in SG if s['a']<=vt<s['b']),SG[-1]);VT[:]=[vt,sg]
    if frame.r is not r: setup(r['sc']);frame.r=r
    SC[r['sc']][0](t);k=0
    if r is not RUNS[0]: k=1-ss(r['a'],r['a']+.28,vt)
    if r is not RUNS[-1]: k=max(k,ss(r['b']-.2,r['b'],vt))
    if k>0:
        sf.flush();E_.white(k*.9,206,214,224) if r['sc'] in 'BCE' else E_.white(k*.9,11,16,24);sf.mark_dirty()
    sf.flush()
frame.r=None
if __name__=='__main__':
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:
            v=float(a);r,_=at(v)
            if r['sc']=='C': frame.r=None
            frame(v);cv2.imwrite(f'stills/{v:06.2f}.jpg',fb[:,:,:3])
    else:
        a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -threads 2 {out}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): frame(i/FPS);p.stdin.write(fb.tobytes())
        p.stdin.close();assert p.wait()==0
