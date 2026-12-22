"""Real app: photo -> Trace -> fade -> draw over it. rec/*.jpg"""
import subprocess,sys,os,time,json,base64; from playwright.sync_api import sync_playwright
[os.makedirs('rec/'+q,exist_ok=True) for q in('fade','draw','hide')]; D=json.load(open('strokes.json')); K=int(sys.argv[1]) if len(sys.argv)>1 else 6
srv=subprocess.Popen([sys.executable,'-m','http.server','8937','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); t0=time.time()
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e)); cdp=c.new_cdp_session(g)
        shot=lambda f:open(f,'wb').write(base64.b64decode(cdp.send('Page.captureScreenshot',dict(format='jpeg',quality=96,optimizeForSpeed=True))['data']))
        g.goto('http://127.0.0.1:8937/index.html?nosw&noonb#/foto'); g.wait_for_timeout(1500); g.locator('input[type=file]').first.set_input_files('photo.jpg'); g.wait_for_timeout(3000)
        g.locator('.style-strip button',has_text='Trace').click(); g.wait_for_timeout(2500); shot('rec/import.jpg'); g.locator('button:visible').last.click(); g.wait_for_timeout(4000); shot('rec/studio.jpg')
        g.wait_for_timeout(400); sh=lambda d,i:shot(f'rec/{d}/{i:03d}.jpg'); fr=lambda js,*x:(g.evaluate(js,*x),g.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))'))
        y=94; g.mouse.move(706,y); sh('fade',0); g.mouse.down(); NF=22
        for i in range(1,NF+1): k=i/NF; k=k*k*(3-2*k); g.mouse.move(706-40*k,y); fr('()=>0'); sh('fade',i)
        g.mouse.up(); g.wait_for_timeout(300); print('opacity',g.evaluate('()=>window.__bhStudio.painter.guideOpacity'),round(time.time()-t0,1))
        S=D['strokes']; nO=D['n_outline']; P=[]   # one unit = one segment of a stroke
        def units(L,step):
            U=[]
            for s in L:
                p=s['p']; i=0
                while i<len(p)-1: j=min(len(p)-1,i+step); j=len(p)-1 if len(p)-1-j<3 else j; U.append({**s,'p':p[i:j+1]}); i=j
            return U
        g.evaluate('''()=>{const S=window.__bhStudio,P=S.painter;const names={line:'marker',fill:'pastel'};window.__u=(L)=>{for(const s of L){const n=names[s.t];if(P.tool!==n)S.setTool(n);P.toolState[n].size=s.t=='line'?16*s.s:25*Math.sqrt(s.s);P.toolState[n].opacity=s.t=='line'?.95:1;S.setColor(s.c);P.debugStroke(s.p.map(([x,y])=>({x:x*P.W,y:y*P.H,p:s.pr})))}P._requestFrame()}}''')
        n=0
        for L,N,st in ((S[:nO],36,6),(S[nO:],40,8)):
            U=units(L,st); print('units',len(U))
            for i in range(N): fr('L=>window.__u(L)',U[len(U)*i//N:len(U)*(i+1)//N]); sh('draw',n); n+=1
        g.wait_for_timeout(1200); shot('rec/c2.jpg'); g.locator('[aria-label="Photo: hide"]:visible').first.click()
        for i in range(8): g.wait_for_timeout(30); sh('hide',i)
        g.wait_for_timeout(800); shot('rec/done.jpg'); print('n',n,round(time.time()-t0,1))
        open('rec/art.png','wb').write(base64.b64decode(g.evaluate('''async()=>{const q=await window.__bhStudio.painter.exportPNG({guide:false});const u=new Uint8Array(await q.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)}'''))); b.close()
finally: srv.terminate()
