"""Assemble the ad. post.py out.mp4 | post.py --stills t1,t2,... (seconds)"""
import sys,json,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H,FPS=1080,1920,24; END=25.0; N=int(END*FPS); FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'
def F(s,w=900): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([w]); return f
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
TL=json.load(open('voice/timeline.json')); NAME=dict(gran=('GRANDMA','#d9b3ff'),boy=('TOMMY','#7fe3cf'))
Q=json.load(open('sb/S1.json')); X0,X1=Q[3][0]*W,Q[1][0]*W; Y0,Y1=(1-Q[3][1])*H,(1-Q[1][1])*H
base=Image.open('sb/S1.png').convert('RGB'); m=np.asarray(Image.open('sb/S1_mask.png').convert('RGB'),float); mask=Image.fromarray((np.clip((m[...,1]-m[...,0]-12)/18,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))
yy,xx=np.mgrid[0:H,0:W]; vig=(1-.20*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.62,0,1)**1.5)[...,None].astype(np.float32); G=np.random.default_rng(1).normal(size=(6,H,W,1)).astype(np.float32)*1.5
def film(im,n): return Image.fromarray(np.clip(np.asarray(im.filter(ImageFilter.UnsharpMask(1.2,45,2)),np.float32)*vig+G[n%6],0,255).astype(np.uint8))
BASE=film(base,0); _c={}
def ui(p):
    if p not in _c:
        if len(_c)>6: _c.clear()
        _c[p]=Image.open(p).convert('RGB').resize((round(X1-X0)+4,round(Y1-Y0)+4),Image.LANCZOS)
    return _c[p]
def tablet(scr,z,cx,cy,n):
    L=Image.new('RGB',(W,H)); L.paste(scr,(round(X0)-2,round(Y0)-2)); im=Image.composite(L,BASE,mask)
    dx,dy=2.5*np.sin(n*.09),3*np.sin(n*.063+1); w,h=W/z,H/z; x=min(max(cx*W-w/2+dx,0),W-w); y=min(max(cy*H-h/2+dy,0),H-h)
    return im.transform((W,H),Image.AFFINE,(1/z,0,x,0,1/z,y),Image.BICUBIC)
def tap(scr,px,py,u):   # soft touch ring on the screen, px of the 1640x2360 capture
    if not 0<=u<=1: return scr
    s=scr.size[0]/1640; o=scr.copy().convert('RGBA'); v=Image.new('RGBA',o.size); r=(40+70*u)*s*1.2; a=int(150*(1-u)); ImageDraw.Draw(v).ellipse((px*s-r,py*s-r,px*s+r,py*s+r),fill=(15,116,128,a//2),outline=(15,116,128,a),width=4); return Image.alpha_composite(o,v).convert('RGB')
def words(im,t):
    d=ImageDraw.Draw(im)
    s=next((s for s in TL['segs'] if (s['s']-.04 if s['k']!='t1' else 0)<=t<s['e']+.28),None)
    if s:
        nm,c=NAME[s['sp']]; toks=s['text'].split(); ws=[w for w in TL['words'] if w['k']==s['k']]; cur=max(0,sum(w['s']<=t+.03 for w in ws)-1); cur=int(round(cur*(len(toks)-1)/max(1,len(ws)-1))); f=F(82); sp=d.textlength(' ',font=f); L=[[]]; 
        for i,q in enumerate(toks):
            if sum(d.textlength(toks[j],font=f)+sp for j in L[-1])+d.textlength(q,font=f)>900 or (toks[i-1].endswith(('...','dear.')) and i): L.append([])
            L[-1].append(i)
        y=1560 if len(L)>1 else 1600; d.text((W/2,y-88),nm,font=F(36,800),fill=c,anchor='mm',stroke_width=6,stroke_fill='#1a1216')
        for l in L:
            tw=sum(d.textlength(toks[j],font=f) for j in l)+sp*(len(l)-1); x=(W-tw)/2
            for j in l: d.text((x,y),toks[j],font=f,fill='#ffd23f' if j==cur else 'white',stroke_width=9,stroke_fill='#1a1216',anchor='lm'); x+=d.textlength(toks[j],font=f)+sp
            y+=98
    if 5.25<=t<8.3:
        q,t0=('One old photo.',5.25) if t<6.2 else ('Paint by number.',6.2); k=ss(t0,t0+.16,t); d.text((W/2,196+14*(1-k)),q,font=F(98),fill='white' if t<6.2 else '#ffd23f',anchor='mm',stroke_width=10,stroke_fill='#1a1216')
    return im
icon=Image.open('/Users/canberkasaroglu/boyama kitabı/icons/icon-512.png').convert('RGBA').resize((168,168),Image.LANCZOS); mk=Image.new('L',(168,168)); ImageDraw.Draw(mk).rounded_rectangle((0,0,167,167),38,fill=255)
A1=Image.open('rec/art_done.png').convert('RGB').resize((900,900),Image.LANCZOS); A0=Image.open('rec/art_noeyes.png').convert('RGB').resize((900,900),Image.LANCZOS)
sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).rectangle((98,300,982,1190),fill=(60,40,20,150)); sh=sh.filter(ImageFilter.GaussianBlur(26))
def card(t):
    im=Image.new('RGB',(W,H),'#efe6d2'); im.paste(sh,(0,0),sh); u=(t-18)/2; im.paste(A1.transform((900,900),Image.AFFINE,(1-.10*u,0,45*u*1.2,0,1-.10*u,45*u*.6),Image.BICUBIC),(90,270)); d=ImageDraw.Draw(im)
    im.paste(icon,(W//2-330,1250),mk); d.text((W//2-128,1306),'Paintroom',font=F(96),fill='#1d3a3f',anchor='lm'); d.text((W//2-124,1386),'on the App Store',font=F(44,700),fill='#0f7480',anchor='lm'); d.text((W/2,1520),'Paint the people you miss.',font=F(70),fill='#1d3a3f',anchor='mm'); return im
sys.path.insert(0,os.path.expanduser('~/cizgi/paintroom-end')); import endcard; EC=endcard.make(A1,['sb-lotus-golu', 'sb-tilki-uykusu', 'lavanta-tarlasi', 'sb-venedik', 'vazoda-sakayiklar'],'Paint the people you miss.',70)
def frame(n):
    t=n/FPS
    if t<3.0: z=1.0+.16*ss(0,3.0,t)*1; return words(tablet(ui('rec/noeyes.png' if os.path.exists('rec/noeyes.png') else 'rec/noeyes.jpg'),1.0+.40*ss(.2,3,t),.5+.10*ss(.2,3,t),.5-.14*ss(.2,3,t),n),t)
    if t<5.2 or 11.2<=t<18.0: return words(film(Image.open(f'full_v4/f{n:04d}.png').convert('RGB'),n),t)
    if t<7.0:   # import screen: photo -> tap "By numbers" -> numbered page (cross-dissolve between two real screens)
        a,b=ui('rec/imp_trace.png'),ui('rec/imp_num.png'); s=Image.blend(a,b,ss(6.1,6.45,t)) if t>6.1 else a; s=tap(s,328,1760,(t-5.95)/.45); return words(tablet(s,1.06+.05*ss(5.2,7,t),.5,.42,n),t)
    if t<8.4: i=min(33,int((t-7.0)*FPS)); return words(tablet(ui(f'rec/paint/{i:03d}.jpg'),1.10,.5,.40,n),t)
    if t<11.2: i=int(round((n-8.4*FPS)/(2.8*FPS-1)*91)); i=min(91,max(0,i)); return words(tablet(ui(f'rec/eyes/{i:03d}.jpg'),1.10+.32*ss(8.6,11.2,t),.5,.33,n),t)
    im=EC(t-18.0); k=ss(18.0,18.25,t)
    return im if k>=1 else Image.blend(film(Image.open('full_v4/f0431.png').convert('RGB'),n),im,k)
if sys.argv[1]=='--stills':
    T=[float(x) for x in sys.argv[2].split(',')]; S=Image.new('RGB',(len(T[:7])*290,((len(T)+6)//7)*516))
    for i,t in enumerate(T): S.paste(frame(int(round(t*FPS))).resize((290,516),Image.LANCZOS),((i%7)*290,(i//7)*516))
    S.save('post_sheet.jpg',quality=91); sys.exit()
def job(n): return frame(n).tobytes()
if __name__=='__main__':
    import multiprocessing as mp
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','voice/mix.wav','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    with mp.get_context('fork').Pool(int(os.environ.get('W',4))) as P:
        for q in P.imap(job,range(N),chunksize=6): p.stdin.write(q)
    p.stdin.close(); print('ok',N,'rc',p.wait())
