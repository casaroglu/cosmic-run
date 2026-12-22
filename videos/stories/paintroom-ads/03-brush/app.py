"""Real app stills: Poppy Bouquet, blank / part / done + the blank sheet with numbers for the physical canvas."""
import subprocess,sys,os,time,base64; from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8937','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e))
        g.goto('http://127.0.0.1:8937/index.html?nosw&noonb#/atolye/p/gelincik-demeti'); g.wait_for_timeout(6000)
        r=g.evaluate('''async()=>{const d=(await import('/js/imaging/pbn/gelincik-demeti.js')).default;const S=window.__bhStudio,P=S.painter,M=24*P.W/1000,k=(P.W-2*M)/d.n;S.setTool('fill');await new Promise(r=>setTimeout(r,400));document.querySelector('.panel__grab')?.click();
          const a=[];for(let i=0;i<d.nums.length;i+=4)a.push([d.nums[i]/2,d.nums[i+1]/2,d.nums[i+3],d.nums[i+2]]);window.__raw=a.filter(q=>q[2]==16).map(q=>[q[0]/d.n,q[1]/d.n,q[3]]);
          a.sort((p,q)=>(p[1]+40*Math.sin(p[0]/60))-(q[1]+40*Math.sin(q[0]/60)));
          window.__fill=async(i,j)=>{let n=0;for(;i<j&&i<a.length;i++){const[x,y,c]=a[i];S.setColor(d.palette[c]);P._fillAt(M+x*k,M+y*k);if(++n%25===0)await new Promise(requestAnimationFrame)}P._requestFrame()};
          window.__art=async(o)=>{const q=await P.exportPNG(o);const u=new Uint8Array(await q.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)};
          return [a.length,d.palette.length,d.palette[16],JSON.stringify(window.__raw.slice(0,40)),P.W,P.H,M]}'''); print(r); A=r[0]
        art=lambda f,o:open(f,'wb').write(base64.b64decode(g.evaluate('(o)=>window.__art(o)',o)))
        g.wait_for_timeout(800); g.screenshot(path='ui/blank.png'); art('ui/art_blank.png',dict(lines=True,guide=True))
        g.evaluate('([i,j])=>window.__fill(i,j)',[0,int(A*.55)]); g.wait_for_timeout(2500); g.screenshot(path='ui/part.png')
        g.evaluate('([i,j])=>window.__fill(i,j)',[int(A*.55),A]); g.wait_for_timeout(2500); g.screenshot(path='ui/done.png'); art('ui/art_done.png',dict(lines=False,guide=False)); b.close()
finally: srv.terminate()
