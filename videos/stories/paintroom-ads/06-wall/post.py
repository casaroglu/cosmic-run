"""Assemble the ad. post.py out.mp4 | post.py --stills t1,t2,... (seconds)"""
import sys,json,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H,FPS=1080,1920,24; END=24.0; FULL=os.environ.get('FULL','full'); N=int(END*FPS); FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'
def F(s,w=900): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([w]); return f
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
TL=json.load(open('voice/timeline.json')); NAME=dict(mom=('MOM','#ffb59c'),mia=('MIA','#ffe08a'),leo=('LEO','#8fe0b8'))
Q=json.load(open(f'{FULL}/F.json')); X0,X1=Q[3][0]*W,Q[1][0]*W; Y0,Y1=(1-Q[3][1])*H,(1-Q[1][1])*H
yy,xx=np.mgrid[0:H,0:W]; vig=(1-.20*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.62,0,1)**1.5)[...,None].astype(np.float32); G=np.random.default_rng(1).normal(size=(6,H,W,1)).astype(np.float32)*1.5
def film(im,n): return Image.fromarray(np.clip(np.asarray(im.filter(ImageFilter.UnsharpMask(1.2,45,2)),np.float32)*vig+G[n%6],0,255).astype(np.uint8))
_c={}
def ui(p):
    if p not in _c:
        if len(_c)>4: _c.clear()
        _c[p]=Image.open(p).convert('RGB').resize((round(X1-X0)+4,round(Y1-Y0)+4),Image.LANCZOS)
    return _c[p]
PEN=json.load(open('ui/pen.json'))['pen']
def tablet(n):
    t=n/FPS+1e-6; base=film(Image.open(f'{FULL}/f{n:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),n); m=np.asarray(Image.open(f'{FULL}/m{n:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),float); qm=np.zeros((H,W)); qm[max(0,int(Y0)-2):int(Y1)+3,max(0,int(X0)-2):int(X1)+3]=1
    mk=Image.fromarray((np.clip((m[...,1]-np.maximum(m[...,0],m[...,2])-12)/18,0,1)*qm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)); o=np.asarray(mk.point(lambda v:255-v)).copy(); o[:int(Y0)+6]=0; o[int(Y1)-6:]=0; o[:,:int(X0)+6]=0; o[:,int(X1)-6:]=0; l=PEN[n-220][2]
    s=np.asarray(Image.fromarray(o).filter(ImageFilter.GaussianBlur(14+10*l)),float); s=np.roll(np.roll(s,int(20+26*l),0),-int(12+16*l),1)/255
    L=Image.new('RGB',(W,H)); L.paste(ui(f'ui/e/{n:04d}.png'),(round(X0)-2,round(Y0)-2)); L=Image.fromarray((np.asarray(L,np.float32)*(1-.42*s[...,None])).astype('uint8')); im=Image.composite(L,base,mk)
    z=1.0+.06*ss(220,288,n); w,h=W/z,H/z; return im.transform((W,H),Image.AFFINE,(1/z,0,(W-w)*.5,0,1/z,(H-h)*.42),Image.BICUBIC)
POS=dict(m1=(1740,104),m2=(1740,112),k1=(1770,96),m3=(1770,100),m4=(250,68),m5=(1780,104),l1=(1760,104)); HOLD=dict(m1=.10,m2=.12,k1=.8,m3=.35,m4=.5,m5=.15,l1=.45)
TXT=dict(m1="It’s quiet.",m2="TOO quiet.",k1="I made it PRETTY!",m3="It’s... beautiful.",m4="Next time, paint THIS one.",m5="Ahh. Quiet.",l1="...She started it.")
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
sys.path.insert(0,os.path.expanduser('~/cizgi/paintroom-end')); import endcard; EC=endcard.make(A1,['num/ck-unicorn','num/ck-agac-ev','num/ck-dinozor','num/ck-kediler','num/ck-balon'],'Kids mode. Your walls say thanks.',56)
S1=408
def frame(n):
    t=n/FPS+1e-6
    if n<S1:
        if 220<=n<288: return words(tablet(n),t)
        im=film(Image.open(f'{FULL}/f{n:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),n); return words(im,t)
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
