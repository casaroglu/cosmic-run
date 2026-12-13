# Pixar-style test: British soldier "Tommy" behind the parapet, Christmas Eve 1914.
# Run: blender -b -P tommy.py -- --shot A|B --out DIR [--still FRAME] [--res 0.5]
import bpy, bmesh, math, sys, json, random, os
from mathutils import Vector, Euler

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default
SHOT = arg("--shot", "A")
OUT = arg("--out", "/tmp/tommy")
STILL = arg("--still")
RES = float(arg("--res", "1.0"))
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
random.seed(7)

# ---------------------------------------------------------------- reset
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS

def mat(name, color, rough=0.5, sss=0.0, sss_rad=(1, 0.4, 0.25), metal=0.0, emit=None, estr=0.0, coat=0.0, alpha=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = sss_rad
        b.inputs["Subsurface Scale"].default_value = 0.03
    if coat:
        b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = estr
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
    return m

def noise_bump(m, scale=40.0, strength=0.25, color_mix=None):
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale
    nz.inputs["Detail"].default_value = 6
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength
    bp.inputs["Distance"].default_value = 0.02
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    if color_mix:
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
        mx.inputs["A"].default_value = (*color_mix[0], 1); mx.inputs["B"].default_value = (*color_mix[1], 1)
        nt.links.new(nz.outputs["Fac"], mx.inputs["Factor"])
        nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
    return m

def snow_top(m, snow=(0.92, 0.95, 1.0)):
    # white where the surface faces up
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    src = b.inputs["Base Color"].links[0].from_socket if b.inputs["Base Color"].is_linked else None
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(geo.outputs["Normal"], sep.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.55; ramp.color_ramp.elements[1].position = 0.75
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
    if src: nt.links.new(src, mx.inputs["A"])
    else: mx.inputs["A"].default_value = b.inputs["Base Color"].default_value[:]
    mx.inputs["B"].default_value = (*snow, 1)
    nt.links.new(ramp.outputs["Color"], mx.inputs["Factor"])
    nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
    return m

def smooth(o, levels=2):
    for p in o.data.polygons: p.use_smooth = True
    if levels:
        s = o.modifiers.new("sub", "SUBSURF"); s.levels = levels; s.render_levels = levels
    return o

def sphere(name, loc=None, r=0.1, scale=(1, 1, 1), m=None, seg=32, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale
    smooth(o, 1)
    if m: o.data.materials.append(m)
    if parent: parent_keep(o, parent)
    return o

def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); sc.collection.objects.link(o); o.location = loc
    if parent: parent_keep(o, parent)
    return o

def parent_keep(o, p):
    bpy.context.view_layer.update()
    o.parent = p; o.matrix_parent_inverse = p.matrix_world.inverted()

# ---------------------------------------------------------------- materials
SKIN = mat("skin", (0.8, 0.5, 0.38), rough=0.42, sss=0.3, sss_rad=(1.0, 0.35, 0.2))
noise_bump(SKIN, scale=300, strength=0.04)
CHEEK = mat("cheek", (0.85, 0.45, 0.4), rough=0.45, sss=0.4)
EYEW = mat("eyewhite", (0.93, 0.92, 0.9), rough=0.04, sss=0.2, coat=1.0)
IRIS = mat("iris", (0.22, 0.38, 0.52), rough=0.1)
PUPIL = mat("pupil", (0.01, 0.01, 0.01), rough=0.05)
BROW = mat("brow", (0.18, 0.11, 0.07), rough=0.8)
MOUTH = mat("mouth", (0.07, 0.01, 0.015), rough=0.8)
TEETH = mat("teeth", (0.95, 0.93, 0.88), rough=0.3)
TONGUE = mat("tongue", (0.7, 0.25, 0.28), rough=0.4)
HELMET = noise_bump(mat("helmet", (0.11, 0.13, 0.08), rough=0.55, metal=0.4), scale=25, strength=0.2)
snow_top(HELMET)
COAT = noise_bump(mat("coat", (0.38, 0.33, 0.21), rough=0.95), scale=120, strength=0.35,
                  color_mix=((0.12, 0.1, 0.05), (0.17, 0.14, 0.07)))
SCARF = noise_bump(mat("scarf", (0.55, 0.1, 0.09), rough=0.95), scale=150, strength=0.5)
STRAP = mat("strap", (0.25, 0.17, 0.09), rough=0.7)
BAG = snow_top(noise_bump(mat("sandbag", (0.3, 0.24, 0.15), rough=0.95), scale=60, strength=0.8,
                          color_mix=((0.2, 0.16, 0.1), (0.34, 0.27, 0.17))))
WOOD = noise_bump(mat("wood", (0.22, 0.15, 0.09), rough=0.85), scale=8, strength=0.4,
                  color_mix=((0.05, 0.035, 0.025), (0.1, 0.07, 0.045)))
MUD = noise_bump(mat("mud", (0.12, 0.09, 0.07), rough=0.7), scale=10, strength=0.8)
TEAR = mat("tear", (0.85, 0.92, 1.0), rough=0.02, coat=1.0, emit=(0.6, 0.75, 1.0), estr=0.6)
tb = TEAR.node_tree.nodes["Principled BSDF"]; tb.inputs["Transmission Weight"].default_value = 0.6
SNOW = mat("snow", (1, 1, 1), rough=0.4, emit=(0.8, 0.85, 1.0), estr=0.6)
CANDLE = mat("candle", (1, 0.7, 0.3), emit=(1.0, 0.62, 0.25), estr=40)

# ---------------------------------------------------------------- head (metaballs -> mesh)
HX, HY, HZ = 0.0, 0.0, 1.62
def sculpt_sphere(name, center, radii, bumps, jaw=0.0, seg=64):
    """UV sphere -> ellipsoid with gaussian bumps; bumps = [(dir xyz, amount, width)]"""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=center)
    o = bpy.context.object; o.name = name
    for v in o.data.vertices:
        d = v.co.normalized(); r = 1.0
        for bd, amt, wid in bumps:
            bd = Vector(bd).normalized(); r += amt * math.exp(-((d - bd).length ** 2) / (wid * wid))
        x, y, z = d.x * radii[0] * r, d.y * radii[1] * r, d.z * radii[2] * r
        if d.z < 0:                     # jaw: lower face fuller and forward
            k = -d.z
            x *= 1 + jaw * 0.35 * k * (1 - k)
            if d.y < 0: y *= 1 + jaw * 0.5 * k * (-d.y)
        v.co = (x, y, z)
    return o
head = sculpt_sphere("head", (HX, HY, HZ), (0.19, 0.18, 0.215),
    [((0.62, -0.7, -0.28), 0.09, 0.35), ((-0.62, -0.7, -0.28), 0.09, 0.35),   # cheeks
     ((0, -0.8, -0.6), 0.05, 0.3),                                              # chin
     ((0, -0.6, 0.55), -0.04, 0.5)], jaw=0.6)                                   # brow ridge in
smooth(head, 1); head.data.materials.append(SKIN)

# raycast helper: front surface of the head at (x,z)
def front_y(x, z):
    dg = bpy.context.evaluated_depsgraph_get()
    hit, loc, nrm, idx = head.ray_cast(Vector((x - HX, -1.0, z - HZ)), Vector((0, 1, 0)), depsgraph=dg)
    if not hit: print("RAYMISS", x, z)
    return loc.y + HY if hit else -0.15

# head rig: neck pivot empty -> head pivot
neck = empty("neck", (0, 0.02, 1.4))
hp = empty("headpivot", (0, 0.0, 1.47), parent=neck)
parent_keep(head, hp)

# nose
ny = front_y(0, HZ - 0.04)
nose = sphere("nose", (0, ny - 0.012, HZ - 0.045), 0.036, (1.0, 0.9, 0.85), SKIN, parent=hp)
# cheeks blush
for s in (-1, 1):
    cy = front_y(s * 0.11, HZ - 0.07)
    pass
# ears
for s in (-1, 1):
    e = sphere("ear%d" % s, (s * 0.205, 0.03, HZ - 0.01), 0.055, (0.4, 0.65, 1.0), SKIN, parent=hp)

# eyes
EYE_R = 0.05
eyes, lids, brows, gaze = [], [], [], []
for s in (-1, 1):
    ex, ez = s * 0.072, HZ + 0.03
    ey = front_y(ex, ez) + EYE_R * 0.42
    piv = empty("eyepiv%d" % s, (ex, ey, ez), parent=hp)
    w = sphere("eye%d" % s, (ex, ey, ez), EYE_R, m=EYEW, parent=hp)
    g = empty("gaze%d" % s, (ex, ey, ez), parent=hp); gaze.append(g)
    iris = sphere("iris%d" % s, (ex, ey - EYE_R * 0.9, ez), EYE_R * 0.5, (1, 0.3, 1), IRIS, parent=g)
    pup = sphere("pupil%d" % s, (ex, ey - EYE_R * 1.035, ez), EYE_R * 0.24, (1, 0.25, 1), PUPIL, seg=48, parent=g)
    # upper lid: hemisphere shell, rotates around X to close
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=EYE_R * 1.07, location=(ex, ey, ez))
    lid = bpy.context.object; lid.name = "lid%d" % s
    bm = bmesh.new(); bm.from_mesh(lid.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.002], context="VERTS")
    bm.to_mesh(lid.data); bm.free(); smooth(lid, 1)
    sol = lid.modifiers.new("sol", "SOLIDIFY"); sol.thickness = 0.006
    lid.data.materials.append(SKIN)
    lp = empty("lidpiv%d" % s, (ex, ey, ez), parent=hp); parent_keep(lid, lp); lids.append(lp)
    # lower lid (static, slight)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=EYE_R * 1.05, location=(ex, ey, ez))
    ll = bpy.context.object; ll.name = "llid%d" % s
    bm = bmesh.new(); bm.from_mesh(ll.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > -EYE_R * 0.55], context="VERTS")
    bm.to_mesh(ll.data); bm.free(); smooth(ll, 1); ll.data.materials.append(SKIN)
    parent_keep(ll, hp)
    # brow: bent capsule; pivot at its centre, rotate around Y (tilt) and move Z
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.017, depth=0.095, location=(0, 0, 0),
                                        rotation=(0, math.pi / 2, 0))
    br = bpy.context.object; br.name = "brow%d" % s
    sdef = br.modifiers.new("bend", "SIMPLE_DEFORM"); sdef.deform_method = "BEND"; sdef.angle = math.radians(35)
    sdef.deform_axis = "Y"
    smooth(br, 1); br.data.materials.append(BROW)
    by = front_y(ex, ez + 0.075)
    br.location = (ex, by - 0.006, ez + 0.068); br.scale = (1, 1, 1.0)
    br.rotation_euler = (0, math.pi / 2, math.pi)  # arch faces up
    bp_ = empty("browpiv%d" % s, (ex, by, ez + 0.068), parent=hp); parent_keep(br, bp_); brows.append(bp_)

# mouth: dark ellipsoid set into the face + teeth
MZ = HZ - 0.115
my = front_y(0, MZ)
mpiv = empty("mouthpiv", (0, my, MZ), parent=hp)
mouth = sphere("mouth", (0, my + 0.004, MZ), 0.062, (1.0, 0.35, 0.36), MOUTH, parent=mpiv)
teeth = sphere("teeth", (0, my - 0.004, MZ + 0.014), 0.05, (0.85, 0.3, 0.08), TEETH, parent=mpiv)
tongue = sphere("tongue", (0, my + 0.012, MZ - 0.01), 0.035, (0.85, 0.35, 0.1), TONGUE, parent=mpiv)
# lips: torus ring around the mouth in skin tone (gives the cartoon lip edge)
bpy.ops.mesh.primitive_torus_add(major_radius=0.05, minor_radius=0.009, location=(0, my + 0.004, MZ),
                                 rotation=(math.pi / 2, 0, 0))
lip = bpy.context.object; lip.name = "lips"; lip.scale = (1.0, 1.0, 1.0); smooth(lip, 1)
lip.data.materials.append(SKIN); parent_keep(lip, mpiv); lip.hide_render = True

# tear (shot A): glass droplet under the left eye (camera right = +x? camera looks +y, so screen-left = -x)
tear = sphere("tear", (0.07, front_y(0.07, HZ - 0.025) - 0.004, HZ - 0.025), 0.011, (0.8, 0.6, 1.2), TEAR, parent=hp)

# helmet (Brodie): shallow dome + wide brim
hel = empty("helmetpiv", (0, 0, HZ + 0.12), parent=hp)
dome = sphere("dome", (0, 0.01, HZ + 0.12), 0.225, (1.0, 1.05, 0.62), HELMET, seg=48, parent=hel)
bm = bmesh.new(); bm.from_mesh(dome.data)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.01], context="VERTS"); bm.to_mesh(dome.data); bm.free()
dome.modifiers.new("sol", "SOLIDIFY").thickness = 0.01
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.3, depth=0.012, location=(0, 0.01, HZ + 0.115))
brim = bpy.context.object; brim.name = "brim"; brim.data.materials.append(HELMET)
bv = brim.modifiers.new("bev", "BEVEL"); bv.width = 0.005; bv.segments = 3
for p in brim.data.polygons: p.use_smooth = True
parent_keep(brim, hel)
hel.rotation_euler = (math.radians(-8), 0, 0)
# chin strap
bpy.ops.mesh.primitive_torus_add(major_radius=0.2, minor_radius=0.006, location=(0, 0.01, HZ - 0.02),
                                 rotation=(math.pi / 2, 0, 0))
strap = bpy.context.object; strap.scale = (1, 1, 1.12); strap.data.materials.append(STRAP); smooth(strap, 0)
parent_keep(strap, hp)

HAIR = noise_bump(mat("hair", (0.09, 0.055, 0.03), rough=0.7), scale=200, strength=0.6)
hair = sphere("hair", (0, 0.035, HZ + 0.05), 0.2, (1.02, 0.98, 0.75), HAIR, parent=hp)
NOSE = mat("nose", (0.85, 0.42, 0.33), rough=0.4, sss=0.3); nose.data.materials[0] = NOSE
WEB = noise_bump(mat("webbing", (0.32, 0.28, 0.18), rough=0.9), scale=200, strength=0.3)
# neck + body
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.075, depth=0.2, location=(0, 0.02, 1.42))
nk = bpy.context.object; nk.data.materials.append(SKIN); smooth(nk, 1); parent_keep(nk, neck)
body = sculpt_sphere("body", (0, 0.04, 1.02), (0.34, 0.2, 0.36),
    [((0.8, 0, 0.55), 0.12, 0.4), ((-0.8, 0, 0.55), 0.12, 0.4)])
smooth(body, 1); body.data.materials.append(COAT)
# coat collar + scarf
bpy.ops.mesh.primitive_torus_add(major_radius=0.1, minor_radius=0.055, location=(0, 0.01, 1.37))
scarf = bpy.context.object; scarf.name = "scarf"; scarf.scale = (1.15, 1.0, 0.8); smooth(scarf, 1)
scarf.data.materials.append(SCARF)
bpy.ops.mesh.primitive_torus_add(major_radius=0.13, minor_radius=0.04, location=(0, 0.03, 1.29))
collar = bpy.context.object; collar.scale = (1.3, 1.05, 0.7); smooth(collar, 1); collar.data.materials.append(COAT); collar.hide_render = True
# buttons
for z in (1.18, 1.05):
    sphere("btn", (0.0, -0.175 if z > 1.1 else -0.19, z), 0.014, (1, 0.5, 1), mat("brass", (0.7, 0.55, 0.2), 0.3, metal=1.0))
for sgn in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.018, depth=0.7, location=(sgn * 0.12, -0.165, 1.08),
                                        rotation=(math.radians(-6), math.radians(-sgn * 9), 0))
    wb = bpy.context.object; wb.scale = (1.6, 0.5, 1); wb.data.materials.append(WEB); smooth(wb, 1)
torso = empty("torso", (0, 0.03, 1.0))
for o in [body, scarf, collar] + [o for o in bpy.data.objects if o.name.startswith("Cylinder") and o.data.materials and o.data.materials[0].name=="webbing"]: parent_keep(o, torso)
parent_keep(neck, torso)

# ---------------------------------------------------------------- set: parapet in front, trench wall behind
def sandbag(loc, rot=(0, 0, 0), size=(0.26, 0.15, 0.1)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = size
    s = o.modifiers.new("sub", "SUBSURF"); s.levels = 3; s.render_levels = 3
    c = o.modifiers.new("cast", "CAST"); c.factor = 0.28
    d = o.modifiers.new("disp", "DISPLACE"); d.strength = 0.012
    tx = bpy.data.textures.new("bagn", "CLOUDS"); tx.noise_scale = 0.08; d.texture = tx
    for p in o.data.polygons: p.use_smooth = True
    o.data.materials.append(BAG); return o
for row in range(5):
    for i in range(-6, 7):
        x = i * 0.25 + (0.125 if row % 2 else 0) + random.uniform(-0.02, 0.02)
        sandbag((x, -0.42 + random.uniform(-0.02, 0.02) + row * 0.01, 0.62 + row * 0.115), size=(0.29, 0.17, 0.13), rot=
                (random.uniform(-0.05, 0.05), random.uniform(-0.06, 0.06), random.uniform(-0.08, 0.08)))
# back wall: wooden revetment planks
for i in range(-10, 11):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(i * 0.16, 0.85, 1.2))
    p = bpy.context.object; p.scale = (0.075, 0.04, 1.4); p.rotation_euler = (random.uniform(-0.04, 0.04), 0, random.uniform(-0.03, 0.03))
    p.data.materials.append(WOOD)
# sandbags on top of the back wall
for i in range(-8, 9):
    sandbag((i * 0.27, 0.85, 1.98), (0, 0, random.uniform(-0.1, 0.1)))
bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0.2, 0.0)); bpy.context.object.data.materials.append(MUD)

# distant German candles (behind the camera, light the face warmly) + a few visible in background bokeh? no: in front
# warm key: candlelight from front-left, low
bpy.ops.object.light_add(type="AREA", location=(-1.1, -2.2, 1.7))
key = bpy.context.object; key.data.energy = 140; key.data.color = (1.0, 0.68, 0.38); key.data.size = 0.8
key.rotation_euler = (math.radians(80), 0, math.radians(-25))
# cold moon rim from behind-right
bpy.ops.object.light_add(type="AREA", location=(1.2, 1.4, 2.6))
rim = bpy.context.object; rim.data.energy = 600; rim.data.color = (0.55, 0.7, 1.0); rim.data.size = 1.2
rim.rotation_euler = (math.radians(-130), math.radians(-20), math.radians(20))
# soft fill (sky)
bpy.ops.object.light_add(type="AREA", location=(0.8, -1.6, 2.4))
fill = bpy.context.object; fill.data.energy = 8; fill.data.color = (0.5, 0.6, 0.9); fill.data.size = 2.0
fill.rotation_euler = (math.radians(55), 0, math.radians(25))
# flickering candle: animate key energy
for f in range(0, 200, 3):
    key.data.energy = 220 * (0.88 + 0.12 * random.random()); key.data.keyframe_insert("energy", frame=f)

# world: deep night blue
w = bpy.data.worlds.new("night"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.004, 0.006, 0.016, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
# sky card with stars behind the wall
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 4.0, 2.6), rotation=(math.pi / 2, 0, 0))
sky = bpy.context.object; sky.scale = (9, 4, 1)
SKY = bpy.data.materials.new("sky"); SKY.use_nodes = True; nt = SKY.node_tree
for n in list(nt.nodes):
    if n.type == "BSDF_PRINCIPLED": nt.nodes.remove(n)
em = nt.nodes.new("ShaderNodeEmission"); vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 90
ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[0].color = (1, 1, 1, 1)
ramp.color_ramp.elements[1].position = 0.03; ramp.color_ramp.elements[1].color = (0.006, 0.012, 0.035, 1)
nt.links.new(vor.outputs["Distance"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
em.inputs["Strength"].default_value = 1.2
nt.links.new(em.outputs["Emission"], nt.nodes["Material Output"].inputs["Surface"])
sky.data.materials.append(SKY)

# falling snow: small emissive spheres, each keyed on a slow drift
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1)
flake_src = bpy.context.object; flake_src.data.materials.append(SNOW); flake_src.hide_render = True; flake_src.hide_viewport = True
NFR = 200
for i in range(160):
    o = bpy.data.objects.new("flake", flake_src.data); sc.collection.objects.link(o)
    r = random.uniform(0.004, 0.011); o.scale = (r, r, r)
    x0, y0, z0 = random.uniform(-1.3, 1.3), random.uniform(-1.0, 1.5), random.uniform(0.6, 3.0)
    sp = random.uniform(0.12, 0.25); ph = random.random() * 6
    for f in (0, NFR):
        t = f / FPS
        o.location = (x0 + 0.04 * math.sin(t * 1.3 + ph), y0, z0 - sp * t)
        o.keyframe_insert("location", frame=f)
    for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action, "fcurves") else []:
        for k in fc.keyframe_points: k.interpolation = "LINEAR"

# ---------------------------------------------------------------- animation helpers
def key(o, path, f, val, idx=None):
    setattr(o, path, val)
    o.keyframe_insert(path, frame=f)

def keyrot(o, f, x=0, y=0, z=0):
    o.rotation_euler = (math.radians(x), math.radians(y), math.radians(z)); o.keyframe_insert("rotation_euler", frame=f)

def keyloc(o, f, loc):
    o.location = loc; o.keyframe_insert("location", frame=f)

base_brow = [b.location.copy() for b in brows]
def brows_at(f, inner_up=0.0, up=0.0):
    # inner_up > 0 = sad/moved (inner ends rise), < 0 = angry
    for i, s in enumerate((-1, 1)):
        b = brows[i]; L = base_brow[i]
        b.location = (L.x, L.y, L.z + up); b.keyframe_insert("location", frame=f)
        b.rotation_euler = (0, math.radians(-s * inner_up * 18), 0); b.keyframe_insert("rotation_euler", frame=f)

def lids_at(f, close):  # 0 open .. 1 shut; resting ~0.25
    for l in lids:
        l.rotation_euler = (math.radians(-60 + close * 95), 0, 0); l.keyframe_insert("rotation_euler", frame=f)

def blink(f):
    lids_at(f - 1, 0.3); lids_at(f + 2, 1.0); lids_at(f + 5, 0.3)

def look(f, x, z):  # degrees: x = right(+)/left(-) on screen, z = up(+)
    for g in gaze:
        g.rotation_euler = (math.radians(z), 0, math.radians(-x)); g.keyframe_insert("rotation_euler", frame=f)

VIS = {"A": (0.95, 0.22, 0.0), "B": (1.0, 0.6, 0.2), "C": (1.05, 0.95, 0.5), "D": (1.12, 1.35, 0.8),
       "E": (0.8, 1.05, 0.5), "F": (0.6, 0.75, 0.2), "G": (1.0, 0.45, 0.3), "H": (1.0, 0.8, 0.5), "X": (0.9, 0.2, 0.0)}
def mouth_at(f, v, smile=0.0):
    sx, sz, teeth_show = VIS[v]
    mpiv.scale = (sx * (1 + 0.25 * smile), 1, max(sz, 0.1)); mpiv.keyframe_insert("scale", frame=f)

# ---------------------------------------------------------------- camera
cam_data = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_data); sc.collection.objects.link(cam)
sc.camera = cam; cam_data.lens = 70; cam_data.sensor_width = 36
cam_data.dof.use_dof = True; cam_data.dof.aperture_fstop = 1.8
focus = empty("focus", (0, -0.2, HZ + 0.02)); cam_data.dof.focus_object = focus
tgt = empty("camtarget", (0, 0, HZ - 0.06))
tr = cam.constraints.new("TRACK_TO"); tr.target = tgt; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"

if SHOT == "A":
    # "The British listened. Then they sang back."  ~3.3 s -> 104 frames
    N = 104
    keyloc(cam, 0, (0.14, -2.3, 1.42)); keyloc(cam, N, (0.06, -1.95, 1.46))       # slow push-in
    keyloc(tgt, 0, (0, 0, HZ - 0.2)); keyloc(tgt, N, (0, 0, HZ - 0.14))
    keyrot(neck, 0, -6, 0, 8); keyrot(neck, 30, -6, 0, 6); keyrot(neck, 48, 4, 0, -4); keyrot(neck, N, 6, 2, -6)
    keyrot(torso, 0, 0, 0, 0); keyrot(torso, N, 0, 0, -3)
    look(0, -10, -12); look(34, -10, -12); look(38, 4, 6); look(N, 2, 7)        # eyes first: look up towards the song
    lids_at(0, 0.35); lids_at(36, 0.35); lids_at(44, 0.05); lids_at(80, 0.3); lids_at(N, 0.35)
    blink(20); blink(92)
    brows_at(0, 0.0, 0.0); brows_at(36, 0.0, 0.0); brows_at(46, 0.4, 0.015); brows_at(70, 0.9, 0.01); brows_at(N, 1.0, 0.008)
    for f, v in ((0, "X"), (60, "X"), (72, "B"), (N, "B")): mouth_at(f, v, smile=0.6 if f >= 72 else 0)
    # tear wells then runs
    tear.scale = (0, 0, 0); tear.keyframe_insert("scale", frame=0); tear.keyframe_insert("scale", frame=62)
    tear.scale = (0.8, 0.6, 1.2); tear.keyframe_insert("scale", frame=74)
    t0 = tear.location.copy(); tear.keyframe_insert("location", frame=78)
    tear.location = (t0.x + 0.01, t0.y - 0.012, t0.z - 0.085); tear.keyframe_insert("location", frame=N)
    sc.frame_start, sc.frame_end = 0, N
else:
    # "Merry Christmas, Fritz!"  lip-synced, 3/4 angle, he smiles and rises
    cues = json.load(open(os.path.join(HERE, "brit_visemes.json")))["mouthCues"]
    N = 64
    keyloc(cam, 0, (-0.85, -1.75, 1.5)); keyloc(cam, N, (-0.78, -1.62, 1.5))
    keyloc(tgt, 0, (0, 0, HZ - 0.16)); keyloc(tgt, N, (0, 0, HZ - 0.14))
    keyloc(focus, 0, (-0.05, -0.2, HZ))
    keyrot(neck, 0, 2, 0, -18); keyrot(neck, 6, -4, 0, -24); keyrot(neck, 30, 3, 3, -20); keyrot(neck, N, 0, 0, -22)
    keyloc(torso, 0, (0, 0.03, 0.97)); keyloc(torso, 8, (0, 0.03, 1.01)); keyloc(torso, N, (0, 0.03, 1.0))
    look(0, -12, 4); look(N, -12, 4)
    lids_at(0, 0.3); lids_at(N, 0.3); blink(48)
    brows_at(0, 0.2, 0.02); brows_at(10, 0.1, 0.03); brows_at(N, 0.15, 0.02)
    tear.scale = (0, 0, 0); tear.keyframe_insert("scale", frame=0)
    for c in cues:
        f = round(c["start"] * FPS); mouth_at(f, c["value"], smile=0.8)
        if c["end"] * FPS - f > 3: mouth_at(round(c["end"] * FPS) - 1, c["value"], smile=0.8)
    sc.frame_start, sc.frame_end = 0, N

# ---------------------------------------------------------------- render settings
try:
    sc.render.engine = "BLENDER_EEVEE_NEXT"
except TypeError:
    sc.render.engine = "BLENDER_EEVEE"
ee = sc.eevee
for attr, val in (("use_raytracing", True), ("taa_render_samples", 32), ("use_shadows", True),
                  ("use_gtao", True), ("use_bloom", True)):
    try: setattr(ee, attr, val)
    except Exception: pass
sc.view_settings.view_transform = "AgX"
try: sc.view_settings.look = "AgX - High Contrast"
except Exception: pass
sc.render.resolution_x = int(1080 * RES); sc.render.resolution_y = int(1920 * RES)
sc.render.film_transparent = False
sc.render.image_settings.file_format = "PNG"
os.makedirs(OUT, exist_ok=True)
if STILL is not None:
    sc.frame_set(int(STILL)); sc.render.filepath = os.path.join(OUT, "still_%s_%s.png" % (SHOT, STILL))
    bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, "f_")
    bpy.ops.render.render(animation=True)
