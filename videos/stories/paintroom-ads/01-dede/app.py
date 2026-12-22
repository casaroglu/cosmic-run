"""Real app UI: import photo.jpg -> Paint by number -> studio. Local server on 127.0.0.1 only."""
import subprocess,sys,os,time; from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8937','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e))
        g.goto('http://127.0.0.1:8937/index.html?nosw&noonb#/foto'); g.wait_for_timeout(1500); g.locator('input[type=file]').first.set_input_files('photo.jpg'); g.wait_for_timeout(5000); g.screenshot(path='ui1.png')
        g.locator('.style-strip button',has_text='By numbers').click(); g.wait_for_timeout(4000); g.locator('input[type=range]:visible').first.evaluate("e=>{e.value=100;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"); g.wait_for_timeout(9000); g.screenshot(path='ui1.png'); print([x.inner_text() for x in g.locator('button:visible').all()][-6:])
        g.locator('button:visible').last.click(); g.wait_for_timeout(5000); g.screenshot(path='ui2.png'); print(g.url,[x.get_attribute('aria-label') or x.inner_text() for x in g.locator('button:visible').all()][:40]); 
        EYES=[tuple(map(float,x.split(','))) for x in sys.argv[1:]]
        r=g.evaluate('''async(E)=>{const {store}=await import('/js/ui/store.js');const id=decodeURIComponent(location.hash.split('/').pop());const W=await (store.getWork?store.getWork(id):store.get(id));const d=W.photo.pbn;const S=window.__bhStudio,P=S.painter,M=24*P.W/1000,k=(P.W-2*M)/d.n;window.__d=d;S.setTool('fill');await new Promise(r=>setTimeout(r,400));document.querySelector('.panel__grab')?.click();const later=[];let n=0;const pal=W.photo.palette||d.palette;
          for(let i=0;i<d.nums.length;i+=4){const x=d.nums[i]/2,y=d.nums[i+1]/2,c=d.nums[i+3];if(E.some(([a,b,r])=>Math.hypot(x/d.n-a,(y/d.n-b)*1.3)<r)){later.push([x,y,c]);continue}S.setColor(pal[c]);P._fillAt(M+x*k,M+y*k);if(++n%25===0)await new Promise(requestAnimationFrame)}
          window.__later=later;window.__go=()=>{for(const[x,y,c]of later){S.setColor(pal[c]);P._fillAt(M+x*k,M+y*k)}};return [n,later.length,pal.length]}''',EYES); print(r); g.wait_for_timeout(2500); g.screenshot(path='ui3.png'); g.evaluate('window.__go()'); g.wait_for_timeout(2500); g.screenshot(path='ui4.png'); b.close()
finally: srv.terminate()
