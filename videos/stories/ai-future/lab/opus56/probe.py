import sys,os; sys.argv=['x','--']; sys.path.insert(0,os.path.expanduser('~/cizgi/opus56-lab'))
exec(open(os.path.expanduser('~/cizgi/opus56-lab/scene.py')).read().split("if __name__=='__main__':")[0])
def T(tag,f):
    act(f/FPS); camera(f/FPS); sc.render.filepath=os.path.expanduser(f'~/cizgi/opus56-lab/speed/p_{tag}_{f}.png'); t=time.time(); bpy.ops.render.render(write_still=True); print('P',ENG,tag,f,round(time.time()-t,1),flush=True)
def sss(v):
    for m in D.materials:
        if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes: m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value*=v
if ENG=='CYCLES':
    setup((1280,720),16); T('warm',48); T('720_16',49); sc.cycles.samples=8; T('720_8',49); setup((320,180),1); T('min',49)
    setup((1280,720),8); sc.cycles.max_bounces=3; sc.cycles.diffuse_bounces=1; T('720_8_b3',49); sss(0); T('720_8_b3_nosss',49)
else:
    setup((1280,720),16); T('warm',48); T('720_16',49); sc.eevee.use_raytracing=False; T('720_16_nort',49); sc.eevee.taa_render_samples=8; T('720_8_nort',49); setup((320,180),1); sc.eevee.use_raytracing=False; T('min',49); setup((1920,1080),16); sc.eevee.use_raytracing=False; T('1080_16_nort',49)
