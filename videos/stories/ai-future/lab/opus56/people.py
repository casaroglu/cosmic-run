import bpy, numpy as np, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face import *
from mathutils import Matrix, Vector, Euler
D=bpy.data
def link(o,par=None):
    bpy.context.scene.collection.objects.link(o)
    if par: o.parent=par
    return o
def mesh(name,V,F,mat=None,par=None,col=None,smooth=True):
    m=D.meshes.new(name); m.from_pydata(np.asarray(V).tolist(),[],np.asarray(F).tolist()); m.update()
    if smooth: m.shade_smooth()
    if col is not None: a=m.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([col,np.ones((len(col),1))],1).astype(np.float32).ravel())
    if mat: m.materials.append(mat)
    return link(D.objects.new(name,m),par)
def setv(o,V): o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); o.data.update()
def srgb(h): h=h.lstrip('#'); c=np.array([int(h[i:i+2],16) for i in (0,2,4)])/255; return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def mat(name,color=(.8,.8,.8),rough=.5,vcol=False,bump=None,**kw):
    m=D.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    if isinstance(color,str): color=srgb(color)
    b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    if vcol: a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; nt.links.new(a.outputs[0],b.inputs['Base Color'])
    if bump:
        prev=None
        for sc,st,dist in bump:
            c=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=4; nt.links.new(c.outputs['Object'],n.inputs['Vector'])
            bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=dist; nt.links.new(n.outputs[0],bp.inputs['Height'])
            if prev: nt.links.new(prev.outputs[0],bp.inputs['Normal'])
            prev=bp
        nt.links.new(prev.outputs[0],b.inputs['Normal'])
    return m
def hairmat(name,col,rough=.38,var=.25):
    m=D.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.55
    h=nt.nodes.new('ShaderNodeHairInfo'); r=nt.nodes.new('ShaderNodeValToRGB'); c=srgb(col); r.color_ramp.elements[0].color=(*(c*(1-var)),1); r.color_ramp.elements[1].color=(*np.minimum(c*(1+var),1),1); nt.links.new(h.outputs['Random'],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    return m
def curves(name,P,rad,m,par=None,taper=True):
    """P: n x k x 3"""
    n,k=P.shape[:2]; c=D.hair_curves.new(name); c.add_curves([k]*n); c.position_data.foreach_set('vector',P.astype(np.float32).ravel())
    t=np.linspace(0,1,k); r=np.broadcast_to(rad*(np.where(t>.5,1-.75*(t-.5)*2,1) if taper else 1),(n,k)); a=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT'); a.data.foreach_set('value',r.astype(np.float32).ravel()); c.materials.append(m)
    return link(D.objects.new(name,c),par)
def setc(o,P): o.data.position_data.foreach_set('vector',P.astype(np.float32).ravel()); o.data.update_tag()
def project(P,sdf,off=0,it=5):
    e=.004
    for _ in range(it):
        f=sdf(P); n=np.stack([sdf(P+np.eye(3)[i]*e)-f for i in range(3)],-1)/e; n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-6); P=P-(f-off)[...,None]*n if np.ndim(off) else P-(f-off)[...,None]*n
    return P,n
def rotx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])

def wetmat(n):
    # tear film: clear, bright fresnel edge, faint milky body. (Refracting glass over SSS skin reads as blood.)
    m=D.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; o=N('ShaderNodeOutputMaterial'); t=N('ShaderNodeBsdfTransparent'); d=N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(.80,.90,1,1); g=N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.04; f=N('ShaderNodeLayerWeight'); f.inputs[0].default_value=.45; a=N('ShaderNodeMixShader'); a.inputs[0].default_value=.26; b=N('ShaderNodeMixShader'); L=nt.links.new
    L(t.outputs[0],a.inputs[1]); L(d.outputs[0],a.inputs[2]); q=N('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=.55; q.inputs[2].default_value=.12; L(f.outputs['Fresnel'],q.inputs[0]); L(q.outputs[0],b.inputs[0]); L(a.outputs[0],b.inputs[1]); L(g.outputs[0],b.inputs[2]); L(b.outputs[0],o.inputs[0]); return m
class Person:
    def __init__(s,name,S,look):
        s.S=S; s.root=link(D.objects.new(name,None)); s.H=H=Head(S); s.look=look; P=H.P0; ns=len(P)-H.ni*H.nphi
        base=srgb(look['skin']); col=np.tile(base,(len(P),1)); red=np.array(look.get('red',[1.0,.52,.46]))
        def tint(w,c): 
            nonlocal col; col=col*(1-w[:,None])+col*np.array(c)*w[:,None]
        tint(np.clip(.75*(G(P,(.46,-.8,-.24),(.26,.6,.22))+G(P,(-.46,-.8,-.24),(.26,.6,.22))+.9*G(P,(0,-1.14,-.22),(.2,.25,.2))+.35*G(P,(0,-.8,-1.),(.25,.4,.2))),0,1),red)
        tint(np.clip(.6*(G(P,(S['eye'][0],-.8,S['eye'][2]-.2),(.26,.5,.13))+G(P,(-S['eye'][0],-.8,S['eye'][2]-.2),(.26,.5,.13))),0,1),look.get('bag',[.86,.66,.68]))
        n=vnoise(P,5,4)*.5+vnoise(P,14,5)*.5; col*=(1+.07*n)[:,None]
        if look.get('spots'):
            q=ss(.42,.6,vnoise(P,11,9))*ss(-.2,.3,P[:,2])*.45; tint(q,[.72,.55,.42])
        if look.get('freckles'):
            q=ss(.50,.66,vnoise(P,24,9))*np.clip(G(P,(.36,-.85,-.16),(.34,.5,.17))+G(P,(-.36,-.85,-.16),(.34,.5,.17))+G(P,(0,-1.,-.1),(.16,.4,.18)),0,1)*.75; tint(q,[.62,.40,.28])
        lip=srgb(look['lip']); w=H.lipm[:,None]*.85; col=col*(1-w)+lip*w; f=H.bagf[:,None]; col=np.where(f>0,(1-ss(0,.4,f))*lip+ss(0,.4,f)*np.array([.10,.012,.012]),col)
        s.skin=mat(name+'_skin',rough=look.get('rough',.46),vcol=True,bump=[(60,.10,.02),(9,.10,.03)],Subsurface_Weight=1.0,Subsurface_Scale=.042,Subsurface_Radius=(1,.34,.18),Specular_IOR_Level=.42,Coat_Weight=.10,Coat_Roughness=.35)
        s.lidm=mat(name+'_lidm',rough=.42,vcol=True,bump=[(70,.08,.02)],Subsurface_Weight=.12,Subsurface_Scale=.02,Specular_IOR_Level=.45)
        s.head=mesh(name+'_head',P,H.F,s.skin,s.root,col); s.low=np.where(H.PHa>=0,0,0)+ss(0.02,-.80,np.sin(H.PHa))*(1-ss(.25,.5,H.rhoa))+ss(.05,-.5,np.sin(H.PHa))*ss(.25,.5,H.rhoa); s.base=base
        # ears
        V,F,R=ear(look['ear']); s.ears=[]
        for sd in (-1,1):
            q=V.copy(); q[:,0]*=1; 
            if sd<0: q[:,0]*=-1
            c=np.tile(base*np.array([1.,.74,.68]),(len(V),1)); a=math.radians(look.get('earout',38)); Rz=np.array(Matrix.Rotation(-sd*a,3,'Z')); q=q@Rz.T; q=q+np.array([sd*(look.get('earx',.86)),.10,look.get('earz',.02)])
            s.ears.append(mesh(name+'_ear',q,F if sd>0 else F[:,::-1],s.skin,s.root,c))
        # eyes
        s.eyes=[]; s.lids=[]; R=S['R']; nr,nt=120,96; th=np.concatenate([np.linspace(0,.75,80),np.linspace(.75,np.pi,41)[1:]]); T=np.linspace(0,2*np.pi,nt,endpoint=False); TH,TT=np.meshgrid(th,T,indexing='ij'); ia=look.get('iris',.50)
        bul=.055*R*np.exp(-(TH/(ia*.8))**4); V=np.stack([np.sin(TH)*np.cos(TT),-np.cos(TH),np.sin(TH)*np.sin(TT)],-1)*(R+bul)[...,None]; V=V.reshape(-1,3)
        i=np.arange(nr-1)[:,None]*nt; j=np.arange(nt)[None]; F=np.stack([i+j,i+j+nt,i+(j+1)%nt+nt,i+(j+1)%nt],-1).reshape(-1,4)
        t_=TH.ravel()/ia; a_=TT.ravel(); wh=np.array([.80,.76,.70]); ic=srgb(look['iriscol']); fib=np.stack([np.cos(a_),np.sin(a_),t_*.6],-1); nz=vnoise(fib*np.array([1,1,.5]),9,3)*.35+vnoise(fib*np.array([1,1,.3]),20,6)*.25
        iris=ic*(1+nz)[:,None]*(.55+.9*ss(.35,.9,t_))[:,None]; iris=iris*(1-.85*ss(.80,1.0,t_))[:,None]; iris+=ic*np.clip(-np.sin(a_),0,1)[:,None]*.9*(ss(.4,.6,t_)*(1-ss(.7,.9,t_)))[:,None]; pu=look.get('pupil',.42)
        iris=iris*ss(pu-.05,pu+.05,t_)[:,None]+.002; vein=ss(1.6,3.2,t_)[:,None]*np.array([.0,.22,.22])*(.6+.4*vnoise(V,18,3))[:,None]; c=np.where(t_[:,None]<1.0,iris,wh-vein); bl=ss(.93,1.07,t_)[:,None]; c=iris*(1-bl)+(wh-vein)*bl
        em=mat(name+'_eye',rough=.25,vcol=True,Coat_Weight=1.0,Coat_Roughness=.02,Specular_IOR_Level=.5,Subsurface_Weight=.15,Subsurface_Scale=.02)
        s.wet=wetmat(name+'_wet')
        for sd in (-1,1):
            piv=link(D.objects.new('piv',None),s.root); piv.location=(sd*S['eye'][0],S['eye'][1],S['eye'][2]); e=mesh(name+'_ball',V,F,em,piv,c); s.eyes.append(e)
            na,nx=26,64; F2=[]
            for q in ('u','l'):
                r2=na+6; i2=np.arange(r2-1)[:,None]*nx; j2=np.arange(nx-1)[None]; F2=np.stack([i2+j2,i2+j2+1,i2+nx+j2+1,i2+nx+j2],-1).reshape(-1,4)
                cc=np.tile(base*np.array(look.get('lidtint',[.92,.72,.70])),(r2*nx,1)); cc[-4*nx:]=base*np.array([.95,.50,.46]); s.lids.append((sd,q,mesh(name+'_lid',np.zeros((r2*nx,3)),F2,s.lidm,s.root,cc),piv.location.copy()))
        s.na,s.nx=26,64
        s.lashm=hairmat(name+'_lash',look.get('lash','#1a0f0a')); nl=look.get('nlash',42); s.nl=nl; s.lash=[curves('lash',np.zeros((nl,5,3))+np.linspace(0,.001,5)[None,:,None],look.get('lashr',.0045),s.lashm,s.root) for _ in (0,1)]
        s.tear=[mesh('tear',*s._tube(np.zeros((40,3))+np.linspace(0,1e-3,40)[:,None],.001),s.wet,s.root) for _ in (0,1)]
        # teeth + tongue
        tm=mat(name+'_teeth',look.get('teeth','#efe6d2'),.22,Subsurface_Weight=.3,Subsurface_Scale=.03,Coat_Weight=.5); gm=mat(name+'_gum','#a8443f',.3); M=np.array(S['mouth'])
        s.tup=s._teeth(tm,M+np.array([0,.10,.055]),look.get('toothw',.092),.13,-1,look.get('gap',0)); s.tlo=s._teeth(tm,M+np.array([0,.20,-.060]),.066,.075,1,0)
        u,v=np.meshgrid(np.linspace(0,np.pi,24),np.linspace(0,2*np.pi,32,endpoint=False),indexing='ij'); V=np.stack([.17*np.sin(u)*np.cos(v)*(1-.0*u),-.30*np.cos(u),.075*np.sin(u)*np.sin(v)-.02*np.exp(-(np.sin(u)*np.cos(v)/.15)**2)],-1).reshape(-1,3); i=np.arange(23)[:,None]*32; j=np.arange(32)[None]
        s.tongue=mesh('tongue',V,np.stack([i+j,i+j+32,i+(j+1)%32+32,i+(j+1)%32],-1).reshape(-1,4),mat(name+'_tongue','#b5524e',.32,Subsurface_Weight=.5,Subsurface_Scale=.05,Coat_Weight=.4),s.root); s.tongueV=V+M+np.array([0,.46,-.11])
        # eyebrows
        rg=np.random.default_rng(3); nb=look['browN']; u=rg.random(nb*2)**.85; sd=np.repeat([-1,1],nb); bw=look['browW']; x=.12+u*.47; z=S['eye'][2]+.335+.10*np.sin(np.clip(u*1.15,0,1)*np.pi*.72)-.10*u**2.5+(rg.random(nb*2)-.5)*bw*(1-.65*u)
        P0=np.stack([sd*x,np.full(nb*2,-1.3),z],-1); 
        for _ in range(60): P0[:,1]+=S['sdf'](P0)*.7
        k=6; Ls=look['browL']*(.7+.6*rg.random(nb*2)); st=np.linspace(0,1,k); an=.9-1.15*u+(rg.random(nb*2)-.5)*look.get('browMess',.5); dirn=np.stack([sd*np.cos(an),-.22*np.ones(nb*2),np.sin(an)],-1); B=P0[:,None]+dirn[:,None]*(Ls[:,None]*st)[...,None]; B[...,1]-=.012+.05*np.sin(st*np.pi)*look['browL']*1.2; B[...,2]-=(st**2)*Ls[:,None]*.35*u[:,None]
        s.brow0=B; s.browR=np.repeat(P0[:,None],k,1); s.brow=curves('brow',B,look.get('browR',.006),hairmat(name+'_browm',look['browCol']),s.root)
    def _teeth(s,m,c,w,h,sgn,gap):
        V=[];F=[];n=0; k=8; x=-(k/2)*w+w/2
        for i in range(k):
            t=(i-(k-1)/2); W=w*(1.18 if abs(t)<1 else .95); ang=t*.21; R=.36; px=np.sin(ang)*R*(w/.092)*1.04+np.sign(t)*gap*.5; py=(1-np.cos(ang))*R*1.9
            u,v=np.meshgrid(np.linspace(0,np.pi,12),np.linspace(0,2*np.pi,20,endpoint=False),indexing='ij'); f=lambda a:np.sign(a)*np.abs(a)**.45
            q=np.stack([f(np.sin(u))*f(np.cos(v))*W*.5,f(np.sin(u))*f(np.sin(v))*.035,f(np.cos(u))*h*(.56 if abs(t)<1 else .5)],-1).reshape(-1,3); ca,sa=np.cos(ang),np.sin(ang); q=np.stack([q[:,0]*ca-q[:,1]*sa+px,q[:,0]*sa+q[:,1]*ca+py,q[:,2]],-1)
            ii=np.arange(11)[:,None]*20; j=np.arange(20)[None]; V.append(q+c); F.append(np.stack([ii+j,ii+j+20,ii+(j+1)%20+20,ii+(j+1)%20],-1).reshape(-1,4)+n); n+=len(q)
        o=mesh('teeth',np.concatenate(V),np.concatenate(F),m,s.root); return (o,np.concatenate(V))
    def _tube(s,P,r,ns=10,ref=(0,0,1.)):
        P=np.asarray(P); t=np.gradient(P,axis=0); t/=np.maximum(np.linalg.norm(t,axis=1,keepdims=True),1e-9); a=np.cross(t,ref); a+=(np.linalg.norm(a,axis=1,keepdims=True)<1e-3)*np.array([1.,0,0]); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(t,a); w=np.linspace(0,2*np.pi,ns,endpoint=False); r=np.broadcast_to(r,(len(P),))
        V=(P[:,None]+(a[:,None]*np.cos(w)[None,:,None]+b[:,None]*np.sin(w)[None,:,None])*r[:,None,None]).reshape(-1,3); i=np.arange(len(P)-1)[:,None]*ns; j=np.arange(ns)[None]; return V,np.stack([i+j,i+(j+1)%ns,i+ns+(j+1)%ns,i+ns+j],-1).reshape(-1,4)
    def pose(s,e):
        """e: expression dict. lidU/lidL opening (radians), gx/gy gaze, tilt = sad lids, tear 0..1"""
        S,H=s.S,s.H; Q=deform(H.P0,S,e,low=s.low); nb=H.ni*H.nphi; d0=(Q-H.P0)[nb:nb+H.nphi]; f=(np.arange(H.ni,0,-1)/H.ni); b=H.P0[:nb].reshape(H.ni,-1,3)+d0[None]*(1-.25*f)[:,None,None]
        # bag widens behind the lips
        jaw=e.get('jaw',0); b[...,2]+=(np.sin(H.PH[:H.nphi])[None]*np.sin(np.pi*np.clip(f*1.05,0,1))[:,None])*(.05+.03*jaw); Q[:nb]=b.reshape(-1,3); setv(s.head,Q)
        setc(s.brow,s.brow0+deform(s.browR.reshape(-1,3),S,e).reshape(s.brow0.shape)-s.browR)
        an=jaw*.42*.88; hy,hz=.25,-.25; V=s.tlo[1].copy(); y,z=V[:,1]-hy,V[:,2]-hz; V[:,1]=hy+y*np.cos(an)-z*np.sin(an); V[:,2]=hz+y*np.sin(an)+z*np.cos(an); V[:,0]*=1-.30*e.get('pucker',0); setv(s.tlo[0],V); V=s.tup[1].copy(); V[:,0]*=1-.30*e.get('pucker',0); V[:,1]+=.05*e.get('pucker',0); V[:,2]+=e.get('lipUp',0)*.02; setv(s.tup[0],V)
        V=s.tongueV.copy(); V[:,2]+=e.get('tongue',0)*.10; y,z=V[:,1]-hy,V[:,2]-hz; V[:,1]=hy+y*np.cos(an)-z*np.sin(an); V[:,2]=hz+y*np.sin(an)+z*np.cos(an); setv(s.tongue,V)
        gx,gy=e.get('gx',0),e.get('gy',0)
        for i,(eb,sd) in enumerate(zip(s.eyes,(-1,1))): eb.rotation_euler=(-gy,0,gx-sd*e.get('verge',.05))
        R=S['R']; na,nx=s.na,s.nx
        for sd,q,o,c in s.lids:
            i=0 if sd<0 else 1; bl=e.get('blink',0)+e.get('blink'+'LR'[i],0); u=np.linspace(0,np.pi,nx); xx=np.cos(u)*-1; sx=np.sin(u); til=e.get('tilt',0)*sd*xx
            if q=='u': op=e.get('lidU',.62)+gy*.55; edge=(op*(1-bl)+(-.30)*bl)*np.ones(nx)-til; far=1.75
            else: op=-(e.get('lidL',.52)-e.get('squint',0)*.18-e.get('smile',0)*.14)+gy*.35; edge=(op*(1-bl)+(-.34)*bl)*np.ones(nx)-til*.25; far=-1.6
            t=np.linspace(0,1,na); A=far+(edge[None]-far)*t[:,None]; bulge=R*(1.045+.030*np.exp(-((t-.90)/.07)**2)-(.02*np.exp(-((t-.62)/.05)**2) if q=='u' else 0))[:,None]*np.ones(nx); sgn=1 if q=='u' else -1
            A2=np.concatenate([A,edge[None]-sgn*np.array([.035,.055,.055,.03,.0,-.05])[:,None]]); r2=np.concatenate([bulge,(R*np.array([1.070,1.058,1.040,1.022,1.010,.99]))[:,None]*np.ones(nx)])
            sq=.35+.65*sx**.55; A2=np.where(True,A2*1.0,A2); V=np.stack([xx[None]*r2,-np.cos(A2)*sx[None]*r2,np.sin(A2)*sx[None]*r2],-1); V=V.reshape(-1,3)+np.array(c); setv(o,V)
            if q=='u' :
                nl=s.nl; m=np.linspace(.12,.88,nl); uu=m*np.pi; ex=np.interp(uu,u,edge); r=R*1.08; rt=np.stack([-np.cos(uu)*r,-np.cos(ex)*np.sin(uu)*r,np.sin(ex)*np.sin(uu)*r],-1); k=np.linspace(0,1,5); ll=s.look.get('lashL',.09); dr=np.stack([-np.cos(uu)*.55,-np.cos(ex)*1.,np.sin(ex)*.6-.25],-1); setc(s.lash[i],rt[:,None]+dr[:,None]*(k*ll)[None,:,None]+np.array([0,0,1.])*(k**2*ll*.75)[None,:,None]+np.array(c))
            else:
                te=e.get('tear',0); uu=np.linspace(.18,.82,40)*np.pi; ex=np.interp(uu,u,edge)+.035; r=R*1.055; pt=np.stack([-np.cos(uu)*r,-np.cos(ex)*np.sin(uu)*r,np.sin(ex)*np.sin(uu)*r],-1)+np.array(c); setv(s.tear[i],s._tube(pt,(.004+.020*te)*np.sin(np.linspace(.1,np.pi-.1,40)))[0])
