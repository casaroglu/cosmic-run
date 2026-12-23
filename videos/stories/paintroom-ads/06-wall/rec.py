"""Real app, kids mode, rainbow page. ui/s0..s3.png + ui/art_done.png"""
import subprocess,sys,os,time,base64; from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8962','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
R,O,Y,LG,G,T,B,V,P='#e53935 #fb8c22 #fdd835 #8bc34a #2e9d57 #26b8d0 #1e7fe0 #7e57c2 #ec5fa5'.split()
S1=[(.5,.222,R),(.5,.270,O),(.5,.316,Y),(.851,.152,Y)]; S2=[(.5,.361,G),(.5,.407,B)]; S3=[(.5,.452,V),(.5,.566,P),(.149,.18,P),(.26,.111,R),(.134,.942,LG),(.134,.715,'#bfe3f5'),(.866,.715,'#bfe3f5')]+[(x,y,B) for x,y in((.149,.81),(.245,.843),(.338,.81),(.66,.81),(.755,.843),(.85,.81))]+[(.5,.80,Y)]+[(.5+.040*__import__('math').cos(a),.80+.040*__import__('math').sin(a),R) for a in(-1.57,-.31,.94,2.2,3.46)]+[(.46,.905,G),(.54,.905,G)]
J='([x,y,c])=>{const S=__bhStudio,P=S.painter;S.setColor(c);P._fillAt(x*P.W,y*P.H);P._requestFrame()}'
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True)
        c.add_init_script("window.bhlog=()=>{};try{const k='boyahane.settings.v1';const s=JSON.parse(localStorage.getItem(k)||'{}');s.kids=true;localStorage.setItem(k,JSON.stringify(s))}catch(e){}")
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://127.0.0.1:8962/index.html?nosw&noonb#/atolye/p/cocuk-gokkusagi'); g.wait_for_timeout(4000); g.screenshot(path='ui/s0.png'); g.evaluate("()=>__bhStudio.setTool('fill')"); g.wait_for_timeout(500)
        for i,L in enumerate((S1,S2,S3)):
            for q in L: g.evaluate(J,list(q)); g.wait_for_timeout(60)
            g.wait_for_timeout(1300); g.screenshot(path=f'ui/s{i+1}.png')
        open('ui/art_done.png','wb').write(base64.b64decode(g.evaluate('''async()=>{const q=await window.__bhStudio.painter.exportPNG({lines:true,guide:false});const u=new Uint8Array(await q.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)}'''))); b.close()
finally: srv.terminate()
