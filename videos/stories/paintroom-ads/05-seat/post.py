"""Assemble the ad. post.py out.mp4 | post.py --stills t1,t2,... (seconds)"""
import sys,json,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H,FPS=1080,1920,24; END=23.25; FULL=os.environ.get('FULL','full'); N=int(END*FPS); FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'
def F(s,w=900): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([w]); return f
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
TL=json.load(open('voice/timeline.json')); NAME=dict(gran=('GRANDMA','#d9b3ff'),boy=('TOMMY','#7fe3cf'),crowd=('EVERYONE','#7fe3cf'))
Q=json.load(open(f'{FULL}/F.json')); X0,X1=Q[3][0]*W,Q[1][0]*W; Y0,Y1=(1-Q[3][1])*H,(1-Q[1][1])*H
yy,xx=np.mgrid[0:H,0:W]; vig=(1-.20*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.62,0,1)**1.5)[...,None].astype(np.float32); G=np.random.default_rng(1).normal(size=(6,H,W,1)).astype(np.float32)*1.5
def film(im,n): return Image.fromarray(np.clip(np.asarray(im.filter(ImageFilter.UnsharpMask(1.2,45,2)),np.float32)*vig+G[n%6],0,255).astype(np.uint8))
_c={}
def ui(p):
    if p not in _c:
        if len(_c)>4: _c.clear()
        _c[p]=Image.open(p).convert('RGB').resize((round(X1-X0)+4,round(Y1-Y0)+4),Image.LANCZOS)
    return _c[p]
def lift(t):   # must follow pen() in anim.py: 0 = touching
    K=((6.0,1),(6.44,.25),(6.5,0),(6.6,0),(6.8,.7),(7.15,.8),(7.4,.2),(7.46,0),(7.56,0),(8.1,1),(10.0,.9),(10.3,.1),(10.36,0),(10.46,0),(10.95,1),(12,1))
    return float(np.interp(t,[k[0] for k in K],[k[1] for k in K]))
def screen_at(t):
    if t<6.52: return ui('ui/s0.png')
    if t<7.48: return ui('ui/s1.png')
    if t<10.38: return ui('ui/s2.png')
    return Image.blend(ui('ui/s2.png'),ui('ui/s3.png'),ss(10.36,10.56,t))
def tablet(n):
    t=n/FPS+1e-6; base=film(Image.open(f'{FULL}/f{n:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),n); m=np.asarray(Image.open(f'{FULL}/m{n:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),float); qm=np.zeros((H,W)); qm[max(0,int(Y0)-2):int(Y1)+3,max(0,int(X0)-2):int(X1)+3]=1
    mk=Image.fromarray((np.clip((m[...,1]-np.maximum(m[...,0],m[...,2])-12)/18,0,1)*qm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)); o=np.asarray(mk.point(lambda v:255-v)).copy(); o[:int(Y0)+6]=0; o[int(Y1)-6:]=0; o[:,:int(X0)+6]=0; o[:,int(X1)-6:]=0; l=lift(t)
    s=np.asarray(Image.fromarray(o).filter(ImageFilter.GaussianBlur(14+10*l)),float); s=np.roll(np.roll(s,int(20+26*l),0),-int(12+16*l),1)/255
    L=Image.new('RGB',(W,H)); L.paste(screen_at(t),(round(X0)-2,round(Y0)-2)); L=Image.fromarray((np.asarray(L,np.float32)*(1-.42*s[...,None])).astype('uint8')); im=Image.composite(L,base,mk)
    z=1.0+(.05*ss(144,204,n) if n<204 else .02+.07*ss(240,288,n)); w,h=W/z,H/z; return im.transform((W,H),Image.AFFINE,(1/z,0,(W-w)*.5,0,1/z,(H-h)*.45),Image.BICUBIC)
def bub():
    z=3; r=54; L=Image.new('RGBA',(2*r*z+30,2*r*z+90)); d=ImageDraw.Draw(L); c=r*z+15
    d.polygon([(c-34,c+r*z-26),(c+34,c+r*z-26),(c,c+r*z+48)],fill='white'); d.ellipse((c-r*z,c-r*z,c+r*z,c+r*z),fill='white')
    for q in(108,72,36): d.arc((c-q,c+52-q,c+q,c+52+q),222,318,fill='#33424f',width=20)
    d.ellipse((c-15,c+36,c+15,c+66),fill='#33424f'); d.line((c-88,c-72,c+88,c+92),fill='white',width=40); d.line((c-88,c-72,c+88,c+92),fill='#e0402f',width=24); return L
BUB=bub()
def nowifi(im,n):
    t=n/FPS; im=im.copy()
    for i,(k,(x,y)) in enumerate(json.load(open(f'{FULL}/f{n:04d}.json')).items()):
        z=(1+.10*max(0,np.sin(t*7+i*1.6))**3)/3; L=BUB.resize((round(BUB.width*z),round(BUB.height*z)),Image.LANCZOS); cx=min(W-68,max(68,x*W)); cy=max(75,(1-y)*H-52); im.paste(L,(round(cx-L.width/2),round(cy-L.height/2)),L)
    return im
POS=dict(t1=(1740,100),t1b=(1740,100),t2=(1700,68),g1=(1780,112),g2=(1800,92),c1=(1770,150),g3=(1740,78)); HOLD=dict(t1=.10,t1b=.45,t2=.35,g1=.18,g2=.6,c1=.45,g3=.08)
TXT=dict(t1="No internet.",t1b="We’re doomed.",t2="How do YOU have internet?",g1="I don’t.",g2="Red... or blue?",c1="BLUE!",g3="Personal space, please.")
def words(im,t):
    d=ImageDraw.Draw(im); s=next((s for s in TL['segs'] if s['s']-.05<=t<s['e']+HOLD.get(s['k'],.2)),None)
    if not s: return im
    y,z=POS[s['k']]; nm,c=NAME[s['sp']]; toks=TXT.get(s['k'],s['text']).split(); ws=[w for w in TL['words'] if w['k']==s['k']]; cur=max(0,sum(w['s']<=t+.03 for w in ws)-1); cur=int(round(cur*(len(toks)-1)/max(1,len(ws)-1)))
    k=ss(s['s']-.05,s['s']+.12,t); y+=14*(1-k); f=F(z); sp=d.textlength(' ',font=f); tw=sum(d.textlength(q,font=f) for q in toks)+sp*(len(toks)-1); x=(W-tw)/2
    d.text((W/2,y-z*.95),nm,font=F(38,800),fill=c,anchor='mm',stroke_width=6,stroke_fill='#1a1216')
    for j,q in enumerate(toks): d.text((x,y),q,font=f,fill='#ffd23f' if j==cur else 'white',stroke_width=10,stroke_fill='#1a1216',anchor='lm'); x+=d.textlength(q,font=f)+sp
    return im
icon=Image.open('/Users/canberkasaroglu/boyama kitabı/icons/icon-512.png').convert('RGBA').resize((168,168),Image.LANCZOS); mk=Image.new('L',(168,168)); ImageDraw.Draw(mk).rounded_rectangle((0,0,167,167),38,fill=255)
A1=Image.open('ui/art_done.png').convert('RGB')
sys.path.insert(0,os.path.expanduser('~/cizgi/paintroom-end')); import endcard; EC=endcard.make(A1,['wc/liman-kasabasi','num/sb-santorini','wc/sb-venedik','num/lavanta-tarlasi','wc/sb-papaganlar'],'Works without internet.',62)
S1=390
def frame(n):
    t=n/FPS+1e-6
    if n<S1:
        if 144<=n<204 or 240<=n<288: return words(tablet(n),t)
        im=film(Image.open(f'{FULL}/f{n:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),n); im=nowifi(im,n) if n<60 else im; return words(im,t)
    im=EC(t-S1/FPS); k=ss(S1/FPS,S1/FPS+.22,t)
    return im if k>=1 else Image.blend(film(Image.open(f'{FULL}/f{S1-1:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),n),im,k)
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
