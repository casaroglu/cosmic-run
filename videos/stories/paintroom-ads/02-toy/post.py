"""Assemble the ad. post.py out.mp4 | post.py --stills t1,t2,... (seconds)"""
import sys,json,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H,FPS=1080,1920,24; END=24.0; N=int(END*FPS); FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'
def F(s,w=900): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([w]); return f
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
TL=json.load(open('voice/timeline.json')); NAME=dict(gran=('GRANDMA','#d9b3ff'),mia=('MIA','#ffb37a'))
Q=json.load(open('sb/K3.json')); X0,X1=Q[3][0]*W,Q[1][0]*W; Y0,Y1=(1-Q[3][1])*H,(1-Q[1][1])*H
base=Image.open('sb/K3.png').convert('RGB'); m=np.asarray(Image.open('sb/K3_mask.png').convert('RGB'),float); mask=Image.fromarray((np.clip((m[...,1]-m[...,0]-12)/18,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))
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
POS=dict(m1=(196,112),g1=(1590,84),m2=(1610,112),m3=(196,98),m4=(196,112),m5=(196,112),m6=(196,132)); HOLD=dict(m1=.9,m2=.18,m3=.7,m4=1.3,m5=.35,m6=.65)
def clean(im,y0,y1):   # smooth the render noise inside the open mouth (dark areas of the face region only)
    b=(420,y0,860,y1); c=im.crop(b); md=c.filter(ImageFilter.MedianFilter(7)); k=md.convert('L').point(lambda v:255 if v<88 else 0).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)); c.paste(md,(0,0),k); im.paste(c,b); return im
def words(im,t):
    d=ImageDraw.Draw(im); s=next((s for s in TL['segs'] if (s['s']-.05 if s['k']!='m1' else 0)<=t<s['e']+HOLD.get(s['k'],.2)),None)
    if not s: return im
    y,z=POS[s['k']]; nm,c=NAME[s['sp']]; toks=s['text'].replace('Bunny!','BUNNY!').split(); ws=[w for w in TL['words'] if w['k']==s['k']]; cur=max(0,sum(w['s']<=t+.03 for w in ws)-1); cur=int(round(cur*(len(toks)-1)/max(1,len(ws)-1)))
    k=1 if s['k']=='m1' else ss(s['s']-.05,s['s']+.12,t); y+=14*(1-k); f=F(z); sp=d.textlength(' ',font=f); tw=sum(d.textlength(q,font=f) for q in toks)+sp*(len(toks)-1); x=(W-tw)/2
    if s['k'] in('m1','g1','m2','m6'): d.text((W/2,y-z*.95),nm,font=F(38,800),fill=c,anchor='mm',stroke_width=6,stroke_fill='#1a1216')
    for j,q in enumerate(toks): d.text((x,y),q,font=f,fill='#ffd23f' if j==cur else 'white',stroke_width=10,stroke_fill='#1a1216',anchor='lm'); x+=d.textlength(q,font=f)+sp
    return im
icon=Image.open('/Users/canberkasaroglu/boyama kitabı/icons/icon-512.png').convert('RGBA').resize((168,168),Image.LANCZOS); mk=Image.new('L',(168,168)); ImageDraw.Draw(mk).rounded_rectangle((0,0,167,167),38,fill=255)
A1=Image.open('rec/art_sq.png').convert('RGB').resize((900,900),Image.LANCZOS)
sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).rectangle((98,300,982,1190),fill=(60,40,20,150)); sh=sh.filter(ImageFilter.GaussianBlur(26))
def card(t):
    im=Image.new('RGB',(W,H),'#efe6d2'); im.paste(sh,(0,0),sh); u=(t-17)/2.5; im.paste(A1.transform((900,900),Image.AFFINE,(1-.025*u,0,11*u,0,1-.025*u,11*u),Image.BICUBIC),(90,270)); d=ImageDraw.Draw(im)
    im.paste(icon,(W//2-330,1250),mk); d.text((W//2-128,1306),'Paintroom',font=F(96),fill='#1d3a3f',anchor='lm'); d.text((W//2-124,1386),'on the App Store',font=F(44,700),fill='#0f7480',anchor='lm'); d.text((W/2,1520),'Trace the things you love.',font=F(70),fill='#1d3a3f',anchor='mm'); return im
sys.path.insert(0,os.path.expanduser('~/cizgi/paintroom-end')); import endcard; EC=endcard.make(A1,['sb-tilki-uykusu', 'r6-mandala-nilufer', 'sb-papaganlar', 'sb-kaplumbaga', 'sb-kolibri'],'Trace the things you love.',70)
def frame(n):
    t=n/FPS
    if t<6.25 or 13.0<=t<17.0: return words(film(clean(Image.open(f'full/f{n:04d}.png').convert('RGB'),*((780,1010) if t<6.25 else (1040,1300 if t<14 else 1200))),n),t)
    if t<13.0:
        if t<8.3: i=round(22*min(1,max(0,(t-6.75)/1.1))); p=f'rec/fade/{i:03d}.jpg'; z,cx,cy=1.04+.05*ss(6.25,8.3,t),.5,.42
        elif t<9.95: i=min(35,int((t-8.3)/1.6*36)); p=f'rec/draw/{i:03d}.jpg'; z,cx,cy=1.09+.03*ss(8.3,9.6,t),.5,.42-.02*ss(8.3,9.6,t)
        elif t<11.45: i=36+min(39,int((t-9.95)/1.4*40)); p=f'rec/draw/{i:03d}.jpg'; z,cx,cy=1.12,.5,.40
        else: i=int((t-11.45)*FPS); p=f'rec/hide/{i:03d}.jpg' if i<8 else 'rec/done.jpg'; z,cx,cy=1.12+.04*ss(11.45,12.8,t),.5,.40
        return words(tablet(ui(p),z,cx,cy,n),t)
    im=EC(t-17.0); k=ss(17.0,17.22,t)
    return im if k>=1 else Image.blend(film(Image.open('full/f0407.png').convert('RGB'),n),im,k)
if sys.argv[1]=='--stills':
    T=[float(x) for x in sys.argv[2].split(',')]; S=Image.new('RGB',(len(T[:7])*290,((len(T)+6)//7)*516))
    for i,t in enumerate(T): S.paste(frame(int(round(t*FPS))).resize((290,516),Image.LANCZOS),((i%7)*290,(i//7)*516))
    S.save('post_sheet.jpg',quality=91); sys.exit()
def job(n): return frame(n).tobytes()
if __name__=='__main__':
    import multiprocessing as mp
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','voice/mix.wav','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    with mp.get_context('fork').Pool(int(os.environ.get("W",4))) as P:
        for q in P.imap(job,range(N),chunksize=6): p.stdin.write(q)
    p.stdin.close(); print('ok',N,'rc',p.wait())
