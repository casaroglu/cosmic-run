"""Real app: our own photo -> Photo screen -> By numbers (max detail) -> painted number by number. phnum.py PORT name,name : ph/<n>.jpg -> album/<n>.png"""
import subprocess,sys,os,time,base64; from playwright.sync_api import sync_playwright
port=sys.argv[1]; srv=subprocess.Popen([sys.executable,'-m','http.server',port,'--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
JS='''async()=>{const {store}=await import('/js/ui/store.js');const id=decodeURIComponent(location.hash.split('/').pop());const W=await (store.getWork?store.getWork(id):store.get(id));const d=W.photo.pbn;const S=window.__bhStudio,P=S.painter,M=24*P.W/1000,k=(P.W-2*M)/d.n;S.setTool('fill');await new Promise(r=>setTimeout(r,400));document.querySelector('.panel__grab')?.click();const pal=W.photo.palette||d.palette;let n=0;
for(let i=0;i<d.nums.length;i+=4){S.setColor(pal[d.nums[i+3]]);P._fillAt(M+d.nums[i]/2*k,M+d.nums[i+1]/2*k);if(++n%40==0){P._requestFrame();await new Promise(requestAnimationFrame)}}
P._requestFrame();await new Promise(r=>setTimeout(r,2500));const e=await P.exportPNG({lines:false,guide:false});const u=new Uint8Array(await e.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return [btoa(s),n,pal.length]}'''
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist'])
        for n in sys.argv[2].split(','):
            t0=time.time(); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.set_default_timeout(90000); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'http://127.0.0.1:{port}/index.html?nosw&noonb#/foto'); g.wait_for_timeout(1500); g.locator('input[type=file]').first.set_input_files(f'ph/{n}.jpg'); g.wait_for_timeout(3500)
            g.locator('.style-strip button',has_text='By numbers').click(); g.wait_for_timeout(2500); g.locator('input[type=range]:visible').first.evaluate("e=>{e.value=100;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"); g.wait_for_timeout(8000); g.locator('button:visible').last.click(); g.wait_for_timeout(4500)
            r=g.evaluate(JS); open(f'album/{n}.png','wb').write(base64.b64decode(r[0])); print(n,r[1:],round(time.time()-t0,1),flush=True); c.close()
        b.close()
finally: srv.terminate()
