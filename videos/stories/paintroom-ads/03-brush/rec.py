"""Frame-exact recording of the REAL app: grandma's stylus paints the Poppy Bouquet. rec/fNNN.jpg + rec/pen.json (tip in css px, lift 0..1) for t0=10.9 s, 24 fps, 96 frames"""
import subprocess,os,time,json,math,base64,shutil; from playwright.sync_api import sync_playwright
shutil.rmtree('rec',ignore_errors=True); os.makedirs('rec'); T0=10.9; N=96
W=json.load(open('voice/timeline.json'))['words']; TAP=[w['s'] for w in W if w['k']=='g4']; F1,F2=[round((t+.04-T0)*24) for t in TAP]; S0,S1=F2+8,82   # sweep frames
srv=subprocess.Popen(['python3','-m','http.server','8937','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); t0=time.time()
try:
    time.sleep(1.5)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.set_default_timeout(90000); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e))
        g.goto('http://127.0.0.1:8937/index.html?nosw&noonb#/atolye/p/gelincik-demeti'); g.wait_for_function('window.__bhStudio&&window.__bhStudio.painter',timeout=90000); g.wait_for_timeout(6000)
        r=g.evaluate('''async()=>{const d=(await import('/js/imaging/pbn/gelincik-demeti.js')).default;const S=window.__bhStudio,P=S.painter,M=24*P.W/1000,k=(P.W-2*M)/d.n;S.setTool('fill');await new Promise(r=>setTimeout(r,600));document.querySelector('.panel__grab')?.click();await new Promise(r=>setTimeout(r,600));
          const R=P.canvas.getBoundingClientRect(),v=P.view;const a=[];for(let i=0;i<d.nums.length;i+=4){const x=M+d.nums[i]/2*k,y=M+d.nums[i+1]/2*k;a.push({x,y,c:d.nums[i+3],r:d.nums[i+2],sx:R.left+v.tx+x*v.s,sy:R.top+v.ty+y*v.s})}window.__a=a;
          const sw=document.querySelectorAll('.sw--num');window.__fill=(L,ui)=>{for(const i of L){const q=a[i];if(ui&&sw[q.c]){sw[q.c].click();sw[q.c].scrollIntoView({inline:'center',block:'nearest'})}else S.setColor(d.palette[q.c]);P._fillAt(q.x,q.y)}P._requestFrame()};return a}''')
        xs=[q['sx'] for q in r]; ys=[q['sy'] for q in r]; bx=(min(xs),min(ys),max(xs),max(ys)); print('regions',len(r),'page css',[round(v) for v in bx],'taps',F1,F2,'sweep',S0,S1)
        fx=lambda q:(q['sx']-bx[0])/(bx[2]-bx[0]); fy=lambda q:(q['sy']-bx[1])/(bx[3]-bx[1])
        big=sorted(range(len(r)),key=lambda i:-r[i]['r']); red=[i for i in big if r[i]['c'] in range(6,22) and .2<fx(r[i])<.62 and .12<fy(r[i])<.45]; A=next(i for i in big if fx(r[i])<.35 and fy(r[i])<.35); B=red[0]; print('tap regions',[(round(r[i]['sx']),round(r[i]['sy']),r[i]['c']+1,r[i]['r']) for i in(A,B)])
        P=4; X0,Y0,X1,Y1=bx; X0+=70; X1-=150   # serpentine path, P passes; each region belongs to the nearest moment of the path
        def path(u): s=u*P; i=min(P-1,int(s)); f=s-i; f=f*f*(3-2*f)*.5+f*.5; x=X0+(X1-X0)*(f if i%2==0 else 1-f); y=Y0+(Y1-Y0)*((i+.5+(f-.5)*.55)/P); return x,y
        U=[k/400 for k in range(401)]; PP=[path(u) for u in U]; own={}
        for i,q in enumerate(r):
            if i in(A,B): continue
            own[i]=U[min(range(401),key=lambda k:((PP[k][0]-q['sx'])*.8)**2+(PP[k][1]-q['sy'])**2)]
        e=lambda f:min(1,max(0,(f-S0)/(S1-S0)))**.9
        PA=(r[A]['sx'],r[A]['sy']); PB=(r[B]['sx'],r[B]['sy']); pen=[]; sm=lambda a,b_,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b_-a))))
        mix=lambda a,b_,u:(a[0]+(b_[0]-a[0])*u,a[1]+(b_[1]-a[1])*u)
        for f in range(N):
            if f<=F1+3: q=mix((PA[0]+120,PA[1]+150),PA,sm(-3,F1,f)); l=1-sm(F1-4,F1,f)
            elif f<=F2+2: q=mix(PA,PB,sm(F1+3,F2-1,f)); l=math.sin(math.pi*min(1,max(0,(f-F1-2)/(F2-F1-2))))*.8
            elif f<=S0: q=mix(PB,PP[0],sm(F2+2,S0,f)); l=math.sin(math.pi*min(1,max(0,(f-F2-2)/(S0-F2-2))))*.8
            elif f<=S1: q=path(e(f)); l=.10*abs(math.sin(f*1.35))
            else: q=mix(PP[-1],(X1+260,Y1+200),sm(S1,N-3,f)); l=sm(S1,N-6,f)*2.2
            pen.append([round(q[0],1),round(q[1],1),round(l,3)])
        cdp=c.new_cdp_session(g); done=set()
        for f in range(N):
            L=[];ui=False
            if f==F1: L=[A];ui=True
            elif f==F2: L=[B];ui=True
            elif f>S0: L=[i for i,u in own.items() if i not in done and u<=e(f)]
            if L: g.evaluate('([L,ui])=>window.__fill(L,ui)',[L,ui]); done|=set(L)
            g.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
            if f==N-6: g.wait_for_timeout(1500)
            open(f'rec/f{f:03d}.jpg','wb').write(base64.b64decode(cdp.send('Page.captureScreenshot',dict(format='jpeg',quality=95,optimizeForSpeed=True))['data']))
        json.dump(dict(pen=pen,F1=F1,F2=F2,S0=S0,S1=S1),open('rec/pen.json','w')); print('done',len(done)+0,round(time.time()-t0,1)); b.close()
finally: srv.terminate()
