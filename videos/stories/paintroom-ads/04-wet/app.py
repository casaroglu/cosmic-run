"""Real app stills, watercolor on the whale page: ui/{blank,leak,part,done}.png + art_done.png"""
import subprocess,sys,os,time,base64; from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8937','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
JS='''async()=>{const S=window.__bhStudio,P=S.painter;S.setTool('watercolor');await new Promise(r=>setTimeout(r,500));document.querySelector('.panel__grab')?.click();
window.__s=(sb,c,sz,pts,op=.9,t='watercolor')=>{P.smartBoundary=sb;if(P.tool!==t)S.setTool(t);P.setSize(sz*P.W/1000);P.toolState[t].opacity=op;S.setColor(c);P.debugStroke(pts.map(([x,y,q])=>({x:x*P.W,y:y*P.H,p:q||.8})));P._requestFrame()};
window.__z=(sx,sy,x0,y0,x1,y1,r)=>{const q=[[sx,sy,.8]];for(let i=0;i<=r;i++){const y=y0+(y1-y0)*i/r;for(let j=0;j<=14;j++){const u=i%2?1-j/14:j/14;q.push([x0+(x1-x0)*u,y+.010*Math.sin(j*1.1+i),.8])}}return q};
window.__drip=(x,y0,y1)=>{const q=[];for(let i=0;i<=20;i++){const t=i/20;q.push([x+.012*Math.sin(t*7+x*30),y0+(y1-y0)*t,.45+.5*t*t])}return q}}'''
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); U='http://127.0.0.1:8937/index.html?nosw&noonb#/atolye/p/cocuk-balina'
        def page(): g=c.new_page(); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e)); g.goto(U); g.wait_for_timeout(3000); g.evaluate(JS); g.wait_for_timeout(700); return g
        g=page(); g.screenshot(path='ui/blank.png')
        g.evaluate('''()=>{__s(false,'#1f6fd0',150,__z(.2,.5,.16,.40,.82,.60,3),.95);__s(false,'#18a6c4',120,__z(.3,.55,.22,.50,.76,.66,2),.9);for(const [x,a,b] of [[.24,.6,.80],[.40,.62,.93],[.55,.6,.84],[.70,.6,.90]])__s(false,'#1f6fd0',46,__drip(x,a,b),.95)}'''); g.wait_for_timeout(350); g.screenshot(path='ui/leak.png'); g.close(); g=page()
        A='''__s(true,'#2f86d8',120,__z(.4,.45,.1,.33,.8,.64,7),.85);__s(true,'#123f9a',80,__z(.4,.36,.2,.33,.7,.39,1),.8);__s(true,'#2f86d8',90,__z(.85,.48,.7,.36,.88,.62,5),.85);'''
        B='''__s(true,'#17a3b8',120,__z(.2,.85,.02,.74,.98,.90,4),.9);__s(true,'#0f5f96',110,__z(.2,.95,.02,.88,.98,.99,3),.9);__s(true,'#f6b21c',90,__z(.82,.17,.74,.09,.90,.25,4),.95);__s(true,'#9ccfe8',70,__z(.2,.16,.05,.08,.34,.20,3),.8);
        for(const [x,y] of [[.41,.2],[.35,.26],[.47,.26]])__s(true,'#35b6d6',60,__z(x,y,.3,.15,.52,.31,4),.85);for(const [x,y] of [[.78,.32],[.89,.32]])__s(true,'#123f9a',60,__z(x,y,.72,.26,.95,.37,3),.85);__s(true,'#f08a4b',50,__z(.8,.825,.74,.79,.85,.86,3),.95);__s(true,'#bfe3f2',90,__z(.3,.64,.14,.6,.7,.72,4),.8);__s(true,'#bfe3f2',90,__z(.6,.68,.45,.6,.80,.74,4),.8);__s(true,'#123f9a',50,__z(.41,.70,.35,.63,.47,.76,3),.8)'''
        g.evaluate('()=>{'+A+'}'); g.wait_for_timeout(300); g.screenshot(path='ui/part.png'); g.evaluate('()=>{'+B+'}'); g.wait_for_timeout(300); g.screenshot(path='ui/done.png')
        open('ui/art_done.png','wb').write(base64.b64decode(g.evaluate('''async()=>{const q=await window.__bhStudio.painter.exportPNG({lines:true,guide:false});const u=new Uint8Array(await q.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)}'''))); b.close()
finally: srv.terminate()
