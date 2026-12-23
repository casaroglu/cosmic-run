"""Paint whole app pages with the REAL watercolor tool, region by region. wc.py port id[,id..] -> wc/<id>.png"""
import subprocess,sys,os,time,base64; from playwright.sync_api import sync_playwright
port=sys.argv[1]; os.makedirs('wc',exist_ok=True); srv=subprocess.Popen([sys.executable,'-m','http.server',port,'--bind','127.0.0.1','--directory',os.path.expanduser('~/boyama kitabı')],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
JS='''async([id])=>{const S=window.__bhStudio,P=S.painter,B=await import('/js/imaging/pbn.js');S.setTool('watercolor');await new Promise(r=>setTimeout(r,500));document.querySelector('.panel__grab')?.click();P._requestFrame=()=>{};
const W=P.W,H=P.H,L=P.labels,n=P.regionCount;const nb=!B.isPbnPage(id);const t=nb?{width:W}:B.renderPbnThumb(id,W,{pale:false});const px=nb?null:t.getContext('2d').getImageData(0,0,t.width,t.height).data,k=t.width/W;
const bb=Array.from({length:n},()=>[1e9,1e9,-1,-1,0,0,0,0]);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=L[y*W+x];if(i<0)continue;const b=bb[i];if(x<b[0])b[0]=x;if(y<b[1])b[1]=y;if(x>b[2])b[2]=x;if(y>b[3])b[3]=y;b[4]++;if(!nb&&(x*7+y*13)%5==0){const q=(Math.floor(y*k)*t.width+Math.floor(x*k))*4;b[5]+=px[q];b[6]+=px[q+1];b[7]+=px[q+2];b[8]=(b[8]||0)+1}}
const seed=new Int32Array(n).fill(-1);for(let y=2;y<H-2;y+=1)for(let x=2;x<W-2;x+=1){const i=L[y*W+x];if(i>=0&&(seed[i]<0||(x*31+y*17)%97==0))seed[i]=y*W+x}
const st_=P.regions,PAL=[['#e8574a','#f6b21c','#f08a4b'],['#17a3b8','#9ccfe8','#2f86d8'],['#7a4aa8','#c79be0','#e55a93'],['#f6b21c','#f7dd8a','#ef7f2f'],['#2f9a74','#a8d8a0','#17a3b8'],['#1f5fb0','#8fc3ea','#7a4aa8']];
const man=(i)=>{const r=st_[i],R=Math.hypot(r.cx-W/2,r.cy-H/2)/(W/2),z=Math.round(Math.log2(r.size+1)*1.4),ring=Math.round(R*11);if(r.size>W*H*.02)return R<.2?'#f6b21c':'#d7ecf4';const p=PAL[Math.floor(ring/1.6)%PAL.length];return p[(z+ring)%3]};
const hex=nb?null:(b)=>'#'+[5,6,7].map(j=>Math.min(255,Math.round(b[j]/Math.max(1,b[8]||1))).toString(16).padStart(2,'0')).join('');
P.smartBoundary=true;P.toolState.watercolor.opacity=.92;const O=[...bb.keys()].filter(i=>bb[i][4]>12&&seed[i]>=0).sort((a,b)=>bb[b][4]-bb[a][4]);let c=0;
for(const i of O){const b=bb[i],w=b[2]-b[0],h=b[3]-b[1],sz=Math.max(26*W/1000,Math.min(170*W/1000,Math.min(w,h)*.75+20));P.setSize(sz);S.setColor(nb?man(i):hex(b));const sx=seed[i]%W,sy=Math.floor(seed[i]/W);const q=[{x:sx,y:sy,p:.9}];const st=sz*.42,rows=Math.max(1,Math.ceil(h/st)),dx=sz*.30,cols=Math.max(1,Math.ceil(w/dx));
 for(let r=0;r<=rows;r++){const y=b[1]+h*r/rows;for(let j=0;j<=cols;j++){const u=(r%2?cols-j:j)/cols;q.push({x:b[0]+w*u,y,p:.9})}}
 P.debugStroke(q);if(++c%40==0){P.debugDry();await new Promise(r=>setTimeout(r,0))}}
P.debugDry();const e=await P.exportPNG({lines:nb||__LINES__,guide:false});const u=new Uint8Array(await e.arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return [btoa(s),O.length,n,W,H]}'''.replace('__LINES__',os.environ.get('LINES_','true'))
try:
    time.sleep(1)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist']); c=b.new_context(viewport=dict(width=820,height=1180),device_scale_factor=2,locale='en-US',has_touch=True)
        for id in sys.argv[2].split(','):
            t0=time.time(); g=c.new_page(); g.set_default_timeout(280000); g.add_init_script('window.bhlog=()=>{}'); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'http://127.0.0.1:{port}/index.html?nosw&noonb#/atolye/p/{id}'); g.wait_for_function('window.__bhStudio&&window.__bhStudio.painter&&window.__bhStudio.painter.regionCount>0'); g.wait_for_timeout(2500); r=g.evaluate(JS,[id]); open(f'wc/{id}.png','wb').write(base64.b64decode(r[0])); print(id,r[1:],round(time.time()-t0,1),flush=True); g.close()
        b.close()
finally: srv.terminate()
