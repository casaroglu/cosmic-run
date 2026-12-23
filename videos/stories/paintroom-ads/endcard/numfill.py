"""Paint numbered app pages with the REAL fill tool (number by number, page palette), lines and numbers kept. numfill.py PORT id,id -> num/<id>.png"""
import subprocess,sys,os,time,base64; from playwright.sync_api import sync_playwright
port=sys.argv[1]; srv=subprocess.Popen([sys.executable,'-m','http.server',port,'--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
JS='''async(id)=>{const d=(await import('/js/imaging/pbn/'+id+'.js')).default;const S=window.__bhStudio,P=S.painter,M=24*P.W/1000,k=(P.W-2*M)/d.n;S.setTool('fill');await new Promise(r=>setTimeout(r,500));document.querySelector('.panel__grab')?.click();let n=0;
for(let i=0;i<d.nums.length;i+=4){S.setColor(d.palette[d.nums[i+3]]);P._fillAt(M+d.nums[i]/2*k,M+d.nums[i+1]/2*k);if(++n%40==0){P._requestFrame();await new Promise(requestAnimationFrame)}}
P._requestFrame();await new Promise(r=>setTimeout(r,2500));const e=await P.exportPNG({lines:true,guide:false});const u=new Uint8Array(await e.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return [btoa(s),n]}'''
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True)
        for id in sys.argv[2].split(','):
            t0=time.time(); g=c.new_page(); g.set_default_timeout(200000); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'http://127.0.0.1:{port}/index.html?nosw&noonb#/atolye/p/{id}'); g.wait_for_function('window.__bhStudio&&window.__bhStudio.painter&&window.__bhStudio.painter.regionCount>0'); g.wait_for_timeout(2500); r=g.evaluate(JS,id); open(f'num/{id}.png','wb').write(base64.b64decode(r[0])); print(id,r[1],round(time.time()-t0,1),flush=True); g.close()
        b.close()
finally: srv.terminate()
