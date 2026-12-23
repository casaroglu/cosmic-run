"""Real app stills: plane page painted with the Bucket. ui/{part,done}.png + ui/art_done.png"""
import subprocess,sys,os,time,json,base64; from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8952','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
R={z['i']:z['p'] for z in json.load(open('ui/regions.json'))}
Y,RD,BL,SK,CR='#d9c04a','#c8553a','#3b7ea8','#93c2dc','#f4ead2'
C={0:SK,4:'#ffffff',25:'#ffffff',26:'#ffffff',5:'#e8a33d',14:CR,20:RD,24:RD,10:BL,13:BL,22:RD,15:SK,16:SK,18:SK,19:SK,17:'#e8a33d',12:'#6b4a35',21:'#6b4a35',**{i:Y for i in(1,2,3,6,7,8,9,11)}}
J='([c,x,y])=>{const S=__bhStudio,P=S.painter;S.setColor(c);P._fillAt(x*P.W,y*P.H);P._requestFrame()}'
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True); g=c.new_page(); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://127.0.0.1:8952/index.html?nosw&noonb#/atolye/p/cocuk-ucak'); g.wait_for_timeout(4000); g.evaluate("()=>{__bhStudio.setTool('fill');document.querySelector('.panel__grab')?.click()}"); g.wait_for_timeout(900)
        for i,col in C.items(): g.evaluate(J,[col,R[i][1],R[i][2]]); g.wait_for_timeout(40)
        g.evaluate("c=>__bhStudio.setColor(c)",BL); g.wait_for_timeout(1500); g.screenshot(path='ui/part.png')
        g.evaluate(J,[BL,R[23][1],R[23][2]]); g.wait_for_timeout(1500); g.screenshot(path='ui/done.png')
        open('ui/art_done.png','wb').write(base64.b64decode(g.evaluate('''async()=>{const q=await window.__bhStudio.painter.exportPNG({lines:true,guide:false});const u=new Uint8Array(await q.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)}'''))); b.close()
finally: srv.terminate()
