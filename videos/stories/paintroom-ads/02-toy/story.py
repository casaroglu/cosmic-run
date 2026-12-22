"""9:16 stills. blender -b -P story.py -- outdir WxH spp K1,K2,K3,K6"""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kid.py')).read()); from bpy_extras.object_utils import world_to_camera_view
def tex(name,fn,par,V,rough=.8,em=0):
    q=mat(name,(1,1,1),rough); nt=q.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(os.path.abspath(HERE+'/'+fn)); B_=nt.nodes['Principled BSDF']; nt.links.new(t.outputs[0],B_.inputs['Base Color'])
    o=mesh(name,V,[(0,1,2,3)],q,par,smooth=False); L=o.data.uv_layers.new(name='UVMap'); L.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); return o
quad=lambda w,h,y=0:[(-w/2,y,-h/2),(w/2,y,-h/2),(w/2,y,h/2),(-w/2,y,h/2)]
# room
yy,xx=np.mgrid[0:512,0:512]/512; dt=((np.minimum(xx%.5,.5-xx%.5)**2+np.minimum(yy%.5,.5-yy%.5)**2)<.0016)|((((xx+.25)%.5-.25)**2+((yy+.25)%.5-.25)**2)<0); wp=np.where(dt[...,None],np.array([.98,.93,.80]),np.array([.52,.74,.74])); wm=mat('wall','#8fc3cf',.9); nt=wm.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.42,.42,.42); mp.inputs['Rotation'].default_value=(math.pi/2,0,0); im=nt.nodes.new('ShaderNodeTexImage'); im.image=img('wp',wp); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],im.inputs[0]); nt.links.new(im.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
YW=6.0; box((0,YW,2),(40,.2,24),wm,None,0); wood=mat('wood','#d8a468',.5,bump=[(5,.25,.04)]); white=mat('white','#f4ecdc',.5)
TBL=box((0,-.2,-.12),(15,4.2,.24),wood,None,.07); FLO=box((0,0,-6.2),(40,30,.2),mat('fl','#b98552',.5),None,0)
SH=[box((-2.6,YW-.6,6.1),(3.6,1.0,.16),white,None,.03)]; 
for i,(c,h) in enumerate((('#e8663a',1.2),('#4fa3a5',1.4),('#ffd23f',1.05),('#7a5aa8',1.3),('#6fae5a',1.15))): SH.append(box((-2.9+.34*i,YW-.6,6.18+h/2),(.28,.8,h),mat('bk%d'%i,c,.6),None,.03))
CR=[]
for i,(c,x,y,a_) in enumerate((('#e0423c',1.5,-1.7,.5),('#4b8fd6',2.1,-1.4,-.3),('#f2c12e',.95,-1.95,1.2),('#6fae5a',2.6,-1.9,.2))): q=lathe((0,0,0),[(.001,.001,0),(.05,.05,.02),(.085,.085,.16),(.085,.085,.95),(.001,.001,.96)],mat('cy%d'%i,c,.55),None,20); q.location=(x,y,.09); q.rotation_euler=(math.pi/2,0,a_); CR.append(q)
area((-5,-7,8),(0,0,2),620,3,(1,.93,.82)); area((7,-7,3),(0,0,2),200,5,(.82,.92,1)); area((3.4,4.4,7),(0,1,2.5),430,2,(1,.86,.66)); area((0,-1,9),(0,6,3),260,4,(1,.95,.86))
TOYS=[bunny(),bear(),robot(),duck(),dino()]; BU,BE,RO,DU,DI=TOYS
# held things: paper or tablet, hands from the wedding ad (scaled for a child)
T_=open(os.path.expanduser('~/cizgi/paintroom-dede/anim.py')).read(); exec(T_[T_.index('def thand(p):'):T_.index('lo,hi,h=')])
TB=link(D.objects.new('tab',None)); TW,TH=1.80,2.55; HANDS=[]; ARM2=[]; ARM3=[]; nail=mat('nail','#f0b8a4',.3,Coat_Weight=.5)
lo,h=np.array((.45,-.35,-1.25)),.018; n_=((np.array((1.45,.42,.30))-lo)/h).astype(int)+1; gr=np.stack(np.meshgrid(*[np.arange(k) for k in n_],indexing='ij'),-1)*h+lo; G2=vdb.FloatGrid(); G2.background=1.0; G2.copyFromArray(np.clip(thand(gr.reshape(-1,3)).reshape(n_),-1,1).astype(np.float32)); HV,HQ=G2.convertToQuads(0.0); HV=HV*h+lo; HQ=HQ[:,::-1]
HC=np.tile(m.base*np.array([.98,.84,.80]),(len(HV),1))
for sd in(1,-1):
    HANDS.append(mesh('thand',HV*np.array([sd,1,1]),HQ if sd>0 else HQ[:,::-1],m.skin,TB,HC)); HANDS.append(mesh('n',SV*np.array([.055,.02,.06])+np.array([sd*.785,-.215,.135]),SF,nail,TB)); sl=mat('slv','#e0a02c',.85) if sd==1 else D.materials['slv']; ARM2.append(tube(spline([(sd*1.13,.10,-.92),(sd*1.32,.45,-1.34),(sd*1.34,1.1,-1.38),(sd*1.0,1.7,-.7)],40),np.linspace(.23,.34,40),sl,TB,20)); ARM3.append(tube(spline([(sd*1.15,.10,-1.02),(sd*1.30,.35,-1.7),(sd*1.55,.9,-2.6),(sd*1.6,1.4,-3.6)],40),np.linspace(.24,.40,40),sl,TB,20))
TAB=[box((0,0,0),(TW+.12,.07,TH+.12),mat('tabbody','#a9adb5',.38),TB,.034,seg=5)]; st=mat('tabscr',(.02,.02,.02),.3); SB=st.node_tree.nodes['Principled BSDF'].inputs; SB['Emission Color'].default_value=(1,.95,.88,1); SB['Emission Strength'].default_value=.9; SCQ=quad(TW,TH,-.040); TAB.append(mesh('tabs',SCQ,[(0,1,2,3)],st,TB,smooth=False)); BKT=cloth('duvet','#f2b8b0',KN,(14,14),.10); BL=mesh('blanket',[(-6,1.0,-6),(6,1.0,-6),(6,1.0,6),(-6,1.0,6)],[(0,1,2,3)],BKT,TB,smooth=False); L_=BL.data.uv_layers.new(name='UVMap'); L_.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); TAB.append(BL)
l2=D.lights.new('lap','AREA'); l2.size=3; l2.color=(1,.90,.78); lo2=link(D.objects.new('lap',l2),TB); lo2.location=(-3.5,-5,4); lo2.rotation_euler=(Vector((0,0,0))-Vector((-3.5,-5,4))).to_track_quat('-Z','Y').to_euler()
PAP=[tex('pot','potato.png',TB,quad(1.8,2.55,-.02))]; q=PAP[0].modifiers.new('t','SOLIDIFY'); q.thickness=.02
# wall pictures
def pinned(name,fn,x,z,s,rot,tape='#ffd23f'):
    o=link(D.objects.new(name,None)); o.location=(x,YW-.16,z); o.rotation_euler=(0,rot,0); tex(name,fn,o,quad(s,s)); box((0,.03,0),(s+.10,.03,s+.10),white,o,.01); box((0,-.03,s/2),(.55,.02,.20),mat('tape',tape,.6),o,.005,rot=(0,.08,0)); return o
ART=pinned('art','rec/art_sq.png',-1.05,5.75,3.3,-.035); POT=pinned('pots','potato_sq.png',2.10,6.75,1.55,.09,'#e8663a')
finish(12,(1080,1920))
def vis(L,on): 
    for o in L: o.hide_render=not on
def shot(k):
    vis(TAB,k=='K3'); vis(PAP,k=='K2'); vis(HANDS,k in('K2','K3')); vis(ARM2,k=='K2'); vis(ARM3,k=='K3'); l2.energy=420 if k=='K3' else 0; vis(CR,k in('K1',)); 
    for o in TOYS: o.location=(60,0,0)
    for r in(ART,POT): vis(r.children,k=='K6')
    vis(SH,k!='K6'); vis([TBL],k!='K3')
    if k=='K1':   # "Don't. Move."
        BU.location=(-.62,-.9,0); BU.rotation_euler=(0,0,.10); m.pose(full(dict(browIn=-.25,browOut=.35,furrow=.55,lidU=.50,lidL=.56,squint=.55,smile=.1,press=.25,gx=-.34,gy=-.30))); put(m,mb,(1.02,1.9,3.35),-.22,.16,.12); look((.1,-17,3.2),(.16,0,2.62),84,1.1,16.6)
    if k=='K2':   # "It's Bunny."
        BU.location=(-1.62,.75,0); BU.rotation_euler=(0,0,.30); m.pose(full(dict(smile=.95,browOut=.75,browIn=.35,lidU=.72,jaw=.22,lipUp=.5,gx=.0,gy=.0))); put(m,mb,(.42,1.6,4.05),-.02,-.02,-.10); TB.location=(.50,-.10,1.66); TB.rotation_euler=(math.radians(-4),math.radians(5),0); look((0,-17,2.9),(.06,0,2.92),76,.9,16.4)
    if k=='K3':   # tablet plate
        put(m,mb,(60,0,0)); TB.location=(0,0,0); TB.rotation_euler=(0,0,0); look((0,-7.6,-.12),(0,0,-.12),74,.6,7.6)
    if k=='K6':   # "Next!"
        for o,x,y,r in((BU,-1.95,.35,.40),(BE,-.80,-1.25,.12),(RO,.62,-.45,-.12),(DU,1.72,-.60,-.35),(DI,2.62,-.05,-.45)): o.location=(x,y,0); o.rotation_euler=(0,0,r)
        m.pose(full(dict(smile=.95,browOut=.9,browIn=.3,lidU=.66,jaw=.42,lipUp=.4,squint=.15,gx=-.10,gy=-.34))); put(m,mb,(1.05,2.4,3.35),-.12,.12,.10); look((.2,-20,4.2),(.25,0,3.72),64,1.5,20.0)
    bpy.context.view_layer.update(); return [tuple(world_to_camera_view(sc,cam,TB.matrix_world@Vector(p)))[:2] for p in SCQ]
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; os.makedirs(a[0],exist_ok=True); sc.render.resolution_x,sc.render.resolution_y=[int(x) for x in a[1].split('x')]; sc.eevee.taa_render_samples=int(a[2])
    for k in a[3].split(','):
        Q=shot(k); shoot(f'{a[0]}/{k}.png')
        if k=='K3': json.dump(Q,open(f'{a[0]}/K3.json','w')); SB['Emission Color'].default_value=(0,1,0,1); SB['Emission Strength'].default_value=6; shoot(f'{a[0]}/K3_mask.png'); SB['Emission Color'].default_value=(1,.95,.88,1); SB['Emission Strength'].default_value=.9
