import sys,os; sys.path.insert(0,os.path.expanduser('~/cizgi/opus56-lab'))
import bpy,json,time; bpy.ops.wm.read_factory_settings(use_empty=True)
from hair import *; from cast import make,EXPR
import openvdb as vdb
FPS=24; TL=json.load(open(os.path.expanduser('~/cizgi/opus56-lab/voice/timeline.json'))); SEG={s['k']:s for s in TL['segs']}
sc=bpy.context.scene
# ---------- helpers
def box(c,s,m,par=None,bev=.03,rot=(0,0,0),seg=3):
    x,y,z=np.array(s)/2; V=[(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)]; F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; o=mesh('box',V,F,m,par,smooth=True); o.location=c; o.rotation_euler=rot
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.harden_normals=False
    return o
def lathe(c,prof,m,par=None,n=64,sq=2.0):
    a=np.linspace(0,2*np.pi,n,endpoint=False); f=lambda v:np.sign(v)*np.abs(v)**(2/sq); V=np.concatenate([np.stack([f(np.cos(a))*p[0],f(np.sin(a))*p[1]+(p[3] if len(p)>3 else 0),np.full(n,p[2])],-1) for p in prof]); i=np.arange(len(prof)-1)[:,None]*n; j=np.arange(n)[None]; o=mesh('lathe',V,np.stack([i+j,i+(j+1)%n,i+n+(j+1)%n,i+n+j],-1).reshape(-1,4),m,par); o.location=c; return o
def tube(P,r,m,par=None,ns=16,ref=(0,0,1.)):
    P=np.array(P,float)
    V,F=Person._tube(None,P,r,ns,ref); return mesh('tube',V,F,m,par)
def spline(K,n):
    K=np.array(K,float); t=np.linspace(0,len(K)-1,n); i=np.clip(t.astype(int),0,len(K)-2); u=(t-i)[:,None]; g=lambda j:K[np.clip(j,0,len(K)-1)]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3)
def img(name,A,nc=False):
    h,w=A.shape[:2]; im=D.images.new(name,w,h,float_buffer=False); B=np.ones((h,w,4),np.float32); B[...,:3]=A if A.ndim==3 else A[...,None]
    if nc: im.colorspace_settings.name='Non-Color'
    im.pixels.foreach_set(B.ravel()); im.pack(); return im
def cloth(name,col,A,rep=(1,1),dist=.05,var=.35,rough=.85):
    m=mat(name,col,rough,Sheen_Weight=.35,Sheen_Roughness=.4,Specular_IOR_Level=.2); nt=m.node_tree; b=nt.nodes['Principled BSDF']; uv=nt.nodes.new('ShaderNodeUVMap'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(*rep,1); t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(name,A,True); nt.links.new(uv.outputs[0],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=dist; bp.inputs['Strength'].default_value=.9; nt.links.new(t.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    r=nt.nodes.new('ShaderNodeValToRGB'); c=srgb(col); r.color_ramp.elements[0].color=(*(c*(1-var)),1); r.color_ramp.elements[1].color=(*np.minimum(c*(1+var*.5),1),1); nt.links.new(t.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color']); return m
def knit(n=256):
    y,x=np.mgrid[0:n,0:n]/n*8; u=x%1-.5; s=(y+np.abs(u)*1.1)%1; return np.clip((1-(np.abs(np.abs(u)-.25)/.25)**2),0,1)**.7*(.35+.65*np.sin(np.pi*s)**.6)
def garment(prof,m,par,n=220,folds=.0,seed=0,uvs=(26,9)):
    K=spline(prof,120); a=np.linspace(0,2*np.pi,n+1); V=np.stack([np.cos(a)[None]*K[:,0:1],np.sin(a)[None]*K[:,1:2]+K[:,3:4],np.repeat(K[:,2:3],n+1,1)],-1); P=V.reshape(-1,3); ds=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))])
    if folds: P=P*(1+folds*(vnoise(P*np.array([1,1,.45]),2.2,seed)+.5*vnoise(P*np.array([1,1,.5]),5,seed+1)))[:,None]
    i=np.arange(119)[:,None]*(n+1); j=np.arange(n)[None]; F=np.stack([i+j,i+j+1,i+n+1+j+1,i+n+1+j],-1).reshape(-1,4); o=mesh('garment',P,F,m,par); uv=np.stack([np.repeat((a/(2*np.pi)*uvs[0])[None],120,0),np.repeat((ds/ds[-1]*uvs[1])[:,None],n+1,1)],-1).reshape(-1,2); L=o.data.uv_layers.new(name='UVMap'); L.data.foreach_set('uv',uv[F.ravel()].astype(np.float32).ravel()); return o
def sdfmesh(fn,lo,hi,h,m,par,col=None):
    lo=np.array(lo); n=((np.array(hi)-lo)/h).astype(int)+1; g=np.stack(np.meshgrid(*[np.arange(k) for k in n],indexing='ij'),-1)*h+lo; d=fn(g.reshape(-1,3)).reshape(n).astype(np.float32); G_=vdb.FloatGrid(); G_.background=1.0; G_.copyFromArray(np.clip(d,-1,1)); V,Q=G_.convertToQuads(0.0); V=V*h+lo; return mesh('sdf',V,Q[:,::-1],m,par,col(V) if col else None)
# ---------- people
LITE=os.environ.get('LITE')=='1'; ENG=os.environ.get('ENG','CYCLES')
t0=time.time(); g=make('grandma'); (lite_grandma if LITE else hair_grandma)(g); b=make('tommy'); (lite_tommy if LITE else hair_tommy)(b); print('people',time.time()-t0,flush=True)
KN=knit(); gb=link(D.objects.new('gbody',None)); tb=link(D.objects.new('tbody',None))
gold=mat('gold','#c79a4b',.22,Metallic=1.0); pearl=mat('pearl','#f1e7da',.18,Coat_Weight=1,Subsurface_Weight=.3,Subsurface_Scale=.03,Sheen_Weight=.3)
tort=mat('tort','#5b2314',.12,Coat_Weight=1.0); black=mat('black','#101114',.18,Coat_Weight=.6)
def glasses():
    R=.030
    for sd in(-1,1):
        a=np.linspace(0,2*np.pi,90); a[-1]+=.05; P=np.stack([sd*.385+.345*np.sign(np.cos(a))*np.abs(np.cos(a))**.88,-1.02+.07*np.cos(a)*sd+0*a,.055+.285*np.sign(np.sin(a))*np.abs(np.sin(a))**.88],-1); tube(P,R,tort,g.root,12,(0,1.,0)); tube(spline([(sd*.73,-.95,.12),(sd*.84,-.55,.13),(sd*.93,0,.12),(sd*.92,.22,.02)],30),.022,tort,g.root,10)
        lens=D.materials.new('lens'); lens.use_nodes=True; nt=lens.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.045; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); gl=nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.03; nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
        r=np.linspace(0,1,8); V=np.concatenate([np.stack([sd*.385+(P[:-1,0]-sd*.385)*q,P[:-1,1]*q+(-1.02)*(1-q)-.05*(1-q*q),.055+(P[:-1,2]-.055)*q],-1) for q in r]); i=np.arange(7)[:,None]*89; j=np.arange(89)[None]; mesh('lens',V,np.stack([i+j,i+(j+1)%89,i+89+(j+1)%89,i+89+j],-1).reshape(-1,4),lens,g.root)
    tube(spline([(-.06,-1.06,.10),(0,-1.10,.135),(.06,-1.06,.10)],16),.026,tort,g.root,10)
glasses()
for sd in(-1,1):   # pearl earrings
    u,v=np.meshgrid(np.linspace(0,np.pi,16),np.linspace(0,2*np.pi,24,endpoint=False),indexing='ij'); V=np.stack([np.sin(u)*np.cos(v),np.sin(u)*np.sin(v),np.cos(u)],-1).reshape(-1,3); i=np.arange(15)[:,None]*24; j=np.arange(24)[None]; SF=np.stack([i+j,i+j+24,i+(j+1)%24+24,i+(j+1)%24],-1).reshape(-1,4); SV=V; mesh('ear_ring',V*.062+np.array([sd*.90,-.02,-.36]),SF,pearl,g.root)
def neck(p,body,r,z0,z1,y=.16):
    c=lambda V:np.tile(p.base*np.array([.96,.80,.76]),(len(V),1)); K=spline([(r*1.05,r*1.05,z0,y),(r,r,(z0+z1)/2,y+.03),(r*1.12,r*1.1,z1,y+.08),(r*1.9,r*1.4,z1-.3,y+.1)],50); a=np.linspace(0,2*np.pi,96,endpoint=False); V=np.stack([np.cos(a)[None]*K[:,0:1],np.sin(a)[None]*K[:,1:2]+K[:,3:4],np.repeat(K[:,2:3],96,1)],-1).reshape(-1,3)
    if p is g: V[:,1]+=(.03*np.exp(-((np.abs(V[:,0])-.16)/.05)**2)+.012*np.sin(V[:,2]*34))*-1*(V[:,1]<0)
    i=np.arange(49)[:,None]*96; j=np.arange(96)[None]; mesh('neck',V,np.stack([i+j,i+(j+1)%96,i+96+(j+1)%96,i+96+j],-1).reshape(-1,4),p.skin,body,c(V))
neck(g,gb,.40,-.62,-1.45); neck(b,tb,.33,-.60,-1.62)
card=cloth('cardigan','#7d4a86',KN,(.9,1.0),.11); bl=cloth('blouse','#f2e6d2',KN*.0+.5+.5*np.random.default_rng(0).random((256,256))*.2,(4,4),.004,.12,.7)
garment([(.56,.52,-1.40,.24),(.80,.66,-1.52,.24),(1.30,.80,-1.72,.26),(1.72,.92,-2.05,.28),(1.88,1.0,-2.6,.28),(1.9,1.1,-4.4,.28)],card,gb,folds=.035,seed=3,uvs=(10,4)); tube(spline([(.50*np.cos(a),.24+.50*np.sin(a),-1.42-.10*max(0,-np.sin(a))) for a in np.linspace(0,2*np.pi,24)],140),.085,card,gb,12)
a=np.linspace(np.pi*1.08,np.pi*1.92,2)
for sd in(-1,1):   # blouse collar leaves
    V=np.array([(0.02*sd,-.42,-1.42),(sd*.42,-.18,-1.24),(sd*.62,-.40,-1.52),(sd*.26,-.66,-1.78)]); o=mesh('collar',V,[(0,1,2,3)],bl,gb); s_=o.modifiers.new('s','SUBSURF'); s_.levels=s_.render_levels=4; s_.subdivision_type='SIMPLE'; q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.05; q=o.modifiers.new('sm','SMOOTH'); q.iterations=6
for k in np.linspace(np.pi*1.10,np.pi*1.90,21): mesh('necklace',SV*.056+np.array([.60*np.cos(k),.10+.62*np.sin(k)-.10,-1.47-.36*(-np.sin(k))**2]),SF,pearl,gb)
hood=cloth('hoodie','#2f7f86',(.5+.5*np.sin(np.mgrid[0:256,0:256][1]/256*2*np.pi*40))*.5+np.random.default_rng(1).random((256,256))*.4,(3,3),.012,.22,.9)
garment([(.52,.50,-1.50,.26),(.80,.64,-1.66,.28),(1.36,.78,-1.90,.30),(1.72,.86,-2.3,.30),(1.80,.92,-3.0,.3),(1.8,1.0,-5,.3)],hood,tb,folds=.06,seed=8,uvs=(8,4))
Pk=spline([(.60*np.cos(a),.26+(.62 if np.sin(a)>0 else .50)*np.sin(a),-1.52+.20*np.sin(a)) for a in np.linspace(0,2*np.pi,24)],140); tube(Pk,.17+.13*np.clip((Pk[:,1]-.2)/.6,0,1),hood,tb,20)
for sd in(-1,1): tube(spline([(sd*.20,-.36,-1.72),(sd*.24,-.60,-1.95),(sd*.25,-.68,-2.4),(sd*.27,-.70,-2.8)],40),.026,bl,tb,8)
hp=mat('hp','#e4572e',.3,Coat_Weight=.5); tube(spline([(.78*np.cos(a),.30+.72*np.sin(a),-1.36+.10*np.sin(a)) for a in np.linspace(-.35,np.pi+.35,16)],60),.055,hp,tb,12)
for sd in(-1,1): mesh('cup',SV*np.array([.13,.24,.28])+np.array([sd*.68,-.10,-1.48]),SF,hp,tb); mesh('pad',SV*np.array([.10,.22,.25])+np.array([sd*.60,-.13,-1.48]),SF,black,tb)
# ---------- phone + hand
ph=link(D.objects.new('phone',None)); PH=link(D.objects.new('ph',None),ph); PH.location=(-1.02,-.30,-.30); PH.rotation_euler=(math.radians(-16),math.radians(-3),math.radians(9))
box((0,0,0),(.085,.70,1.42),black,PH,.05,seg=5); box((-.047,.19,.50),(.03,.24,.26),mat('cam','#25272d',.25),PH,.03); scr=mat('screen',(.02,.05,.10),.1); scr.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.35,.65,1,1); scr.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.2; so_=mesh('screen',[(.047,.31,-.66),(.047,-.31,-.66),(.047,-.31,.66),(.047,.31,.66)],[(0,1,2,3)][::1],scr,PH,smooth=False); lu=so_.data.uv_layers.new(name='UVMap'); lu.data.foreach_set('uv',[1,0,0,0,0,1,1,1]); ti=scr.node_tree.nodes.new('ShaderNodeTexImage'); ti.image=D.images.load(os.path.expanduser('~/cizgi/opus56-lab/screen.png')); scr.node_tree.links.new(ti.outputs[0],scr.node_tree.nodes['Principled BSDF'].inputs['Emission Color'])
def hand(p):
    d=ell(p,(-.17,.20,-.22),(.10,.27,.36)); d=smin(d,cap(p,(-.17,.22,-.45),(-.26,.32,-1.0),.19,.17),.12); r=.088
    for z,l,q in((.16,.0,.0),(-.035,.05,.02),(-.23,.04,.0),(-.41,-.05,-.02)):
        A=[(-.17,.08,z*.95),(-.185,-.20-l*.5,z+.03),(-.135,-.425,z+.02),(.0,-.455,z)]
        for i in range(3): d=smin(d,cap(p,A[i],A[i+1],r*(1.05-.06*i),r*(1.0-.07*i)),.028)
        d=smin(d,sph(p,A[1],r*1.10),.03)
    T=[(-.16,.26,-.42),(-.13,.42,-.10),(-.03,.41,.22)]
    for i in range(2): d=smin(d,cap(p,T[i],T[i+1],.115-.015*i,.10-.012*i),.05)
    return d+.004*np.sin(p[...,2]*46)*G(p,(-.2,-.2,-.1),(.2,.06,.5))
def hcol(V):
    c=np.tile(g.base*np.array([.98,.84,.80]),(len(V),1)); w=np.zeros(len(V))
    for z,l in((.16,0),(-.035,.05),(-.23,.04),(-.41,-.05)): w+=G(V,(-.2,-.20-l*.5,z+.03),(.1,.09,.08))+.8*G(V,(.0,-.46,z),(.09,.1,.09))
    w=np.clip(w,0,1)[:,None]*.6; c=c*(1-w)+np.array([.95,.50,.44])*w; q=(ss(.35,.6,vnoise(V,9,3))*.4)[:,None]; return c*(1-q)+np.array([.70,.52,.40])*q
sdfmesh(hand,(-.60,-.72,-1.15),(.22,.70,.45),.016,g.skin,PH,hcol)
nail=mat('nail','#c4454f',.15,Coat_Weight=1)
for z in(.16,-.035,-.23,-.41): mesh('nail',SV*np.array([.055,.022,.048])+np.array([.03,-.530,z]),SF,nail,PH)
AR=spline([(-1.25,-.22,-1.16),(-1.40,-.16,-1.65),(-1.70,-.1,-2.5),(-2.0,-.2,-3.6)],60); arm=garment([(.27,.27,0,0),(.33,.33,.4,0),(.42,.42,1.4,0),(.50,.5,2.6,0)],card,ph,n=80,folds=.05,seed=5,uvs=(3,4)); V=np.zeros(len(arm.data.vertices)*3); arm.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); tt=V[:,2]/2.6; ax=np.stack([np.interp(tt,np.linspace(0,1,60),AR[:,i]) for i in range(3)],-1); V=np.stack([V[:,0],V[:,1],0*V[:,0]],-1)+ax; setv(arm,V); tube([AR[0]+np.array([.27*np.cos(a),.27*np.sin(a),.02]) for a in np.linspace(0,2*np.pi,40)],.07,card,ph,12)
# ---------- room
W=lambda A:A; yy,xx=np.mgrid[0:512,0:512]/512; dm=ss(.02,-.02,np.abs((xx*2)%1-.5)+np.abs((yy*2)%1-.5)-.30); wp=srgb('#d8a45c')[None,None]*(1-dm[...,None])+srgb('#c98f45')[None,None]*dm[...,None]; wp=wp**(1/2.2)
wallm=mat('wall','#d3a05a',.8); nt=wallm.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,.55,.55); mp.inputs['Rotation'].default_value=(math.pi/2,0,0); im=nt.nodes.new('ShaderNodeTexImage'); im.image=img('wp',wp); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],im.inputs[0]); nt.links.new(im.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
white=mat('trim','#efe5d3',.45); wood=mat('wood','#6b3f22',.4,bump=[(4,.3,.05)]); hallm=mat('hall','#5f7f8f',.8); fl=mat('floor','#7a4a28',.35)
Y=7.5; box((-6.1,Y,1),(16.2,.3,14),wallm,None,0); box((10.6,Y,1),(9,.3,14),wallm,None,0); box((4.05,Y,6.9),(4.1,.3,4),wallm,None,0)
for x in(2.1,6.0): box((x,Y-.1,0),(.42,.5,10.2),white,None,.05)
box((4.05,Y-.1,5.0),(4.4,.55,.45),white,None,.05); box((-6.1,Y-.12,-3.6),(16,.3,.5),white,None,.05); box((4,13,1),(16,.3,14),hallm,None,0); box((0,4,-7),(40,30,.2),fl,None,0)
def pic(x,z,w,h,A): box((x,Y-.24,z),(w+.35,.12,h+.35),gold if w>1.6 else wood,None,.05); m=mat('pic',(1,1,1),.5); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=img('p',A); nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); o=mesh('pic',[(x-w/2,Y-.32,z-h/2),(x+w/2,Y-.32,z-h/2),(x+w/2,Y-.32,z+h/2),(x-w/2,Y-.32,z+h/2)],[(0,1,2,3)],m,None,smooth=False); L=o.data.uv_layers.new(name='UVMap'); L.data.foreach_set('uv',[0,0,1,0,1,1,0,1])
v,u=np.mgrid[0:200,0:300]/np.array([200,300])[:,None,None]; hills=np.where((v<.35+.12*np.sin(u*7))[...,None],np.array([.35,.55,.30]),np.where((v<.52+.10*np.sin(u*5+2))[...,None],np.array([.52,.68,.42]),np.array([.62,.80,.90])*(1-.3*v[...,None])+.2)); pic(-1.9,2.7,2.6,1.7,np.clip(hills,0,1))
face_=np.tile(np.array([.85,.78,.66]),(200,160,1)); vv,uu=np.mgrid[0:200,0:160]; 
for cx,cy,r,c in((55,120,24,(.80,.58,.45)),(105,95,20,(.86,.62,.48)),(55,40,40,(.45,.28,.50)),(105,28,34,(.2,.5,.52)),(105,112,17,(.25,.13,.07))): face_[((uu-cx)**2+(vv-cy)**2)<r*r]=c
pic(.55,2.2,1.15,1.45,face_); pic(-4.6,2.9,1.2,1.5,face_[:,::-1]*.95)
# lamp + table
shade=mat('shade','#ffe2b0',.8); q=shade.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=(1,.62,.28,1); q.inputs['Emission Strength'].default_value=3.2
lathe((-3.9,4.6,0),[(1.05,1.05,.15),(.95,.95,.6),(.72,.72,1.35),(.60,.60,1.65)],shade); lathe((-3.9,4.6,0),[(.06,.06,.4),(.06,.06,-.3),(.30,.30,-.7),(.42,.42,-1.2),(.25,.25,-1.7),(.40,.40,-1.85),(.02,.02,-1.86)],mat('lampbase','#2f6f73',.15,Coat_Weight=1)); lathe((-3.9,4.6,0),[(1.5,1.5,-1.9),(1.55,1.55,-1.98),(1.5,1.5,-2.1),(.1,.1,-2.12),(.12,.12,-6)],wood)
# armchair (the green chair from the old scene)
vel=cloth('velvet','#3f6b3a',np.random.default_rng(4).random((256,256)),(6,6),.01,.18,.7); box((0,1.95,-2.3),(4.5,.95,4.3),vel,None,.42,seg=8)
for sd in(-1,1): box((sd*2.35,1.2,-2.6),(.75,2.3,3.4),vel,None,.34,seg=8)
for x in(-1.35,-.45,.45,1.35): mesh('btn',SV*np.array([.08,.05,.08])+np.array([x,1.47,-.75]),SF,gold)
# shelf + books, plant
rg=np.random.default_rng(6); box((9,Y-.7,.2),(4.6,1.2,.14),wood,None,.02); x=6.9
while x<11: w=.18+.2*rg.random(); h=1.1+.6*rg.random(); box((x+w/2,Y-.7,.27+h/2),(w,.8,h),mat('bk',['#9c3b2e','#2e5d7c','#c99a3b','#4a6b45','#7a4a7f'][rg.integers(5)],.6),None,.02); x+=w+.02
leaf=mat('leaf','#3f7a3c',.4,Subsurface_Weight=.2,Subsurface_Scale=.05)
for i in range(16): a=i*2.4; r=.9+.6*rg.random(); tube(spline([(1.05,Y-1.1,-2.0),(1.05+.4*r*np.cos(a),Y-1.1+.4*r*np.sin(a),-1.0),(1.05+r*np.cos(a),Y-1.1+r*np.sin(a)*.6,-.9+.8*rg.random())],24),.13*np.sin(np.linspace(.15,np.pi,24)),leaf,None,6)
# ---------- light
def area(n,l,to,e,sz,c,sy=None):
    L=D.lights.new(n,'AREA'); L.energy=e; L.size=sz; L.color=c
    if sy: L.shape='RECTANGLE'; L.size_y=sy
    o=link(D.objects.new(n,L)); o.location=l; o.rotation_euler=(Vector(to)-Vector(l)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
key=area('key',(-5,-6.5,5),(0,0,0),560,2.6,(1,.87,.72)); fill=area('fill',(6,-7,1),(0,0,-.3),120,5,(.62,.76,1)); rim=area('rim',(3.6,4.4,4.2),(0,.2,.4),520,1.4,(1,.80,.58)); area('hall',(6.5,10,4),(3.2,5,0),700,2.5,(.62,.82,1)); tk=area('tkey',(.6,-1.0,4.4),(3.5,4,.6),420,1.6,(1,.82,.62)); area('wash',(-2,2.5,6.5),(-2,7.4,1),260,4,(1,.78,.5))
L=D.lights.new('bulb','POINT'); L.energy=260; L.color=(1,.62,.30); L.shadow_soft_size=.5; o=link(D.objects.new('bulb',L)); o.location=(-3.9,3.2,1.0)
sl=D.lights.new('scr','AREA'); sl.energy=9; sl.size=.6; sl.color=(.45,.7,1); so=link(D.objects.new('scr',sl),PH); so.location=(.08,-.1,0); so.rotation_euler=(0,-math.pi/2,0); so.visible_camera=False
w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.16,.13,.12,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
C=D.cameras.new('c'); cam=link(D.objects.new('cam',C)); sc.camera=cam; C.dof.use_dof=True; C.clip_end=100
# ---------- tear drops riding the skin
hv=g.H.P0; tp=[(-.40+.03*np.sin(q*5),-.18-.52*q) for q in np.linspace(0,1,24)]; idx=[int(np.argmin((hv[:,0]-x)**2+(hv[:,2]-z)**2+(hv[:,1]>-.3)*9+(g.H.bagf>0)*9)) for x,z in tp]; drop=mesh('drop',SV*.001,SF,g.wet,g.root); trail=mesh('trail',*g._tube(np.array([hv[i] for i in idx]),.0005,8),g.wet,g.root)
# ---------- acting
def key_(K,t):
    ks=sorted({k for _,d in K for k in d}); out={}
    for k in ks:
        p=[(a,d[k]) for a,d in K if k in d]
        if t<=p[0][0]: out[k]=p[0][1]; continue
        if t>=p[-1][0]: out[k]=p[-1][1]; continue
        for (a,x),(c,y) in zip(p,p[1:]):
            if a<=t<c: u=(t-a)/(c-a); u=u*u*(3-2*u); out[k]=x+(y-x)*u; break
    return out
def full(d): z=dict(smile=0,sad=0,browIn=0,browOut=0,furrow=0,lidU=.52,lidL=.48,squint=0,stretch=0,jaw=0,pucker=0,press=0,chin=0,lipUp=0,lipDn=0,tilt=0,tear=0,gx=0,gy=0,yaw=0,pitch=0,roll=0,sneer=0); z.update(d); return z
JOY=dict(smile=.95,browOut=.75,browIn=.35,squint=.75,lidU=.52,lipUp=.45,jaw=.16); FEAR=dict(browIn=1.35,browOut=.55,furrow=.4,lidU=1.0,lidL=.66,stretch=.25,sad=.75,lipUp=.3,lipDn=.35,jaw=.14,tear=.4); GRIEF=dict(browIn=1.55,furrow=.65,lidU=.60,tilt=.28,sad=1.0,chin=1.0,press=.15,squint=.35,tear=1,jaw=.03); SHOCK=dict(browIn=1.0,browOut=1.35,lidU=1.13,lidL=.76,jaw=.60,pucker=.55,sad=.75,lipUp=.40,tear=.8)
GK=[(0,full({**JOY,'gx':.10,'gy':.05,'roll':-.09,'yaw':.10,'pitch':.02})),(1.35,full({**JOY,'smile':.85,'gx':.12,'roll':-.10,'yaw':.10})),(1.62,full(dict(smile=.35,browIn=.6,browOut=.3,lidU=.70,gx=0,roll=-.05,yaw=.08,jaw=.06))),(1.95,full({**FEAR,'gx':-.10,'yaw':.04,'pitch':-.03})),(3.55,full({**FEAR,'gx':.10,'yaw':.0,'pitch':.03,'roll':.05})),(4.0,full({**GRIEF,'gx':.05,'gy':-.18,'pitch':.09,'roll':.09,'yaw':.05})),(5.17,full({**GRIEF,'gx':.0,'gy':-.24,'pitch':.12,'roll':.10,'yaw':.05})),
 (5.36,full({**SHOCK,'jaw':.12,'gx':.10,'roll':.03})),(5.50,full({**SHOCK,'jaw':.15,'gx':.55,'yaw':.18})),(5.78,full({**SHOCK,'jaw':.25,'gx':.50,'yaw':.80,'pitch':-.02})),(6.55,full({**SHOCK,'jaw':.35,'gx':.42,'yaw':.82})),(6.86,full({**SHOCK,'jaw':.45,'gx':-.10,'yaw':.10})),(7.02,full({**SHOCK,'jaw':.62,'gx':-.50,'gy':-.05,'yaw':-.12})),(7.9,full({**SHOCK,'jaw':.50,'gx':-.52,'gy':-.18,'yaw':-.16,'pitch':.04})),(8.6,full(dict(browIn=1.2,browOut=.7,furrow=.5,lidU=.86,lidL=.6,jaw=.18,sad=.95,gx=-.46,gy=-.32,yaw=-.20,pitch=.10,tear=.8))),(9.7,full(dict(browIn=1.0,browOut=.4,furrow=.75,lidU=.74,lidL=.55,jaw=.08,sad=1.05,gx=-.46,gy=-.32,yaw=-.20,pitch=.10,tear=.7))),(10.05,full(dict(browIn=1.3,browOut=.9,furrow=.3,lidU=1.05,lidL=.7,jaw=.16,sad=.4,gx=.0,gy=.0,yaw=.0,pitch=.0,tear=.7)))]
BK=[(0,full(dict(smileR=.6,smileL=.25,browOut=.4,lidU=.50,yaw=-.25))),(5.6,full(dict(smileR=.55,smileL=.2,browOut=.7,browIn=.2,lidU=.56,yaw=-.30,roll=.12,gx=-.25,gy=-.05))),(6.5,full(dict(smileR=.45,browOut=1.0,browIn=.3,lidU=.60,yaw=-.28,roll=.14,gx=-.25,gy=-.05))),(7.1,full(dict(browIn=.9,furrow=.35,lidU=.72,jaw=.06,yaw=-.24,roll=.05,gx=-.28))),(8.2,full(dict(browIn=1.25,furrow=.6,sad=.45,lidU=.78,jaw=.08,yaw=-.24,roll=.04,gx=-.30,gy=-.08))),(11,full(dict(browIn=1.3,furrow=.6,sad=.5,lidU=.76,jaw=.05,yaw=-.22,roll=.03,gx=-.26,gy=-.05)))]
def env(sp,t,k): A=TL['env'][sp][k]; f=t*FPS; i=int(f); return float(A[min(i,len(A)-1)]*(1-f%1)+A[min(i+1,len(A)-1)]*(f%1))
def blink(t,T): return max([0]+[float(np.exp(-((t-c)/.055)**2)) for c in T])
nz=lambda t,s:np.sin(t*2.1+s)*.5+np.sin(t*3.7+s*2.3)*.3+np.sin(t*7.9+s*1.7)*.2
def act(t):
    e=key_(GK,t); o=env('gran',t,'open'); wd=env('gran',t,'wide'); e['jaw']+=o*.55; e['stretch']+=o*wd*.5; e['pucker']+=o*(1-wd)*.45; e['lipUp']+=o*.35; e['blink']=blink(t,(.62,2.62,3.86,7.45,9.25))
    if 3.7<t<5.2: e['chin']*=1+.35*np.sin(t*47); e['jaw']+=.02*np.sin(t*39)
    dr=0 if t<5.3 else ss(6.85,7.75,t); tr=.006*np.sin(t*41)*(t>1.9)
    g.root.rotation_mode='YXZ'; g.root.location=(0,.0-.05*nz(t,1),.012*np.sin(t*2.6)+.0); g.root.rotation_euler=(e['pitch']+.018*nz(t,2),e['roll']+.016*nz(t,3),e['yaw']+.022*nz(t,4)); g.pose(e); gb.location=(0,0,.02*np.sin(t*2.6)); gb.rotation_euler=(0,0,e['yaw']*.22)
    # phone hugs the ear, then sinks away from it
    away=ss(5.45,5.75,t); f=.8*(1-away); ph.rotation_mode='YXZ'; ph.rotation_euler=(e['pitch']*f,e['roll']*f-.10*away*(1-dr)-.05*dr,e['yaw']*f*(1-away)); ph.location=(-.30*away-.30*dr+tr,-.45*dr-.1*away,-.10*away-.62*dr+tr+.02*np.sin(t*2.6))
    zr=9-62*(t>=CUT['E'][0]); PH.rotation_euler=(math.radians(-16),math.radians(-3),math.radians(zr)); wl=Vector((-.26,.32,-1.0)); PH.location=Vector((-1.02,-.30,-.30))+Euler((math.radians(-16),math.radians(-3),math.radians(9))).to_matrix()@wl-PH.rotation_euler.to_matrix()@wl
    q=ss(4.05,5.05,t); H=np.zeros(len(g.head.data.vertices)*3,np.float32); g.head.data.vertices.foreach_get('co',H); H=H.reshape(-1,3); PT=np.array([H[i] for i in idx])+np.array([0,.007,0]); PT[1:-1]=(PT[:-2]+PT[1:-1]*2+PT[2:])/4; on=t>4.02; c=np.stack([np.interp(q*23,np.arange(24),PT[:,i]) for i in range(3)]); drop.visible_shadow=trail.visible_shadow=False; setv(drop,(SV*np.array([.036,.026,.056])*(1-.2*(SV[:,2:]>0)*SV[:,2:]) if on else SV*1e-4)+c); m=np.minimum(np.arange(24),q*23); P2=np.stack([np.interp(m,np.arange(24),PT[:,i]) for i in range(3)],-1)+np.arange(24)[:,None]*1e-5; setv(trail,g._tube(P2,(.012+.004*np.linspace(0,1,24))*np.clip(np.arange(24)/5,.15,1) if on else 1e-5,8)[0])
    e=key_(BK,t); o=env('boy',t,'open'); wd=env('boy',t,'wide'); e['jaw']=e.get('jaw',0)+o*.55; e['stretch']+=o*wd*.4; e['pucker']+=o*(1-wd)*.5; e['lipUp']+=o*.4; e['blink']=blink(t,(5.35,6.75,8.75)); en=ss(4.15,5.15,t); X=8.2+(3.45-8.2)*en; bob=.05*np.sin(t*9)*(1-en); b.root.rotation_mode='YXZ'
    b.root.location=(X,4.0,.62+bob); b.root.rotation_euler=(e['pitch']+.015*nz(t,7),e['roll']+.02*nz(t,8)+.10*(1-en),e['yaw']+.03*nz(t,9)); b.pose(e); tb.location=(X+.10,4.05,.62+bob+.015*np.sin(t*2.2)); tb.rotation_euler=(0,.08,e['yaw']*.5)
CUT=dict(A=(0,3.70),B=(3.70,5.08),C=(5.08,6.72),D=(6.72,7.55),E=(7.55,99))
def camera(t):
    sh=[k for k,(a,z) in CUT.items() if a<=t<z][0]; a,z=CUT[sh]; u=t-a; j=np.array([nz(t*.6,1),0,nz(t*.6,5)])*.022
    if sh=='A': p,l,f,fs=(-.9+.10*u,-12.2+.42*u,.25),(.12,0,.05),62,11.3-.42*u
    if sh=='B': p,l,f,fs=(-1.0,-10.6+.35*u,-.10),(.34,0,-.08),82,9.75-.35*u
    if sh=='C': r=ss(.10,.42,u); p,l,f,fs=(-.7-.10*u,-12.2,.35),(1.35,0,.12),50,11.4*(1-r)+16.0*r
    if sh=='D': p,l,f,fs=(-.35,-10.2+.9*u,.05),(-.05,0,-.13),76,9.3-.9*u
    if sh=='E': p,l,f,fs=(-.2,-12.6+.16*u,.15),(.42,0,-.18),54,11.7-.16*u
    cam.location=np.array(p)+j; cam.rotation_euler=(Vector(l)-cam.location).to_track_quat('-Z','Y').to_euler(); C.lens=f; C.dof.focus_distance=fs; C.dof.aperture_fstop=dict(A=.17,B=.16,C=.20,D=.2,E=.30)[sh]
# ---------- render
def setup(res,sp):
    if ENG!='CYCLES':
        sc.render.engine='BLENDER_EEVEE'; e=sc.eevee
        for k,v in dict(taa_render_samples=sp,use_raytracing=False,use_shadows=True,shadow_ray_count=1,shadow_step_count=6,use_fast_gi=True,shadow_resolution_scale=1.0).items():
            if hasattr(e,k): setattr(e,k,v)
            else: print('eevee: no',k)
        for m in D.materials:
            if m.name.startswith('lens') or m.name.endswith('_wet'): m.surface_render_method='BLENDED'
            if m.name.endswith('_teeth'): m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=0; q_=m.node_tree.nodes['Principled BSDF'].inputs['Base Color']; q_.default_value=(.80,.70,.54,1); B_=m.node_tree.nodes['Principled BSDF'].inputs; B_['Coat Weight'].default_value=0; B_['Roughness'].default_value=.5; B_['Specular IOR Level'].default_value=.25; B_['Emission Color'].default_value=(.80,.62,.46,1); B_['Emission Strength'].default_value=.10
            if m.name.endswith('_wet'):
                for n_ in m.node_tree.nodes:
                    if n_.type=='MIX_SHADER' and not n_.inputs[0].is_linked: n_.inputs[0].default_value=.08
        for p_ in (g,b):
            for o_ in p_.tear: o_.visible_shadow=False
            r_=p_.brow.data.attributes['radius'].data; R_=np.zeros(len(r_),np.float32); r_.foreach_get('value',R_); r_.foreach_set('value',R_*1.9)
        D.objects['hall'].data.energy=1500; fill.data.energy=170
        for n_ in('wash','bulb','scr'): D.objects[n_].data.use_shadow=False
        sc.render.resolution_x,sc.render.resolution_y=res; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.15; sc.render.image_settings.file_format='PNG'; return
    sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=(d.type=='METAL')
    cy=sc.cycles; cy.device='GPU'; cy.samples=sp; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_use_gpu=True; cy.max_bounces=6; cy.diffuse_bounces=3; cy.glossy_bounces=3; cy.transmission_bounces=4; cy.transparent_max_bounces=10; cy.caustics_reflective=cy.caustics_refractive=False; cy.sample_clamp_indirect=4
    sc.render.use_persistent_data=True; sc.render.resolution_x,sc.render.resolution_y=res; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.15; sc.render.image_settings.file_format='PNG'
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; res=tuple(int(x) for x in a[1].split('x')); setup(res,int(a[2])); os.makedirs(out,exist_ok=True)
    if len(a)>5: sc.cycles.use_adaptive_sampling=False
    fr=[int(x) for x in a[3].split(',')] if ',' in a[3] or '-' not in a[3] else list(range(int(a[3].split('-')[0]),int(a[3].split('-')[1])+1,int(a[5]) if len(a)>5 else 1)); print('ready',time.time()-t0,flush=True)
    for f in fr:
        fn=f'{out}/f{f:04d}.png'
        if os.path.exists(fn) and len(a)<5: continue
        t=time.time(); cy=sc.cycles; cy.seed=f; act(f/FPS); camera(f/FPS); ta=round(time.time()-t,1); sc.render.filepath=fn; bpy.ops.render.render(write_still=True); print('F',f,round(time.time()-t,1),'act',ta,flush=True)
