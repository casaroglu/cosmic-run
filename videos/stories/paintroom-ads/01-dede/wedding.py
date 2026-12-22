"""Wedding photo (1960s) with the procedural cast. blender -b -P wedding.py -- out.png 1080 16"""
import sys,os; LAB=os.path.expanduser('~/cizgi/opus56-lab'); sys.path.insert(0,LAB)
SRC=open(LAB+'/scene.py').read(); exec(SRC.split('# ---------- people')[0])
HS=open(LAB+'/hair.py').read()
def hairns(**rep):
    s=HS
    for a,b in rep.items(): s=s.replace('#'+a[1:],b)
    d={}; exec(s,d); return d
import face; from face import *
# --- young grandma: same skull, eyes, glasses, mole; no jowls, no wrinkles
def young():
    S=face.grandma(); E=S['eye']
    def sdf(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0])
        d=ell(q,(0,.16,.36),(.88,1.0,.92)); d=smin(d,ell(q,(0,-.14,-.38),(.62,.72,.80)),.24)
        d=smin(d,sph(q,(.42,-.52,-.25),.28),.18); d=smin(d,ell(q,(0,-.62,-.96),(.26,.18,.18)),.30); d=smin(d,ell(q,(0,-.70,-.60),(.30,.29,.26)),.14); d=smin(d,cap(q,(.12,-.80,.38),(.50,-.64,.38),.07,.06),.12)
        d=smax(d,-ell(q,(E[0],-.97,E[2]-.01),(.24,.22,.19)),.10); d=smin(d,ell(q,E,(.250,.236,.236)),.07)
        d=smin(d,cap(q,(0,-.80,.20),(0,-1.08,-.18),.055,.09),.10); d=smin(d,ell(q,(0,-1.11,-.21),(.128,.125,.115)),.08); d=smin(d,ell(q,(.11,-1.0,-.235),(.07,.10,.065)),.05); return smax(d,-ell(q,(.056,-1.08,-.32),(.032,.05,.035)),.025)
    S.update(sdf=sdf,wrinkle=.15,lip=(.075,.095),lip_out=.055); S['detail']=lambda P,h:G(P,(.50,-.72,-.47),(.03,.2,.03))*.035+vnoise(P,8,3)*.003*ss(.1,.3,h.rho); return S
def dede():
    S=face.tommy(); b=S['sdf']
    def sdf(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0]); return smin(b(p),smin(ell(q,(0,-.58,-.98),(.36,.22,.22)),ell(q,(.40,-.20,-.74),(.22,.30,.24)),.2),.16)
    S.update(sdf=sdf,wrinkle=.3); return S
import cast
LG={**cast.LOOK['grandma'],'spots':0,'skin':'#eab596','lip':'#c23b45','browCol':'#5a3018','browN':300,'browW':.055,'browMess':.4,'lash':'#1a0f0a','nlash':44,'lashL':.13,'teeth':'#f6eedd','lidtint':[.95,.70,.66]}; LG['ear']=.66
LD={**cast.LOOK['tommy'],'freckles':0,'skin':'#d99c74','iriscol':'#3f7a4a','browCol':'#2a1710','browN':420,'browW':.085,'gap':0,'lashL':.05,'ear':.86}
g=Person('young',young(),LG); b=Person('dede',dede(),LD)
hairns(_cfc8c0='#7a3f1e',_a59d95='#5a2c14',_aaa29a='#6a3518')['lite_grandma'](g); hairns(_4a2612='#2b1810',_2e180c='#1c0f08')['lite_tommy'](b)
i0=SRC.index("KN=knit()"); i1=SRC.index("neck(g,gb"); exec(SRC[i0:i1]); neck(g,gb,.34,-.62,-1.55); neck(b,tb,.40,-.60,-1.62)
# moustache riding the lip
EXG=dict(smile=1.0,browOut=.5,browIn=1.3,squint=.75,lidU=.58,lidL=.48,lipUp=.45,jaw=.16,gx=.06); EXB=dict(smile=1.0,browOut=.45,browIn=1.4,squint=.8,lidU=.55,lidL=.48,lipUp=.35,jaw=.14,gx=-.03)
rg=np.random.default_rng(3); hn=hairns(); C=[]; t=np.linspace(0,1,11)
# clothes
lace=cloth('lace','#fbf6ea',(.5+.5*np.sin(np.mgrid[0:256,0:256][0]/256*2*np.pi*10)*np.sin(np.mgrid[0:256,0:256][1]/256*2*np.pi*10)),(5,5),.03,.08,.6); suit=cloth('suit','#20242e',np.random.default_rng(1).random((256,256)),(6,6),.004,.2,.7); shirt=mat('shirt','#f7f4ec',.6); red=mat('bow','#7d1f2b',.45)
garment([(.42,.42,-1.18,.24),(.60,.54,-1.42,.24),(1.20,.72,-1.72,.26),(1.55,.84,-2.1,.28),(1.6,.9,-2.8,.28),(1.6,1,-4.4,.28)],lace,gb,folds=.015,seed=3)
garment([(.47,.47,-1.22,.26),(.50,.50,-1.42,.26),(.90,.66,-1.60,.28),(1.60,.84,-1.86,.30),(1.95,.92,-2.4,.30),(1.98,.98,-3.2,.3),(1.98,1.0,-5,.3)],suit,tb,folds=.012,seed=8)
def tri(P,m,par,th=.03): o=mesh('t',P,[tuple(range(len(P)))],m,par,smooth=False); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=th; return o
tri([(-.34,-.42,-1.50),(.34,-.42,-1.50),(.30,-.66,-2.0),(0,-.80,-2.9),(-.30,-.66,-2.0)],shirt,tb)
for sd in(-1,1): tri([(sd*.30,-.42,-1.42),(sd*.72,-.52,-1.72),(sd*.62,-.80,-2.1),(sd*.02,-.92,-3.0),(sd*.34,-.76,-2.0)],suit,tb,.05); mesh('bow',SV*np.array([.20,.08,.13])+np.array([sd*.19,-.62,-1.62]),SF,red,tb)
mesh('knot',SV*np.array([.07,.09,.08])+np.array([0,-.66,-1.62]),SF,red,tb)
# veil: open shell behind the head
u=np.linspace(-1.9,1.9,60); w_=np.linspace(0,1,40); U,Wv=np.meshgrid(u,w_); r=1.12+.55*Wv**1.4+.05*np.sin(U*14)*Wv; V=np.stack([np.sin(U)*r,.25+np.cos(U)*r*.95,1.25-3.6*Wv+.30*np.cos(U)*(1-Wv)],-1).reshape(-1,3); i=np.arange(39)[:,None]*60; j=np.arange(59)[None]
vm=mat('veil','#ffffff',.6,Alpha=.30); vm.surface_render_method='BLENDED'; mesh('veil',V,np.stack([i+j,i+j+1,i+61+j,i+60+j],-1).reshape(-1,4),vm,g.root)
fl_=[mat('f%d'%k,c,.6) for k,c in enumerate(('#fff7ee','#f3a6a0','#fff7ee'))]
for k in range(9): a=-1.2+2.4*k/8; mesh('fl',SV*.13*np.array([1,.8,1])+np.array([np.sin(a)*.98,.28+.1*np.cos(a),1.02+.42*np.cos(a)]),SF,fl_[k%3],g.root)
# bouquet
lm=mat('lf','#4f7a45',.6)
for k in range(30): v=rg.normal(size=3); v/=np.linalg.norm(v); mesh('bq',SV*(.17+.06*rg.random())+np.array([-.05,-1.45,-3.05])+v*np.array([.62,.32,.42]),SF,(fl_+[lm])[k%4],None)
# garden: sky, hedge, arch blobs
sky=mat('sky','#bcd9ea',1,Emission_Strength=.8); sky.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.60,.80,.95,1); box((0,16,2),(40,.2,24),sky,None,0)
gm=[mat('g%d'%k,c,.8) for k,c in enumerate(('#5c8a4a','#79a558','#466f3d','#e9a9b0','#f6e3da'))]
for k in range(1500):
    x=(rg.random()-.5)*17; z=-5+rg.random()**.7*(4.6+.40*abs(x)**1.4); r_=.12+.20*rg.random(); mesh('lv',SV*r_*np.array([1.3,.5,.8])@np.array(Euler((0,rg.random()*3,0)).to_matrix())+np.array([x,6+rg.random()*4,z]),SF,gm[int(rg.integers(3)) if rg.random()<.84 else int(3+rg.integers(2))],None)
for k in range(260):   # rose arch
    a=np.pi*rg.random(); r_=.10+.17*rg.random(); mesh('ar',SV*r_+np.array([np.cos(a)*(3.9+.45*rg.normal()*.6),3.2+.4*rg.normal(),-.6+np.sin(a)*(3.3+.3*rg.normal())]),SF,gm[int(rg.integers(3)) if rg.random()<.45 else int(3+rg.integers(2))],None)
for k in np.linspace(np.pi*1.05,np.pi*1.95,23): mesh('nk',SV*.055+np.array([.70*np.cos(k),.20+.68*np.sin(k),-1.46-.20*np.sin(k)**2]),SF,pearl,gb)
# pose
def full(**d): z=dict(smile=0,lidU=.56,lidL=.48); z.update(d); return z
g.pose(EXG); b.pose(EXB)
for p,B,x,y,z,yaw,roll in((g,gb,-.93,0,-.25,.16,.13),(b,tb,.92,.25,.42,-.16,-.10)):
    p.root.rotation_mode='YXZ'; p.root.location=(x,y,z); p.root.rotation_euler=(.02,roll,yaw); B.location=(x,y,z); B.rotation_euler=(0,0,yaw)
def area(l,to,e,sz,c): L=D.lights.new('a','AREA'); L.energy=e; L.size=sz; L.color=c; o=link(D.objects.new('a',L)); o.location=l; o.rotation_euler=(Vector(to)-Vector(l)).to_track_quat('-Z','Y').to_euler()
area((-4,-7,5),(0,0,0),620,3,(1,.93,.82)); area((6,-7,1),(0,0,0),300,5,(.85,.92,1)); area((2,5,6),(0,0,.5),520,2,(1,.90,.72)); area((0,2,9),(0,9,0),900,6,(1,.96,.85))
w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.62,.68,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
Cc=D.cameras.new('c'); cam=link(D.objects.new('cam',Cc)); sc.camera=cam; cam.location=(0,-13.5,.1); cam.rotation_euler=(Vector((0.02,0,-.12))-cam.location).to_track_quat('-Z','Y').to_euler(); Cc.lens=float(a_[3]) if len(a_:=sys.argv[sys.argv.index("--")+1:])>3 else 78; Cc.dof.use_dof=True; Cc.dof.focus_distance=12.7; Cc.dof.aperture_fstop=.35
sc.render.engine='BLENDER_EEVEE'; a=sys.argv[sys.argv.index('--')+1:]; sc.eevee.taa_render_samples=int(a[2]); sc.render.resolution_x=sc.render.resolution_y=int(a[1]); sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.2
for m in D.materials:
    if m.name.startswith('lens') or m.name.endswith('_wet'): m.surface_render_method='BLENDED'
    if m.name.endswith('_teeth'):
        B_=m.node_tree.nodes['Principled BSDF'].inputs; B_['Subsurface Weight'].default_value=0; B_['Coat Weight'].default_value=0; B_['Base Color'].default_value=(.82,.74,.62,1); B_['Roughness'].default_value=.5
sc.render.filepath=os.path.abspath(a[0]); bpy.ops.render.render(write_still=True); print('OK',flush=True)
