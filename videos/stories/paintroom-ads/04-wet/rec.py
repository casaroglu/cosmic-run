"""Frame-exact recording of the REAL app on a virtual clock (24 fps, sim runs at real speed). rec/B###.jpg (45 f, the 'leak'), rec/F###.jpg (72 f, stylus paints whale + sea), rec/pen.json, ui/card.png"""
import subprocess,sys,os,time,base64,json,math,shutil; from playwright.sync_api import sync_playwright
shutil.rmtree('rec',ignore_errors=True); os.makedirs('rec'); t0=time.time(); src=open('app.py').read(); JS=src[src.index("JS='''")+6:src.index("'''\ntry")]
srv=subprocess.Popen([sys.executable,'-m','http.server','8937','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
VC='''()=>{const S=window.__bhStudio,P=S.painter;cancelAnimationFrame(P._raf);P._raf=0;P._requestFrame=()=>{};let vt=1e5;P._lastT=vt;
window.__tick=()=>{for(let i=0;i<3;i++){vt+=1000/72;P._lastT=P._lastT||vt-1000/72;P._frame(vt)}};let st=0;
window.__down=(sb,c,sz,op)=>{P.smartBoundary=sb;P.setSize(sz*P.W/1000);P.toolState.watercolor.opacity=op;S.setColor(c);P._stroke=P._newStroke('watercolor','pen');st=0};
window.__pts=(L)=>{const s=P._stroke;for(const [x,y,p] of L){st+=5;s.raw.push({x:x*P.W,y:y*P.H,p:p||.8,tilt:0,t:st})}if(!s.started)P._startStroke(s)};window.__up=()=>P._endStroke();
const R=P.canvas.getBoundingClientRect(),v=P.view;return [R.left+v.tx,R.top+v.ty,P.W*v.s,P.H*v.s]}'''
sm=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def poly(L):   # arc-length walk along a rounded polyline
    P=[]; 
    for a,b in zip(L,L[1:]): P+=[(a[0]+(b[0]-a[0])*i/40,a[1]+(b[1]-a[1])*i/40) for i in range(40)]
    P.append(L[-1]); 
    for _ in range(60): P=[P[0]]+[((P[i-1][0]+2*P[i][0]+P[i+1][0])/4,(P[i-1][1]+2*P[i][1]+P[i+1][1])/4) for i in range(1,len(P)-1)]+[P[-1]]
    S=[0]
    for a,b in zip(P,P[1:]): S.append(S[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    def at(u):
        s=u*S[-1]; i=next((i for i in range(1,len(S)) if S[i]>=s),len(S)-1); f=(s-S[i-1])/max(1e-9,S[i]-S[i-1]); return P[i-1][0]+(P[i][0]-P[i-1][0])*f,P[i-1][1]+(P[i][1]-P[i-1][1])*f
    return at
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True)
        def page(): g=c.new_page(); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://127.0.0.1:8937/index.html?nosw&noonb#/atolye/p/cocuk-balina'); g.wait_for_timeout(3000); g.evaluate(JS); g.wait_for_timeout(900); return g,c.new_cdp_session(g)
        def shot(g,cdp,fn): g.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))'); open(fn,'wb').write(base64.b64decode(cdp.send('Page.captureScreenshot',dict(format='jpeg',quality=95,optimizeForSpeed=True))['data']))
        # ---- B: the leak
        g,cdp=page(); g.evaluate(VC); g.evaluate("()=>{__s(false,'#1f6fd0',150,__z(.2,.5,.16,.40,.82,.60,3),.95);__s(false,'#18a6c4',120,__z(.3,.55,.22,.50,.76,.66,2),.9)}")
        for _ in range(8): g.evaluate('()=>__tick()')
        DR=[(0,10,.24,.58,.82,46),(10,20,.40,.60,.95,54),(20,28,.55,.58,.86,44),(28,36,.315,.62,.93,38),(36,44,.68,.58,.90,46)]
        q=lambda D,u:(D[2]+.012*math.sin(u*7+D[2]*30),D[3]+(D[4]-D[3])*u,.45+.5*u*u)
        for f in range(45):
            for D in DR:
                a,z=D[:2]
                if f==a: g.evaluate("s=>__down(false,'#1f6fd0',s,.95)",D[5])
                if a<=f<z:
                    e=lambda x:(max(0,x)/(z-a))**.85; g.evaluate('L=>__pts(L)',[q(D,e(f-a+i/4)) for i in range(4)])
                if f==z-1: g.evaluate('()=>__up()')
            g.evaluate('()=>__tick()'); shot(g,cdp,f'rec/B{f:03d}.jpg')
        g.close(); print('B',round(time.time()-t0,1),flush=True)
        # ---- F: painting for real
        g,cdp=page(); i=src.index("B='''")+5; BB=src[i:src.index("'''\n",i)]; sea="__s(true,'#17a3b8',120,__z(.2,.85,.02,.74,.98,.90,4),.9);"; assert sea in BB
        g.evaluate('()=>{'+"__s(true,'#2f86d8',90,__z(.85,.48,.7,.36,.88,.62,5),.85);"+BB.replace(sea,'')+'}'); g.wait_for_timeout(300); g.evaluate('()=>window.__bhStudio.painter.debugDry()'); X0,Y0,PW,PH=g.evaluate(VC)
        body=poly([(.70,.42),(.45,.36),(.22,.40),(.14,.49),(.45,.475),(.74,.49),(.72,.575),(.45,.585),(.14,.57)]); wave=poly([(.05,.785),(.96,.785),(.97,.86),(.05,.87)]); ST=[(6,38,'#2f86d8',270,.85,body),(45,63,'#17a3b8',250,.9,wave)]; pen=[]; e=lambda u:.15*sm(u)+.85*u
        for f in range(72):
            for a,z,col,s,op,P in ST:
                if f==a: g.evaluate('([c,s,o])=>__down(true,c,s,o)',[col,s,op])
                if a<=f<z: g.evaluate('L=>__pts(L)',[P(e((f-a+(i+1)/6)/(z-a))) for i in range(6)])
                if f==z-1: g.evaluate('()=>__up()')
            if f<6: x,y=body(0); u=1-sm(f/6); x+=.10*u; y+=.14*u; l=u*.9
            elif f<38: x,y=body(e((f-5)/32)); l=0
            elif f<45: u=sm((f-37)/8); A=body(1); B=wave(0); x=A[0]+(B[0]-A[0])*u; y=A[1]+(B[1]-A[1])*u; l=math.sin(math.pi*u)*.7
            elif f<63: x,y=wave(e((f-44)/18)); l=0
            else: u=sm((f-62)/8); A=wave(1); x=A[0]+.95*u; y=A[1]+.35*u; l=1.6*u
            pen.append([round(X0+x*PW,1),round(Y0+y*PH,1),round(l,3)]); g.evaluate('()=>__tick()'); shot(g,cdp,f'rec/F{f:03d}.jpg')
        g.evaluate('()=>window.__bhStudio.painter.debugDry()'); g.wait_for_timeout(200); g.screenshot(path='ui/card.png'); json.dump(dict(pen=pen,page=[X0,Y0,PW,PH]),open('rec/pen.json','w')); print('F',round(time.time()-t0,1)); b.close()
finally: srv.terminate()
