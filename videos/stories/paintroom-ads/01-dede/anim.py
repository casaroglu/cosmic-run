"""Storyboard stills, 9:16. LITE=1 ENG=EEVEE blender -b -P story.py -- outdir 1080x1920 12 S2,S5,S6,S1"""
import sys,os,json; LAB=os.path.expanduser('~/cizgi/opus56-lab'); sys.path.insert(0,LAB); HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(LAB+'/scene.py').read().split("if __name__=='__main__':")[0])
from bpy_extras.object_utils import world_to_camera_view
def hide(o): 
    o.hide_render=True
    for c in o.children: hide(c)
hide(ph)
TB=link(D.objects.new('tab',None)); TW,TH=1.80,2.55
bz=mat('tabbody','#a9adb5',.38); box((0,.0,0),(TW+.12,.07,TH+.12),bz,TB,.034,seg=5); box((-.68,.05,1.02),(.26,.04,.26),black,TB,.04)
st=mat('tabscr',(.02,.02,.02),.3); st.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.93,.82,1); st.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.9
SC=[(-TW/2,-.040,-TH/2),(TW/2,-.040,-TH/2),(TW/2,-.040,TH/2),(-TW/2,-.040,TH/2)]; mesh('tabs',SC,[(0,1,2,3)],st,TB,smooth=False)
glow=D.lights.new('glow','AREA'); glow.energy=26; glow.size=1.7; glow.color=(1,.90,.74); go=link(D.objects.new('glow',glow),TB); go.location=(0,-.12,.2); go.rotation_euler=(math.radians(90),0,0); go.visible_camera=False
# hands: palm at the side edge, four fingers across the back (+y), thumb over the front (-y)
def thand(p):
    d=ell(p,(.99,.05,-.30),(.17,.20,.40)); d=smin(d,cap(p,(1.02,.05,-.5),(1.16,.10,-1.10),.19,.17),.12)
    for z,l in((.10,-.04),(-.10,.0),(-.29,-.02),(-.47,-.10)):
        A=[(1.03,.10,z-.06),(.88,.185,z),(.62-l,.150,z+.05)]
        for i in range(2): d=smin(d,cap(p,A[i],A[i+1],.095-.008*i,.088-.010*i),.035)
    T=[(1.0,-.06,-.34),(.93,-.135,-.10),(.80,-.125,.10)]
    for i in range(2): d=smin(d,cap(p,T[i],T[i+1],.115-.014*i,.10-.014*i),.05)
    return d
lo,hi,h=np.array((.45,-.35,-1.25)),(1.45,.42,.30),.018; n_=((np.array(hi)-lo)/h).astype(int)+1; gr=np.stack(np.meshgrid(*[np.arange(k) for k in n_],indexing='ij'),-1)*h+lo; G2=vdb.FloatGrid(); G2.background=1.0; G2.copyFromArray(np.clip(thand(gr.reshape(-1,3)).reshape(n_),-1,1).astype(np.float32)); HV,HQ=G2.convertToQuads(0.0); HV=HV*h+lo; HQ=HQ[:,::-1]
HC=np.tile(g.base*np.array([.98,.82,.78]),(len(HV),1)); w_=np.clip(sum(G(HV,(.88,.185,z),(.1,.1,.07)) for z in(.10,-.10,-.29,-.47)),0,1)[:,None]*.55; HC=HC*(1-w_)+np.array([.95,.50,.44])*w_
for sd in(1,-1):
    V=HV*np.array([sd,1,1]); mesh('thand',V,HQ if sd>0 else HQ[:,::-1],g.skin,TB,HC); 
    for z,l in((.10,-.04),(-.10,.0),(-.29,-.02),(-.47,-.10)): mesh('n',SV*np.array([.055,.022,.045])+np.array([sd*(.60-l),.236,z+.055]),SF,nail,TB)
    mesh('n',SV*np.array([.055,.02,.06])+np.array([sd*.785,-.215,.135]),SF,nail,TB)
    tube(spline([(sd*1.15,.10,-1.02),(sd*1.35,.35,-1.7),(sd*1.75,.9,-2.6),(sd*1.95,1.4,-3.6)],40),np.linspace(.27,.46,40),card,TB,20); tube([(sd*1.15+.27*np.cos(a),.10+.27*np.sin(a),-1.04) for a in np.linspace(0,2*np.pi,40)],.07,card,TB,12)
wd=wetmat('dropm'); wd.surface_render_method='BLENDED'
for n_ in wd.node_tree.nodes:
    if n_.type=='MIX_SHADER' and not n_.inputs[0].is_linked: n_.inputs[0].default_value=.30
    if n_.type=='MATH': n_.inputs[1].default_value=.9; n_.inputs[2].default_value=.22
drop.data.materials[0]=wd; wt=wd.copy(); trail.data.materials[0]=wt
for n_ in wt.node_tree.nodes:
    if n_.type=='MIX_SHADER' and not n_.inputs[0].is_linked: n_.inputs[0].default_value=.10
    if n_.type=='MATH': n_.inputs[1].default_value=.55; n_.inputs[2].default_value=.05
def tears(q):
    H=np.zeros(len(g.head.data.vertices)*3,np.float32); g.head.data.vertices.foreach_get('co',H); H=H.reshape(-1,3); PT=np.array([H[i] for i in idx])+np.array([0,-.002,0]); PT[1:-1]=(PT[:-2]+PT[1:-1]*2+PT[2:])/4; on=q>0
    c=np.stack([np.interp(q*23,np.arange(24),PT[:,i]) for i in range(3)]); setv(drop,(SV*np.array([.030,.015,.046])*(1-.2*(SV[:,2:]>0)*SV[:,2:]) if on else SV*1e-4)+c); m=np.minimum(np.arange(24),q*23); P2=np.stack([np.interp(m,np.arange(24),PT[:,i]) for i in range(3)],-1)+np.arange(24)[:,None]*1e-5; setv(trail,g._tube(P2,(.0085+.006*np.linspace(0,1,24)**2)*np.clip(np.arange(24)/5,.15,1) if on else 1e-5,8)[0])
def put(p,B,loc,yaw=0,pitch=0,roll=0,bz_=None): p.root.rotation_mode='YXZ'; p.root.location=loc; p.root.rotation_euler=(pitch,roll,yaw); B.location=(loc[0],loc[1],loc[2]); B.rotation_euler=(0,0,yaw*.3)
def look(p,l,f,fs): cam.location=p; cam.rotation_euler=(Vector(l)-Vector(p)).to_track_quat('-Z','Y').to_euler(); C.lens=f; C.dof.focus_distance=(Vector(l)-Vector(p)).length+(fs[1] if isinstance(fs,tuple) else 0); C.dof.aperture_fstop=fs[0] if isinstance(fs,tuple) else fs
def tab(loc,tilt,yaw=0): TB.location=loc; TB.rotation_mode='XYZ'; TB.rotation_euler=(math.radians(tilt),0,math.radians(yaw)+math.pi)   # screen toward her
bk=cloth('blanket','#d9c3a0',KN,(26,26),.10); BL=mesh('blanket',[(-6,1.0,-6),(6,1.0,-6),(6,1.0,6),(-6,1.0,6)],[(0,1,2,3)],bk,TB,smooth=False); L_=BL.data.uv_layers.new(name='UVMap'); L_.data.foreach_set('uv',[0,0,1,0,1,1,0,1])
l2=D.lights.new('lap','AREA'); l2.energy=0; l2.size=3; l2.color=(1,.84,.66); lo2=link(D.objects.new('lap',l2),TB); lo2.location=(-3.5,-5,4); lo2.rotation_euler=(Vector((0,0,0))-Vector((-3.5,-5,4))).to_track_quat('-Z','Y').to_euler()
def shot(k):
    BL.hide_render=True; l2.energy=520 if k=='S1' else 0
    tears(0); b.root.location=(30,0,0); tb.location=(30,0,0); q=0
    if k=='S2':   # "I saved them for last."
        g.pose(full(dict(smile=.42,browIn=1.15,browOut=.25,lidU=.58,lidL=.5,squint=.35,gx=.28,gy=.10,jaw=.05,lipUp=.0,tear=.45))); put(g,gb,(0,0,0),.10,.05,.07); tab((0,-2.1,-2.55),-38); look((-.7,-12,.35),(.05,0,-.25),92,(.22,-.8))
    if k=='S5':   # "There you are."
        g.pose(full(dict(smile=.72,browIn=1.45,browOut=.15,lidU=.52,lidL=.55,squint=.65,gx=-.03,gy=-.20,jaw=.0,lipUp=.0,tear=1,chin=.45,press=.12))); tears(.85); put(g,gb,(0,0,0),.02,.13,.05); tab((0,-2.1,-2.45),-38); look((-.35,-10.5,-.35),(0,0,-.30),92,(.20,-.85))
    if k=='S6':   # "He looks like me." / "No, dear. You look like him."
        g.pose(full(dict(smile=.85,browIn=.8,browOut=.5,lidU=.56,squint=.5,gx=.55,gy=.22,jaw=.10,lipUp=.4,tear=.7))); put(g,gb,(-.42,0,-.55),.34,-.05,.10); g.root.location.z=-.55
        b.pose(full(dict(smile=.55,browIn=1.1,browOut=.6,lidU=.58,squint=.2,gx=-.25,gy=-.30,jaw=.10,lipUp=.3,tear=.3))); put(b,tb,(1.02,2.4,1.02),-.30,.16,-.16); tab((-.15,-2.0,-3.0),-34); look((-.3,-14.5,.55),(.18,0,-.62),66,(.42,-.3))
    if k=='S1':   # over the tablet: the painting without his eyes
        g.root.location=(30,0,0); gb.location=(30,0,0); BL.hide_render=False; tab((0,-2.0,-2.2),-55); cam.location=(0,0,0); M=TB.matrix_basis; bpy.context.view_layer.update(); n=(M.to_3x3()@Vector((0,-1,0))); up=M.to_3x3()@Vector((0,0,1)); ce=Vector(TB.location); cam.location=ce+n*7.6-up*.12; zc=n; xc=up.cross(zc).normalized(); from mathutils import Matrix as MX
        cam.rotation_euler=MX((xc,up,zc)).transposed().to_euler(); C.lens=74; C.dof.focus_distance=7.6; C.dof.aperture_fstop=.5
    bpy.context.view_layer.update(); return [tuple(world_to_camera_view(sc,cam,TB.matrix_world@Vector(p)))[:2] for p in SC]

# ---------- animation (global time t in seconds, same clock as voice/timeline.json)
TL=json.load(open(HERE+'/voice/timeline.json')); WS={k:[w for w in TL['words'] if w['k']==k] for k in('t1','g1','g2','t2','g3')}; SG={s['k']:s for s in TL['segs']}
SHOT=dict(S2=(3.0,5.2),S5=(11.2,14.1),S6=(14.1,18.4))
glow.specular_factor=0; fill.data.specular_factor=0
def eyefix(p,bl):   # pull the ball behind the lid while it closes, so the cornea never pokes through
    k=1-.085*ss(.0,.22,bl)
    for eb in p.eyes: eb.scale=(k,k,k)
def talk(e,sp,t): o=env(sp,t+.02,'open'); wd=env(sp,t+.02,'wide'); e['jaw']+=o*.27; e['stretch']+=o*wd*.35; e['pucker']+=o*(1-wd)*.40; e['lipUp']+=o*.28; return e
def anim(t):
    k=[k for k,(a,z) in SHOT.items() if a<=t<z][0]; u=t-SHOT[k][0]; j=np.array([nz(t*.5,1),0,nz(t*.5,5)])*.014; hb=.016*np.sin(t*2.2)
    BL.hide_render=True; l2.energy=0; b.root.location=(30,0,0); tb.location=(30,0,0); tears(0)
    if k=='S2':
        a_=SG['g1']['s']; K=[(3.0,full(dict(smile=.30,browIn=.8,browOut=.2,lidU=.44,lidL=.5,squint=.25,gx=-.05,gy=-.34,pitch=.13,yaw=.02,roll=.03,tear=.25))),(a_-.02,full(dict(smile=.34,browIn=1.0,browOut=.3,lidU=.56,lidL=.5,squint=.2,gx=.28,gy=.08,pitch=.05,yaw=.10,roll=.05,tear=.35))),(4.55,full(dict(smile=.42,browIn=1.15,browOut=.25,lidU=.58,lidL=.5,squint=.32,gx=.28,gy=.10,pitch=.05,yaw=.10,roll=.07,tear=.45))),(5.0,full(dict(smile=.46,browIn=1.2,browOut=.2,lidU=.44,lidL=.5,squint=.35,gx=-.04,gy=-.30,pitch=.12,yaw=.03,roll=.05,tear=.5)))]
        e=talk(key_(K,t),'gran',t); e['blink']=blink(t,(3.18,4.62)); g.pose(e); eyefix(g,e['blink']); put(g,gb,(0,0,0),e['yaw']+.014*nz(t,4),e['pitch']+.012*nz(t,2),e['roll']+.012*nz(t,3)); tab((0,-2.1,-2.55+hb),-38); look(np.array((-.7,-12+.22*u,.35))+j,(.05,0,-.25),92,(.22,-.8))
    if k=='S5':
        a_=SG['g2']['s']; K=[(11.2,full(dict(smile=.18,browIn=1.0,browOut=.25,lidU=.60,lidL=.5,squint=.15,gx=-.03,gy=-.24,pitch=.13,yaw=.02,roll=.02,tear=.7,chin=.2))),(11.75,full(dict(smile=.28,browIn=1.5,browOut=.2,lidU=.62,lidL=.55,squint=.3,gx=-.03,gy=-.22,pitch=.12,yaw=.02,roll=.03,tear=1,chin=.75,press=.15))),(a_+.2,full(dict(smile=.45,browIn=1.5,browOut=.15,lidU=.54,lidL=.55,squint=.5,gx=-.03,gy=-.20,pitch=.12,yaw=.02,roll=.05,tear=1,chin=.4))),(13.3,full(dict(smile=.78,browIn=1.4,browOut=.2,lidU=.52,lidL=.55,squint=.68,gx=-.03,gy=-.20,pitch=.12,yaw=.02,roll=.07,tear=1,chin=.35,press=.08)))]
        e=talk(key_(K,t),'gran',t); 
        if t<12.2: e['chin']*=1+.3*np.sin(t*43)
        e['blink']=blink(t,(11.98,13.75)); g.pose(e); eyefix(g,e['blink']); tears(.02+.95*ss(12.02,13.6,t) if t>12.02 else 0); put(g,gb,(0,0,0),e['yaw']+.012*nz(t,4),e['pitch']+.012*nz(t,2),e['roll']+.012*nz(t,3)); tab((0,-2.1,-2.45+hb),-38); look(np.array((-.35,-10.9+.26*u,-.35))+j,(0,0,-.30),92,(.20,-.85))
    if k=='S6':
        a_=SG['g3']['s']; K=[(14.1,full(dict(smile=.55,browIn=1.0,browOut=.3,lidU=.50,squint=.45,gx=-.05,gy=-.30,yaw=.05,pitch=.10,roll=.02,tear=.8))),(a_-.35,full(dict(smile=.55,browIn=1.0,browOut=.4,lidU=.52,squint=.4,gx=.0,gy=-.25,yaw=.08,pitch=.08,roll=.02,tear=.8))),(a_,full(dict(smile=.60,browIn=.8,browOut=.6,lidU=.60,squint=.35,gx=.55,gy=.25,yaw=.34,pitch=-.05,roll=.08,tear=.7))),(17.4,full(dict(smile=.72,browIn=.9,browOut=.5,lidU=.56,squint=.5,gx=.52,gy=.22,yaw=.32,pitch=-.03,roll=.12,tear=.7))),(18.1,full(dict(smile=.80,browIn=1.0,browOut=.4,lidU=.42,squint=.65,gx=.1,gy=-.1,yaw=.18,pitch=.05,roll=.17,tear=.7)))]
        e=talk(key_(K,t),'gran',t); e['blink']=blink(t,(14.9,15.72,17.55)); g.pose(e); eyefix(g,e['blink']); put(g,gb,(-.42,0,-.55),e['yaw']+.014*nz(t,4),e['pitch']+.012*nz(t,2),e['roll']+.012*nz(t,3))
        K=[(14.1,full(dict(smile=.22,browIn=.7,browOut=.5,lidU=.62,gx=-.28,gy=-.46,yaw=-.22,pitch=.18,roll=-.08))),(a_-.2,full(dict(smile=.35,browIn=.9,browOut=.6,lidU=.60,gx=-.28,gy=-.44,yaw=-.24,pitch=.18,roll=-.10))),(a_+.3,full(dict(smile=.40,browIn=1.1,browOut=.7,lidU=.62,gx=-.40,gy=-.20,yaw=-.30,pitch=.13,roll=-.12,tear=.2))),(17.3,full(dict(smile=.62,browIn=1.2,browOut=.5,lidU=.55,squint=.3,gx=-.38,gy=-.24,yaw=-.32,pitch=.16,roll=-.17,tear=.5))),(18.2,full(dict(smile=.72,browIn=1.2,browOut=.4,lidU=.44,squint=.5,gx=-.3,gy=-.34,yaw=-.34,pitch=.18,roll=-.21,tear=.6)))]
        e=talk(key_(K,t),'boy',t); e['blink']=blink(t,(14.32,16.35,17.9)); dn=ss(16.9,18.1,t); b.pose(e); eyefix(b,e['blink']); put(b,tb,(1.02-.05*dn,2.4,1.02-.05*dn+.5*hb),e['yaw']+.016*nz(t,9),e['pitch']+.012*nz(t,7),e['roll']+.014*nz(t,8)); tab((-.15,-2.0,-3.0+hb),-34); look(np.array((-.3,-14.5+.16*u,.55))+j,(.18,0,-.62),66,(.42,-.3))
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); res=tuple(int(x) for x in a[1].split('x')); setup(res,int(a[2])); sc.render.resolution_percentage=100
    F_=[f for q in a[3].split(',') for f in (range(int(q.split('-')[0]),int(q.split('-')[1])+1,int(a[4]) if len(a)>4 else 1) if '-' in q else [int(q)])]
    for f in F_:
        if not any(a_<=f/FPS<z_ for a_,z_ in SHOT.values()): continue
        fn=os.path.abspath(f'{out}/f{f:04d}.png')
        if os.path.exists(fn): continue
        t_=time.time(); anim(f/FPS); sc.render.filepath=fn; bpy.ops.render.render(write_still=True); print('F',f,round(time.time()-t_,1),flush=True)
