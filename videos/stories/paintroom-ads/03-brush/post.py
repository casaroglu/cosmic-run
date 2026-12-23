"""Assemble the ad. post.py out.mp4 | post.py --stills t1,t2,... (seconds)"""
import sys,json,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H,FPS=1080,1920,24; END=24.4; N=int(END*FPS); FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'
def F(s,w=900): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([w]); return f
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
TL=json.load(open('voice/timeline.json')); NAME=dict(gran=('GRANDMA','#d9b3ff'),boy=('TOMMY','#7fe3cf'))
Q=json.load(open('sb/F.json')); X0,X1=Q[3][0]*W,Q[1][0]*W; Y0,Y1=(1-Q[3][1])*H,(1-Q[1][1])*H
yy,xx=np.mgrid[0:H,0:W]; vig=(1-.20*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.62,0,1)**1.5)[...,None].astype(np.float32); G=np.random.default_rng(1).normal(size=(6,H,W,1)).astype(np.float32)*1.5
def film(im,n): return Image.fromarray(np.clip(np.asarray(im.filter(ImageFilter.UnsharpMask(1.2,45,2)),np.float32)*vig+G[n%6],0,255).astype(np.uint8))
_c={}
def ui(p):
    if p not in _c:
        if len(_c)>6: _c.clear()
        _c[p]=Image.open(p).convert('RGB').resize((round(X1-X0)+4,round(Y1-Y0)+4),Image.LANCZOS)
    return _c[p]
PEN=json.load(open('rec/pen.json')); T0=10.9
def tablet(n):
    k=min(95,max(0,n-262)); base=film(Image.open(f'full/f{n:04d}.png').convert('RGB'),n); m=np.asarray(Image.open(f'full/m{n:04d}.png').convert('RGB'),float); mk=Image.fromarray((np.clip((m[...,1]-m[...,0]-12)/18,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))
    o=np.asarray(mk.point(lambda v:255-v)).copy(); o[:int(Y0)+6]=0; o[int(Y1)-6:]=0; o[:,:int(X0)+6]=0; o[:,int(X1)-6:]=0; l=PEN['pen'][k][2]; s=np.asarray(Image.fromarray(o).filter(ImageFilter.GaussianBlur(14+10*l)),float); s=np.roll(np.roll(s,int(20+26*l),0),-int(12+16*l),1)/255
    scr=ui(f'rec/f{k:03d}.jpg')
    for f in(PEN['F1'],PEN['F2']): scr=tap(scr,PEN['pen'][f][0]*2,PEN['pen'][f][1]*2,(k-f)/12)
    L=Image.new('RGB',(W,H)); L.paste(scr,(round(X0)-2,round(Y0)-2)); L=Image.fromarray((np.asarray(L,np.float32)*(1-.42*s[...,None])).astype('uint8')); im=Image.composite(L,base,mk)
    z=1.0+.05*ss(262,358,n); w,h=W/z,H/z; return im.transform((W,H),Image.AFFINE,(1/z,0,(W-w)*.5,0,1/z,(H-h)*.40),Image.BICUBIC)
def tap(scr,px,py,u):   # soft touch ring on the screen, px of the 1640x2360 capture
    if not 0<=u<=1: return scr
    s=scr.size[0]/1640; o=scr.copy().convert('RGBA'); v=Image.new('RGBA',o.size); r=(40+70*u)*s*1.2; a=int(150*(1-u)); ImageDraw.Draw(v).ellipse((px*s-r,py*s-r,px*s+r,py*s+r),fill=(15,116,128,a//2),outline=(15,116,128,a),width=4); return Image.alpha_composite(o,v).convert('RGB')
POS=dict(t1=(1790,104),g1=(1790,104),g2=(1400,118),t2=(1500,66),g3=(1800,92),g4=(1760,112),g5=(1760,100),g6=(1740,88)); HOLD=dict(t1=.2,g1=.35,g2=.55,t2=.45,g3=.3,g4=.4,g5=.4,g6=.45)
# circle around the tiny 33
q=[(x*W,(1-y)*H) for x,y in json.load(open('sb/C.json'))]; CX=q[3][0]+(q[2][0]-q[3][0])*(38.4+.796*1523.2)/1600; CY=q[3][1]+(q[0][1]-q[3][1])*(38.4+.330*1523.2)/1600
def circle(im,t):
    u=ss(6.55,6.8,t)*(1-ss(7.72,7.80,t))
    if u<=0: return im
    d=ImageDraw.Draw(im); r=62+40*(1-u)+2.5*np.sin(t*9)
    for w_,c in((20,'#1a1216'),(10,'#ff3d2e')): d.ellipse((CX-r-w_/2,CY-r-w_/2,CX+r+w_/2,CY+r+w_/2),outline=c,width=w_)
    return im
# paint hits the lens
_r=np.random.default_rng(8); _a=np.linspace(0,2*np.pi,721)[:-1]; _sp=sum(_r.uniform(.4,1)*np.cos(k_*_a+_r.uniform(0,6.3))/k_**.55 for k_ in range(5,34)); _sp=(_sp-_sp.min())/(_sp.max()-_sp.min()); BLB=[(_r.uniform(0,6.28),_r.uniform(.85,1.35),_r.uniform(14,58)) for _ in range(46)]
_st=np.convolve(_r.normal(size=H+400),np.ones(7)/7,'same'); _st=_st[np.clip((yy+.09*xx).astype(int),0,H+399)]; PAINT=Image.fromarray(np.clip(np.array([246,164,28.])*(1+.16*_st)[...,None],0,255).astype('uint8'))
def splash(im,t):
    if t<8.10: return im
    u=min(1,(t-8.10)/.20)**.7; R=1750*u; mk_=Image.new('L',(W,H)); d=ImageDraw.Draw(mk_); x0,y0=560,1080; d.polygon([(x0+R*(.55+.6*s_)*np.cos(a_),y0+R*(.55+.6*s_)*np.sin(a_)) for a_,s_ in zip(_a,_sp)],fill=255)
    for a_,k_,r_ in BLB: x,y=x0+R*k_*np.cos(a_),y0+R*k_*np.sin(a_); d.ellipse((x-r_,y-r_,x+r_,y+r_),fill=255)
    if t>8.29: return PAINT
    mk_=mk_.filter(ImageFilter.GaussianBlur(1.5)); sh_=Image.fromarray(np.roll(np.asarray(mk_.filter(ImageFilter.GaussianBlur(12))),14,0)); im=Image.composite(Image.blend(im,Image.new('RGB',(W,H)),.35),im,sh_); return Image.composite(PAINT,im,mk_)
def words(im,t):
    d=ImageDraw.Draw(im); s=next((s for s in TL['segs'] if s['s']-.05<=t<s['e']+HOLD.get(s['k'],.2)),None)
    if not s: return im
    y,z=POS[s['k']]; nm,c=NAME[s['sp']]; toks=s['text'].split(); ws=[w for w in TL['words'] if w['k']==s['k']]; cur=max(0,sum(w['s']<=t+.03 for w in ws)-1); cur=int(round(cur*(len(toks)-1)/max(1,len(ws)-1)))
    if s['k']=='t2': f_=F(z)
    k=ss(s['s']-.05,s['s']+.12,t); y+=14*(1-k); f=F(z); sp=d.textlength(' ',font=f); tw=sum(d.textlength(q,font=f) for q in toks)+sp*(len(toks)-1); x=(W-tw)/2
    if s['k'] not in('g5',): d.text((W/2,y-z*.95),nm,font=F(38,800),fill=c,anchor='mm',stroke_width=6,stroke_fill='#1a1216')
    for j,q in enumerate(toks): d.text((x,y),q,font=f,fill='#ffd23f' if j==cur else 'white',stroke_width=10,stroke_fill='#1a1216',anchor='lm'); x+=d.textlength(q,font=f)+sp
    return im
icon=Image.open('/Users/canberkasaroglu/boyama kitabı/icons/icon-512.png').convert('RGBA').resize((168,168),Image.LANCZOS); mk=Image.new('L',(168,168)); ImageDraw.Draw(mk).rounded_rectangle((0,0,167,167),38,fill=255)
A1=Image.open('ui/done.png').convert('RGB').crop((29,282,1611,1864)).resize((900,900),Image.LANCZOS)
sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).rectangle((98,300,982,1190),fill=(60,40,20,150)); sh=sh.filter(ImageFilter.GaussianBlur(26))
def card(t):
    im=Image.new('RGB',(W,H),'#efe6d2'); im.paste(sh,(0,0),sh); u=(t-17.4)/2.6; im.paste(A1.transform((900,900),Image.AFFINE,(1-.025*u,0,11*u,0,1-.025*u,11*u),Image.BICUBIC),(90,270)); d=ImageDraw.Draw(im)
    im.paste(icon,(W//2-330,1250),mk); d.text((W//2-128,1306),'Paintroom',font=F(96),fill='#1d3a3f',anchor='lm'); d.text((W//2-124,1386),'on the App Store',font=F(44,700),fill='#0f7480',anchor='lm'); d.text((W/2,1520),'Paint by numbers. No mess.',font=F(68),fill='#1d3a3f',anchor='mm'); return im
sys.path.insert(0,os.path.expanduser('~/cizgi/paintroom-end')); import endcard; EC=endcard.make(A1,['num/sb-santorini', 'num/sb-japon-bahcesi', 'num/tavus-kusu', 'num/lavanta-tarlasi', 'num/sb-kolibri'],'Paint by numbers. No mess.',68)
def frame(n):
    t=n/FPS+1e-6
    if t<17.4:
        if 10.9<=t<14.9: return words(tablet(n),t)
        im=film(Image.open(f'full/f{n:04d}.png').convert('RGB'),n)
        if 5.9<=t<8.4: im=splash(circle(im,t),t)
        return words(im,t)
    im=EC(t-17.4); k=ss(17.4,17.62,t)
    return im if k>=1 else Image.blend(film(Image.open('full/f0417.png').convert('RGB'),n),im,k)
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
