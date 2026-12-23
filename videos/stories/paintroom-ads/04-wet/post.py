"""Assemble the ad. post.py out.mp4 | post.py --stills t1,t2,... (seconds)"""
import sys,json,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
W,H,FPS=1080,1920,24; END=24.0; FULL=os.environ.get('FULL','full'); N=int(END*FPS); FT='/Users/canberkasaroglu/cizgi/ai-future-long/fonts/Nunito.ttf'
def F(s,w=900): f=ImageFont.truetype(FT,s); f.set_variation_by_axes([w]); return f
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
TL=json.load(open('voice/timeline.json')); NAME=dict(gran=('GRANDMA','#d9b3ff'),boy=('TOMMY','#7fe3cf'))
Q=json.load(open('sb/F.json')); X0,X1=Q[3][0]*W,Q[1][0]*W; Y0,Y1=(1-Q[3][1])*H,(1-Q[1][1])*H
yy,xx=np.mgrid[0:H,0:W]; vig=(1-.20*np.clip(np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2))-.62,0,1)**1.5)[...,None].astype(np.float32); G=np.random.default_rng(1).normal(size=(6,H,W,1)).astype(np.float32)*1.5
def film(im,n): return Image.fromarray(np.clip(np.asarray(im.filter(ImageFilter.UnsharpMask(1.2,45,2)),np.float32)*vig+G[n%6],0,255).astype(np.uint8))
_c={}
def ui(p):
    if p not in _c:
        if len(_c)>4: _c.clear()
        _c[p]=Image.open(p).convert('RGB').resize((round(X1-X0)+4,round(Y1-Y0)+4),Image.LANCZOS)
    return _c[p]
PEN=json.load(open('rec/pen.json'))['pen']
def tablet(n):
    B=n<96; k=n-51 if B else n-240; base=film(Image.open(f'{FULL}/f{n:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),n); m=np.asarray(Image.open(f'{FULL}/m{n:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),float); qm=np.zeros((H,W)); qm[max(0,int(Y0)-2):int(Y1)+3,max(0,int(X0)-2):int(X1)+3]=1
    mk=Image.fromarray((np.clip((m[...,1]-np.maximum(m[...,0],m[...,2])-12)/18,0,1)*qm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)); o=np.asarray(mk.point(lambda v:255-v)).copy(); o[:int(Y0)+6]=0; o[int(Y1)-6:]=0; o[:,:int(X0)+6]=0; o[:,int(X1)-6:]=0; l=.25 if B else PEN[k][2]
    s=np.asarray(Image.fromarray(o).filter(ImageFilter.GaussianBlur(14+10*l)),float); s=np.roll(np.roll(s,int(20+26*l),0),-int(12+16*l),1)/255
    L=Image.new('RGB',(W,H)); L.paste(ui(f"rec/{'B' if B else 'F'}{k:03d}.jpg"),(round(X0)-2,round(Y0)-2)); L=Image.fromarray((np.asarray(L,np.float32)*(1-.42*s[...,None])).astype('uint8')); im=Image.composite(L,base,mk)
    z=1.0+(.07*ss(51,96,n) if B else .05*ss(240,312,n)); w,h=W/z,H/z; return im.transform((W,H),Image.AFFINE,(1/z,0,(W-w)*.5,0,1/z,(H-h)*.45),Image.BICUBIC)
POS=dict(t1=(1700,84),t2=(1700,104),g1=(1790,84),t3=(1760,112),g2=(1700,104)); HOLD=dict(t1=.45,t2=.3,g1=.13,t3=.3,g2=.4); TXT=dict(t1="Grandma! It’s LEAKING!",t2="It’s... dry?",g1="It’s watercolor, dear.",g2="Now THAT is wet.")
def words(im,t):
    d=ImageDraw.Draw(im); s=next((s for s in TL['segs'] if s['s']-.05<=t<s['e']+HOLD.get(s['k'],.2)),None)
    if not s: return im
    y,z=POS[s['k']]; nm,c=NAME[s['sp']]; toks=TXT.get(s['k'],s['text']).split(); ws=[w for w in TL['words'] if w['k']==s['k']]; cur=max(0,sum(w['s']<=t+.03 for w in ws)-1); cur=int(round(cur*(len(toks)-1)/max(1,len(ws)-1)))
    k=ss(s['s']-.05,s['s']+.12,t); y+=14*(1-k); f=F(z); sp=d.textlength(' ',font=f); tw=sum(d.textlength(q,font=f) for q in toks)+sp*(len(toks)-1); x=(W-tw)/2
    d.text((W/2,y-z*.95),nm,font=F(38,800),fill=c,anchor='mm',stroke_width=6,stroke_fill='#1a1216')
    for j,q in enumerate(toks): d.text((x,y),q,font=f,fill='#ffd23f' if j==cur else 'white',stroke_width=10,stroke_fill='#1a1216',anchor='lm'); x+=d.textlength(q,font=f)+sp
    return im
icon=Image.open('/Users/canberkasaroglu/boyama kitabı/icons/icon-512.png').convert('RGBA').resize((168,168),Image.LANCZOS); mk=Image.new('L',(168,168)); ImageDraw.Draw(mk).rounded_rectangle((0,0,167,167),38,fill=255)
A1=Image.open('ui/card.png').convert('RGB').crop((29,323,1611,1905)).resize((900,900),Image.LANCZOS)
sh=Image.new('RGBA',(W,H)); ImageDraw.Draw(sh).rectangle((98,300,982,1190),fill=(60,40,20,150)); sh=sh.filter(ImageFilter.GaussianBlur(26))
def card(t):
    im=Image.new('RGB',(W,H),'#efe6d2'); im.paste(sh,(0,0),sh); u=(t-17.0)/4.5; im.paste(A1.transform((900,900),Image.AFFINE,(1-.025*u,0,11*u,0,1-.025*u,11*u),Image.BICUBIC),(90,270)); d=ImageDraw.Draw(im)
    im.paste(icon,(W//2-330,1250),mk); d.text((W//2-128,1306),'Paintroom',font=F(96),fill='#1d3a3f',anchor='lm'); d.text((W//2-124,1386),'on the App Store',font=F(44,700),fill='#0f7480',anchor='lm'); d.text((W/2,1520),'Watercolor. Nothing to mop up.',font=F(62),fill='#1d3a3f',anchor='mm'); return im
sys.path.insert(0,os.path.expanduser('~/cizgi/paintroom-end')); import endcard; EC=endcard.make(A1,['sb-kolibri', 'sb-santorini', 'sb-kaplumbaga', 'sb-papaganlar', 'art-mandala-tavus'],'Watercolor. Nothing to mop up.',62)
def frame(n):
    t=n/FPS+1e-6
    if n<408:
        if 51<=n<96 or 240<=n<312: return words(tablet(n),t)
        return words(film(Image.open(f'{FULL}/f{n:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS),n),t)
    im=EC(t-17.0); k=ss(17.0,17.22,t)
    return im if k>=1 else Image.blend(film(Image.open(f'{FULL}/f0407.png').convert('RGB').resize((W,H),Image.LANCZOS),n),im,k)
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
