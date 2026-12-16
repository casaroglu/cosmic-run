"""Blender: real-terrain flyover from a heightmap (.npy, metres) + albedo.png.
blender -b -P terrain_fly.py -- DEMDIR OUTDIR --frames 240 --path "x0,y0,z0;x1,y1,z1" --look "x0,y0;x1,y1" [--test]
Coordinates in DEM pixels (col,row), altitude z in metres. Units: 1 BU = 100 m."""
import bpy, sys, numpy as np, math, os
argv=sys.argv[sys.argv.index('--')+1:]
dem, out = argv[0], argv[1]
def opt(k,d): return argv[argv.index(k)+1] if k in argv else d
frames=int(opt('--frames','240')); test='--test' in argv; step=int(opt('--step','2'))
path=[tuple(map(float,p.split(','))) for p in opt('--path','300,1100,900;900,640,500').split(';')]
look=[tuple(map(float,p.split(','))) for p in opt('--look','700,700;1000,560').split(';')]
sun_el=float(opt('--sun','8')); sun_az=float(opt('--az','315'))
H=np.load(os.path.join(dem,'H_render.npy'))[::step,::step]; h,w=H.shape
PX=0.199*step
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
# mesh
xs=(np.arange(w)-w/2)*PX; ys=-(np.arange(h)-h/2)*PX
X,Y=np.meshgrid(xs,ys); Z=H/100.0
verts=np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32)
idx=np.arange(h*w).reshape(h,w)
q=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('terrain'); me.vertices.add(len(verts)); me.vertices.foreach_set('co',verts.ravel())
me.loops.add(q.size); me.loops.foreach_set('vertex_index',q.ravel().astype(np.int32))
me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',(np.arange(len(q))*4).astype(np.int32)); me.polygons.foreach_set('loop_total',np.full(len(q),4,np.int32))
uv=np.stack([(X-xs[0])/(xs[-1]-xs[0]),(Y-ys[-1])/(ys[0]-ys[-1])],-1).reshape(-1,2)
me.update(); ul=me.uv_layers.new(); ul.data.foreach_set('uv',uv[q.ravel()].ravel().astype(np.float32))
me.polygons.foreach_set('use_smooth',np.ones(len(q),bool))
ob=bpy.data.objects.new('terrain',me); sc.collection.objects.link(ob)
mat=bpy.data.materials.new('t'); mat.use_nodes=True; nt=mat.node_tree; bs=nt.nodes['Principled BSDF']
tex=nt.nodes.new('ShaderNodeTexImage'); tex.image=bpy.data.images.load(os.path.join(dem,'albedo.png'))
nt.links.new(tex.outputs['Color'],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=0.95
ob.data.materials.append(mat)
# water
bpy.ops.mesh.primitive_plane_add(size=1); wp=bpy.context.object; wp.scale=(w*PX,h*PX,1); wp.location.z=-0.005
wm=bpy.data.materials.new('w'); wm.use_nodes=True; b=wm.node_tree.nodes['Principled BSDF']
b.inputs['Base Color'].default_value=(0.02,0.05,0.07,1); b.inputs['Roughness'].default_value=0.12
wp.data.materials.append(wm)
# sun + sky
sd=bpy.data.lights.new('sun','SUN'); sd.energy=6.0; sd.color=(1.0,0.78,0.55); sd.angle=math.radians(1.5)
so=bpy.data.objects.new('sun',sd); sc.collection.objects.link(so)
so.rotation_euler=(math.radians(90-sun_el),0,math.radians(sun_az-90))
wo=bpy.data.worlds.new('w'); sc.world=wo; wo.use_nodes=True
sky=wo.node_tree.nodes.new('ShaderNodeTexSky')
try: sky.sky_type='MULTIPLE_SCATTERING'
except: 
    try: sky.sky_type='NISHITA'
    except: pass
try: sky.sun_elevation=math.radians(sun_el); sky.sun_rotation=math.radians(sun_az)
except: pass
wo.node_tree.links.new(sky.outputs[0],wo.node_tree.nodes['Background'].inputs[0])
wo.node_tree.nodes['Background'].inputs[1].default_value=0.22
# camera
cd=bpy.data.cameras.new('cam'); cd.lens=24; cd.clip_end=2000; cam=bpy.data.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam
tg=bpy.data.objects.new('tgt',None); sc.collection.objects.link(tg)
c=cam.constraints.new('TRACK_TO'); c.target=tg; c.track_axis='TRACK_NEGATIVE_Z'; c.up_axis='UP_Y'
def P(px,py,z): return ((px/step - w/2)*PX, -(py/step - h/2)*PX, z/100.0)
def ease(t): return t*t*(3-2*t)
sc.frame_start=1; sc.frame_end=frames
for f in range(1,frames+1):
    t=ease((f-1)/max(1,frames-1))
    seg=t*(len(path)-1); i=min(int(seg),len(path)-2); u=seg-i
    p=[path[i][k]*(1-u)+path[i+1][k]*u for k in range(3)]
    l=[look[0][k]*(1-t)+look[1][k]*t for k in range(2)]
    cam.location=P(*p); cam.keyframe_insert('location',frame=f)
    tg.location=P(l[0],l[1],0); tg.keyframe_insert('location',frame=f)
r=sc.render
try: r.engine='BLENDER_EEVEE_NEXT'
except: r.engine='BLENDER_EEVEE'
r.resolution_x,r.resolution_y=(960,540) if test else (1920,1080); r.fps=30
try: sc.eevee.taa_render_samples=16
except: pass
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast' if 'AgX - Medium High Contrast' in [x for x in []] else 'None'
# mist via compositor-free trick: world fog through volume is slow; keep clean
r.image_settings.file_format='JPEG'; r.image_settings.quality=92
r.filepath=os.path.join(out,'f_')
if test:
    for f in (1,frames//2,frames):
        sc.frame_set(f); r.filepath=os.path.join(out,f'test_{f:03d}.jpg'); bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
