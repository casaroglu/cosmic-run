"""Frame-exact recording of the REAL app: rec/imp_trace.png, rec/imp_num.png, rec/paint/NNN.png (fills, eyes blank), rec/eyes/NNN.png (zoom + eyes), rec/art_noeyes.png, rec/art_done.png"""
import subprocess,sys,os,time,shutil; from playwright.sync_api import sync_playwright
NP,NZ,NE,NH=34,18,60,14   # frames: painting time-lapse, zoom in, eyes, hold
for d in('rec/paint','rec/eyes'): shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
srv=subprocess.Popen([sys.executable,'-m','http.server','8937','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); t0=time.time()
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e))
        g.goto('http://127.0.0.1:8937/index.html?nosw&noonb#/foto'); g.wait_for_timeout(1500); g.locator('input[type=file]').first.set_input_files('photo.jpg'); g.wait_for_timeout(3500)
        g.locator('.style-strip button',has_text='Trace').click(); g.wait_for_timeout(2500); g.screenshot(path='rec/imp_trace.png')
        g.locator('.style-strip button',has_text='By numbers').click(); g.wait_for_timeout(2500); g.locator('input[type=range]:visible').first.evaluate("e=>{e.value=100;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"); g.wait_for_timeout(7000); g.screenshot(path='rec/imp_num.png')
        g.locator('button:visible').last.click(); g.wait_for_timeout(4000)
        r=g.evaluate('''async()=>{const {store}=await import('/js/ui/store.js');const id=decodeURIComponent(location.hash.split('/').pop());const W=await (store.getWork?store.getWork(id):store.get(id));const d=W.photo.pbn;const S=window.__bhStudio,P=S.painter,M=24*P.W/1000,k=(P.W-2*M)/d.n;S.setTool('fill');await new Promise(r=>setTimeout(r,400));document.querySelector('.panel__grab')?.click();const pal=W.photo.palette||d.palette;const E=[[.602,.362,.062],[.772,.348,.066]];const a=[],e=[];
          const hsv=h=>{const [r,g,b]=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));return {g:g-Math.max(r,b),l:(r+g+b)/3}};
          for(let i=0;i<d.nums.length;i+=4){const x=d.nums[i]/2,y=d.nums[i+1]/2,c=d.nums[i+3];(E.some(([p,q,r])=>Math.hypot(x/d.n-p,(y/d.n-q)*1.3)<r)?e:a).push([x,y,c])}
          a.sort((p,q)=>(p[1]+40*Math.sin(p[0]/60))-(q[1]+40*Math.sin(q[0]/60)));
          const rank=c=>{const v=hsv(pal[c]);return v.g>12?2:(v.l<75?3:(1))}; e.sort((p,q)=>rank(p[2])-rank(q[2])||p[0]-q[0]);
          const sws=document.querySelectorAll('.sw--num');
          window.__fill=(L,i,j,ui)=>{for(;i<j&&i<L.length;i++){const[x,y,c]=L[i];if(ui&&sws[c]){sws[c].click();sws[c].scrollIntoView({inline:'center',block:'nearest'})}else S.setColor(pal[c]);P._fillAt(M+x*k,M+y*k)}P._requestFrame()};window.__a=a;window.__e=e;
          window.__zoom=(fx,fy,z)=>{const r=P.canvas.getBoundingClientRect();const X=fx*P.W,Y=fy*P.W;const v=P.view;const cx=v.tx+X*v.s,cy=v.ty+Y*v.s;P._zoomAt(r.left+cx,r.top+cy,z);P._requestFrame()};
          window.__pan=(fx,fy,t)=>{const r=P.canvas.getBoundingClientRect(),v=P.view;v.tx+=(r.width/2-(v.tx+fx*P.W*v.s))*t;v.ty+=(r.height*.40-(v.ty+fy*P.W*v.s))*t;P._requestFrame()};
          window.__art=async(n)=>{const q=await P.exportPNG({lines:false,guide:false});const u=new Uint8Array(await q.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)};
          return [a.length,e.length,e.map(q=>q[2]+1).join(' '),P.W,P.H]}'''); print(r,round(time.time()-t0,1),flush=True); A,E=r[0],r[1]
        import base64; cdp=c.new_cdp_session(g)
        shot=lambda f:open(f.replace('.png','.jpg'),'wb').write(base64.b64decode(cdp.send('Page.captureScreenshot',dict(format='jpeg',quality=96,optimizeForSpeed=True))['data']))
        def grid(js,*x): g.evaluate(js,*x); g.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
        g.wait_for_timeout(500); shot('rec/blank.png')
        for i in range(NP):
            u=lambda q:int(A*(q/NP)**1.25) if q<NP else A
            grid('([i,j])=>window.__fill(window.__a,i,j,false)',[u(i),u(i+1)]); shot(f'rec/paint/{i:03d}.png')
        g.wait_for_timeout(2000); shot('rec/noeyes.png'); import base64; open('rec/art_noeyes.png','wb').write(base64.b64decode(g.evaluate('()=>window.__art()'))); print('painted',round(time.time()-t0,1),flush=True)
        FX,FY,Z=.687,.40,2.6; n=0
        for i in range(NZ):
            grid('([x,y,z,t])=>{window.__zoom(x,y,z);window.__pan(x,y,t)}',[FX,FY,Z**(1/NZ),.22]); shot(f'rec/eyes/{n:03d}.png'); n+=1
        for i in range(NE):
            grid('([i,j])=>window.__fill(window.__e,i,j,true)',[E*i//NE,E*(i+1)//NE]); shot(f'rec/eyes/{n:03d}.png'); n+=1
        for i in range(NH): g.wait_for_timeout(60); shot(f'rec/eyes/{n:03d}.png'); n+=1
        open('rec/art_done.png','wb').write(base64.b64decode(g.evaluate('()=>window.__art()'))); print('done',n,round(time.time()-t0,1)); b.close()
finally: srv.terminate()
