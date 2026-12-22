"""Mia (6), her toys and her room. Shared by photo/story/anim. EEVEE only."""
import sys,os,json; LAB=os.path.expanduser('~/cizgi/opus56-lab'); sys.path.insert(0,LAB); HERE=os.path.dirname(os.path.abspath(__file__))
SRC=open(LAB+'/scene.py').read(); exec(SRC.split('# ---------- people')[0])
import face,cast,hair; from face import *; from hair import scalp,skullpush,undercoat,locks
def full(d): z=dict(smile=0,sad=0,browIn=0,browOut=0,furrow=0,lidU=.60,lidL=.50,squint=0,stretch=0,jaw=0,pucker=0,press=0,chin=0,lipUp=0,lipDn=0,tilt=0,tear=0,gx=0,gy=0,yaw=0,pitch=0,roll=0,sneer=0); z.update(d); return z
u_,v_=np.meshgrid(np.linspace(0,np.pi,24),np.linspace(0,2*np.pi,36,endpoint=False),indexing='ij'); SV=np.stack([np.sin(u_)*np.cos(v_),np.sin(u_)*np.sin(v_),np.cos(u_)],-1).reshape(-1,3); i=np.arange(23)[:,None]*36; j=np.arange(36)[None]; SF=np.stack([i+j,i+j+36,i+(j+1)%36+36,i+(j+1)%36],-1).reshape(-1,4)
NOSE=(0,-1.03,-.330)
def mia():
    E=(.365,-.60,-.10); S=face.tommy()
    def sdf(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0])
        d=ell(q,(0,.16,.38),(.94,1.0,.92)); d=smin(d,ell(q,(0,-.12,-.32),(.74,.74,.61)),.28)
        d=smin(d,sph(q,(.40,-.47,-.40),.34),.26); d=smin(d,ell(q,(0,-.60,-.83),(.225,.18,.15)),.28); d=smin(d,ell(q,(0,-.70,-.64),(.245,.25,.19)),.16)
        d=smax(d,-ell(q,(E[0],-.97,E[2]),(.24,.21,.20)),.12); d=smin(d,ell(q,E,(.240,.214,.224)),.08)
        d=smin(d,cap(q,(0,-.82,-.10),(0,-.98,-.285),.04,.06),.12); d=smin(d,ell(q,NOSE,(.088,.080,.074)),.07); return smin(d,sph(q,(.078,-.985,-.350),.040),.045)
    S.update(sdf=sdf,eye=E,R=.264,mouth=(0,-.95,-.6625),mw=.135,mouth_w=.150,mouth_curve=0,wrinkle=0,lip=(.050,.064),lip_out=.045); S['detail']=lambda P,h:vnoise(P,8,3)*.001*ss(.1,.3,h.rho)-.016*np.exp(-(P[:,0]/.030)**2)*np.exp(-((P[:,2]+.510)/.065)**4)*(P[:,1]<-.5); return S
LM={**cast.LOOK['tommy'],'freckles':0,'skin':'#f6c6a6','red':[1.0,.64,.58],'bag':[1.0,.90,.86],'lip':'#e07f7c','iriscol':'#2f74b8','iris':.80,'pupil':.44,'browCol':'#a67c4c','browN':620,'browW':.030,'browL':.070,'browR':.0045,'browMess':.12,'gap':.006,'toothw':.054,'lash':'#3a2116','nlash':30,'lashL':.050,'lashr':.0062,'ear':.66,'earout':46,'earz':-.10,'lidtint':[1.0,.86,.80]}
_pose=Person.pose
def _soft(s,e):   # cheeks may rise in a smile, but skin never shows through the eyeball
    _pose(s,e); n=len(s.head.data.vertices); V=np.zeros(n*3,np.float32); s.head.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); R=s.S['R']
    H=s.H; nb=H.ni*H.nphi; g=V[nb:nb+H.nr*H.nphi].reshape(H.nr,H.nphi,3).copy(); P0=H.P0[nb:nb+H.nr*H.nphi]
    k=(ss(.10,.24,np.linalg.norm((P0-np.array(s.S['mouth']))*np.array([.8,.3,1.]),axis=1))*ss(.25,-.25,P0[:,1])*(1-np.exp(-(np.linalg.norm(P0-np.array(NOSE),axis=1)/.20)**4))).reshape(H.nr,H.nphi,1)
    for _ in range(70): L=(np.roll(g,1,1)+np.roll(g,-1,1)); L[1:-1]=(L[1:-1]+g[2:]+g[:-2])/4; L[0]/=2; L[-1]/=2; g+=(L-g)*k*.8
    V[nb:nb+H.nr*H.nphi]=g.reshape(-1,3)
    G_=lambda k,d=0:e.get(k,d)
    X0=H.P0; zm=s.S['mouth'][2]; ju=nb+H.nphi//4; mid=min(1.3,G_('smile'))
    # philtrum: a smile pulls the corners, the middle of the upper lip stays well below the nose
    lift=(V[ju,2]-X0[ju,2])-.012*mid; V[:,2]-=.6*max(0,lift)*np.exp(-(X0[:,0]/.17)**4)*np.exp(-((X0[:,2]-zm)/.20)**4)*(X0[:,1]<0)
    q_=np.clip(np.abs(X0[:,0])/.15,0,1.15)**2.2*np.exp(-(np.abs(X0[:,0])/.27)**4)*np.exp(-((X0[:,2]-zm+.035)/.17)**2)*s.low*(X0[:,1]<0); V[:,2]+=q_*G_('jaw')*min(1,G_('smile'))*.27; g[:]=V[nb:nb+H.nr*H.nphi].reshape(g.shape)   # round U-shaped laugh
    for sd,sn in((-1,'L'),(1,'R')):
        c=np.array([sd*s.S['eye'][0],s.S['eye'][1],s.S['eye'][2]]); d=V-c; r=np.maximum(np.linalg.norm(d,axis=1),1e-6); A=np.arctan2(d[:,2],-d[:,1]); sx=np.sqrt(np.clip(1-(d[:,0]/r)**2,0,1)); bl=G_('blink')+G_('blink'+sn)
        eu=(G_('lidU',.62)+G_('gy')*.55)*(1-bl)-.30*bl; el=(-(G_('lidL',.52)-G_('squint')*.18-G_('smile')*.14)+G_('gy')*.35)*(1-bl)-.34*bl; near=(r<R*1.35)&(d[:,1]<.02)
        op=ss(el-.20,el-.06,A)*(1-ss(eu+.25,eu+.55,A))*ss(.12,.34,sx); t=np.minimum(r,R*.93)*op+np.maximum(r,R*1.085)*(1-op); lo=(A<(el+eu)/2)|(op>0)
        V+=d*((t/r-1)*near*lo)[:,None]
    nb0=H.ni*H.nphi; f_=np.repeat(np.arange(H.ni,0,-1)/H.ni,H.nphi); zc=g[0][:,2].mean(); V[:nb0,2]=zc+(V[:nb0,2]-zc)*(1-.45*f_)+.04*f_   # small child mouth: keep the bag, teeth and tongue inside
    setv(s.head,V); s.tup[0].scale=(1,1,.72); s.tup[0].location=(0,.075,V[ju,2]-.004-.72*(zm+.055)); s.tlo[0].hide_render=True; s.tongue.location=(0,.20,.2*(zm-.11)-.035); s.tongue.scale=(.7,1,.8)
Person.pose=_soft
k_=Person('mia',mia(),LM); m=k_
_c=m.head.data.color_attributes['Col'].data; _n=len(m.head.data.vertices); _q=np.zeros(_n*4,np.float32); _c.foreach_get('color',_q); _q=_q.reshape(-1,4); _P=m.H.P0
def _tn(w,c):
    w=np.clip(w,0,1)[:,None]; _q[:,:3]=_q[:,:3]*(1-w)+srgb(c)*w
for sd in(-1,1): _tn(np.exp(-(np.linalg.norm((_P-np.array([sd*.52,-.74,-.46]))*np.array([1,.5,1.05]),axis=1)/.23)**2)*.52,'#f27f74')
_tn(np.exp(-(np.linalg.norm(_P-np.array(NOSE),axis=1)/.11)**2)*.42,'#f08a74')
_r=np.random.default_rng(12); _fx=_r.normal(size=46)*.30; _fz=-.36+_r.normal(size=46)*.055-.10*np.abs(_fx)
for x_,z_,a_ in zip(_fx,_fz,_r.random(46)): _tn((1-ss(.006,.013,np.hypot(_P[:,0]-x_,_P[:,2]-z_)))*(_P[:,1]<-.3)*(.22+.25*a_),'#a85f3c')
for sd,q,o,c in m.lids:   # dark lash line instead of heavy lashes
    if q=='u': _a=o.data.color_attributes['Col'].data; _z=np.zeros(len(o.data.vertices)*4,np.float32); _a.foreach_get('color',_z); _z=_z.reshape(32,64,4); _z[-5:-1,:,:3]=srgb('#4a2a1c'); _a.foreach_set('color',_z.ravel())
_c.foreach_set('color',_q.ravel())
mb=link(D.objects.new('mbody',None))
def blonde(p,seed=4,col='#f3c673',dark='#cf9c4e'):
    S=p.S; rg=np.random.default_rng(seed); k=16; t=np.linspace(0,1,k); hm=mat('mhair',rough=.40,vcol=True,Sheen_Weight=.25); line=([-1,-.72,-.55,-.2,.05,.3,.6,1.3],[.92,.80,.52,.10,.0,-.34,-.52,-.62]); L=lambda n,C,r,sd,**z:locks(n,C,r,hm,p.root,col,ns=5,var=.20,seed=sd,**z)
    bez=lambda A,M,B:(1-t)[None,:,None]**2*A[:,None]+2*(t*(1-t))[None,:,None]*M[:,None]+(t**2)[None,:,None]*B[:,None]
    P,N=scalp(S,3000,rg,line); n=len(P); sd=np.where(P[:,0]+.03*rg.normal(size=n)>0,1.,-1.); T=np.stack([sd*.66,np.full(n,.26),np.full(n,1.10)],-1); h=rg.random(n)
    end=T+rg.normal(size=(n,3))*.05; mid=(P+end)/2+N*(.10+.07*h)[:,None]; C=bez(P,mid,end); C=skullpush(C,S,.012+.075*np.sin(np.pi*np.clip(t*1.05,0,1))[None]**.7*(.5+.5*h[:,None])); L('mlocks',C,.020+.010*rg.random(n),2,root=.04)
    for s_ in(-1,1):   # messy buns
        B=np.array([s_*.80,.26,1.26]); nb=420; an=rg.random(nb)[:,None]*6.28+t[None]*3.0; la=np.linspace(-1.35,1.35,nb)[:,None]*.8+.16*np.sin(an+rg.random((nb,1))*1.5); r=.30*(1+.07*rg.normal(size=(nb,1))); X=np.stack([np.cos(an)*np.cos(la)*r,np.sin(an)*np.cos(la)*r,np.sin(la)*r*.92],-1)
        q=s_*.55; Rm=np.array([[np.cos(q),0,np.sin(q)],[0,1,0],[-np.sin(q),0,np.cos(q)]]); L('bun',X@Rm.T+B,.034+.014*rg.random(nb),5+s_); mesh('buncore',SV*np.array([.27,.27,.25])+B,SF,mat('bc%d'%s_,dark,.6),p.root)
        nw=46; d=rg.normal(size=(nw,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); A=B+d*.27; M=A+d*.16+rg.normal(size=(nw,3))*.05; E_=A+d*(.16+.16*rg.random((nw,1)))+np.array([s_*.05,0,-.18]); L('wisp',bez(A,M,E_),.010,8+s_)
        tube([B+Rm@np.array([.17*np.cos(q_),.17*np.sin(q_),-.27]) for q_ in np.linspace(0,2*np.pi,30)],.045,mat('tie%d'%s_,'#3d6fa8',.6),p.root,12)
    def drape(x0,x1,z1,r,sd,lift=.05):   # hair lying on the forehead / temples
        n=len(x0); F=np.stack([x0,np.full(n,-.42),np.full(n,1.15)],-1); F,_=project(F,S['sdf'],0,4); E2=np.stack([x1,np.where(np.abs(x1)>.72,-.62,-.98),z1],-1); E2,_=project(E2,S['sdf'],.03,4); M=(F+E2)/2+np.stack([(x1-x0)*.05,np.full(n,-.22),np.full(n,.16)],-1); C=bez(F,M,E2); C=skullpush(C,S,np.broadcast_to(lift+.03*np.sin(np.pi*t)[None],C.shape[:2]).copy()); L('fringe',C,r,sd,root=.05)
    n=250; u=rg.random(n); x0=.16+.10*rg.normal(size=n); x1=.16-.86*u+.05*rg.normal(size=n); z1=.38+.17*rg.random(n)-.62*np.clip(-x1-.28,0,1)**1.15; drape(x0,x1,z1,.017+.009*rg.random(n),9)
    n=130; u=rg.random(n); x0=.22+.08*rg.normal(size=n); x1=.22+.62*u+.05*rg.normal(size=n); z1=.46+.15*rg.random(n)-.85*np.clip(x1-.40,0,1); drape(x0,x1,z1,.017+.009*rg.random(n),10)
    n=16; x1=np.linspace(-.42,.30,n)+.05*rg.normal(size=n); drape(.16+.05*rg.normal(size=n),x1,.20+.12*rg.random(n),.009,11,.06)
    for s_ in(-1,1):   # loose strands framing the face
        n=34; A=np.stack([s_*(.72+.05*rg.normal(size=n)),np.full(n,-.40),.62+.10*rg.random(n)],-1); A,_=project(A,S['sdf'],.02,4); ln=rg.random(n); M=np.stack([s_*(.98+.05*rg.normal(size=n)),-.66+.08*rg.normal(size=n),.10+.1*rg.normal(size=n)],-1); E_=np.stack([s_*(.86+.14*rg.random(n)),-.60+.12*rg.normal(size=n),-.30-.55*ln],-1); C=bez(A,M,E_); C[...,0]+=s_*.02*np.sin(t*7+ln[:,None]*6)*t; C=skullpush(C,S,np.full(C.shape[:2],.03)); L('side',C,.011+.007*rg.random(n),13+s_)
    undercoat(p,dark,line)
blonde(m)
def neck(p,body,r,z0,z1,y=.16):
    K=spline([(r*1.05,r*1.05,z0,y),(r,r,(z0+z1)/2,y+.03),(r*1.12,r*1.1,z1,y+.08),(r*1.9,r*1.4,z1-.3,y+.1)],50); a=np.linspace(0,2*np.pi,96,endpoint=False); V=np.stack([np.cos(a)[None]*K[:,0:1],np.sin(a)[None]*K[:,1:2]+K[:,3:4],np.repeat(K[:,2:3],96,1)],-1).reshape(-1,3); i=np.arange(49)[:,None]*96; j=np.arange(96)[None]; mesh('neck',V,np.stack([i+j,i+(j+1)%96,i+96+(j+1)%96,i+96+j],-1).reshape(-1,4),p.skin,body,np.tile(p.base*np.array([.96,.82,.78]),(len(V),1)))
neck(m,mb,.29,-.55,-1.40); KN=knit(); black=mat('black','#101114',.18,Coat_Weight=.6)
st_=np.where((np.mgrid[0:256,0:256][0]//32)%2==0,.15,.95)*(.9+.1*np.random.default_rng(1).random((256,256))); tee=cloth('tee','#b9d3ea',st_,(1,3),.004,.55,.8); den=cloth('denim','#3d6fa8',np.random.default_rng(3).random((256,256)),(5,5),.012,.22,.8)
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
    B_=D.materials['mia_tongue'].node_tree.nodes['Principled BSDF'].inputs; B_['Coat Weight'].default_value=0; B_['Subsurface Weight'].default_value=0; B_['Roughness'].default_value=.7; B_['Base Color'].default_value=(*srgb('#c9726e'),1); B_['Specular IOR Level'].default_value=.2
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
