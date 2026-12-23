"""Ad 06 'The Wall': Mom and Dad on top of Mia's kid.py. PX[name]=(person,body)"""
import os,types
_K=os.path.expanduser('~/cizgi/paintroom-toy/kid.py'); exec(open(_K).read().replace("HERE=os.path.dirname(os.path.abspath(__file__))","HERE=os.path.expanduser('~/cizgi/paintroom-toy')")); HERE=os.path.expanduser('~/cizgi/paintroom-wall')
PX={'MI':(m,mb)}
def mom_():
    S=face.grandma(); E=S['eye']
    def sdf(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0])
        d=ell(q,(0,.16,.36),(.90,1.0,.92)); d=smin(d,ell(q,(0,-.14,-.38),(.63,.72,.77)),.24)
        d=smin(d,sph(q,(.42,-.51,-.30),.29),.20); d=smin(d,ell(q,(0,-.62,-.94),(.23,.18,.16)),.30); d=smin(d,ell(q,(0,-.70,-.60),(.28,.28,.25)),.15); d=smin(d,cap(q,(.12,-.79,.38),(.50,-.63,.38),.06,.05),.12)
        d=smax(d,-ell(q,(E[0],-.97,E[2]-.01),(.25,.22,.20)),.10); d=smin(d,ell(q,E,(.250,.236,.236)),.07)
        d=smin(d,cap(q,(0,-.80,.14),(0,-1.02,-.21),.045,.07),.11); d=smin(d,ell(q,(0,-1.06,-.245),(.100,.098,.088)),.08); return smin(d,ell(q,(.085,-.985,-.265),(.052,.08,.05)),.05)
    S.update(sdf=sdf,wrinkle=.05,lip=(.070,.090),lip_out=.055); S['detail']=lambda P,h:vnoise(P,8,3)*.002*ss(.1,.3,h.rho); return S
def dad_():
    S=face.tommy(); b=S['sdf']
    def sdf(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0]); return smin(b(p),ell(q,(0,-.60,-.99),(.32,.22,.20)),.16)
    S.update(sdf=sdf,wrinkle=.12); return S
def tint(p,L):   # L: (weight array fn(P), colour)
    a=p.head.data.color_attributes['Col'].data; q=np.zeros(len(p.H.P0)*4,np.float32); a.foreach_get('color',q); q=q.reshape(-1,4)
    for f,c in L: w=np.clip(f(p.H.P0),0,1)[:,None]; q[:,:3]=q[:,:3]*(1-w)+srgb(c)*w
    a.foreach_set('color',q.ravel())
_d={}; exec(open(LAB+'/hair.py').read().replace('(.94-root)','(.992-root)'),_d); flock=_d['locks']
def bob(p,seed=7,col='#c98f4a',dark='#8a5a2a'):   # side part, loose waves to the chin
    S=p.S; rg=np.random.default_rng(seed); k=20; t=np.linspace(0,1,k); hm=mat('momhair',rough=.42,vcol=True,Sheen_Weight=.15); PART=.20
    line=([-1,-.72,-.55,-.2,.05,.3,.6,1.3],[.96,.86,.58,.14,.0,-.34,-.52,-.62]); P,N=scalp(S,900,rg,line); q_=~((P[:,1]<-.30)&(P[:,2]<1.12)&(np.abs(P[:,0])<.75)); P,N=P[q_],N[q_]; n=len(P); h=rg.random(n); sd=np.where(P[:,0]>PART+.03*rg.normal(size=n),1.,-1.)
    y1=np.clip(P[:,1]*.75+.10,-.42,.95)+.05*rg.normal(size=n); back=np.clip((y1-.35)/.6,0,1); x1=sd*(1.02-.55*back*rg.random(n)+.10*h); z1=-.62-.46*rg.random(n)**1.4
    E2=np.stack([x1,y1,z1],-1); M1=np.stack([sd*(1.05+.12*h)*(1-.35*back),np.clip(P[:,1],-.45,1.2)+.25*back,np.full(n,.72)],-1); M2=np.stack([sd*(1.22+.10*h)*(1-.30*back),y1+.12*back,np.full(n,-.20)],-1)
    a,b_,c_,d_=[f[None,:,None] for f in((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3)]; C=a*P[:,None]+b_*M1[:,None]+c_*M2[:,None]+d_*E2[:,None]
    ph=6.28*np.floor(np.arctan2(y1,sd)*3)/3+h*1.2; wv=ss(.35,.8,t)[None]*.085*np.sin(t[None]*12+ph[:,None]); C[...,0]+=wv*sd[:,None]; C[...,1]+=wv*.8; C[...,0]-=(ss(.72,1,t)[None]*(.16+.22*h[:,None]))*sd[:,None]
    C=skullpush(C,S,.015+(.05+.07*h[:,None])*np.sin(np.pi*np.clip(t*.9+.05,0,1))[None]); flock('bob',C,.050+.040*rg.random(n),hm,p.root,col,ns=6,var=.26,seed=seed,flat=.42,root=.12)
    for s_,nn in((1,46),(-1,74)):   # front sweep framing the forehead
        u=rg.random(nn); F=np.stack([PART+s_*.05*u,-.55+.35*rg.random(nn),np.full(nn,1.2)],-1); F,_=project(F,S['sdf'],0,4); E3=np.stack([s_*(.98+.10*rg.random(nn)),-.50+.12*rg.random(nn),-.30-.62*rg.random(nn)],-1); A1=np.stack([PART+s_*(.40+.15*u),-.98+.10*u,.78+.22*u],-1); A2=np.stack([s_*(1.10+.10*u),-.72+.15*u,.22+.15*u],-1)
        C=a*F[:,None]+b_*A1[:,None]+c_*A2[:,None]+d_*E3[:,None]; C[...,0]+=s_*ss(.5,.9,t)[None]*.075*np.sin(t[None]*12+u[:,None]*2); C=skullpush(C,S,np.broadcast_to(.05+.03*np.sin(np.pi*t)[None],C.shape[:2]).copy()); flock('sweep',C,.044+.034*rg.random(nn),hm,p.root,col,ns=6,var=.26,seed=20+s_,flat=.42,root=.12)
    for s_ in(1,-1):
        nn=60; u=np.linspace(0,1,nn); F=np.stack([s_*(.55+.25*rg.random(nn)),-.50+.62*u,np.full(nn,1.0)],-1); F,_=project(F,S['sdf'],0,4); E3=np.stack([s_*(1.02+.10*rg.random(nn)),-.42+.55*u,-.55-.40*rg.random(nn)],-1); A1=np.stack([np.full(nn,s_*1.02),-.55+.62*u,np.full(nn,.80)],-1); A2=np.stack([np.full(nn,s_*1.20),-.50+.60*u,np.full(nn,.10)],-1)
        C=a*F[:,None]+b_*A1[:,None]+c_*A2[:,None]+d_*E3[:,None]; C[...,0]+=s_*ss(.5,.9,t)[None]*.06*np.sin(t[None]*12+u[:,None]*3); C=skullpush(C,S,np.broadcast_to(.05+.04*np.sin(np.pi*t)[None],C.shape[:2]).copy()); flock('temple',C,.050+.030*rg.random(nn),hm,p.root,col,ns=6,var=.24,seed=30+s_,flat=.42,root=.12)
    undercoat(p,dark,line)
def crop(p):   # Dad: Tommy's curl builder, shorter and dark blond
    s=open(LAB+'/hair.py').read().replace('#4a2612','#7a4e28').replace('#2e180c','#4a2e18').replace("L=(.34+.22*rg.random(n))","L=(.24+.14*rg.random(n))"); d={}; exec(s,d); d['lite_tommy'](p)
LMOM={**cast.LOOK['grandma'],'spots':0,'skin':'#f0bd9e','lip':'#cf6a66','browCol':'#8a5a2e','browN':340,'browW':.050,'browMess':.3,'iriscol':'#2f74b8','iris':.60,'lash':'#2a1810','nlash':34,'lashL':.055,'lashr':.0065,'teeth':'#f6eedd','lidtint':[.97,.76,.70],'ear':.66}
LDAD={**cast.LOOK['tommy'],'freckles':0,'skin':'#e6ac88','browN':460,'browW':.092,'browCol':'#5a3a1e','gap':0,'nlash':20,'lashL':.02,'ear':.84,'iriscol':'#5a7a4a'}
PW=[(.42,.42,-1.18,.24),(.60,.54,-1.42,.24),(1.20,.72,-1.72,.26),(1.50,.84,-2.1,.28),(1.53,.9,-2.8,.28),(1.54,.92,-4.2,.28),(1.55,.94,-6.4,.28),(1.55,.95,-9,.28)]; PM=[(.47,.47,-1.22,.26),(.50,.50,-1.42,.26),(.95,.66,-1.60,.28),(1.70,.84,-1.86,.30),(1.95,.92,-2.4,.30),(1.95,.98,-3.2,.3),(1.93,1.0,-5,.3),(1.92,1.0,-7,.3),(1.92,1.0,-9,.3)]
coral=cloth('coral','#d9694f',np.random.default_rng(3).random((256,256)),(6,6),.010,.14,.85); plaid=cloth('plaid','#2f7f68',np.random.default_rng(9).random((256,256)),(6,6),.010,.16,.85)
def add_p(n,S,look,hr,nk,prof,cl,seed,uvs=(10,4)):
    p=Person(n,S,look); p.pose=types.MethodType(_pose,p); hr(p); B=link(D.objects.new(n+'body',None)); r,z0,z1=nk; neck(p,B,r,z0,z1); garment(prof,cl,B,folds=.03,seed=seed,uvs=uvs); PX[n]=(p,B); PEOPLE.append(p); return p,B
mo,B_mo=add_p('MO',mom_(),LMOM,bob,(.33,-.62,-1.55),PW,coral,3)
def leo_():   # little brother: Mia's child proportions, rounder cheeks, button nose
    S=mia(); b=S['sdf']
    def sdf(p): q=p.copy(); q[...,0]=np.abs(q[...,0]); return smin(b(p),sph(q,(.44,-.46,-.44),.33),.16)
    S.update(sdf=sdf); return S
LLEO={**LM,'skin':'#eeb794','iriscol':'#5f8a45','browCol':'#5a3a1e','browW':.050,'browL':.085,'browN':520,'lash':'#3a2116','lashL':.028,'ear':.78,'lip':'#d4766e'}
KP=[(.40,.40,-1.18,.24),(.58,.52,-1.32,.24),(1.02,.66,-1.50,.26),(1.26,.74,-1.80,.28),(1.32,.80,-2.4,.28),(1.33,.82,-3.4,.28),(1.34,.82,-4.6,.28),(1.34,.82,-6,.28)]
le,B_le=add_p('LE',leo_(),LLEO,crop,(.29,-.55,-1.40),KP,plaid,5); le.pose=types.MethodType(_soft,le)
ck=lambda x,z,r:(lambda P:np.exp(-(np.linalg.norm((np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],-1)-np.array([x,-.74,z]))*np.array([1,.5,1.05]),axis=1)/r)**2))
tint(mo,[(lambda P:ck(.50,-.34,.22)(P)*.38,'#ee7f72')])
tint(le,[(lambda P:np.exp(-(np.linalg.norm((np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],-1)-np.array([.52,-.74,-.46]))*np.array([1,.5,1.05]),axis=1)/.23)**2)*.45,'#ee7a68')])
for p_,c_ in((mo,'#2a1810'),(le,'#4a2a1c')):
    for sd,q,o,c in p_.lids:
        if q=='u': _a=o.data.color_attributes['Col'].data; _z=np.zeros(len(o.data.vertices)*4,np.float32); _a.foreach_get('color',_z); _z=_z.reshape(32,64,4); _z[-6 if p_ is mo else -4:-1,:,:3]=srgb(c_); _a.foreach_set('color',_z.ravel())
D.materials['thair'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.55

mo.tlo[0].hide_render=True; mo.tup[0].location.z-=.012

B_=D.materials['LE_tongue'].node_tree.nodes['Principled BSDF'].inputs
for k_,v_ in {'Coat Weight':0,'Subsurface Weight':0,'Roughness':.7,'Base Color':(*srgb('#c9726e'),1),'Specular IOR Level':.2}.items(): B_[k_].default_value=v_
