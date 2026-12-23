"""Ad 06 'The Wall'. LITE=1 ENG=EEVEE blender -b -P story.py -- outdir 1080x1920 12 A,B,C,D,E,F,G"""
import os,sys,time; T0=time.time(); H6=os.path.expanduser('~/cizgi/paintroom-wall'); exec(open(H6+'/cast6.py').read()); from bpy_extras.object_utils import world_to_camera_view; from mathutils import Matrix as MX
E_=lambda n,p=None: link(D.objects.new(n,None),p) if p else link(D.objects.new(n,None))
def vis(o,on):
    for q in(o if isinstance(o,(list,tuple)) else [o]):
        q.hide_render=not on
        for c in q.children: vis(c,on)
_T=open(os.path.expanduser('~/cizgi/paintroom-toy/story.py')).read(); exec(_T[_T.index('def tex('):_T.index('# room')])
def texa(name,fn,par,V,rough=.8):   # texture with alpha
    o=tex(name,fn,par,V,rough); nt=o.data.materials[0].node_tree; t=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0]; nt.links.new(t.outputs[1],nt.nodes['Principled BSDF'].inputs['Alpha']); o.data.materials[0].surface_render_method='DITHERED'; return o
# ---------- playroom
YW=6.0; wallm=mat('wallc','#efe6d3',.92); wood=mat('wood','#d8a468',.5,bump=[(5,.25,.04)]); white=mat('white','#f4ecdc',.5)
ROOM=[box((0,YW,2),(40,.2,24),wallm,None,0),box((0,0,-6.6),(40,30,.2),mat('fl','#c08a55',.55),None,0),box((0,YW-.16,-5.6),(40,.16,1.8),white,None,.04)]
mur=texa('mural','ui/mural.png',None,quad(12.6,10.5)); mur.location=(-.2,YW-.115,2.35); ROOM.append(mur)
CH=[box((0,-.6,-5.0),(11,2.2,3.2),mat('chest','#5aa0a6',.45,Coat_Weight=.2),None,.12,seg=5),box((0,-.6,-3.34),(11.3,2.5,.22),wood,None,.07)]
def pot(x,y,c,s=1,z=-3.23):
    o=E_('pot'); o.location=(x,y,z); o.scale=(s,s,s); p=mat('pp'+c,c,.22,Coat_Weight=.8); lathe((0,0,0),[(.001,.001,0),(.36,.36,0),(.38,.38,.05),(.38,.38,.78),(.41,.41,.80),(.41,.41,.86),(.35,.35,.86),(.35,.35,.74),(.001,.001,.74)],mat('tin','#e9e4da',.35,Coat_Weight=.3),o,36); mesh('pt',SV*np.array([.35,.35,.04])+np.array([0,0,.76]),SF,p,o); lathe((0,0,0),[(.385,.385,.22),(.386,.386,.23),(.386,.386,.60),(.385,.385,.61)],p,o,36)
    for a in(.6,2.2,4.4): tube([(.40*np.cos(a),.40*np.sin(a),.86),(.405*np.cos(a),.405*np.sin(a),.62-.12*np.sin(a*7))],.05,p,o,10); 
    return o
PC=['#e0423c','#f6cb2e','#3f86d6','#4fae57','#8a55b8','#f08a2c']; POTS=[pot(x,y,c,s) for x,y,c,s in((-2.7,-.8,PC[0],1),(-1.75,-.2,PC[1],.9),(-.75,-1.0,PC[2],1.05),(2.95,-.4,PC[3],.95),(2.1,-1.1,PC[4],.85))]
for x,y,c,r in((-.1,-1.2,PC[2],.30),(1.3,-1.3,PC[4],.24),(-2.1,-1.3,PC[0],.20),(.55,-.7,PC[1],.16)): POTS.append(mesh('spl',SV*np.array([r*1.3,r,.025])+np.array([x,y,-3.22]),SF,D.materials['pp'+c],None))
# ---------- doorway set, 40 units to the right
DO=[box((40,5,2),(20,.2,24),mat('hall','#c9b79c',.9),None,0),box((36.6,-.2,1),(3.0,.5,24),wallm,None,0),box((43.4,-.2,1),(3.0,.5,24),wallm,None,0)]+[box((40+s*1.98,-.35,1),(.42,.9,24),white,None,.06,seg=4) for s in(-1,1)]+[box((40+s*1.79,-.46,1),(.10,.8,24),white,None,.03) for s in(-1,1)]
for i,(x,z,c) in enumerate(((39.2,1.9,'#7fa7a0'),(41.0,1.2,'#d98a5a'))): DO+=[box((x,4.85,z),(1.2,.08,1.5),wood,None,.03),box((x,4.80,z),(.95,.06,1.25),mat('art%d'%i,c,.8),None,.01)]
area((-5,-8,8),(0,0,1),760,3.5,(1,.94,.85)); area((7,-7,3),(0,0,1),240,5,(.84,.92,1)); area((3.4,4.4,8),(0,1,1),380,2,(1,.88,.70)); area((0,-2,10),(0,6,3),420,5,(1,.96,.88))
area((36,-9,5),(40,0,0),620,3,(1,.94,.86)); area((45,-7,1),(40,0,0),190,4,(.82,.90,1)); area((41.5,3.8,5),(40,0,.5),260,1.5,(1,.84,.62)); area((40,2,8),(40,5,2),160,3,(1,.86,.66))
# ---------- arms, fists, brush
_B=open(os.path.expanduser('~/cizgi/paintroom-brush/story.py')).read(); nail=mat('nail','#f0b8a4',.3,Coat_Weight=.5); exec(_B[_B.index('def fist(p):'):_B.index('FG=mkfist')])
_R=open(os.path.expanduser('~/cizgi/paintroom-wet/arms.py')).read(); BODY={}; _R=_R[:_R.index('ARM={')].replace("(tb if o.name[4]=='b' else gb)","BODY[o.name]"); exec(_R)
SLV=dict(MI=tee,MO=coral,LE=plaid); SC=dict(MI=.70,MO=.86,LE=.70); SH=dict(MI=(.98,.30,-2.02),MO=(1.16,.28,-2.32),LE=(1.0,.30,-2.02)); ARM={}; FST={}
for n in PX:
    p=PX[n][0]
    for sd in(1,-1):
        A=arm_new(f'arm_{n}{sd}',SLV[n],2,3); ARM[n,sd]=A; BODY[A.name]=PX[n][1]; F_=mkfist(f'f{n}{sd}',p.skin,p.base*np.array([.99,.85,.80]),SLV[n],n=='MO'); nosleeve(F_); FST[n,sd]=F_
def limb(n,sd,W,pole,twist=0,dirW=None):   # sd: +1 = screen right. fist wrist at W
    s=SC[n]; B=PX[n][1]; bpy.context.view_layer.update(); S=shoulder(B,sd,*SH[n]); H=FST[n,sd]; E=arm_ik(S,W,(sd*abs(pole[0]),pole[1],pole[2]),1.75*s,1.55*s); f=(Vector(E)-Vector(W)).normalized(); mx=-sd; d=Vector((mx*D0.x,D0.y,D0.z)); R=MX.Rotation(twist,3,f)@d.rotation_difference(f).to_matrix(); H.rotation_mode='XYZ'; H.rotation_euler=R.to_euler(); H.scale=(mx*s,s,s); vis(H,True); nosleeve(H); H.location=Vector(W)-R@Vector((mx*WL.x,WL.y,WL.z))*s; arm_set(ARM[n,sd],S,E,W,np.array(f),r=tuple(q*s*.92 for q in(.10,.54,.54,.47,.40,.29))); return H
BRS={}
for n,c in(('MI',PC[2]),('LE',PC[1])):
    o=E_('br'+n,FST[n,-1 if n=='MI' else 1]); BRS[n]=o; o.location=(.04,-.02,0); lathe((0,0,0),[(.001,.001,-1.5),(.10,.10,-1.45),(.13,.13,-.7),(.09,.09,.2),(.15,.15,.62)],mat('bh'+n,'#d9603a' if n=='MI' else '#3a6ea5',.25,Coat_Weight=.8),o,24); lathe((0,0,0),[(.17,.17,.60),(.19,.19,.64),(.19,.19,.95),(.18,.18,.97)],mat('fer','#c9ccd2',.25,Metallic=.9),o,28); lathe((0,0,0),[(.18,.18,.95),(.23,.23,1.15),(.22,.22,1.36),(.10,.10,1.62),(.001,.001,1.72)],mat('brp'+n,c,.18,Coat_Weight=1.),o,28)
MUG=E_('mug'); mg=mat('mug','#f3d36b',.22,Coat_Weight=.8); lathe((0,0,0),[(.001,.001,-.40),(.34,.34,-.40),(.38,.38,-.34),(.38,.38,.40),(.35,.35,.42),(.33,.33,.38),(.33,.33,-.30),(.001,.001,-.32)],mg,MUG,48); mesh('cof',SV*np.array([.33,.33,.02])+np.array([0,0,.28]),SF,mat('cof','#4a2a18',.15),MUG); tube([(-.36-.24*np.sin(a),0,.24*np.cos(a)) for a in np.linspace(.1,3.04,30)],.06,mg,MUG,12)
# ---------- tablet with Mia's and Mom's hands
T_=open(os.path.expanduser('~/cizgi/paintroom-dede/anim.py')).read(); exec(T_[T_.index('def thand(p):'):T_.index('lo,hi,h=')])
TB=E_('tab'); TW,TH=1.80,2.55; lo,h=np.array((.45,-.35,-1.25)),.018; n_=((np.array((1.45,.42,.30))-lo)/h).astype(int)+1; gr=np.stack(np.meshgrid(*[np.arange(k) for k in n_],indexing='ij'),-1)*h+lo; G2=vdb.FloatGrid(); G2.background=1.0; G2.copyFromArray(np.clip(thand(gr.reshape(-1,3)).reshape(n_),-1,1).astype(np.float32)); HV,HQ=G2.convertToQuads(0.0); HV=HV*h+lo; HQ=HQ[:,::-1]; TH_={}
for n in('MI','MO'):
    for sd in(1,-1): p=PX[n][0]; TH_[n,sd]=[mesh('thand',HV*np.array([sd,1,1]),HQ if sd>0 else HQ[:,::-1],p.skin,TB,np.tile(p.base*np.array([.98,.84,.80]),(len(HV),1))),mesh('n',SV*np.array([.055,.02,.06])+np.array([sd*.785,-.215,.135]),SF,nail,TB)]
TAB=[box((0,0,0),(TW+.12,.07,TH+.12),mat('tabbody','#8f949c',.38,Metallic=.3),TB,.034,seg=5),box((.62,.05,1.0),(.30,.05,.30),black,TB,.04,seg=4)]; st=mat('tabscr',(.02,.02,.02),.3); SB=st.node_tree.nodes['Principled BSDF'].inputs; SB['Emission Color'].default_value=(1,.95,.88,1); SB['Emission Strength'].default_value=.9; SCQ=quad(TW,TH,-.040); TAB.append(mesh('tabs',SCQ,[(0,1,2,3)],st,TB,smooth=False))
KN2=mesh('lapk',[(-6,1.2,-6),(6,1.2,-6),(6,1.2,6),(-6,1.2,6)],[(0,1,2,3)],den,TB,smooth=False); L_=KN2.data.uv_layers.new(name='UVMap'); L_.data.foreach_set('uv',[0,0,3,0,3,3,0,3])
l2=D.lights.new('lap','AREA'); l2.size=3; l2.color=(1,.92,.82); lo2=link(D.objects.new('lap',l2),TB); lo2.location=(-3.5,-5,4); lo2.rotation_euler=(Vector((0,0,0))-Vector((-3.5,-5,4))).to_track_quat('-Z','Y').to_euler()
def rest(n,sd,out=.25):   # arm hanging down out of frame
    s=SC[n]; bpy.context.view_layer.update(); S=shoulder(PX[n][1],sd,*SH[n]); E=S+np.array([sd*out,-.10,-1.75*s]); W=E+np.array([-sd*.05,-.45,-2.6*s]); arm_set(ARM[n,sd],S,E,W,np.array([0,.25,.97]),r=tuple(q*s*.92 for q in(.10,.54,.54,.47,.40,.29)))
def tabarm(n,sd,ts,pole):   # person's arm on screen side sd holds tablet edge ts (tablet-local side)
    bpy.context.view_layer.update(); s=SC[n]; M=TB.matrix_world; W=np.array(M@Vector((ts*1.15,.10,-1.0))); f=np.array((M.to_3x3()@Vector((ts*.18,-.05,-.55))).normalized()); S=shoulder(PX[n][1],sd,*SH[n]); E=arm_ik(S,W,(sd*abs(pole[0]),pole[1],pole[2]),1.75*s,1.55*s); arm_set(ARM[n,sd],S,E,W,f,r=tuple(q*s*.92 for q in(.10,.54,.54,.47,.40,.29))); vis(TH_[n,ts],True)
# paint on the painters
_sm=lambda c,r,a=1:(lambda P:(1-ss(.75,1.05,np.linalg.norm((P-np.array(c))*np.array([1/r[0],.6/r[0],1/r[1]]),axis=1)+.18*np.sin(P[:,0]*60)*a))*(P[:,1]<-.2)*.95)
tint(m,[(_sm((.50,-.80,-.42),(.17,.06)),'#3f86d6'),(_sm((-.44,-.84,-.52),(.13,.05)),'#f6cb2e')])
tint(le,[(_sm(NOSE,(.12,.10)),'#f6cb2e'),(_sm((-.50,-.80,-.44),(.15,.055)),'#4fae57')])
finish(12,(1080,1920)); sc.view_settings.exposure=.5; e=sc.eevee; e.shadow_ray_count=2; e.shadow_step_count=8
def off_all():
    for n,(p,B) in PX.items(): put(p,B,(90,0,0))
    vis(list(FST.values())+[TB,MUG],False); vis(list(ARM.values()),False); l2.energy=0
def P(n,e,loc,yaw=0,pitch=0,roll=0): PX[n][0].pose(full(e)); put(*PX[n],loc,yaw,pitch,roll)
def shot(k):
    off_all(); vis(CH+POTS,k in('B',))
    if k=='A':   # "Too quiet."
        P('MO',dict(browIn=-.15,browOut=.75,furrow=.45,lidU=.46,lidL=.60,squint=.5,gx=.62,gy=.02,press=.2,smile=-.25,pucker=.30),(40.05,.6,.0),.34,.04,-.10); rest('MO',-1); rest('MO',1); look((40.0,-15.5,.25),(40.0,0,-.10),72,1.4)
    if k=='B':   # "I made it pretty!"
        P('MI',dict(smile=1.1,browOut=.65,browIn=.5,lidU=.86,lidL=.56,jaw=.40),(.75,1.7,-.55),-.10,-.06,.10); limb('MI',-1,(-1.35,.6,-.75),(1,-.1,-.6)); limb('MI',1,(2.55,.9,-2.35),(1,.2,-.4)); look((.1,-19,1.6),(.0,0,.55),54,1.8,20)
    if k=='C':   # "It's... beautiful."
        P('MO',dict(smile=.62,stretch=.75,browIn=1.15,browOut=.85,lidU=1.04,lidL=.62,jaw=.10,press=0,gx=.05,gy=.0),(40.0,.3,-.10),.04,-.03,.06); rest('MO',-1); rest('MO',1); look((40.0,-15,.1),(40.0,0,-.34),104,1.4)
    if k=='D':   # Mom offers the tablet
        P('MO',dict(smile=.8,browOut=.7,browIn=.6,lidU=.62,lidL=.5,jaw=.16,gx=.35,gy=-.25),(-1.35,1.3,1.55),.62,.16,.05); P('MI',dict(smile=.7,browOut=.95,browIn=.75,lidU=.95,lidL=.58,jaw=.26,pucker=.1,gx=-.35,gy=-.25),(1.50,1.0,-.75),-.55,.02,-.06)
        TB.rotation_mode='XYZ'; TB.location=(.12,-.75,-2.62); TB.rotation_euler=(math.radians(-38),math.radians(4),math.radians(180-22)); vis(TB,True); vis([KN2]+[o for q in TH_.values() for o in q],False); vis([o for o in TAB],True); tabarm('MO',-1,1,(1,.1,-1)); rest('MO',1); rest('MI',-1); rest('MI',1); look((.1,-17.5,1.7),(.10,0,.42),76,1.4,17)
    if k=='E':   # tablet plate
        vis(TB,True); vis([o for q in TH_.values() for o in q],False); vis(TH_['MI',-1],True); TB.location=(0,0,0); TB.rotation_euler=(0,0,0); l2.energy=420; look((0,-7.6,-.12),(0,0,-.12),74,.6,7.6)
    if k=='F':   # absorbed. Mom breathes out
        P('MI',dict(smile=.62,browOut=.45,browIn=.3,lidU=.50,lidL=.50,gx=.0,gy=-.50,press=.1),(.35,-.2,-.60),.0,.20,.05); P('MO',dict(smile=.72,browOut=.5,browIn=.6,lidU=.34,lidL=.48,gx=.25,gy=-.35),(-1.45,3.2,2.0),.22,.12,.14)
        TB.rotation_mode='XYZ'; TB.location=(.35,-2.0,-2.55); TB.rotation_euler=(math.radians(-24),0,math.pi); vis(TB,True); vis([KN2]+[o for q in TH_.values() for o in q],False); tabarm('MI',-1,1,(1,.1,-1)); tabarm('MI',1,-1,(1,.1,-1)); limb('MO',-1,(-2.18,1.60,-.30),(1,-.35,-1.2)); vis(MUG,True); q_=FST['MO',-1].matrix_basis@Vector((.02,-.05,0)); MUG.location=(q_.x+.52,q_.y-.10,q_.z+.05); MUG.rotation_euler=(0,-.06,.25); rest('MO',1); look((.0,-18,1.8),(-.25,0,.42),75,1.4,17.5)
    if k=='G':   # little brother, caught
        P('LE',dict(browIn=1.0,browOut=.85,lidU=.98,lidL=.60,stretch=.45,jaw=.06,gx=-.55,gy=.30),(.72,2.3,-.55),-.16,-.10,.08); limb('LE',1,(2.30,2.1,.10),(1,-.3,-.6)); rest('LE',-1)
        P('MO',dict(browIn=-.3,browOut=.9,furrow=.5,lidU=.52,lidL=.52,press=.4,gx=.3,gy=-.35),(-1.90,-.2,1.35),.98,.14,.0); rest('MO',1); look((.10,-18,1.9),(.10,0,.95),79,1.6,20)
    bpy.context.view_layer.update(); return [tuple(world_to_camera_view(sc,cam,TB.matrix_world@Vector(p)))[:2] for p in SCQ]
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; os.makedirs(a[0],exist_ok=True); sc.render.resolution_x,sc.render.resolution_y=[int(x) for x in a[1].split('x')]; sc.eevee.taa_render_samples=int(a[2]); print('ready',round(time.time()-T0,1),flush=True)
    for k in a[3].split(','):
        Q=shot(k); shoot(f'{a[0]}/{k}.png')
        if k=='E': json.dump(Q,open(f'{a[0]}/E.json','w')); o_=(tuple(SB['Emission Color'].default_value),SB['Emission Strength'].default_value); SB['Emission Color'].default_value=(0,1,0,1); SB['Emission Strength'].default_value=6; shoot(f'{a[0]}/E_mask.png'); SB['Emission Color'].default_value,SB['Emission Strength'].default_value=o_
