import sys,os; sys.argv=['x','--']; sys.path.insert(0,os.path.expanduser('~/cizgi/opus56-lab'))
exec(open(os.path.expanduser('~/cizgi/opus56-lab/scene.py')).read().split("if __name__=='__main__':")[0])
def T(tag,f):
    act(f/FPS); camera(f/FPS); sc.render.filepath=os.path.expanduser(f'~/cizgi/opus56-lab/speed/p_{tag}_{f}.png'); t=time.time(); bpy.ops.render.render(write_still=True); print('P',ENG,tag,f,round(time.time()-t,1),flush=True)
def sss(v):
    for m in D.materials:
        if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes: m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value*=v

R=(1920,1080); setup(R,16); sc.eevee.use_raytracing=False; T('warm',49); T('ref16',110); sc.eevee.taa_render_samples=8; T('s8',110); C.dof.use_dof=False; T('s8_nodof',110); C.dof.use_dof=True
sc.eevee.use_shadows=False; T('s8_noshadow',110); sc.eevee.use_shadows=True
for n in('wash','bulb','scr','tkey','hall'): D.objects[n].data.use_shadow=False
T('s8_fewshadow',110); T('s8_fewshadow',150); sss(0); T('s8_fewshadow_nosss',110)
