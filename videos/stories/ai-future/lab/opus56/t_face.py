import sys,os; sys.path.insert(0,os.path.expanduser('~/cizgi/opus56-lab'))
import bpy,time; bpy.ops.wm.read_factory_settings(use_empty=True)
from people import *; from cast import *; from hair import *
def rig(sp,res,cam=(0,-9.5,0),look=(0,0,-.1),lens=85):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=(d.type=='METAL')
    sc.cycles.device='GPU'; sc.cycles.samples=sp; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'; sc.render.resolution_x,sc.render.resolution_y=res; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
    w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.12,.17,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
    for n,l,e,sz,c in (('key',(-4,-5,4),420,2.2,(1,.86,.70)),('fill',(5,-5,1),90,4,(.7,.8,1)),('rim',(3.5,4,4),420,1.5,(1,.75,.5))):
        L=D.lights.new(n,'AREA'); L.energy=e; L.size=sz; L.color=c; o=link(D.objects.new(n,L)); o.location=l; o.rotation_euler=(Vector((0,0,0))-Vector(l)).to_track_quat('-Z','Y').to_euler()
    C=D.cameras.new('c'); C.lens=lens; o=link(D.objects.new('c',C)); o.location=cam; o.rotation_euler=(Vector(look)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); sc.camera=o; return o
if __name__=='__main__':
    t=time.time(); a=sys.argv[sys.argv.index('--')+1:]; who=a[0]; ex=a[1].split(','); p=make(who); hair_grandma(p) if who=='grandma' else hair_tommy(p); print('built',time.time()-t,flush=True)
    cam=rig(32,(620,720),lens=95); out='/private/tmp/claude-501/s/357615091457/scratchpad/o56/'
    for x in ex:
        t=time.time(); p.pose(EXPR[x]); p.root.rotation_euler=(0,0,math.radians(float(a[2]) if len(a)>2 else 0)); bpy.context.scene.render.filepath=out+f'{who}_{x}.png'; bpy.ops.render.render(write_still=True); print(x,time.time()-t,flush=True)
