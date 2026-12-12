"""SAFE MODE ep03 cold open sample: a match flares in a black warehouse; outside, hundreds of white drones turn toward it.
run: blender -b -P ep03_coldopen.py -- <out_dir> [still_frame]"""
import bpy, math, random, sys, os
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = args[0] if args else "/tmp/safe_mode_sample"
STILL = int(args[1]) if len(args) > 1 else None
FPS, SECS = 30, 4.0
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try: sc.render.engine = eng; break
    except TypeError: pass
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, int(FPS * SECS)
ee = sc.eevee
for attr, val in (("taa_render_samples", 48), ("use_volumetric_shadows", True), ("volumetric_tile_size", "4"),
                  ("volumetric_samples", 96), ("use_shadows", True)):
    if hasattr(ee, attr):
        try: setattr(ee, attr, val)
        except Exception: pass
sc.view_settings.view_transform = "AgX"
try: sc.view_settings.look = "AgX - Punchy"
except Exception: pass

def T(sec): return 1 + sec * FPS

def mat(name, base=(1, 1, 1, 1), rough=0.4, emit=None, strength=0.0, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = base
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = emit
        b.inputs["Emission Strength"].default_value = strength
    return m

# world: almost black, cool
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.004, 0.005, 0.008, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 1.0

M_WALL = mat("wall", (0.015, 0.015, 0.017, 1), 0.9)
M_DRONE = mat("drone", (0.92, 0.93, 0.95, 1), 0.25)
M_RING = mat("ring", (0.05, 0.05, 0.06, 1), 0.3, metal=0.6)
M_EYE = mat("eye", (0.8, 0.9, 1, 1), 0.2, emit=(0.75, 0.88, 1.0, 1), strength=14.0)
M_STICK = mat("stick", (0.55, 0.4, 0.25, 1), 0.7)
M_HEAD = mat("head", (0.35, 0.03, 0.02, 1), 0.6)
M_BOX = mat("box", (0.12, 0.1, 0.08, 1), 0.8)
M_FLAME = mat("flame", (1, 0.5, 0.1, 1), 0.5, emit=(1.0, 0.42, 0.08, 1), strength=60.0)
M_FLOOR = mat("floor", (0.02, 0.02, 0.022, 1), 0.55)

# ---- warehouse: back wall with a big gridded window at y=0
def box(name, loc, size, m):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); o.data.materials.append(m); return o
WX0, WX1, WZ0, WZ1 = -3.6, 3.6, 1.0, 7.5
box("wall_l", (-7.6, 0, 5), (8, 0.3, 10), M_WALL); box("wall_r", (7.6, 0, 5), (8, 0.3, 10), M_WALL)
box("wall_b", (0, 0, WZ0 / 2), (7.2, 0.3, WZ0), M_WALL); box("wall_t", (0, 0, (WZ1 + 10) / 2), (7.2, 0.3, 10 - WZ1), M_WALL)
for i in range(1, 6):   # vertical mullions
    box(f"mv{i}", (WX0 + i * (WX1 - WX0) / 6, 0, (WZ0 + WZ1) / 2), (0.09, 0.25, WZ1 - WZ0), M_WALL)
for j in range(1, 7):   # horizontal mullions
    box(f"mh{j}", (0, 0, WZ0 + j * (WZ1 - WZ0) / 7), (WX1 - WX0, 0.25, 0.07), M_WALL)
box("floor", (0, -6, -0.05), (20, 12, 0.1), M_FLOOR)
box("ceiling", (0, -6, 10), (20, 12, 0.1), M_WALL)
box("side_l", (-5, -6, 5), (0.1, 12, 10), M_WALL); box("side_r", (5, -6, 5), (0.1, 12, 10), M_WALL)
# a few crates as silhouettes
for x, y, s in ((-2.8, -2.0, 1.1), (2.6, -1.6, 1.4), (-1.6, -3.5, 0.8)):
    box("crate", (x, y, s / 2), (s, s, s), M_WALL)

# ---- outside: fog volume + moon backlight
bpy.ops.mesh.primitive_cube_add(location=(0, 45, 8)); fog = bpy.context.object; fog.scale = (60, 44, 14)
fm = bpy.data.materials.new("fog"); fm.use_nodes = True; nt = fm.node_tree
nt.nodes.remove(nt.nodes["Principled BSDF"])
pv = nt.nodes.new("ShaderNodeVolumePrincipled"); pv.inputs["Density"].default_value = 0.018
pv.inputs["Color"].default_value = (0.75, 0.82, 0.95, 1)
nt.links.new(pv.outputs[0], nt.nodes["Material Output"].inputs["Volume"]); fog.data.materials.append(fm)
bpy.ops.object.light_add(type="SUN", location=(0, 80, 30)); moon = bpy.context.object
moon.data.energy = 3.2; moon.data.color = (0.7, 0.8, 1.0); moon.data.angle = math.radians(2)
moon.rotation_euler = (math.radians(-70), 0, math.radians(180))   # shining back toward the warehouse
bpy.ops.object.light_add(type="AREA", location=(0, 30, 25)); sky = bpy.context.object
sky.data.energy = 9000; sky.data.size = 60; sky.data.color = (0.65, 0.75, 1.0)
sky.rotation_euler = (math.radians(180), 0, 0)

bpy.ops.object.light_add(type="AREA", location=(0, 4, 6)); fill = bpy.context.object
fill.data.energy = 6000; fill.data.size = 30; fill.data.color = (0.85, 0.9, 1.0)
fill.rotation_euler = (math.radians(-90), 0, 0)

# ---- drone master mesh: flattened white sphere + dark ring + eye on local +Y
def drone_master():
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.5); body = bpy.context.object
    body.scale = (1, 1, 0.78); body.data.materials.append(M_DRONE)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.53, minor_radius=0.035); ring = bpy.context.object
    ring.data.materials.append(M_RING)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.17, location=(0, 0.46, 0.04)); eye = bpy.context.object
    eye.scale = (1, 0.4, 1); eye.data.materials.append(M_EYE)
    for o in (body, ring, eye): o.select_set(True)
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.ops.object.join(); m = bpy.context.object; m.name = "drone_master"
    return m
master = drone_master(); master.location = (0, -100, -100)

MATCH = Vector((0.12, -3.75, 1.25))
drones = []
for _ in range(650):
    x = random.uniform(-34, 34); y = random.uniform(7, 70); z = random.uniform(1.5, 16)
    if abs(x) < 3 and y < 10: continue
    o = master.copy(); o.data = master.data; sc.collection.objects.link(o)
    s = random.uniform(0.9, 1.25); o.scale = (s, s, s); o.location = (x, y, z)
    face_away = math.atan2(0, 1)   # eye on +Y = looking out to sea, away from the warehouse
    o.rotation_euler = (0, 0, face_away + random.uniform(-0.25, 0.25))
    drones.append(o)

for o in drones:   # turn toward the flame in a wave that spreads from the window outward
    d = (o.location - MATCH).length
    t0 = 1.55 + (d - 9) * 0.011 + random.uniform(0, 0.08)
    to = MATCH - o.location
    yaw = math.atan2(-to.x, to.y)            # eye (+Y) points at the match
    pitch = math.atan2(to.z, math.hypot(to.x, to.y)) * 0.6
    o.keyframe_insert("rotation_euler", frame=T(t0))
    start = o.rotation_euler.copy()
    while yaw - start.z > math.pi: yaw -= 2 * math.pi
    while yaw - start.z < -math.pi: yaw += 2 * math.pi
    o.rotation_euler = (pitch, 0, yaw); o.keyframe_insert("rotation_euler", frame=T(t0 + 0.38))
    # idle hover bob
    z0 = o.location.z; ph = random.uniform(0, 6.28)
    for k in range(0, 5):
        o.location.z = z0 + 0.12 * math.sin(ph + k * 1.6); o.keyframe_insert("location", index=2, frame=T(k))

# ---- the match: a long match enters from below frame (hand off-screen), strikes, flares, lifts
def emit_mat(name, col, strength, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = col; e.inputs[1].default_value = strength
    out = nt.nodes["Material Output"]
    if alpha < 1.0:
        tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
        mx.inputs[0].default_value = alpha
        nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
        for a, v in (("surface_render_method", "BLENDED"), ("blend_method", "BLEND")):
            try: setattr(m, a, v)
            except Exception: pass
    else:
        nt.links.new(e.outputs[0], out.inputs[0])
    return m
L_STICK = 0.11
bpy.ops.mesh.primitive_cylinder_add(radius=0.0032, depth=L_STICK, location=(0, 0, -L_STICK / 2)); stick = bpy.context.object
stick.data.materials.append(M_STICK)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0058, location=(0, 0, 0.002)); head = bpy.context.object
head.scale = (1, 1, 1.5); head.data.materials.append(M_HEAD)
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=(0, 0, 0.02)); flame = bpy.context.object
flame.scale = (0.0085, 0.0085, 0.021); flame.data.materials.append(emit_mat("flame_core", (1.0, 0.6, 0.2, 1), 9))
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=(0, 0, 0.024)); halo = bpy.context.object
halo.scale = (0.014, 0.014, 0.034); halo.data.materials.append(emit_mat("flame_outer", (1.0, 0.26, 0.03, 1), 3.5, alpha=0.6))
bpy.ops.object.empty_add(location=(0, 0, 0)); fgrp = bpy.context.object; fgrp.name = "flame_grp"
for o in (flame, halo): o.parent = fgrp
bpy.ops.object.empty_add(location=(0, 0, 0)); rig = bpy.context.object; rig.name = "match_rig"
for o in (stick, head, fgrp): o.parent = rig
path = [(0.0, (0.02, -3.75, 1.16), (0, math.radians(-62), 0)),
        (0.45, (0.045, -3.75, 1.165), (0, math.radians(-62), 0)),
        (0.70, (0.165, -3.75, 1.18), (0, math.radians(-55), 0)),     # the strike
        (1.25, (0.12, -3.75, 1.23), (math.radians(-4), math.radians(-6), 0))]
for t, p, r in path:
    rig.location = p; rig.rotation_euler = r
    rig.keyframe_insert("location", frame=T(t)); rig.keyframe_insert("rotation_euler", frame=T(t))
fgrp.scale = (0.001,) * 3; fgrp.keyframe_insert("scale", frame=T(0.66))
fgrp.scale = (1.45, 1.45, 1.35); fgrp.keyframe_insert("scale", frame=T(0.74))      # the flare
fgrp.scale = (1.0, 1.0, 1.0); fgrp.keyframe_insert("scale", frame=T(1.15))
for k in range(int(T(1.15)), int(T(SECS)) + 1, 2):                              # flicker
    f = 1.0 + random.uniform(-0.1, 0.1); fgrp.scale = (f, f, f * random.uniform(0.95, 1.15)); fgrp.keyframe_insert("scale", frame=k)
M_SPARK = emit_mat("spark", (1.0, 0.6, 0.2, 1), 40)
for i in range(14):   # sparks off the strike
    bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=4, radius=0.0015, location=(0.13, -3.75, 1.175)); sp = bpy.context.object
    sp.data.materials.append(M_SPARK)
    sp.scale = (0.001,) * 3; sp.keyframe_insert("scale", frame=T(0.64))
    sp.scale = (1, 1, 1); sp.keyframe_insert("scale", frame=T(0.67)); sp.keyframe_insert("location", frame=T(0.67))
    sp.location = (0.13 + random.uniform(0.02, 0.12), -3.75 + random.uniform(-0.05, 0.05), 1.17 + random.uniform(-0.05, 0.08))
    sp.keyframe_insert("location", frame=T(0.67 + random.uniform(0.12, 0.25)))
    sp.scale = (0.001,) * 3; sp.keyframe_insert("scale", frame=T(0.67 + random.uniform(0.12, 0.25)))

bpy.ops.object.light_add(type="POINT", location=(0, 0, 0.03)); fl = bpy.context.object; fl.parent = rig
fl.data.color = (1.0, 0.55, 0.2); fl.data.shadow_soft_size = 0.01
fl.data.energy = 0; fl.data.keyframe_insert("energy", frame=T(0.66))
fl.data.energy = 30; fl.data.keyframe_insert("energy", frame=T(0.74))
for k in range(int(T(1.0)), int(T(SECS)) + 1, 2):
    fl.data.energy = 14 + random.uniform(-3, 3); fl.data.keyframe_insert("energy", frame=k)
# a crate edge in the near dark, catching the warm light
box("near_crate", (-0.25, -3.55, 0.75), (0.5, 0.4, 0.4), M_WALL)

# ---- camera: low, close on the match, racks focus out to the drones as they turn
bpy.ops.object.camera_add(location=(0.12, -4.36, 1.30)); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 35; cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24
cam.rotation_euler = (math.radians(92), 0, 0)
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.0
cam.data.dof.focus_distance = 0.62; cam.data.dof.keyframe_insert("focus_distance", frame=T(1.3))
cam.data.dof.focus_distance = 20.0; cam.data.dof.keyframe_insert("focus_distance", frame=T(2.0))
cam.keyframe_insert("location", frame=T(0)); cam.location = (0.12, -4.46, 1.31); cam.keyframe_insert("location", frame=T(SECS))

os.makedirs(OUT, exist_ok=True)
sc.render.image_settings.file_format = "PNG"
if STILL:
    sc.frame_set(STILL); sc.render.filepath = os.path.join(OUT, f"still_{STILL:03d}.png")
    bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, "f_")
    bpy.ops.render.render(animation=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "ep03_coldopen.blend"))
print("DONE")
