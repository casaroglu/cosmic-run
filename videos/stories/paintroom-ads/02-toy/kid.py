"""Mia (6), her toys and her room. Shared by photo/story/anim. EEVEE only."""
import sys,os,json; LAB=os.path.expanduser('~/cizgi/opus56-lab'); sys.path.insert(0,LAB); HERE=os.path.dirname(os.path.abspath(__file__))
SRC=open(LAB+'/scene.py').read(); exec(SRC.split('# ---------- people')[0])
import face,cast,hair; from face import *; from hair import scalp,skullpush,undercoat,locks
def full(d): z=dict(smile=0,sad=0,browIn=0,browOut=0,furrow=0,lidU=.60,lidL=.50,squint=0,stretch=0,jaw=0,pucker=0,press=0,chin=0,lipUp=0,lipDn=0,tilt=0,tear=0,gx=0,gy=0,yaw=0,pitch=0,roll=0,sneer=0); z.update(d); return z
u_,v_=np.meshgrid(np.linspace(0,np.pi,24),np.linspace(0,2*np.pi,36,endpoint=False),indexing='ij'); SV=np.stack([np.sin(u_)*np.cos(v_),np.sin(u_)*np.sin(v_),np.cos(u_)],-1).reshape(-1,3); i=np.arange(23)[:,None]*36; j=np.arange(36)[None]; SF=np.stack([i+j,i+j+36,i+(j+1)%36+36,i+(j+1)%36],-1).reshape(-1,4)
def mia():
    E=(.352,-.60,-.02); S=face.tommy()
    def sdf(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0])
        d=ell(q,(0,.16,.38),(.92,1.0,.92)); d=smin(d,ell(q,(0,-.12,-.28),(.72,.72,.64)),.26)
        d=smin(d,sph(q,(.40,-.46,-.36),.33),.26); d=smin(d,ell(q,(0,-.54,-.74),(.27,.20,.17)),.30); d=smin(d,ell(q,(0,-.68,-.56),(.26,.27,.20)),.16)
        d=smax(d,-ell(q,(E[0],-.97,E[2]),(.25,.22,.21)),.12); d=smin(d,ell(q,E,(.268,.238,.250)),.08)
        d=smin(d,cap(q,(0,-.80,.04),(0,-.97,-.20),.045,.06),.12); return smin(d,ell(q,(0,-1.02,-.235),(.088,.080,.070)),.08)
    S.update(sdf=sdf,eye=E,R=.292,mouth=(0,-.93,-.56),mw=.21,mouth_w=.215,wrinkle=0,lip=(.046,.062),lip_out=.036); S['detail']=lambda P,h:vnoise(P,8,3)*.001*ss(.1,.3,h.rho); return S
LM={**cast.LOOK['tommy'],'freckles':0,'skin':'#f2bd9e','red':[1.0,.60,.54],'bag':[1.0,.90,.86],'lip':'#d9807a','iriscol':'#6a8f3c','iris':.70,'pupil':.52,'browCol':'#a85a2a','browN':900,'browW':.042,'browL':.075,'browR':.0065,'browMess':.18,'gap':.012,'toothw':.074,'lash':'#4a2a1a','nlash':15,'lashL':.07,'lashr':.0075,'ear':.66,'earout':40,'lidtint':[1.0,.88,.83]}
_pose=Person.pose
def _soft(s,e):   # cheeks may rise in a smile, but skin never shows through the eyeball
    _pose(s,e); n=len(s.head.data.vertices); V=np.zeros(n*3,np.float32); s.head.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); R=s.S['R']
    H=s.H; nb=H.ni*H.nphi; g=V[nb:nb+H.nr*H.nphi].reshape(H.nr,H.nphi,3).copy(); P0=H.P0[nb:nb+H.nr*H.nphi]
    k=(ss(.10,.24,np.linalg.norm((P0-np.array(s.S['mouth']))*np.array([.8,.3,1.]),axis=1))*ss(.25,-.25,P0[:,1])*(1-.75*np.exp(-(np.linalg.norm(P0-np.array([0,-1.05,-.23]),axis=1)/.13)**4))).reshape(H.nr,H.nphi,1)
    for _ in range(70): L=(np.roll(g,1,1)+np.roll(g,-1,1)); L[1:-1]=(L[1:-1]+g[2:]+g[:-2])/4; L[0]/=2; L[-1]/=2; g+=(L-g)*k*.8
    V[nb:nb+H.nr*H.nphi]=g.reshape(-1,3)
    G_=lambda k,d=0:e.get(k,d)
    for sd,sn in((-1,'L'),(1,'R')):
        c=np.array([sd*s.S['eye'][0],s.S['eye'][1],s.S['eye'][2]]); d=V-c; r=np.maximum(np.linalg.norm(d,axis=1),1e-6); A=np.arctan2(d[:,2],-d[:,1]); sx=np.sqrt(np.clip(1-(d[:,0]/r)**2,0,1)); bl=G_('blink')+G_('blink'+sn)
        eu=(G_('lidU',.62)+G_('gy')*.55)*(1-bl)-.30*bl; el=(-(G_('lidL',.52)-G_('squint')*.18-G_('smile')*.14)+G_('gy')*.35)*(1-bl)-.34*bl; near=(r<R*1.35)&(d[:,1]<.02)
        op=ss(el-.20,el-.06,A)*(1-ss(eu+.25,eu+.55,A))*ss(.12,.34,sx); t=np.minimum(r,R*.93)*op+np.maximum(r,R*1.085)*(1-op); lo=(A<(el+eu)/2)|(op>0)
        V+=d*((t/r-1)*near*lo)[:,None]
    setv(s.head,V)
Person.pose=_soft
k_=Person('mia',mia(),LM); m=k_
_c=m.head.data.color_attributes['Col'].data; _n=len(m.head.data.vertices); _q=np.zeros(_n*4,np.float32); _c.foreach_get('color',_q); _q=_q.reshape(-1,4); _w=np.clip(sum(np.exp(-(np.linalg.norm((m.H.P0-np.array([sd*.50,-.78,-.34]))*np.array([1,.5,1.15]),axis=1)/.20)**2) for sd in(-1,1)),0,1)[:,None]*.62; _q[:,:3]=_q[:,:3]*(1-_w)+srgb('#f08a78')*_w
for x_,z_ in((.27,-.36),(.36,-.31),(.45,-.35),(.33,-.43),(.43,-.44),(.53,-.41),(.09,-.17)):
    for sd in(-1,1): _d=np.hypot(m.H.P0[:,0]-sd*(x_+.012*sd),m.H.P0[:,2]-z_-.01*sd); _w=((1-ss(.010,.019,_d))*(m.H.P0[:,1]<-.3))[:,None]*.55; _q[:,:3]=_q[:,:3]*(1-_w)+srgb('#a85f3c')*_w
_c.foreach_set('color',_q.ravel())
mb=link(D.objects.new('mbody',None))
def pigtails(p,seed=4,col='#c06a2c',dark='#8a4418'):
    S=p.S; rg=np.random.default_rng(seed); k=16; t=np.linspace(0,1,k); hm=mat('mhair',rough=.36,vcol=True); line=([-1,-.72,-.55,-.2,.05,.3,.6,1.3],[.98,.86,.58,.20,.04,-.30,-.5,-.62])
    P,N=scalp(S,1000,rg,line); n=len(P); sd=np.where(P[:,0]+.02*rg.normal(size=n)>0,1.,-1.); T=np.stack([sd*1.00,np.full(n,.30),np.full(n,.52)],-1); h=rg.random(n)
    end=T+rg.normal(size=(n,3))*.035; mid=(P+end)/2+N*(.12+.06*h)[:,None]; C=(1-t)[None,:,None]**2*P[:,None]+2*(t*(1-t))[None,:,None]*mid[:,None]+(t**2)[None,:,None]*end[:,None]; C=skullpush(C,S,.015+.085*np.sin(np.pi*np.clip(t*1.05,0,1))[None]**.7*(.6+.4*h[:,None])); locks('mlocks',C,.044+.02*rg.random(n),hm,p.root,col,seed=2,root=.05)
    for s_ in(-1,1):   # tails
        n=80; a=rg.random(n)*6.28; r=np.sqrt(rg.random(n))*.20; o=np.stack([np.cos(a)*r*.7,np.sin(a)*r,np.zeros(n)],-1); base=np.array([s_*1.02,.30,.52]); A=base+o*.35; M=base+np.array([s_*.42,-.05,.16])+o*1.3; Bz=base+np.array([s_*.50,-.12,-.62])+o*1.5+rg.normal(size=(n,3))*.05; C=(1-t)[None,:,None]**2*A[:,None]+2*(t*(1-t))[None,:,None]*M[:,None]+(t**2)[None,:,None]*Bz[:,None]; locks('tail',C,.055+.02*rg.random(n),hm,p.root,col,seed=5+s_)
        tube([base+np.array([s_*.03,.17*np.cos(q),.17*np.sin(q)]) for q in np.linspace(0,2*np.pi,30)],.055,mat('tie','#ffd23f',.35),p.root,12)
    x=np.linspace(-.70,.70,60)+rg.normal(size=60)*.02; F=np.stack([x*.72,-.50+.0*x,np.full(60,1.05)],-1); F,_=project(F,S['sdf'],0,4); E2=np.stack([x*1.02+.05*rg.normal(size=60),np.full(60,-.98),.50+.09*rg.random(60)-.22*x**2],-1); E2,_=project(E2,S['sdf'],0,4); M=(F+E2)/2+np.array([0,-.14,.06]); C=(1-t)[None,:,None]**2*F[:,None]+2*(t*(1-t))[None,:,None]*M[:,None]+(t**2)[None,:,None]*E2[:,None]; C=skullpush(C,S,np.broadcast_to(.05+.03*np.sin(np.pi*t)[None],C.shape[:2]).copy()); locks('fringe',C,.040+.018*rg.random(60),hm,p.root,col,seed=9,root=.04)
    undercoat(p,dark,line)
pigtails(m)
def neck(p,body,r,z0,z1,y=.16):
    K=spline([(r*1.05,r*1.05,z0,y),(r,r,(z0+z1)/2,y+.03),(r*1.12,r*1.1,z1,y+.08),(r*1.9,r*1.4,z1-.3,y+.1)],50); a=np.linspace(0,2*np.pi,96,endpoint=False); V=np.stack([np.cos(a)[None]*K[:,0:1],np.sin(a)[None]*K[:,1:2]+K[:,3:4],np.repeat(K[:,2:3],96,1)],-1).reshape(-1,3); i=np.arange(49)[:,None]*96; j=np.arange(96)[None]; mesh('neck',V,np.stack([i+j,i+(j+1)%96,i+96+(j+1)%96,i+96+j],-1).reshape(-1,4),p.skin,body,np.tile(p.base*np.array([.96,.82,.78]),(len(V),1)))
neck(m,mb,.29,-.55,-1.40); KN=knit(); black=mat('black','#101114',.18,Coat_Weight=.6)
st_=np.where((np.mgrid[0:256,0:256][0]//32)%2==0,.15,.95)*(.9+.1*np.random.default_rng(1).random((256,256))); tee=cloth('tee','#f3b13a',st_,(1,3),.004,.55,.8); den=cloth('denim','#3d6fa8',np.random.default_rng(3).random((256,256)),(5,5),.012,.22,.8)
garment([(.40,.40,-1.18,.24),(.58,.52,-1.32,.24),(1.00,.64,-1.50,.26),(1.24,.72,-1.80,.28),(1.30,.78,-2.4,.28),(1.32,.8,-4.4,.28)],tee,mb,folds=.02,seed=3,uvs=(6,5))
def bib():
    o=mesh('bib',[(-.55,-.60,-2.0),(.55,-.60,-2.0),(.78,-.62,-3.4),(-.78,-.62,-3.4)],[(0,1,2,3)],den,mb,smooth=False); L=o.data.uv_layers.new(name='UVMap'); L.data.foreach_set('uv',[0,1,1,1,1,0,0,0]); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.07; q=o.modifiers.new('b','BEVEL'); q.width=.05; q.segments=4
    for sd in(-1,1): tube(spline([(sd*.46,-.62,-2.12),(sd*.52,-.55,-1.72),(sd*.56,-.22,-1.40),(sd*.55,.4,-1.35)],40),.075,den,mb,10); mesh('btn',SV*np.array([.085,.05,.085])+np.array([sd*.46,-.69,-2.12]),SF,mat('brass','#d9a441',.25,Metallic=1.),mb)
bib()
# ---------- toys (each on its own empty, sitting at z=0, facing -Y)
fz=[(26,.55,.03),(70,.4,.012)]
def plush(n,c): return mat(n,c,.95,bump=fz,Sheen_Weight=.8,Sheen_Roughness=.5,Subsurface_Weight=.12,Subsurface_Scale=.05)
eyeb=mat('eyeb','#14100e',.08,Coat_Weight=1); thr=mat('thr','#6b4636',.7); TOY={}
def toy(n): o=link(D.objects.new(n,None)); TOY[n]=o; return o
def eyes(o,x,y,z,r):
    for s_ in(-1,1): mesh('eye',SV*np.array([r,r*.6,r])+np.array([s_*x,y,z]),SF,eyeb,o)
def bunny():
    o=toy('bunny'); w=plush('bw','#d8cfc6'); pk=plush('bp','#f0a5a2'); cr=plush('bc','#fbf3e6')
    def body(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0]); d=ell(p,(0,0,.62),(.60,.52,.66)); d=smin(d,ell(p,(0,-.04,1.62),(.60,.52,.54)),.10); d=smin(d,cap(q,(.40,-.30,.22),(.52,-.86,.20),.21,.23),.10); d=smin(d,cap(q,(.50,-.12,.98),(.62,-.52,.52),.15,.17),.08); return smin(d,sph(q,(.24,-.36,1.50),.22),.14)
    sdfmesh(body,(-1,-1.25,-.1),(1,.7,2.3),.028,w,o)
    R=lambda p:cap(p,(.24,.02,2.02),(.34,.02,2.98),.15,.19); L=lambda p:smin(cap(p,(-.24,.02,2.02),(-.42,.0,2.62),.15,.18),cap(p,(-.42,.0,2.62),(-.92,-.12,2.40),.18,.19),.10)
    flat=lambda f:(lambda p:f(p*np.array([1,1.9,1])-np.array([0,.02*.9,0]))*.8)
    sdfmesh(flat(R),(0,-.4,1.8),(.7,.4,3.3),.026,w,o); sdfmesh(flat(L),(-1.25,-.4,1.8),(0,.4,3.0),.026,w,o)
    mesh('in',SV*np.array([.095,.05,.40])+np.array([.30,-.095,2.62]),SF,pk,o)
    q=mesh('in',SV*np.array([.27,.05,.095]),SF,pk,o); q.location=(-.70,-.15,2.51); q.rotation_euler=(0,-.42,.20)
    mesh('tum',SV*np.array([.38,.14,.44])+np.array([0,-.43,.62]),SF,cr,o); eyes(o,.225,-.50,1.72,.088)
    mesh('nose',SV*np.array([.085,.06,.062])+np.array([0,-.615,1.55]),SF,mat('nz','#d9726f',.5),o); tube([(0,-.625,1.50),(0,-.63,1.40)],.014,thr,o,8); tube(spline([(-.13,-.585,1.37),(-.06,-.62,1.33),(0,-.63,1.39),(.06,-.62,1.33),(.13,-.585,1.37)],24),.014,thr,o,8)
    for s_ in(-1,1): mesh('pad',SV*np.array([.145,.05,.145])+np.array([s_*.535,-1.075,.20]),SF,pk,o)
    sc_=cloth('scarf','#c8443c',KN,(3,.6),.05); K=[(.44*np.cos(a),.02+.40*np.sin(a),1.17+.03*np.sin(3*a)) for a in np.linspace(0,2*np.pi,30)]; tube(K,.105,mat('sc2','#c8443c',.9,bump=[(30,.5,.03)],Sheen_Weight=.5),o,16); tube(spline([(.14,-.42,1.16),(.20,-.54,.95),(.24,-.58,.62)],24),np.linspace(.09,.12,24),D.materials['sc2'],o,14)
    pt=mesh('patch',SV*np.array([.15,.06,.15])+np.array([-.40,-.37,.88]),SF,mat('pt','#5d8fc4',.9,bump=[(40,.4,.02)]),o); 
    for a in np.linspace(0,6.28,8,endpoint=False): tube([(-.40+.12*np.cos(a),-.445,.88+.12*np.sin(a)),(-.40+.18*np.cos(a),-.41,.88+.18*np.sin(a))],.010,thr,o,6)
    return o
def bear():
    o=toy('bear'); w=plush('brw','#a56a3c'); c=plush('brc','#e6c08c')
    def f(p): q=p.copy(); q[...,0]=np.abs(q[...,0]); d=ell(p,(0,0,.62),(.64,.54,.66)); d=smin(d,ell(p,(0,-.04,1.66),(.62,.55,.54)),.08); d=smin(d,sph(q,(.46,.02,2.10),.21),.06); d=smin(d,cap(q,(.42,-.30,.22),(.56,-.80,.20),.21,.24),.10); return smin(d,cap(q,(.52,-.10,1.02),(.80,-.46,.62),.16,.18),.08)
    sdfmesh(f,(-1.1,-1.15,-.1),(1.1,.7,2.4),.032,w,o); mesh('mz',SV*np.array([.27,.20,.21])+np.array([0,-.52,1.52]),SF,c,o); mesh('tm',SV*np.array([.40,.14,.44])+np.array([0,-.46,.62]),SF,c,o); eyes(o,.21,-.535,1.78,.078); mesh('ns',SV*np.array([.09,.06,.065])+np.array([0,-.715,1.60]),SF,eyeb,o); return o
def robot():
    o=toy('robot'); a_=mat('rb','#4fa3a5',.35,Coat_Weight=.4); r_=mat('rr','#e8663a',.35,Coat_Weight=.4); y_=mat('ry','#ffd76a',.3,Emission_Strength=.6); y_.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.7,.2,1)
    box((0,0,.85),(1.0,.75,1.0),a_,o,.10,seg=5); box((0,-.03,1.72),(.85,.68,.62),a_,o,.12,seg=5); box((0,-.40,.88),(.55,.06,.42),mat('rp','#f3ead8',.5),o,.03)
    for s_ in(-1,1): box((s_*.26,-.05,.18),(.34,.5,.36),r_,o,.06); box((s_*.66,-.05,.90),(.20,.28,.72),r_,o,.08); mesh('e',SV*np.array([.13,.06,.13])+np.array([s_*.19,-.36,1.76]),SF,y_,o); mesh('pu',SV*np.array([.05,.03,.05])+np.array([s_*.19,-.42,1.76]),SF,eyeb,o)
    tube([(0,0,2.0),(0,0,2.30)],.03,r_,o,8); mesh('an',SV*.09+np.array([0,0,2.36]),SF,y_,o); tube([(-.18,-.375,1.54),(.18,-.375,1.54)],.022,eyeb,o,8); return o
def duck():
    o=toy('duck'); y_=mat('dk','#ffc928',.30,Coat_Weight=.6,Subsurface_Weight=.2,Subsurface_Scale=.1); f=lambda p:smin(smin(ell(p,(0,.10,.52),(.62,.80,.52)),sph(p,(0,-.30,1.22),.45),.16),cap(p,(0,.70,.62),(0,1.0,.98),.20,.07),.12); sdfmesh(f,(-.8,-1.0,-.1),(.8,1.2,1.8),.03,y_,o); mesh('bk',SV*np.array([.21,.24,.085])+np.array([0,-.76,1.14]),SF,mat('dbk','#f0702a',.35),o); eyes(o,.19,-.66,1.36,.07); return o
def dino():
    o=toy('dino'); gm=plush('dn','#6fae5a'); f=lambda p:(lambda q:smin(smin(smin(ell(p,(0,.05,.66),(.56,.58,.66)),smin(cap(p,(0,0,1.0),(0,-.10,1.78),.34,.34),ell(p,(0,-.38,1.80),(.33,.42,.27)),.14),.16),cap(p,(0,.4,.42),(.25,1.3,.16),.34,.10),.2),smin(cap(q,(.36,-.25,.20),(.42,-.62,.18),.21,.21),cap(q,(.34,-.35,1.02),(.40,-.68,.94),.10,.09),.03),.08))(np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)); sdfmesh(f,(-.9,-1.1,-.1),(.9,1.6,2.4),.034,gm,o)
    om=plush('do','#f2a13c'); [mesh('sp',SV*np.array([.05,.17,.17])*(1-.05*i)+np.array([0,.26+.09*i,2.05-.27*i]),SF,om,o) for i in range(7)]; mesh('bl',SV*np.array([.36,.12,.44])+np.array([0,-.47,.62]),SF,plush('db','#f3e3a4'),o); eyes(o,.24,-.60,1.98,.07); return o
def finish(sp,res):
    sc.render.engine='BLENDER_EEVEE'; e=sc.eevee
    for k,v in dict(taa_render_samples=sp,use_raytracing=False,use_shadows=True,shadow_ray_count=1,shadow_step_count=6,use_fast_gi=True).items():
        if hasattr(e,k): setattr(e,k,v)
    for q in D.materials:
        if q.name.startswith('lens') or q.name.endswith('_wet'): q.surface_render_method='BLENDED'
        if q.name.endswith('_wet'):
            for n_ in q.node_tree.nodes:
                if n_.type=='MIX_SHADER' and not n_.inputs[0].is_linked: n_.inputs[0].default_value=.08
        if q.name.endswith('_teeth'): B_=q.node_tree.nodes['Principled BSDF'].inputs; B_['Subsurface Weight'].default_value=0; B_['Coat Weight'].default_value=0; B_['Base Color'].default_value=(.82,.74,.62,1); B_['Roughness'].default_value=.5
    for p_ in PEOPLE:
        for o_ in p_.tear: o_.visible_shadow=False
        r_=p_.brow.data.attributes['radius'].data; R_=np.zeros(len(r_),np.float32); r_.foreach_get('value',R_); r_.foreach_set('value',R_*1.7)
    sc.render.resolution_x,sc.render.resolution_y=res; sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.2; sc.render.image_settings.file_format='PNG'
PEOPLE=[m]
def area(l,to,e,sz,c): L=D.lights.new('a','AREA'); L.energy=e; L.size=sz; L.color=c; o=link(D.objects.new('a',L)); o.location=l; o.rotation_euler=(Vector(to)-Vector(l)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.46,.52,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
C=D.cameras.new('c'); cam=link(D.objects.new('cam',C)); sc.camera=cam; C.dof.use_dof=True; C.clip_end=100
def look(p,l,f,fs,d=None): cam.location=p; cam.rotation_euler=(Vector(l)-Vector(p)).to_track_quat('-Z','Y').to_euler(); C.lens=f; C.dof.focus_distance=d or (Vector(l)-Vector(p)).length; C.dof.aperture_fstop=fs
def put(p,B,loc,yaw=0,pitch=0,roll=0): p.root.rotation_mode='YXZ'; p.root.location=loc; p.root.rotation_euler=(pitch,roll,yaw); B.location=(loc[0],loc[1]+.05,loc[2]+.24); B.rotation_euler=(0,0,yaw*.3)
def shoot(fn): sc.render.filepath=os.path.abspath(fn); bpy.ops.render.render(write_still=True); print('OK',fn,flush=True)
