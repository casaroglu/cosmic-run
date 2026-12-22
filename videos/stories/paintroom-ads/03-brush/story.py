"""Ad 03 'One brush'. LITE=1 ENG=EEVEE blender -b -P story.py -- outdir 1080x1920 12 A,B,C,D,E"""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); _S=open(os.path.expanduser('~/cizgi/paintroom-dede/story.py')).read(); exec(_S[:_S.index('def shot(k):')]); HERE=os.path.expanduser('~/cizgi/paintroom-brush')
from mathutils import Matrix as MX
E_=lambda n,p=None: link(D.objects.new(n,None),p) if p else link(D.objects.new(n,None))
def vis(o,on):
    o.hide_render=not on
    for c in o.children: vis(c,on)
def tex(name,fn,par,V,rough=.8,em=0):
    q=mat(name,(1,1,1),rough); nt=q.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(HERE+'/'+fn); B_=nt.nodes['Principled BSDF']; nt.links.new(t.outputs[0],B_.inputs['Base Color'])
    if em: nt.links.new(t.outputs[0],B_.inputs['Emission Color']); B_.inputs['Emission Strength'].default_value=em; B_.inputs['Base Color'].default_value=(0,0,0,1)
    o=mesh(name,V,[(0,1,2,3)],q,par,smooth=False); L=o.data.uv_layers.new(name='UVMap'); L.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); return o
quad=lambda w,h,y=0:[(-w/2,y,-h/2),(w/2,y,-h/2),(w/2,y,h/2),(-w/2,y,h/2)]
CHAIR=[o for o in D.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and (o.data.materials[0].name=='velvet' or o.name.startswith('btn'))]
pine=mat('pine','#d9a566',.5,bump=[(5,.25,.03)]); steel=mat('steel','#e3b45a',.32,Metallic=.55); enam=mat('enam','#6fb7d6',.3,Coat_Weight=.6); lac=mat('lac','#1f7f86',.18,Coat_Weight=1.0); RED=mat('paintred','#f2a01a',.18,Coat_Weight=1.0); capm=mat('capw','#f3efe6',.4); kraft=mat('kraft','#c08a55',.85)
# ---------- the brush: broom-sized. origin = top of the ferrule, bristles up
def brush(n):
    o=E_(n); lathe((0,0,0),[(.001,.001,-7.2),(.10,.10,-7.15),(.15,.15,-6.6),(.13,.13,-5),(.17,.17,-3.2),(.25,.25,-1.9),(.20,.20,-1.15)],lac,o,40); lathe((0,0,0),[(.21,.21,-1.2),(.23,.23,-1.1),(.24,.24,-.85),(.27,.27,-.82),(.27,.27,-.72),(.28,.28,-.68),(.40,.40,0),(.42,.42,.05)],steel,o,48)
    nn=260; a=np.linspace(0,2*np.pi,nn,endpoint=False); zs=np.linspace(0,2.35,60); rg_=np.random.default_rng(3); ph_=rg_.random(nn)
    prof=np.interp(zs/2.35,np.linspace(0,1,80),spline([(.40,),(.50,),(.58,),(.59,),(.52,),(.36,),(.02,)],80)[:,0]); V=[]
    for z,r in zip(zs,prof): k=1+.055*np.sin(a*34+z*.7)+.035*np.sin(a*57-z)+.04*(ph_-.5); V.append(np.stack([r*k*np.cos(a),r*k*np.sin(a),np.full(nn,z)+.10*(ph_-.5)*(z/2.35)**3],-1))
    V=np.concatenate(V); i=np.arange(59)[:,None]*nn; j=np.arange(nn)[None]; F=np.stack([i+j,i+(j+1)%nn,i+nn+(j+1)%nn,i+nn+j],-1).reshape(-1,4); hair_=mat(n+'br','#8a5a34',.5); paint=mat(n+'pt','#f2a01a',.16,Coat_Weight=1.0); z=V[F].mean(1)[:,2]; an=np.arctan2(V[F].mean(1)[:,1],V[F].mean(1)[:,0]); wet=z>1.05+.12*np.sin(an*5)+.08*np.sin(an*11)
    o['dry']=mesh(n+'dry',V,F[~wet],hair_,o).name; o['wet']=mesh(n+'wet',V*np.array([1.03,1.03,1]),F[wet],paint,o).name; o['paint']=paint.name; o['hair']=hair_.name; return o
BR=brush('BR')
def load(on): D.objects[BR['wet']].data.materials[0]=D.materials[BR['paint'] if on else BR['hair']]
# fist closed around a vertical stick
def fist(p):
    d=ell(p,(.10,.24,.0),(.24,.17,.36))
    for z in(.29,.10,-.09,-.27):
        A=[(.27,.12,z),(.25,-.17,z+.01),(.02,-.29,z+.01),(-.17,-.20,z)]
        for i in range(3): d=smin(d,cap(p,A[i],A[i+1],.105,.098),.03)
    T=[(-.02,.30,.18),(-.22,.12,.30),(-.20,-.10,.36)]
    for i in range(2): d=smin(d,cap(p,T[i],T[i+1],.115,.10),.05)
    return smin(d,cap(p,(.16,.28,-.2),(.34,.42,-.75),.18,.19),.12)
lo_=(-.55,-.6,-1.05); Gx=[]
def mkfist(n,skin,col,sleeve,pol):
    o=E_(n); sdfmesh(fist,lo_,(.75,.75,.65),.018,skin,o,lambda V:np.tile(col,(len(V),1))); tube(spline([(.32,.40,-.62),(.55,.62,-1.15),(1.0,.95,-1.9),(1.7,1.2,-2.7)],40),np.linspace(.27,.44,40),sleeve,o,20); tube([(.32+.27*np.cos(a),.40+.25*np.sin(a),-.66) for a in np.linspace(0,2*np.pi,40)],.07,sleeve,o,12)
    if pol:
        for z in(.29,.10,-.09,-.27): mesh('n',SV*np.array([.05,.025,.045])+np.array([-.16,-.292,z]),SF,nail,o)
    return o
FG=mkfist('fg',g.skin,g.base*np.array([.98,.80,.76]),card,True); FT_=mkfist('ft',b.skin,b.base*np.array([1,.86,.82]),hood,False); FT2=mkfist('ft2',b.skin,b.base*np.array([1,.86,.82]),hood,False)
# ---------- canvas
CV=E_('CV'); box((0,.10,0),(4.12,.18,4.12),capm,CV,.03); C_ok=tex('cv','ui/canvas.png',CV,quad(4.1,4.1,-.012)); C_sp=tex('cvs','ui/canvas_splat.png',CV,quad(4.1,4.1,-.014),.35)
EZ=E_('EZ',CV); box((0,-.10,-2.16),(3.2,.42,.16),pine,EZ,.03); box((-1.5,.4,-3.4),(.22,.16,8),pine,EZ,.03,rot=(0,.10,0)); box((1.5,.4,-3.4),(.22,.16,8),pine,EZ,.03,rot=(0,-.10,0))
# ---------- jars
COL=['#e23b2e','#f2b51d','#2f7fd0','#3f9a4c','#7a4aa8','#ef7f2f','#e55a93','#28a5a0','#f4e04a','#8a4a2a','#1f3f7a','#9ccf5a']
JM=[mat('jar%d'%i,c,.25,Coat_Weight=.8) for i,c in enumerate(COL)]
def jar(par,loc,i,s=1,rot=(0,0,0)):
    o=E_('jar',par); o.location=loc; o.rotation_euler=rot; o.scale=(s,s,s); lathe((0,0,0),[(.001,.001,0),(.24,.24,0),(.26,.26,.05),(.26,.26,.46),(.22,.22,.52)],JM[i%12],o,28); lathe((0,0,0),[(.23,.23,.50),(.24,.24,.52),(.24,.24,.66),(.21,.21,.69),(.001,.001,.69)],capm,o,28); return o
# ---------- walking pile (origin on the floor)
PL=E_('PL'); stock=mat('stock','#d9b79a',.7); slip=mat('slip','#ef8fb0',.95,Sheen_Weight=.8,bump=[(40,.5,.03)]); skirt=cloth('skirt','#5a3a66',KN,(6,3),.05)
def legs(par,m_leg,m_shoe,r,pom=False,h=2.6,step=.0):
    for sd in(-1,1):
        y=-.25*sd*step; tube(spline([(sd*.52,.25,h),(sd*.54,.1+y*.5,h*.5),(sd*.56,.05+y,.30)],20),np.linspace(r*1.15,r,20),m_leg,par,20)
        lift=.28 if(step and sd==1) else 0
        mesh('shoe',SV*np.array([.36,.62,.27])*(1-.0*SV[:,2:])+np.array([sd*.58,-.22+y,.22+lift]),SF,m_shoe,par)
        if pom: mesh('pom',SV*np.array([.20,.20,.18])+np.array([sd*.58,-.55+y,.47+lift]),SF,mat('pom','#fff0e2',.95,Sheen_Weight=.8),par)
legs(PL,stock,slip,.21,True,2.4,1.0); garment([(1.0,.8,3.2,.3),(1.15,.9,2.2,.3),(1.22,.95,1.65,.3)],skirt,PL,folds=.05,seed=2,uvs=(6,2))
CR=E_('CR',PL); CR.location=(0,-.75,2.9); wdn=mat('crate','#c98f52',.6,bump=[(5,.3,.04)])
for z in(-.55,0,.55): box((0,-.85,z),(3.5,.10,.46),wdn,CR,.02)
box((0,0,-.80),(3.5,1.7,.10),wdn,CR,.02); [box((sd*1.72,0,0),(.10,1.7,1.6),wdn,CR,.02) for sd in(-1,1)]
k=0
for r in range(2):
    for i in range(6): jar(CR,(-1.40+.56*i,-.50+.6*r,.42+.12*r),k,1.0,(0,.05*np.sin(k*2),0)); k+=1
CV2=E_('CV2',PL); CV2.location=(-.05,-.35,5.35); CV2.rotation_euler=(.05,-.09,0); box((0,.10,0),(3.72,.18,3.72),capm,CV2,.03); tex('cv2','ui/canvas.png',CV2,quad(3.7,3.7,-.012))
for x,ro,L in((-1.0,.20,8.2),(.35,-.05,8.8),(1.25,-.24,8.0)): box((x,.15,5.6),(.20,.14,L),pine,PL,.03,rot=(.0,ro,0))
for i,(x,z,ro) in enumerate(((-1.15,7.30,.1),(-1.10,8.0,-.05),(-1.18,8.70,.12))): jar(PL,(x,-.45,z-.14),i+4,1.05,(0,ro,0))
pal=mesh('pal',np.concatenate([SV*np.array([1.0,.05,.72])]),SF,pine,PL); pal.location=(1.35,-.62,6.7); pal.rotation_euler=(0,.35,0)
for i in range(6): q=mesh('dab',SV*np.array([.13,.06,.12]),SF,JM[i],PL); a=i*.75+.3; q.location=(1.35+.62*np.cos(a),-.69,6.7+.42*np.sin(a))
buc=lathe((1.15,-.2,7.55),[(.001,.001,0),(.42,.42,0),(.55,.55,.95),(.58,.58,1.0),(.50,.50,.98),(.42,.42,.2)],enam,PL,40)
for i,(x,l) in enumerate(((1.0,1.2),(1.25,1.7),(1.4,1.0))): lathe((x,-.2,7.7),[(.10,.10,0),(.10,.10,l),(.07,.07,l+.01)],capm,PL,20)
HP=E_('HP',PL); HP.location=(0,-.75,3.1); HP.rotation_euler=(0,0,math.pi)
for sd in(1,-1): V=HV*np.array([sd,1,1])+np.array([sd*.72,-1.03+2.0*0,0]); V=V*np.array([1,1,1]); o=mesh('ph',HV*np.array([sd*1.0,1,1])+np.array([sd*.74,.72,0]),HQ if sd>0 else HQ[:,::-1],g.skin,HP,HC); tube(spline([(sd*1.88,.80,-1.0),(sd*2.05,.45,-1.25),(sd*2.0,-.5,-.9),(sd*1.5,-1.5,.2)],40),np.linspace(.28,.46,40),card,HP,20)
# ---------- open cardboard box in front (shot B), spilled jars
BX=E_('BX'); box((0,0,0),(3.4,1.6,1.5),kraft,BX,.02); [box((sd*1.95,-.1,.62),(.95,1.5,.05),kraft,BX,.01,rot=(0,sd*.45,0)) for sd in(-1,1)]; box((0,-1.05,.55),(3.3,.7,.05),kraft,BX,.01,rot=(.6,0,0))
for i in range(5): jar(BX,(-1.2+.6*i,-.1,.52+.1*(i%2)),i+2,1.05,(.1*np.sin(i),.15*np.cos(i*2),0))
# ---------- handbag (shot E)
BG=E_('BG'); lea=mat('lea','#a83a2c',.42,Coat_Weight=.3,bump=[(30,.25,.02)]); box((0,-.40,0),(2.9,.16,2.0),lea,BG,.08,seg=5); box((0,.42,0),(2.9,.16,2.0),lea,BG,.08,seg=5); [box((sd*1.42,0,0),(.14,.9,2.0),lea,BG,.06,seg=5) for sd in(-1,1)]; box((0,-.50,.35),(.34,.06,.30),gold,BG,.03); tube(spline([(-.95,-.46,.8),(-.90,-.62,1.15),(-.3,-.95,1.20),(.3,-.95,1.20),(.90,-.62,1.15),(.95,-.46,.8)],50),.07,lea,BG,14)
TSC=tex('tsc','ui/done.png',TB,quad(TW,TH,-.046),.5,.85)
# ---------- Tommy's legs, flecks
TL_=E_('TL'); legs(TL_,mat('jean','#36507c',.85),mat('snk','#f1eee6',.5),.34,False,3.4)
def flecks(p,L,n):
    H=np.zeros(len(p.head.data.vertices)*3,np.float32); p.head.data.vertices.foreach_get('co',H); H=H.reshape(-1,3); O=[]
    for x,z,s in L:
        i=int(np.argmin((H[:,0]-x)**2+(H[:,2]-z)**2+(H[:,1]>-.35)*9)); r=H[i]/np.linalg.norm(H[i]*np.array([1,1,.6])); O.append(mesh(n,SV*np.array([s,s*.35,s*1.15])+H[i],SF,RED,p.root))
    return O
# ---------- stylus and the hand that holds it. origin = pen tip on the glass, x right, z up the page, -y toward the viewer
PD=np.array([.55,-.60,-.58]); PD/=np.linalg.norm(PD); ST=E_('ST'); pw=mat('stylus','#f7f7f5',.22,Coat_Weight=.5); pg=mat('stylusring','#b9bcc2',.3,Metallic=.6)
def stylus(par,o,d,n):
    q=E_(n,par); q.location=o; q.rotation_mode='QUATERNION'; q.rotation_quaternion=Vector(d).to_track_quat('Z','Y'); lathe((0,0,0),[(.001,.001,0),(.010,.010,.006),(.016,.016,.03),(.047,.047,.20),(.050,.050,.23),(.050,.050,1.72),(.046,.046,1.755),(.030,.030,1.775),(.001,.001,1.78)],pw,q,32); lathe((0,0,0),[(.0515,.0515,1.50),(.0515,.0515,1.53)],pg,q,32); return q
stylus(ST,(0,0,0),PD,'pen')
def phand(p):
    d=ell(p,(.84,-.33,-.84),(.27,.19,.34)); d=smin(d,cap(p,(.90,-.30,-1.0),(1.22,-.30,-1.72),.21,.185),.14)
    F=[([(.98,-.50,-.52),(.70,-.70,-.24),(.30,-.36,-.19)],.105,.082),([(1.04,-.42,-.66),(.76,-.46,-.34),(.38,-.20,-.27)],.102,.082),([(1.04,-.30,-.80),(.78,-.26,-.52),(.52,-.13,-.50)],.098,.082),([(1.00,-.20,-.94),(.78,-.16,-.72),(.58,-.10,-.70)],.090,.076),([(.66,-.38,-1.02),(.36,-.50,-.70),(.20,-.36,-.38)],.125,.090)]
    for A,r0,r1 in F:
        rm=(r0+r1)/2; e=np.minimum(cap(p,A[0],A[1],r0,rm),1e3); e=smin(e,cap(p,A[1],A[2],rm,r1),.03); d=smin(d,e,.045)
    return d
def pcol(V):
    c=np.tile(g.base*np.array([.98,.80,.76]),(len(V),1)); w_=np.clip(sum(G(V,q,(.10,.10,.09)) for q in((.30,-.36,-.19),(.70,-.70,-.24),(.20,-.36,-.38),(.76,-.46,-.34))),0,1)[:,None]*.5; return c*(1-w_)+np.array([.95,.50,.44])*w_
sdfmesh(phand,(0,-.95,-2.0),(1.55,.1,.05),.016,g.skin,ST,pcol)
for c,a_ in(((.315,-.432,-.175),(-.45,.55,.1)),((.165,-.435,-.350),(-.35,.35,.2))): o_=mesh('n',SV*np.array([.052,.022,.062]),SF,nail,ST); o_.location=c; o_.rotation_euler=a_
tube(spline([(1.19,-.30,-1.62),(1.42,-.32,-2.15),(1.75,-.35,-2.9),(2.1,-.35,-3.8)],40),np.linspace(.27,.48,40),card,ST,20); tube([(1.19+.27*np.cos(a),-.30+.27*np.sin(a),-1.64) for a in np.linspace(0,2*np.pi,40)],.07,card,ST,12)
DOCK=stylus(TB,(-.89,-.0,TH/2+.115),(1,0,0),'dock')
RIGHT=[o for o in TB.children if o.type=='MESH' and o.name.split('.')[0] in('thand','n','tube') and np.mean([v.co.x for v in o.data.vertices])>.3]
OLDSL=[o for o in TB.children if o.type=='MESH' and o.name.split('.')[0]=='tube']
NEWSL=[tube(spline([(sd*1.15,.10,-1.00),(sd*1.30,-.05,-1.45),(sd*1.52,-.60,-1.85),(sd*1.70,-1.6,-1.95)],40),np.linspace(.26,.44,40),card,TB,20) for sd in(-1,1)]+[tube([(sd*1.15+.27*np.cos(a),.10+.27*np.sin(a),-1.04) for a in np.linspace(0,2*np.pi,40)],.07,card,TB,12) for sd in(-1,1)]
# ---------- shots
LAP=E_('LAP'); mesh('lap',SV*np.array([2.7,1.8,1.6]),SF,skirt,LAP)
ALL=[ST,LAP,BR,FG,FT_,FT2,CV,PL,BX,BG,TL_]
sA=area('sA',(4.6,-1.0,-2.6),(4,2.4,-6.4),0,2.2,(1,.88,.74)); cL=area('cL',(-3,-7,4),(.6,0,.4),0,3,(1,.95,.88)); sE=area('sE',(4.5,-1,0),(4.2,5,-6.8),0,2.2,(1,.88,.74))
TIP=(.13,-.045,-.02)
def shot(k):
    sA.data.energy=cL.data.energy=sE.data.energy=0
    tears(0); BL.hide_render=True; l2.energy=0; load(k in'CDE')
    for o in ALL: vis(o,False)
    vis(TB,k=='E'); st_vis=k=='E'; BL.hide_render=True; go.hide_render=True
    for o in CHAIR: o.hide_render=k in'BCD'
    for p,B in((g,gb),(b,tb)): put(p,B,(40,0,0))
    if k=='A':
        vis(PL,True); sA.data.energy=330; cL.data.energy=170; cL.location=(3.2,-9,1.5); PL.location=(3.95,2.6,-6.9); PL.rotation_euler=(0,.035,-.10); put(g,gb,(4.10,4.0,-.42)); g.pose(full({}))
        b.pose(full(dict(browIn=.7,browOut=1.0,lidU=.98,lidL=.62,jaw=.30,pucker=.25,gx=.35,gy=.05))); put(b,tb,(.98,-3.5,-4.0),.72,-.10,-.04); look((2.7,-17.5,-1.4),(2.95,2.6,-2.75),51,(.9,3.2))
    if k=='F':   # painting on the tablet with the stylus
        vis(TB,True); vis(DOCK,False); [vis(o,False) for o in NEWSL]; [setattr(o,'hide_render',True) for o in RIGHT]; TSC.hide_render=True; BL.hide_render=False; go.hide_render=False; l2.energy=520; tab((0,-2.0,-2.2),-55); ST.parent=TB; ST.location=TIP; vis(ST,True); bpy.context.view_layer.update()
        M=TB.matrix_basis; n=M.to_3x3()@Vector((0,-1,0)); up=M.to_3x3()@Vector((0,0,1)); xc=up.cross(n).normalized(); cam.location=Vector(TB.location)+n*7.6-up*.12; cam.rotation_euler=MX((xc,up,n)).transposed().to_euler(); C.lens=74; C.dof.focus_distance=7.6; C.dof.aperture_fstop=.5
    if k=='B':
        g.pose(full(dict(smile=-.05,browIn=.25,browOut=1.05,lidU=.74,lidL=.52,press=.25,gx=.38,gy=.34,furrow=.1))); put(g,gb,(-.62,0,-.30),.26,-.10,.05)
        vis(BR,True); BR.location=(1.35,-.75,1.15); BR.rotation_euler=(0,.05,0); vis(FG,True); FG.location=(1.27,-.75,-1.55); vis(BX,True); BX.location=(-.2,-2.3,-4.0); look((.1,-15.5,.3),(.22,0,-.05),60,(.5,-.2))
    if k=='C':
        vis(CV,True); vis(C_sp,False); CV.location=(0,0,0); cL.data.energy=230; cL.location=(-3,-7,4); vis(BR,True); BR.location=(2.66,-.75,2.74); BR.rotation_euler=(.10,math.pi+.62,0); BR.rotation_mode='XYZ'; look((.95,-12,.55),(1.02,0,.50),128,(.9,-.2))
    if k=='D':
        vis(CV,True); vis(C_ok,False); CV.location=(0,-1.2,-3.05); cL.data.energy=150; cL.location=(-3,-9,1); g.pose(full(dict(smile=.05,browIn=.15,browOut=.35,lidU=.50,lidL=.48,press=.3,gx=.0,gy=.0))); put(g,gb,(-.98,0,.30),.05,.02,.04)
        b.pose(full(dict(browIn=1.0,browOut=.8,lidU=.98,lidL=.62,jaw=.05,press=.1,stretch=.35,gx=-.45,gy=.0))); put(b,tb,(1.28,.5,-.02),-.30,.03,-.05)
        flecks(g,((-.45,-.35,.06),(.30,-.52,.045),(.10,.55,.07),(-.2,.42,.035),(.62,-.10,.04)),'fl'); flecks(b,((-.42,-.30,.07),(.35,-.25,.05),(.05,.35,.06),(-.25,.42,.04),(.5,-.5,.04)),'fl'); vis(BR,True); BR.location=(-2.05,-.5,1.35); BR.rotation_euler=(0,-.10,0); vis(FG,True); FG.location=(-1.98,-.5,-.55); FG.rotation_euler=(0,0,0); look((0,-19,.3),(-.12,0,-.75),66,(.7,-.6))
    if k=='E':
        g.pose(full(dict(smile=.85,browOut=.6,browIn=.4,lidU=.56,squint=.5,gx=.0,gy=.0,lipUp=.05,jaw=.0))); put(g,gb,(-.35,0,-.35),.06,.02,.07); vis(TB,True); BL.hide_render=True; go.hide_render=True; TB.rotation_mode='XYZ'; TB.location=(-.35,-2.15,-2.35); TB.rotation_euler=(math.radians(-14),0,math.pi); [vis(o,False) for o in OLDSL]; go.hide_render=False; BG.scale=(.80,1,1); vis(ST,False); vis(BG,True); vis(LAP,True); LAP.location=(-.25,-1.0,-6.15); BG.location=(-.35,-2.15,-4.25)
        X,Yy=4.35,5.4; sE.data.energy=420; vis(TL_,True); TL_.location=(X,Yy,-6.9); b.pose(full(dict(smile=-.3,sad=.5,browIn=.8,browOut=.1,lidU=.42,lidL=.5,gx=-.2,gy=-.45,jaw=.04))); put(b,tb,(X,Yy,.35),-.25,.22,.10); vis(BR,True); BR.location=(X-.92,Yy-1.5,-4.75); BR.rotation_euler=(.10,math.pi+.30,0); vis(FT_,True); vis(FT2,True); M=MX.Rotation(.42,4,'Y')
        FT_.location=(X-.12,Yy-1.25,-2.15); FT2.location=(X+.24,Yy-1.13,-.98); FT_.rotation_euler=FT2.rotation_euler=(0,.30,0); look((.85,-15.5,.4),(1.16,0,-1.25),50,(1.1,.3))
    bpy.context.view_layer.update(); return [tuple(world_to_camera_view(sc,cam,(CV if k in'CD' else TB).matrix_world@Vector(p)))[:2] for p in (quad(4.1,4.1,-.012) if k in'CD' else SC)]
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); setup(tuple(int(x) for x in a[1].split('x')),int(a[2])); sc.render.resolution_percentage=100
    for k in a[3].split(','):
        Q=shot(k); json.dump(Q,open(f'{out}/{k}.json','w')); sc.render.filepath=os.path.abspath(f'{out}/{k}.png'); bpy.ops.render.render(write_still=True); print('OK',k,flush=True)
        if k=='F': B_=st.node_tree.nodes['Principled BSDF'].inputs; B_['Emission Color'].default_value=(0,1,0,1); B_['Emission Strength'].default_value=6; glow.energy=0; sc.render.filepath=os.path.abspath(f'{out}/F_mask.png'); bpy.ops.render.render(write_still=True)
