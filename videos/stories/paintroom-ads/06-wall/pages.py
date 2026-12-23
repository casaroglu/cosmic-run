import subprocess,sys,os,time,json; from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8961','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=1,locale='en-US',has_touch=True)
        c.add_init_script("window.bhlog=()=>{};try{const k='boyahane.settings.v1';const s=JSON.parse(localStorage.getItem(k)||'{}');s.kids=true;localStorage.setItem(k,JSON.stringify(s))}catch(e){}")
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://127.0.0.1:8961/index.html?nosw&noonb#/'); g.wait_for_timeout(3000); g.screenshot(path='ui/home.png')
        for n in sys.argv[1:]:
            q=c.new_page(); q.goto(f'http://127.0.0.1:8961/index.html?nosw&noonb#/atolye/p/{n}'); q.wait_for_timeout(3200); q.screenshot(path=f'ui/p_{n}.png'); q.close()
        b.close()
finally: srv.terminate()
