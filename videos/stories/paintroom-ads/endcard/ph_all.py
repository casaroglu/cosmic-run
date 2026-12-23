import os,sys; HERE_=os.path.expanduser('~/cizgi/paintroom-toy'); s=open(HERE_+'/story.py').read().split("if __name__=='__main__':")[0].replace("os.path.join(os.path.dirname(os.path.abspath(__file__)),'kid.py')","'%s/kid.py'"%HERE_); __file__=HERE_+'/story.py'; exec(s)
OUT=os.path.expanduser('~/cizgi/paintroom-end/ph/'); sc.render.resolution_x=sc.render.resolution_y=1440; sc.eevee.taa_render_samples=16
which=sys.argv[sys.argv.index('--')+1].split(',')
CRT=box((0,.75,.80),(4.3,1.5,1.6),mat('crt','#d9a45c',.6),None,.05); CR2=[CRT]+[box((0,-.02,z),(4.3,.03,.05),mat('crl','#8a5a30',.7),None,0) for z in(.55,1.08)]
def base():
    vis(CR2,False)
    shot('K1'); vis(CR,False); vis(SH,False); put(m,mb,(60,0,0)); [setattr(o,'location',(60,0,0)) for o in TOYS]
def scene(k):
    base()
    if k in('bear','robot','dino'):
        o=dict(bear=BE,robot=RO,dino=DI)[k]; o.location=(0,0,0); o.rotation_euler=(0,0,dict(bear=.14,robot=.22,dino=-.62)[k]); look((.1,-14,2.6),(dict(dino=.12).get(k,0),0,1.17),dict(bear=108,robot=104,dino=104)[k],1.6)
    if k=='all':
        vis(CR2,True)
        for o,x,y,z,r in((BU,-1.25,.65,1.60,.18),(RO,.22,.75,1.60,-.10),(DI,1.42,.65,1.60,-.35),(BE,-.95,-1.05,0,.16),(DU,1.05,-1.15,0,-.45)): o.location=(x,y,z); o.rotation_euler=(0,0,r)
        look((.1,-18,3.6),(.02,0,2.2),80,2.2,17.8)
    if k=='mia':
        m.pose(full(dict(smile=1.0,browOut=.55,browIn=.45,lidU=.80,lidL=.56,jaw=.20,gx=0,gy=0))); put(m,mb,(0,1.0,3.3),.05,.0,.05); look((0,-14,3.5),(0,0,2.95),84,1.4)
    if k=='miabunny':
        BU.location=(-1.02,-.35,0); BU.rotation_euler=(0,0,.22); m.pose(full(dict(smile=1.05,browOut=.60,browIn=.45,lidU=.80,lidL=.58,jaw=.26,gx=0,gy=.0))); put(m,mb,(.62,1.2,3.15),-.06,.02,.12); look((0,-15,3.1),(-.05,0,2.28),82,1.2)
    bpy.context.view_layer.update()
for k in which: scene(k); shoot(OUT+k+'.png')
ID=[k for k in which if k!='miabunny']
if ID:
    names=[]
    for i,q in enumerate(D.materials):
        q.use_nodes=True; nt=q.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); j=i+1; c=[(j%6)*51/255,(j//6%6)*51/255,(j//36%6)*51/255]; e.inputs[0].default_value=(*c,1); u=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],u.inputs[0]); names.append(q.name); q.surface_render_method='DITHERED'
        if q.name.startswith('lens') or q.name.endswith('_wet'): nt.nodes.remove(e); t=nt.nodes.new('ShaderNodeBsdfTransparent'); nt.links.new(t.outputs[0],u.inputs[0])
    json.dump(names,open(OUT+'names2.json','w')); w.node_tree.nodes['Background'].inputs[1].default_value=0; C.dof.use_dof=False; sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'; sc.view_settings.exposure=0; sc.eevee.taa_render_samples=1; sc.render.filter_size=.01
    for k in ID: scene(k); shoot(OUT+k+'_id.png')
