"""Ad 05 'Seat 14B'. LITE=1 ENG=EEVEE blender -b -P story.py -- outdir 1080x1920 12 A,B,D,E,F"""
import os,sys,time; T0=time.time()
_Q=open(os.path.expanduser('~/cizgi/paintroom-wet/story.py')).read(); exec(_Q[:_Q.index('# ---------- sponge, bucket')]); HERE=os.path.expanduser('~/cizgi/paintroom-plane')
OLD=[o for o in D.objects if o.type in('MESH','CURVES')]
_R=open(os.path.expanduser('~/cizgi/paintroom-wet/arms.py')).read().replace("(tb if o.name[4]=='b' else gb)","BODY.get(o.name,tb if o.name[4]=='b' else gb)"); BODY={}; _R=_R.replace("ALL+=[FG2]","pass"); exec(_R)
def rootof(o):
    while o.parent: o=o.parent
    return o
KEEP={gb.name,tb.name,g.root.name,b.root.name,TB.name,ST.name}
for o in OLD:
    if rootof(o).name not in KEEP: o.hide_render=True
exec(open(HERE+'/cast5.py').read()); print('cast',round(time.time()-T0,1),flush=True)
# ---------- cabin
CB=[]; cb=lambda *a,**k:(CB.append(box(*a,**k)),CB[-1])[1]
sea=cloth('seat','#2c4f78',np.random.default_rng(4).random((256,256)),(6,6),.01,.18,.7); pipe=mat('pipe','#e4a23c',.5); cov=cloth('cover','#f4efe4',np.random.default_rng(6).random((256,256)),(5,5),.006,.08,.8); wal=mat('cabinw','#e9e4da',.55); bin_=mat('bin','#f3efe7',.35,Coat_Weight=.3); trim=mat('ctrim','#b9b4aa',.4); arm_m=mat('armr','#4a4f58',.45); carp=mat('carpet','#33405a',.95)
DX=3.05
def seat(x,y,n=None):
    cb((x,y+1.95,-2.6),(2.95,.85,8.0),sea,None,.36,seg=8); cb((x,y+1.60,.35),(2.5,.40,1.75),sea,None,.18,seg=6); cb((x,y+1.38,.55),(2.3,.06,1.35),cov,None,.03,seg=3); cb((x,y+.7,-5.2),(2.95,2.6,.9),sea,None,.3,seg=6)
    for sd in(-1,1): cb((x+sd*1.52,y+.75,-3.55),(.22,2.1,.32),arm_m,None,.10,seg=5)
for y in(0,5.4,10.8,16.2):
    for x in(-DX,0,DX): seat(x,y)
cb((0,8,-7),(20,40,.2),carp,None,0)
sky=mat('sky','#8fc8ee',.9); q=sky.node_tree.nodes['Principled BSDF'].inputs; q['Emission Color'].default_value=(.42,.72,1,1); q['Emission Strength'].default_value=1.6
XW=5.9
for sd in(-1,1):
    cb((sd*(XW+.2),8,-1),(.3,40,14),wal,None,0); cb((sd*(XW-1.0),8,6.45),(1.9,40,.12),trim,None,.03)
    cb((sd*(XW-.75),8,7.7),(1.7,40,2.1),trim,None,0)
    for y in np.arange(-6,24,3.4): cb((sd*(XW-1.15),y,7.7),(2.3,3.28,2.3),bin_,None,.38,seg=8); cb((sd*(XW-2.32),y,6.95),(.06,.8,.12),trim,None,.03)
    for y in np.arange(-3,24,2.7):
        o=mesh('win',SV*np.array([.05,.62,.92])+np.array([sd*(XW+.03),y,2.6]),SF,sky,None); CB.append(o); CB.append(tube([(sd*(XW+.02),y+.70*np.cos(a),2.6+1.0*np.sin(a)) for a in np.linspace(0,2*np.pi,40)],.11,bin_,None,10))
ceil=mat('ceil','#efe8da',.8); q=ceil.node_tree.nodes['Principled BSDF'].inputs; q['Emission Color'].default_value=(1,.92,.80,1); q['Emission Strength'].default_value=.34; cb((0,8,9.6),(13,40,.3),ceil,None,0); lite=mat('cl','#fff3df',.9); q=lite.node_tree.nodes['Principled BSDF'].inputs; q['Emission Color'].default_value=(1,.90,.74,1); q['Emission Strength'].default_value=4
for sd in(-1,1): cb((sd*1.75,8,9.40),(.35,40,.08),lite,None,.03)
cb((0,24,1),(14,.3,20),mat('bulk','#cfc6b6',.6),None,0); [cb((-1.5+.34*i,23.7,.5),(.30,.25,14),mat('curt','#2f7f86',.8),None,.12,seg=5) for i in range(10)]
PLQ=[tex('pl%d'%i,'ui/14%s.png'%c,None,[(x+.62-.36,1.33,1.02),(x+.62+.36,1.33,1.02),(x+.62+.36,1.33,1.02+.36),(x+.62-.36,1.33,1.02+.36)],.6) for i,(x,c) in enumerate(((-DX,'A'),(0,'B'),(DX,'C')))]; CB+=PLQ
LC=[area('c%d'%i,(0,y,9.0),(0,y,0),e,5,(1,.94,.84)) for i,(y,e) in enumerate(((-2,420),(6,760),(13,900),(20,700)))]; FR=area('front',(-5,-13,6),(0,0,0),620,5,(1,.93,.84)); RD=area('read',(-1.2,-3.5,8),(-1.8,0,-1),0,1.0,(1,.86,.62))
for n_ in('sA','cL','sE'): globals()[n_].data.energy=0
jean=cloth('jean','#4a5a78',np.random.default_rng(7).random((256,256)),(5,5),.008,.2,.8); skirt=cloth('skirt','#6b5a4c',np.random.default_rng(8).random((256,256)),(5,5),.008,.15,.85)
def lap(B,m_,w,r,z,dx=0):   # seated thighs and shins
    for sd in(-1,1): x=sd*w+dx; tube(spline([(x*.8,.9,z),(x,-.6,z+.05),(x,-1.35,z-.02),(x,-1.95,z-.36),(x,-2.25,z-1.0),(x,-2.3,z-1.9),(x,-2.25,z-3.2)],40),np.concatenate([np.linspace(1.08,.92,16),np.linspace(.92,.80,24)])*r,m_,B,28)
    mesh('hip',SV*np.array([1.75 if B is tb else w+r+.12,1.35,.80 if B is tb else .62])+np.array([dx*.3 if B is tb else dx*.6,.4,z]),SF,m_,B)
lap(gb,skirt,.52,.56,-4.75); lap(tb,jean,.44,.44,-4.95,.42); lap(PX['MI'][1],den if 'den' in globals() else jean,.34,.34,-4.2,-.25)
for n_,sl in(('PL',wsh),('W2',org),('M1',chk),('W1',yel)):   # hanging sleeves
    B_=PX[n_][1]; HS_=[]
    for sd in(-1,1): HS_.append(tube(spline([(sd*1.30,.22,-1.95),(sd*1.72,.18,-2.35),(sd*1.92,.10,-3.4),(sd*1.90,-.10,-5.2)],40),np.linspace(.46,.34,40),sl,B_,24))
    globals()['HS_'+n_]=HS_
RT=[o for o in TB.children if o.type=='MESH' and o.name.split('.')[0] in('tth',)]
def off(p,B): put(p,B,(60,0,0))
ACT=set()
def phone_up(n,W,pole=(.6,-.2,-1),sd=1,twist=0):
    ACT.add(n); B=tb if n=='TO' else PX[n][1]; bpy.context.view_layer.update(); hand_arm(ARMX[n],FISTX[n],shoulder(B,sd),W,(sd*abs(pole[0]),pole[1],pole[2]),mir=sd<0,twist=twist); vis(FISTX[n],True); nosleeve(FISTX[n])
def gtab(loc,tilt,roll=0):   # Grandma holds the tablet, we see its back
    vis(TB,True); BL.hide_render=TSC.hide_render=True; vis(DOCK,False); [setattr(o,'hide_render',True) for o in OLDSL+NEWSL+RT]; TB.rotation_mode='XYZ'; TB.location=loc; TB.rotation_euler=(math.radians(tilt),roll,math.pi); go.hide_render=False
    for s in(1,-1):
        for o in TSF[s]+TSB[s]: o.hide_render=True
    for n,sd in(('gL',1),('gR',-1)): tab_arm(ARM[n],sd,shoulder(gb,-sd),(-sd*.8,.1,-1))
FT=lambda **d:full(d)
UP=dict(browOut=.9,browIn=.7,lidU=.90,lidL=.58,gy=.55)
def shot(k):
    ACT.clear()
    for o in list(ARM.values())+list(ARMX.values()): o.hide_render=True
    for f in list(FISTX.values())+[FG,FT_,FT2,FT3,FG2,S2,ST]: vis(f,False)
    vis(TB,False); BL.hide_render=True; go.hide_render=True; l2.energy=0; glow.energy=26; RD.data.energy=0
    for o in CB: o.hide_render=k=='F'
    for p,B in [(g,gb),(b,tb)]+list(PX.values()): off(p,B)
    P=lambda n,e,loc,yaw=0,pitch=0,roll=0:(PX[n][0].pose(full(e)),put(*PX[n],loc,yaw,pitch,roll))
    if k=='A':   # "No internet. We're doomed."
        g.pose(full(dict(smile=.45,browOut=.30,browIn=.2,lidU=.40,lidL=.46,gx=.0,gy=-.38))); put(g,gb,(0,0,-.10),.0,.14,.03); gtab((.0,-1.9,-2.55),-24,.03)
        b.pose(full(dict(browIn=1.1,browOut=.8,sad=.5,lidU=1.0,lidL=.68,jaw=.38,stretch=.4,gx=.10,gy=.50))); put(b,tb,(DX-.10,.1,.15),-.08,-.18,.08); phone_up('TO',(DX+1.0,-.75,2.05))
        P('MI',dict(UP,sad=.35,jaw=.0,pucker=.25),(-DX+.15,.1,-.55),.12,-.20,-.05); phone_up('MI',(-DX-.95,-.6,1.25),sd=-1)
        P('W1',dict(UP,jaw=.12,pucker=.3,gx=.2),(-2.6,5.1,3.1),.15,-.15,.10); phone_up('W1',(-1.15,4.4,5.0))
        P('M1',dict(UP,furrow=.5,browIn=.2,jaw=.05,gx=-.1),(.9,5.4,3.35),-.05,-.15,-.06); phone_up('M1',(2.35,4.6,5.35))
        look((0,-21.5,3.0),(.0,0,1.35),45,(.9,2.0))
    if k in('B','C'):   # "How do you have internet?" "I don't."
        if k=='B': g.pose(full(dict(smile=.40,browOut=.25,browIn=.2,lidU=.40,lidL=.46,gx=.05,gy=-.38)))
        else: g.pose(full(dict(smile=.55,browOut=.75,browIn=.35,lidU=.52,lidL=.50,squint=.2,gx=.52,gy=.02,jaw=.08)))
        put(g,gb,(0,0,-.10),.05 if k=='B' else .30,.12 if k=='B' else .02,.04); gtab((.03,-1.9,-2.55),-24,.03)
        b.pose(full(dict(browIn=.35,browOut=1.15,furrow=.35,lidU=.92,lidL=.64,squint=.1,jaw=.24,pucker=.35,gx=-.55,gy=-.28) if k=='B' else dict(browIn=1.0,browOut=1.2,lidU=1.12,lidL=.70,jaw=.42,gx=-.50,gy=-.10))); put(b,tb,(DX-.05,-.15,.12),-.52,.06,-.16); phone_up('TO',(DX+1.15,-1.5,-2.35),(1,.1,-.7))
        look((1.5,-16,.7),(1.5,0,-.45),53,(.9,-.2))
    if k in('D','E'):   # everyone is watching
        dn=lambda x,**d:dict(dict(browOut=.8,browIn=.55,lidU=.70,lidL=.52,smile=.7,gx=x,gy=-.50),**d)
        if k=='D': g.pose(full(dict(smile=.55,browOut=.8,browIn=.4,lidU=.58,lidL=.50,jaw=.22,pucker=.15,gx=.42,gy=.10)))
        else: g.pose(full(dict(smile=-.12,browIn=.05,browOut=.42,lidU=.40,lidL=.46,press=.35,gx=0,gy=.03)))
        put(g,gb,(0,0,-.35),.18 if k=='D' else .0,.04,.02); gtab((.02,-1.95,-2.85),-22,.02)
        j=.30 if k=='D' else .05
        b.pose(full(dn(-.42,jaw=j,smile=.6))); put(b,tb,(2.0,.35,.20),-.35,.22,-.26)
        P('MI',dn(.40,jaw=j,smile=1.0,lidU=.80),(-1.80,.75,-.15),.30,.20,.22)
        P('M1',dn(-.05,jaw=j),(.95,2.95,2.65),-.10,.36,-.10)
        P('W1',dn(.25,jaw=j),(-1.30,2.95,2.5),.14,.34,.12)
        if k=='E':
            P('PL',dn(-.25,jaw=.10,browOut=1.0),(3.35,4.4,3.3),-.24,.28,-.14); P('W2',dn(.12),(-3.4,4.6,3.6),.22,.28,.12)
        look(*(((0,-15.5,1.4),(.05,0,.40),52,(.9,.6)) if k=='D' else ((0,-20.5,2.6),(.0,0,1.05),46,(.9,1.2))))
    if k=='F':   # the tablet from her side, stylus in hand
        vis(TB,True); vis(DOCK,False); [setattr(o,'hide_render',True) for o in RIGHT+RT]; TSC.hide_render=True; BL.hide_render=False; go.hide_render=False; l2.energy=520
        for s in(1,-1):
            for o in TSF[s]+TSB[s]: o.hide_render=True
        for o in OLDSL+NEWSL: o.hide_render=True
        for o in OLDSL: o.hide_render=o in RIGHT
        tab((0,-2.0,-2.2),-55); ST.parent=TB; ST.location=(.0,-.045,-.22); vis(ST,True); bpy.context.view_layer.update()
        M=TB.matrix_basis; n=M.to_3x3()@Vector((0,-1,0)); up=M.to_3x3()@Vector((0,0,1)); xc=up.cross(n).normalized(); cam.location=Vector(TB.location)+n*7.6-up*.12; cam.rotation_euler=MX((xc,up,n)).transposed().to_euler(); C.lens=74; C.dof.focus_distance=7.6; C.dof.aperture_fstop=.5
    bpy.context.view_layer.update(); globals()['PHP']={n:tuple(world_to_camera_view(sc,cam,D.objects['ph'+n].matrix_world@Vector((0,0,1.05))))[:2] for n in FISTX if not FISTX[n].hide_render or n in ACT}; return [tuple(world_to_camera_view(sc,cam,TB.matrix_world@Vector(p)))[:2] for p in SC]
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); setup(tuple(int(x) for x in a[1].split('x')),int(a[2])); sc.render.resolution_percentage=100; sc.eevee.shadow_ray_count=3; sc.eevee.shadow_pool_size='1024'; sc.eevee.shadow_step_count=8; print('ready',round(time.time()-T0,1),flush=True)
    for k in a[3].split(','):
        Q=shot(k); json.dump({n:PHP[n] for n in ACT},open(f'{out}/{k}_ph.json','w')); json.dump(Q,open(f'{out}/{k}.json','w')); sc.render.filepath=os.path.abspath(f'{out}/{k}.png'); bpy.ops.render.render(write_still=True); print('OK',k,round(time.time()-T0,1),flush=True)
        if k=='F':
            B_=st.node_tree.nodes['Principled BSDF'].inputs; o_=(tuple(B_['Emission Color'].default_value),B_['Emission Strength'].default_value); B_['Emission Color'].default_value=(0,1,0,1); B_['Emission Strength'].default_value=6; glow.energy=0; sc.render.filepath=os.path.abspath(f'{out}/F_mask.png'); bpy.ops.render.render(write_still=True); B_['Emission Color'].default_value,B_['Emission Strength'].default_value=o_
