import numpy as np,ctypes as ct,cv2,cairocffi as cr,subprocess,sys,os,math
W,H,FPS=1080,1920,30
E_=ct.CDLL('./eng.so');F=ct.c_float
E_.hgt.restype=F;E_.hgt.argtypes=[F,F]
E_.world.argtypes=[ct.c_void_p,ct.c_int,F,F,ct.c_void_p,ct.c_int,ct.c_void_p,F,F,F,F,F,F]
E_.cam.argtypes=[F]*6;E_.proj.argtypes=[F,F,F,ct.c_void_p];E_.addag.argtypes=[F,F,ct.c_int,ct.c_int];E_.setph.argtypes=[F];E_.movag.argtypes=[ct.c_int,F,F]
E_.agents.argtypes=[F,F];E_.snow.argtypes=[F,ct.c_int,F,F,F,F];E_.setfb.argtypes=[ct.c_void_p];E_.white.argtypes=[F]*4;E_.puff.argtypes=[F]*8
fb=np.zeros((H,W,4),np.uint8);E_.setfb(fb.ctypes.data)
sf=cr.ImageSurface.create_for_data(fb,cr.FORMAT_RGB24,W,H,W*4);c=cr.Context(sf)
def ss(a,b,x):
    x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def P(x,z,up=0):
    o=(F*3)();ok=E_.proj(x,E_.hgt(x,z)+up,z,o);return (o[0],o[1]) if ok else None
BY=(.62,.78,1.);OT=(1.,.50,.44);GO=(.95,.80,.50);PA=(.97,.96,.93);INK=(.045,.065,.095)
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
def badge(x,y,sd,r):
    # our own simple markers: crescent for the Ottomans, plain cross for the defenders
    c.arc(x,y,r,0,7);c.set_source_rgb(*((.74,.14,.15) if sd==0 else (.20,.30,.58)));c.fill();c.arc(x,y,r,0,7);c.set_source_rgba(*INK,1);c.set_line_width(r*.14);c.stroke()
    if sd==0:
        c.arc(x-r*.05,y,r*.56,0,7);c.set_source_rgb(.97,.96,.93);c.fill();c.arc(x+r*.17,y,r*.45,0,7);c.set_source_rgb(.74,.14,.15);c.fill()
    else:
        c.set_source_rgb(.95,.80,.50);c.rectangle(x-r*.13,y-r*.62,r*.26,r*1.24);c.rectangle(x-r*.5,y-r*.30,r*1.0,r*.26);c.fill()
VT=[0.,None];WD={};SG=[]
E_.setstone.argtypes=[F]*3;E_.patch.argtypes=[ct.c_void_p];E_.grade.argtypes=[F]*4;E_.agst.argtypes=[ct.c_int,ct.c_int,F,F];E_.addarrow.argtypes=[F]*7+[ct.c_int];E_.settn.argtypes=[F]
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
    font('Grenze Bold',84);text('Constantinople',64,196,PA);w=width('Constantinople');font('Grenze Medium',84);text('1453',64+w+20,196,GO)
    if armies>0:
        a=armies
        for sd,(nm,num,cl) in enumerate((('Ottomans','Mehmed II',OT),('Defenders','Constantine XI',BY))):
            x=64 if sd==0 else W-64;s=1 if sd==0 else -1
            badge(x+s*26,262,sd,24);font('Grenze SemiBold',44);text(nm,x+s*64,262,cl,a,'l' if sd==0 else 'r');font('Alegreya Sans Medium',34);text(num,x+s*64,300,PA,a,'l' if sd==0 else 'r')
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
