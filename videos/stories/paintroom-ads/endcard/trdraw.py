"""Real app: photo -> Trace -> strokes drawn over it with marker/pastel -> photo hidden -> export. trdraw.py PORT name,name -> trace/<n>.png"""
import subprocess,sys,os,time,base64,json; from playwright.sync_api import sync_playwright
port=sys.argv[1]; srv=subprocess.Popen([sys.executable,'-m','http.server',port,'--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist'])
        for n in sys.argv[2].split(','):
            t0=time.time(); L=json.load(open(f'trace/{n}.json'))['strokes']; c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.set_default_timeout(90000); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'http://127.0.0.1:{port}/index.html?nosw&noonb#/foto'); g.wait_for_timeout(1500); g.locator('input[type=file]').first.set_input_files(f'trace/{n}.jpg'); g.wait_for_timeout(3000)
            g.locator('.style-strip button',has_text='Trace').click(); g.wait_for_timeout(2500); g.locator('button:visible').last.click(); g.wait_for_timeout(4000)
            r=g.evaluate('''async(L)=>{const S=window.__bhStudio,P=S.painter,names={line:'marker',fill:'pastel'};let n=0;for(const s of L){const t=names[s.t];if(P.tool!==t)S.setTool(t);P.toolState[t].size=s.t=='line'?16*s.s:25*Math.sqrt(s.s);P.toolState[t].opacity=s.t=='line'?.95:1;S.setColor(s.c);P.debugStroke(s.p.map(([x,y])=>({x:x*P.W,y:y*P.H,p:s.pr})));if(++n%20==0){P._requestFrame();await new Promise(requestAnimationFrame)}}
              P._requestFrame();await new Promise(r=>setTimeout(r,1500));const q=await P.exportPNG({guide:false});const u=new Uint8Array(await q.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)}''',L); open(f'trace/{n}.png','wb').write(base64.b64decode(r)); print(n,round(time.time()-t0,1),flush=True); c.close()
        b.close()
finally: srv.terminate()
