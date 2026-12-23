"""ph/<k>.png + ph/<k>_id.png -> trace/<k>.jpg (guide photo) + trace/<k>.json (hand-like pencil strokes over it)"""
import numpy as np,json,sys; from PIL import Image,ImageFilter
k=sys.argv[1]; src=open('/Users/canberkasaroglu/cizgi/paintroom-toy/trace_strokes.py').read(); n=720; rg=np.random.default_rng(3); exec(src[src.index('def lab(M)'):src.index("S=[]; add=")]); exec(src[src.index('def hatch('):src.index("for M in lab(red): hatch")])
N=json.load(open('ph/names2.json' if k=='all' else 'ph/names.json')); I=Image.open(f'ph/{k}_id.png').convert('RGB'); ph=Image.open(f'ph/{k}.png').convert('RGB')
dec=lambda im:(lambda q:q[...,0]+6*q[...,1]+36*q[...,2])(np.rint(np.asarray(im).astype(int)/51).astype(int))
J=dec(I); nm=np.array(['?']+[x.split('.')[0] for x in N]+['?']*(216-len(N))); bg=np.isin(nm[J],('wall','wood','?')); ys,xs=np.nonzero(~bg); W=max(np.ptp(xs),np.ptp(ys))*1.16; cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2; bx=tuple(int(v) for v in(cx-W/2,cy-W/2,cx+W/2,cy+W/2))
I=I.crop(bx).resize((n,n),Image.NEAREST); ph=ph.crop(bx).resize((1440,1440),Image.LANCZOS); ph.save(f'trace/{k}.jpg',quality=95); A=nm[dec(I)]; F=np.asarray(ph.resize((n,n),Image.LANCZOS)).astype(float)/255
COL=dict(crt='#e3b06a',brw='#b9793f',brc='#f0d3a0',rb='#3fa9b5',rr='#e8663a',rp='#dfe6ea',ry='#ffd24a',dn='#63b34f',db='#f6e2a0',do='#f2a13c',bc='#fbe3b0',bp='#f28f9a',bw='#cdbfe0',dbk='#f0702a',dk='#ffcf33',nz='#e2566a',pt='#4b8fd6',sc2='#e0423c',brass='#e0a92c',denim='#2f78c4',mhair='#f0c55e',mia_skin='#f8cdb0',tee='#cfe2f3')
INK='#4a3a36'; S=[]; add=lambda P,tool,col,size,pr=.6:S.append(dict(p=np.clip(np.asarray(P,float)/n,.004,.996).round(4).tolist(),t=tool,c=col,s=size,pr=pr))
G=k in('all',); LW=.62 if G else .95; HG=.8 if G else 1.0
def clean(M,r): return np.asarray(Image.fromarray((M*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)))>127
def smooth2(c,small): 
    w,st,wb=(5,3,.5) if small else (9,5,1.2); return close(smooth(c,w,st,wb*(.6 if G else 1)))
regs=[]
M0=dict((c,A==c) for c in COL if (A==c).any())
if 'mhair' in M0: h_=Image.fromarray((M0['mhair']*255).astype(np.uint8)); h_=np.asarray(h_.filter(ImageFilter.MaxFilter(29)).filter(ImageFilter.MinFilter(29)))>127; ey_=np.nonzero(A=='mia_eye')[0].min(); h_[ey_-14:]=M0['mhair'][ey_-14:]; M0['mhair']=clean(h_&~np.isin(A,('mia_eye',)),4.0); M0['mia_skin']=clean(np.isin(A,('mia_skin','mia_eye','mia_lash','mia_lidm','mia_teeth','mia_browm','mia_lip')),2)&~M0['mhair']
for c,M in M0.items():
    M=M if c=='mia_skin' else (clean(M,1.0) if c!='mhair' else M)
    for q in lab(M):
        if q.sum()>(160 if G else 260): regs.append((c,q))
regs.sort(key=lambda r:-r[1].sum()); angs=dict(brw=.6,dn=.7,rb=.15,dk=.5,tee=.0,denim=1.2,mhair=1.35,mia_skin=.5,bw=.9)
for c,q in regs:
    s=np.sqrt(q.sum()); gap=(12 if c=='bw' else 9)*HG if s>70 else 6*HG
    if c!='rp': hatch(q,COL[c],gap,(1.45 if s>70 else .9)*HG**2,angs.get(c,-.5+.35*(len(c)%4)),.6)
if k=='mia':   # stripes on the jumper, cheeks
    T=M0['tee']; 
    for y in range(int(np.nonzero(T)[0].min())+8,n-4,15):
        yy=np.clip((y+3*np.sin(np.arange(n)/40.)).astype(int),0,n-1); on=T[yy,np.arange(n)]; e=np.flatnonzero(np.diff(np.r_[0,on.astype(int),0]))
        for a,z in zip(e[::2],e[1::2]):
            if z-a>14: x=np.linspace(a+2,z-3,max(5,(z-a)//14)); add(np.stack([x,y+3*np.sin(x/40)],-1),'line','#5f97cc',.55)
for c,q in regs:
    s=np.sqrt(q.sum()); add(smooth2(contour(q),s<60),'line','#a9782a' if c=='mhair' else INK,LW*(.85 if s<60 else 1))
if k=='all':
    q=A=='crl'
    for r_ in lab(clean(q,.6)|q):
        ys_,xs_=np.nonzero(r_)
        if np.ptp(xs_)>14: x=np.linspace(xs_.min(),xs_.max(),max(4,int(np.ptp(xs_)//16))); add(np.stack([x,np.full(len(x),ys_.mean())+.8*np.sin(x/9)],-1),'line','#8a5a30',.6)
if k=='dino':
    P=np.array([(312,250),(280,262),(250,281),(237,303),(248,328),(272,333),(300,318),(322,300)],float)*720/556; u=np.linspace(0,7,30); c_=np.stack([np.interp(u,range(8),P[:,i]) for i in(0,1)],-1); add(c_,'line',INK,LW)
if k!='mia':
    for q in lab(A=='eyeb'):
        y,x=[v.mean() for v in np.nonzero(q)]; h,w=[np.ptp(v)/2 for v in np.nonzero(q)]; a=np.linspace(0,26,80); u=a/26; add(np.stack([x+max(1,w-3)*u*np.cos(a),y+max(1,h-3)*u*np.sin(a)],-1),'line','#2a2226',LW*.8)
        if w<h*2 and w>7: add([(x-w*.3,y-h*.35),(x-w*.2,y-h*.38),(x-w*.25,y-h*.25)],'line','#ffffff',.35)
    for q in lab(A=='thr'):
        if q.sum()>150: add(smooth2(contour(q),True),'line',INK,.4)
else:
    E=lab(A=='mia_eye'); fc=M0['mia_skin']; fy,fx=[v.mean() for v in np.nonzero(fc)]; arc=lambda x,y,rx,ry,a,b,m_=24:np.stack([x+rx*np.cos(np.linspace(a,b,m_)),y+ry*np.sin(np.linspace(a,b,m_))],-1); C_=[]
    for q in E:
        if q.sum()<900: continue
        blue=q&(F[...,2]-F[...,0]>.16); y,x=[np.median(v) for v in np.nonzero(blue)]; r=np.sqrt(blue.sum()/np.pi)*1.12; h,w=[np.ptp(v)/2 for v in np.nonzero(q)]; oy,ox=[(v.min()+v.max())/2 for v in np.nonzero(q)]; C_.append((ox,oy,w))
        a=np.linspace(0,40,150); add(np.stack([ox+w*.95*a/40*np.cos(a),oy+h*.95*a/40*np.sin(a)],-1),'line','#ffffff',.9); a=np.linspace(0,30,110); add(np.stack([x+r*a/30*np.cos(a),y+r*.98*a/30*np.sin(a)],-1),'line','#3f8fdc',.8); add(arc(x,y,r,r,0,6.5,40),'line','#1f4f8a',.5); a=np.linspace(0,20,60); add(np.stack([x+r*.5*a/20*np.cos(a),y+r*.5*a/20*np.sin(a)],-1),'line','#1c1a20',.8); add(arc(x-r*.35,y-r*.38,2.4,2.4,0,6.5,10),'line','#ffffff',.6)
        add(arc(ox,oy,w,h,np.pi*1.02,np.pi*1.98),'line',INK,1.0); add(arc(ox,oy,w,h,.25,np.pi-.25),'line',INK,.45); sd=np.sign(ox-fx)
        for t in(.0,.3,.6): a=(-.25-t) if sd>0 else np.pi+.25+t; add([(ox+w*np.cos(a),oy+h*np.sin(a)),(ox+(w+7)*np.cos(a),oy+(h+8)*np.sin(a))],'line',INK,.5)
        add(arc(ox,oy-h*.55,w*.95,h*1.0,np.pi*1.2,np.pi*1.8),'line','#a9782a',.8)
    ty=np.nonzero(A=='mia_teeth'); mx,my=ty[1].mean(),ty[0].mean(); mw=np.ptp(ty[1])/2+9; ey=np.mean([c[1] for c in C_]); ex=np.mean([c[0] for c in C_])
    U=arc(mx,my-4,mw,5,np.pi,0,14); L_=arc(mx,my-4,mw,mw*.62,0,np.pi,20); Mm=np.concatenate([U[:,:]*[1,1],L_])
    for t in np.linspace(.15,.95,7): add([(mx-mw*np.sqrt(1-t*t)*.9,my-4+mw*.58*t),(mx+mw*np.sqrt(1-t*t)*.9,my-4+mw*.58*t)],'line','#d9606a',.6)
    add([(mx-mw*.8,my-1),(mx,my+1),(mx+mw*.8,my-1)],'line','#ffffff',.6); add(np.concatenate([Mm,Mm[:3]]),'line',INK,.75)
    add(arc((ex+mx)/2,ey+(my-ey)*.55,9,6,.3,np.pi-.3,10),'line','#c9785c',.7)
    for c in C_:
        a=np.linspace(0,18,70); add(np.stack([c[0]+np.sign(c[0]-fx)*8+17*a/18*np.cos(a),ey+(my-ey)*.72+12*a/18*np.sin(a)],-1),'fill','#f29a9a',.55,.5)
    hy,hx=np.nonzero(M0['mhair']); top=np.percentile(hy,30)-40; Hm=M0['mhair']
    for x1 in np.linspace(fx-95,fx+95,15):   # strands follow the fringe
        col=np.flatnonzero(Hm[:int(ey)-6,int(x1)]); 
        if len(col)<30: continue
        y1=col.max()-2; x0=fx+(x1-fx)*.35; y0=max(col.min()+8,y1-95); t=np.linspace(0,1,12); P=np.stack([x0+(x1-x0)*t**1.4,y0+(y1-y0)*t],-1)
        if all(Hm[int(min(n-1,b)),int(a)] for a,b in P): add(P,'line','#b98630',.5)
json.dump(dict(strokes=S),open(f'trace/{k}.json','w')); print(k,len(S),sum(len(s['p']) for s in S))
