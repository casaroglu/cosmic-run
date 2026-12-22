"""Real app: photo -> Trace -> fade -> draw over it. rec/*.jpg"""
import subprocess,sys,os,time,json,base64; from playwright.sync_api import sync_playwright
os.makedirs('rec/draw',exist_ok=True); D=json.load(open('strokes.json')); K=int(sys.argv[1]) if len(sys.argv)>1 else 6
srv=subprocess.Popen([sys.executable,'-m','http.server','8937','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); t0=time.time()
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e)); cdp=c.new_cdp_session(g)
        shot=lambda f:open(f,'wb').write(base64.b64decode(cdp.send('Page.captureScreenshot',dict(format='jpeg',quality=96,optimizeForSpeed=True))['data']))
        g.goto('http://127.0.0.1:8937/index.html?nosw&noonb#/foto'); g.wait_for_timeout(1500); g.locator('input[type=file]').first.set_input_files('photo.jpg'); g.wait_for_timeout(3000)
        g.locator('.style-strip button',has_text='Trace').click(); g.wait_for_timeout(2500); shot('rec/import.jpg'); g.locator('button:visible').last.click(); g.wait_for_timeout(4000); shot('rec/studio.jpg')
        y=94; g.mouse.move(706,y); g.mouse.down(); [g.mouse.move(706-3*i,y) for i in range(1,14)]; g.mouse.up(); g.wait_for_timeout(500); shot('rec/faded.jpg'); print('opacity',g.evaluate('()=>window.__bhStudio.painter.guideOpacity'),round(time.time()-t0,1))
        g.evaluate('''(D)=>{const S=window.__bhStudio,P=S.painter;window.__D=D;const names={line:'marker',fill:'pastel'};window.__do=(i,j)=>{for(;i<j;i++){const s=D[i],n=names[s.t];if(P.tool!==n)S.setTool(n);P.toolState[n].size=s.t=='line'?16*s.s:25*Math.sqrt(s.s);P.toolState[n].opacity=s.t=='line'?.95:1;S.setColor(s.c);P.debugStroke(s.p.map(([x,y])=>({x:x*P.W,y:y*P.H,p:s.pr})))}P._requestFrame()}}''',D['strokes'])
        N=len(D['strokes']); nO=D['n_outline']; step=lambda i,j:(g.evaluate('([i,j])=>window.__do(i,j)',[i,j]),g.wait_for_timeout(350))
        step(0,nO//2); shot('rec/o1.jpg'); step(nO//2,nO); shot('rec/o2.jpg'); step(nO,nO+(N-nO)//2); shot('rec/c1.jpg'); step(nO+(N-nO)//2,N); shot('rec/c2.jpg')
        g.locator('[aria-label="Photo: hide"]:visible').first.click(); g.wait_for_timeout(900); shot('rec/done.jpg'); print('n',N,round(time.time()-t0,1))
        open('rec/art.png','wb').write(base64.b64decode(g.evaluate('''async()=>{const q=await window.__bhStudio.painter.exportPNG({guide:false});const u=new Uint8Array(await q.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)}'''))); b.close()
finally: srv.terminate()
