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
    if n_.type=='MIX_SHADER' and not n_.inputs[0].is_linked: n_.inputs[0].default_value=.42
    if n_.type=='MATH': n_.inputs[1].default_value=.9; n_.inputs[2].default_value=.22
drop.data.materials[0]=wd; trail.data.materials[0]=wd
def tears(q):
    H=np.zeros(len(g.head.data.vertices)*3,np.float32); g.head.data.vertices.foreach_get('co',H); H=H.reshape(-1,3); PT=np.array([H[i] for i in idx])+np.array([0,.007,0]); PT[1:-1]=(PT[:-2]+PT[1:-1]*2+PT[2:])/4; on=q>0
    c=np.stack([np.interp(q*23,np.arange(24),PT[:,i]) for i in range(3)]); setv(drop,(SV*np.array([.052,.036,.078])*(1-.2*(SV[:,2:]>0)*SV[:,2:]) if on else SV*1e-4)+c); m=np.minimum(np.arange(24),q*23); P2=np.stack([np.interp(m,np.arange(24),PT[:,i]) for i in range(3)],-1)+np.arange(24)[:,None]*1e-5; setv(trail,g._tube(P2,(.018+.006*np.linspace(0,1,24))*np.clip(np.arange(24)/5,.15,1) if on else 1e-5,8)[0])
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
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; os.makedirs(out,exist_ok=True); res=tuple(int(x) for x in a[1].split('x')); setup(res,int(a[2])); sc.render.resolution_percentage=100
if len(sys.argv)>1:
    for k in a[3].split(','):
        Q=shot(k); json.dump(Q,open(f'{out}/{k}.json','w')); sc.render.filepath=os.path.abspath(f'{out}/{k}.png'); bpy.ops.render.render(write_still=True); print('OK',k,Q,flush=True)
        if k=='S1':
            B_=st.node_tree.nodes['Principled BSDF'].inputs; B_['Emission Color'].default_value=(0,1,0,1); B_['Emission Strength'].default_value=6; glow.energy=0; sc.render.filepath=os.path.abspath(f'{out}/S1_mask.png'); bpy.ops.render.render(write_still=True); B_['Emission Color'].default_value=(1,.93,.82,1); B_['Emission Strength'].default_value=.9; glow.energy=26
