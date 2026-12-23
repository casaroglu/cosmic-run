"""Real app, kids mode, one finger: green band, tap blue, blue band. ui/e/NNNN.png for frames 220-287 + ui/pen.json (x,y,lift per frame, css px)"""
import subprocess,sys,os,time,json,math; from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8963','--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
ns={}; s=open('rec.py').read(); exec(s[s.index('R,O,Y'):s.index("try:")],ns); J=ns['J']; S1=ns['S1']; GR,BL=(262,1072),(378,1072); ease=lambda u:u*u*(3-2*u)
def arc(r,n,rev=False):
    P=[(410-r,622) for i in range(1)]+[(410-r*math.cos(a),622-r*math.sin(a)) for a in [math.pi*i/60 for i in range(61)]]+[(410+r,622) for i in range(1)]
    if rev: P=P[::-1]
    P=[p for i,p in enumerate(P) if i==0 or math.dist(p,P[i-1])>.01]; P=P[3:-3]; d=[0]; [d.append(d[-1]+math.dist(a,b)) for a,b in zip(P,P[1:])]; o=[]
    for k in range(n):
        u_=k/(n-1); q=d[-1]*(.65*u_+.35*ease(u_)); i=max(0,min(len(P)-2,sum(1 for v in d if v<=q)-1)); u=(q-d[i])/(d[i+1]-d[i]); o.append((P[i][0]+(P[i+1][0]-P[i][0])*u,P[i][1]+(P[i+1][1]-P[i][1])*u))
    return o
G_=arc(182,22); B_=arc(146,21,True)
def pol(p): return math.dist(p[:2],(410,622)),math.atan2(622-p[1],p[0]-410)
def scrib(a,b):   # child's zigzag inside the band between two finger positions
    (r0,q0),(r1,q1)=pol(a),pol(b); r=(r0+r1)/2; n=6; [g.mouse.move(410+(r+(7 if k%2 else -7)*(k<n))*math.cos(q0+(q1-q0)*k/n),622-(r+(7 if k%2 else -7)*(k<n))*math.sin(q0+(q1-q0)*k/n)) for k in range(1,n+1)]
def ends(r,left): return (410+(-r if left else r)*math.cos(math.radians(1)),622-r*math.sin(math.radians(1)))
mv=lambda a,b,n,h:[(a[0]+(b[0]-a[0])*ease(i/n),a[1]+(b[1]-a[1])*ease(i/n),max(0,h*math.sin(math.pi*i/n))) for i in range(1,n)]
PEN=[(G_[0][0]+60*(1-i/5),G_[0][1]+120*(1-i/5),.8*(1-i/5)) for i in range(5)]+[(*p,0) for p in G_]+mv(G_[-1],BL,9,.7)+[(*BL,0)]*2+mv(BL,B_[0],8,.7)+[(*p,0) for p in B_]; PEN+= [(B_[-1][0]+16*i,B_[-1][1]+30*i,min(1,.22*i)) for i in range(1,69-len(PEN))]
print(len(PEN)); g0,g1=5,5+len(G_); tb=g1+8; b0=tb+2+7; b1=b0+len(B_); json.dump(dict(pen=PEN,g=(g0,g1),tap=tb,b=(b0,b1)),open('ui/pen.json','w')); print(g0,g1,tb,b0,b1)
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US')
        c.add_init_script("window.bhlog=()=>{};try{const k='boyahane.settings.v1';const s=JSON.parse(localStorage.getItem(k)||'{}');s.kids=true;localStorage.setItem(k,JSON.stringify(s))}catch(e){}")
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://127.0.0.1:8963/index.html?nosw&noonb#/atolye/p/cocuk-gokkusagi'); g.wait_for_timeout(4000)
        g.evaluate("()=>__bhStudio.setTool('fill')"); [ (g.evaluate(J,list(q)),g.wait_for_timeout(60)) for q in S1]; g.wait_for_timeout(1000)
        g.locator('button:visible',has_text='Pastel').first.click(); g.locator('.kidsize').nth(2).click(); g.mouse.click(*GR); g.wait_for_timeout(900); g.mouse.move(300,1010); g.wait_for_timeout(700)
        for i,(x,y,l) in enumerate(PEN):
            if i in(g0,b0): S_=ends(182 if i==g0 else 146,i==g0); g.mouse.move(*S_); g.mouse.down(); scrib(S_,(x,y))
            elif g0<i<g1 or b0<i<b1:
                scrib(PEN[i-1],(x,y)); (scrib((x,y),ends(182 if i<g1 else 146,i>=g1)) if i in(g1-1,b1-1) else None)
            elif i==g1 or i==b1: g.mouse.up()
            elif i==tb: g.mouse.click(x,y)
            g.wait_for_timeout(25); g.screenshot(path=f'ui/e/{220+i:04d}.png')
        b.close()
finally: srv.terminate()
from PIL import Image
S=Image.new('RGB',(8*205,295))
for k,i in enumerate((0,12,20,27,36,46,56,67)): S.paste(Image.open(f'ui/e/{220+i:04d}.png').convert('RGB').resize((205,295)),(k*205,0))
S.save('ui/e.jpg')
