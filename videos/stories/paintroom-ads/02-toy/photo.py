import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'kid.py')).read())
put(m,mb,(40,0,0)); wall=mat('w','#a9cfc4',.9); box((0,4.5,0),(30,.2,20),wall,None,0); rug=cloth('rug','#e9dcc6',KN,(16,16),.10); o=mesh('rug',[(-9,-6,0),(9,-6,0),(9,6,0),(-9,6,0)],[(0,1,2,3)],rug,None,smooth=False); L=o.data.uv_layers.new(name='UVMap'); L.data.foreach_set('uv',[0,0,1,0,1,1,0,1])
area((-4,-7,6),(0,0,1),420,3,(1,.94,.86)); area((6,-6,3),(0,0,1),150,5,(.85,.92,1)); area((3,3.5,6),(0,0,1.5),260,2,(1,.9,.75))
B=bunny(); B.rotation_euler=(0,0,.10); finish(16,(1440,1440)); look((.1,-13,2.5),(-.12,0,1.50),112,1.2,12.6); shoot('photo_raw.png')
IDS={'bw':(1,1,1),'bp':(1,0,0),'bc':(0,1,0),'eyeb':(0,0,1),'nz':(1,1,0),'thr':(0,0,0),'sc2':(0,1,1),'pt':(1,0,1)}
for q in D.materials:
    q.use_nodes=True; nt=q.node_tree; c=IDS.get(q.name.split('.')[0],(.0,.0,.0)); nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); u=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],u.inputs[0])
w.node_tree.nodes['Background'].inputs[1].default_value=0; C.dof.use_dof=False; sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'; sc.view_settings.exposure=0; shoot('ids.png')
