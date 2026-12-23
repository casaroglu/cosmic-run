"""Ad 04 'It's wet!'. LITE=1 ENG=EEVEE blender -b -P story.py -- outdir 1080x1920 12 A,B,C,D,E,F,G"""
import os,sys
_B=open(os.path.expanduser('~/cizgi/paintroom-brush/story.py')).read(); exec(_B[:_B.index('TIP=(')]); HERE=os.path.expanduser('~/cizgi/paintroom-wet')
TSC.hide_render=True; BC=b.base*np.array([1,.86,.82])
# ---------- Tommy's hands on the tablet
GRH=[o for o in TB.children if o.type=='MESH' and o.name.split('.')[0] in('thand','n','tube')]
TH_={-1:[],1:[]}; TSB={-1:[],1:[]}; TSF={-1:[],1:[]}; HT=np.tile(BC,(len(HV),1))
for sd in(1,-1):
    TH_[sd].append(mesh('tth',HV*np.array([sd,1,1]),HQ if sd>0 else HQ[:,::-1],b.skin,TB,HT))
    TSB[sd]+=[tube(spline([(sd*1.15,.10,-1.02),(sd*1.35,.35,-1.7),(sd*1.75,.9,-2.6),(sd*1.95,1.4,-3.6)],40),np.linspace(.27,.46,40),hood,TB,20),tube([(sd*1.15+.27*np.cos(a),.10+.27*np.sin(a),-1.04) for a in np.linspace(0,2*np.pi,40)],.07,hood,TB,12)]
    TSF[sd]+=[tube(spline([(sd*1.15,.10,-1.00),(sd*1.30,-.05,-1.45),(sd*1.52,-.60,-1.85),(sd*1.70,-1.6,-1.95)],40),np.linspace(.26,.44,40),hood,TB,20),tube([(sd*1.15+.27*np.cos(a),.10+.27*np.sin(a),-1.04) for a in np.linspace(0,2*np.pi,40)],.07,hood,TB,12)]
def hold(L=True,R=True,front=False):   # which Tommy hands are on the tablet; front=True when we see the tablet's back
    for o in GRH: o.hide_render=True
    for sd,on in((-1,L),(1,R)):
        for o in TH_[sd]: o.hide_render=not on
        for o in TSB[sd]: o.hide_render=not(on and not front)
        for o in TSF[sd]: o.hide_render=not(on and front)
# ---------- Tommy's writing hand: stylus or tissue at the finger tips
S2=E_('S2'); sdfmesh(phand,(0,-.95,-2.0),(1.55,.1,.05),.016,b.skin,S2,lambda V:np.tile(BC,(len(V),1)))
tube(spline([(1.19,-.30,-1.62),(1.42,-.32,-2.15),(1.75,-.35,-2.9),(2.1,-.35,-3.8)],40),np.linspace(.27,.48,40),hood,S2,20); tube([(1.19+.27*np.cos(a),-.30+.27*np.sin(a),-1.64) for a in np.linspace(0,2*np.pi,40)],.07,hood,S2,12)
PEN2=stylus(S2,(0,0,0),PD,'pen2'); tis=mat('tissue','#fbfaf5',.95,Sheen_Weight=.3,Subsurface_Weight=.15,Subsurface_Scale=.05)
def tissue(par,s=1,seed=1):   # one crumpled sheet: pinched in the middle, corners flaring
    n=70; u,v=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n),indexing='ij'); r=np.hypot(u,v); a=np.arctan2(v,u); k=r*(.55+.12*np.sin(a*3+seed)); z=.62*r**1.3+.10*np.sin(a*9+seed)*r+.05*np.sin(a*17+r*6)*r
    V=np.stack([k*np.cos(a),k*np.sin(a),z],-1).reshape(-1,3)*s; i=np.arange(n-1)[:,None]*n; j=np.arange(n-1)[None]; o=mesh('tis',V,np.stack([i+j,i+j+1,i+n+j+1,i+n+j],-1).reshape(-1,4),tis,par); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.018; return o
T2=tissue(S2,.72); T2.location=(.16,-.10,-.26); T2.rotation_euler=(math.radians(92),.35,0); T2.scale=(.85,.85,.26)
FT3=mkfist('ft3',b.skin,BC,hood,False); T3=tissue(FT3,1.0,3); T3.location=(0,-.05,.30)
# ---------- sponge, bucket, cup, chair seat, Grandma's lower half
spg=mat('sponge','#f0c63a',.32,Coat_Weight=.35,Subsurface_Weight=.15,Subsurface_Scale=.05); rs=np.random.default_rng(5); PT_=rs.uniform((-.95,-.55,-.36),(.95,.55,.36),(230,3)); ax_=rs.integers(0,3,230); sg_=rs.choice([-1,1],230); PT_[np.arange(230),ax_]=sg_*np.array([.92,.55,.36])[ax_]; PR_=rs.uniform(.025,.085,230)
def spf(p):
    q=np.abs(p)-np.array([.82,.45,.26]); d=np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-.10+.012*np.sin(p[:,0]*7)*np.sin(p[:,1]*9)
    for c,r in zip(PT_,PR_): d=np.maximum(d,-(np.linalg.norm(p-c,axis=-1)-r))
    return d
SP=E_('SP'); sdfmesh(spf,(-1.1,-.7,-.5),(1.1,.7,.5),.020,spg,SP)
wat=mat('water','#a9dcf2',.04,Coat_Weight=1.0,Transmission_Weight=.0,Alpha=.75); DR=E_('DR')
def drop_(x,y,z,s,par=DR): t=np.clip(SV[:,2:],0,1); return mesh('dr',SV*np.array([1,1,1.25])*(1-.75*t*np.array([1,1,0]))*s+np.array([x,y,z]),SF,wat,par)
for x,z,s in((-.35,-.62,.10),(.10,-1.05,.12),(.42,-.70,.08),(.18,-1.75,.09)): drop_(x,-.35,z,s)
PUD=E_('PUD'); mesh('pud',SV*np.array([1.22,.80,.035])*(1+.10*np.sin(np.arctan2(SV[:,1:2],SV[:,:1])*5)),SF,mat('wetvel','#1f3d20',.12,Coat_Weight=.8),PUD)
BK_=E_('BK_'); lathe((0,0,0),[(.001,.001,.05),(1.0,1.0,.05),(1.02,1.02,0),(1.28,1.28,1.9),(1.36,1.36,1.94),(1.36,1.36,2.0),(1.24,1.24,2.0),(.98,.98,.12),(.001,.001,.12)],enam,BK_,64); tube(spline([(-1.32*np.cos(a),-.2-1.25*np.sin(a),1.9-.75*np.sin(a)) for a in np.linspace(0,np.pi,14)],60),.035,steel,BK_,10)
CUP=E_('CUP'); por=mat('porc','#f7efe4',.15,Coat_Weight=.8); lathe((0,0,0),[(.001,.001,0),(.20,.20,0),(.34,.34,.18),(.42,.42,.46),(.39,.39,.46),(.30,.30,.16),(.001,.001,.12)],por,CUP,40); lathe((0,0,-.05),[(.001,.001,0),(.35,.35,0),(.62,.62,.07),(.60,.60,.09),(.001,.001,.05)],por,CUP,40); tube(spline([(.38,0,.38),(.62,0,.36),(.60,0,.14),(.33,0,.12)],24),.04,por,CUP,10)
SEAT=[box((0,.55,-4.72),(4.05,2.9,.95),vel,None,.34,seg=8),box((0,1.0,-5.65),(5.3,2.7,1.5),vel,None,.2,seg=6)]+[box((sd*2.35,1.2,-4.6),(.75,2.3,2.6),vel,None,.30,seg=8) for sd in(-1,1)]+[box((sd*2.2,y,-6.65),(.3,.3,.55),wood,None,.06) for sd in(-1,1) for y in(.0,2.0)]
GL_=E_('GL_'); legs(GL_,stock,slip,.21,True,2.4); garment([(1.55,1.0,3.6,.28),(1.60,1.05,2.8,.28),(1.68,1.1,1.65,.28)],skirt,GL_,folds=.05,seed=2,uvs=(6,2))
UL=area('UL',(0,-1.6,-2.4),(0,0,0),0,1.0,(.25,.60,1)); UL.data.specular_factor=.25
ALL+=[S2,FT3,SP,DR,PUD,BK_,CUP,GL_]
TIP2=(.13,-.045,-.02)
def shot(k):
    sA.data.energy=cL.data.energy=sE.data.energy=UL.data.energy=0; tears(0); [setattr(D.objects[n].data,'specular_factor',.25 if k=='D' else 1) for n in('key','fill')]; BL.hide_render=True; l2.energy=0; glow.energy=26; go.hide_render=True; vis(TB,False)
    for o in ALL: vis(o,False)
    for o in CHAIR+SEAT: o.hide_render=False
    for p,B in((g,gb),(b,tb)): put(p,B,(40,0,0))
    def tb_(loc,tilt,roll=0,L=True,R=True): vis(TB,True); BL.hide_render=TSC.hide_render=True; vis(DOCK,False); hold(L,R,True); TB.rotation_mode='XYZ'; TB.location=loc; TB.rotation_euler=(math.radians(tilt),roll,math.pi); go.hide_render=False
    if k=='A':   # "It's LEAKING!"
        b.pose(full(dict(browIn=1.0,browOut=1.15,lidU=1.12,lidL=.74,jaw=.52,stretch=.35,lipUp=.4,sad=.2,gx=.0,gy=-.10))); put(b,tb,(0,0,0),.04,.03,.07); tb_((.06,-1.75,-2.35),-20,.05); UL.data.energy=34; UL.location=(0,-1.45,-1.75); cL.data.energy=60; look((-.25,-11.5,-.1),(0,0,-.42),66,(.45,-.6))
    if k in 'BF':
        vis(TB,True); TSC.hide_render=True; vis(DOCK,False); hold(True,False); BL.hide_render=False; go.hide_render=False; l2.energy=520; tab((0,-2.0,-2.2),-55); S2.parent=TB; vis(S2,True); vis(PEN2,k=='F'); vis(T2,k=='B'); S2.location=(.30,-.05,-.22) if k=='B' else (.02,-.045,-.02); bpy.context.view_layer.update()
        M=TB.matrix_basis; n=M.to_3x3()@Vector((0,-1,0)); up=M.to_3x3()@Vector((0,0,1)); xc=up.cross(n).normalized(); cam.location=Vector(TB.location)+n*7.6-up*.12; cam.rotation_euler=MX((xc,up,n)).transposed().to_euler(); C.lens=74; C.dof.focus_distance=7.6; C.dof.aperture_fstop=.5
    if k=='C':   # "It's... dry?"
        b.pose(full(dict(browIn=.35,browOut=1.0,furrow=.5,lidU=.70,lidL=.60,squint=.25,jaw=.10,pucker=.25,gx=.52,gy=-.10))); put(b,tb,(-.35,0,0),.26,.04,-.10); tb_((-.75,-1.75,-3.0),-24,-.06,L=False,R=True); vis(FT3,True); FT3.location=(1.28,-1.0,-1.15); FT3.rotation_euler=(0,.12,0); UL.data.energy=10; UL.location=(-.7,-1.35,-2.0); cL.data.energy=60; look((.1,-12.5,.0),(.18,0,-.62),64,(.5,-.4))
    if k=='D':   # bucket, sponge on the seat, Grandma with her tea
        X,Yy=3.35,2.6; g.pose(full(dict(smile=.12,browIn=.10,browOut=.75,lidU=.46,lidL=.48,gx=-.42,gy=-.25,jaw=.10,lipUp=.15))); put(g,gb,(X,Yy,.15),-.42,.08,.05); vis(GL_,True); GL_.location=(X,Yy,-6.9); vis(CUP,True); CUP.location=(X-.75,Yy-1.75,-2.05); CUP.scale=(1.15,)*3; vis(FG,True); FG.location=(X-.18,Yy-1.70,-2.0); FG.rotation_euler=(0,0,.1)
        b.pose(full(dict(browIn=1.0,browOut=.7,furrow=.3,lidU=1.08,lidL=.72,jaw=.22,stretch=.9,lipUp=.3,gx=.10,gy=-.50))); put(b,tb,(-1.72,-1.7,-1.25),.10,.26,.16); vis(TL_,True); TL_.location=(-1.75,-1.3,-6.9)
        tb_((-1.38,-3.7,-3.70),-12,.62); vis(BK_,True); BK_.location=(-1.12,-3.9,-6.9); vis(SP,True); SP.location=(1.22,-.10,-4.00); SP.rotation_euler=(.10,0,-.35); vis(PUD,True); PUD.location=(1.10,-.25,-4.235); cL.data.energy=520; cL.data.specular_factor=0; cL.location=(1,-10,3); sE.data.energy=260; look((.5,-19,1.3),(.62,0,-2.95),46,(1.6,-1.0))
    if k=='E':   # "Whoa."
        for o in CHAIR+SEAT: o.hide_render=True
        vis(GL_,True); GL_.location=(-1.25,1.3,-5.85)
        g.pose(full(dict(smile=.75,browOut=.5,browIn=.4,lidU=.50,squint=.45,gx=.22,gy=-.45))); put(g,gb,(-1.25,1.3,1.05),.24,.16,.10); b.pose(full(dict(smile=.35,browIn=.9,browOut=1.1,lidU=.92,lidL=.6,jaw=.32,pucker=.55,gx=.0,gy=-.50))); put(b,tb,(.80,-.2,-.75),-.10,.14,-.05); tb_((.62,-2.0,-3.35),-26,-.03); UL.data.energy=16; UL.location=(.45,-1.5,-2.35); cL.data.energy=60; look((.1,-15.5,.45),(-.12,0,-.45),58,(.9,.0))
    if k=='G':   # "Now THAT is wet."
        g.pose(full(dict(smile=-.10,browIn=.05,browOut=.55,lidU=.42,lidL=.46,press=.25,gx=.0,gy=.02,chin=.1))); put(g,gb,(-.45,0,-.35),.05,.02,.03); vis(LAP,True); LAP.location=(-.25,-1.0,-6.15); vis(FG,True); FG.location=(1.22,-1.75,-2.35); FG.rotation_euler=(0,.05,0); vis(SP,True); SP.location=(1.12,-1.80,-1.52); SP.rotation_euler=(.25,-.10,.10); vis(DR,True); DR.location=(1.12,-1.95,-1.45)
        X,Yy=3.95,4.6; vis(TL_,True); TL_.location=(X,Yy,-6.9); b.pose(full(dict(stretch=.75,browIn=1.2,browOut=.6,lidU=.90,lidL=.6,sad=.2,gx=-.45,gy=-.12,jaw=.05))); put(b,tb,(X,Yy,.35),-.28,.05,.10); sE.data.energy=420; look((.85,-15.5,.4),(1.05,0,-1.25),50,(1.0,-.3))
    bpy.context.view_layer.update(); return [tuple(world_to_camera_view(sc,cam,TB.matrix_world@Vector(p)))[:2] for p in SC]
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); setup(tuple(int(x) for x in a[1].split('x')),int(a[2])); sc.render.resolution_percentage=100
    for k in a[3].split(','):
        Q=shot(k); json.dump(Q,open(f'{out}/{k}.json','w')); sc.render.filepath=os.path.abspath(f'{out}/{k}.png'); bpy.ops.render.render(write_still=True); print('OK',k,flush=True)
        if k in 'BF':
            B_=st.node_tree.nodes['Principled BSDF'].inputs; o_=(tuple(B_['Emission Color'].default_value),B_['Emission Strength'].default_value); B_['Emission Color'].default_value=(0,1,0,1); B_['Emission Strength'].default_value=6; glow.energy=0; sc.render.filepath=os.path.abspath(f'{out}/{k}_mask.png'); bpy.ops.render.render(write_still=True); B_['Emission Color'].default_value,B_['Emission Strength'].default_value=o_
