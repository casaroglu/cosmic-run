import subprocess,sys,os,time,json; from playwright.sync_api import sync_playwright; from PIL import Image,ImageDraw
srv=subprocess.Popen([sys.executable,'-m','http.server','8951','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.add_init_script('window.bhlog=()=>{}'); g.goto('http://127.0.0.1:8951/index.html?nosw&noonb#/atolye/p/cocuk-ucak'); g.wait_for_timeout(4000); g.evaluate("document.querySelector('.panel__grab')?.click()"); g.wait_for_timeout(700); g.screenshot(path='ui/blank.png')
        r=g.evaluate('''()=>{const P=__bhStudio.painter,W=P.W,H=P.H,L=P.labels;const best={};const f=(id)=>{};const o=P.regions.map((r,i)=>({i,s:r.size,b:[r.x0/W,r.y0/H,r.x1/W,r.y1/H]}));/* a point deep inside each region */
          const D=new Uint16Array(W*H);for(let y=1;y<H-1;y++)for(let x=1;x<W-1;x++){const k=y*W+x,i=L[k];if(i<0)continue;D[k]=1+Math.min(L[k-1]===i?D[k-1]:0,L[k-W]===i?D[k-W]:0)}for(let y=H-2;y>0;y--)for(let x=W-2;x>0;x--){const k=y*W+x,i=L[k];if(i<0)continue;D[k]=Math.min(D[k],1+(L[k+1]===i?D[k+1]:0),1+(L[k+W]===i?D[k+W]:0));if(!best[i]||D[k]>best[i][0])best[i]=[D[k],x/W,y/H]}
          return o.map(q=>({...q,p:best[q.i]}))}'''); json.dump(r,open('ui/regions.json','w'))
        im=Image.open('ui/blank.png').convert('RGB').crop((29,282,1611,1905)); d=ImageDraw.Draw(im); q=g.evaluate("()=>{const P=__bhStudio.painter,R=P.canvas.getBoundingClientRect(),v=P.view;return [R.left+v.tx,R.top+v.ty,v.s*P.W,v.s*P.H]}"); print(q)
        for z in r:
            if z['s']>300 and z['p']: x=(q[0]+z['p'][1]*q[2])*2-29; y=(q[1]+z['p'][2]*q[3])*2-282; d.ellipse((x-16,y-16,x+16,y+16),fill='#ffe08a'); d.text((x,y),str(z['i']),fill='red',anchor='mm',font_size=26)
        im.save('ui/map.jpg'); b.close()
finally: srv.terminate()
