# hs-motion: render one shot from plan.json inside Blender.
# blender -b -P shot.py -- PLAN.json SHOT_ID OUT_DIR [--still FRAME] [--res 0.5] [--samples 32]
import bpy, sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import charlib as C

argv = sys.argv[sys.argv.index("--") + 1:]
PLAN, SID, OUT = argv[0], argv[1], argv[2]
def opt(n, d=None): return argv[argv.index(n) + 1] if n in argv else d
STILL, RES, SAMPLES = opt("--still"), float(opt("--res", "1.0")), int(opt("--samples", "32"))

plan = json.load(open(PLAN)); shot = next(s for s in plan["shots"] if s["id"] == SID)
FPS = C.FPS; N = shot["frames"]; random.seed(hash(SID) & 0xffff)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = FPS; sc.frame_start, sc.frame_end = 0, N - 1

# ------------------------------------------------------------ sets
def sandbag(loc, rot=(0, 0, 0), size=(0.29, 0.17, 0.13), m=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = size
    s = o.modifiers.new("sub", "SUBSURF"); s.levels = 3; s.render_levels = 3
    o.modifiers.new("cast", "CAST").factor = 0.28
    d = o.modifiers.new("disp", "DISPLACE"); d.strength = 0.012
    tx = bpy.data.textures.get("bagn") or bpy.data.textures.new("bagn", "CLOUDS"); tx.noise_scale = 0.08; d.texture = tx
    for p in o.data.polygons: p.use_smooth = True
    o.data.materials.append(m); return o

def mats_set():
    M = {}
    M["bag"] = C.snow_top(C.noise_bump(C.mat("sandbag", (0.3, 0.24, 0.15), rough=0.95), 60, 0.8, ((0.2, 0.16, 0.1), (0.34, 0.27, 0.17))))
    M["wood"] = C.noise_bump(C.mat("wood", (0.07, 0.05, 0.03), rough=0.85), 8, 0.4, ((0.05, 0.035, 0.025), (0.1, 0.07, 0.045)))
    M["mud"] = C.snow_top(C.noise_bump(C.mat("mud", (0.12, 0.09, 0.07), rough=0.7), 10, 0.8))
    M["wire"] = C.mat("wire", (0.05, 0.05, 0.05), rough=0.6, metal=0.8)
    M["candle"] = C.mat("candlefl", (1, 0.7, 0.3), emit=(1.0, 0.62, 0.25), estr=40)
    M["tree"] = C.snow_top(C.noise_bump(C.mat("fir", (0.03, 0.12, 0.06), rough=0.8), 30, 0.5))
    return M

def sky(night=True):
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.004, 0.006, 0.016, 1) if night else (0.5, 0.6, 0.75, 1)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 9.0, 3.0), rotation=(math.pi / 2, 0, 0))
    o = bpy.context.object; o.scale = (22, 9, 1)
    m = bpy.data.materials.new("sky"); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type == "BSDF_PRINCIPLED": nt.nodes.remove(n)
    em = nt.nodes.new("ShaderNodeEmission"); vor = nt.nodes.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 140
    rp = nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color = (1, 1, 1, 1)
    rp.color_ramp.elements[1].position = 0.03; rp.color_ramp.elements[1].color = (0.006, 0.012, 0.035, 1)
    nt.links.new(vor.outputs["Distance"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], nt.nodes["Material Output"].inputs["Surface"]); o.data.materials.append(m)

def light(kind, loc, energy, color, size, rot):
    bpy.ops.object.light_add(type=kind, location=loc); l = bpy.context.object
    l.data.energy = energy; l.data.color = color
    if kind == "AREA": l.data.size = size
    l.rotation_euler = tuple(math.radians(a) for a in rot); return l

def night_lights(key_from=(-1.1, -2.2, 1.7)):
    key = light("AREA", key_from, 220, (1.0, 0.68, 0.38), 0.8, (80, 0, -25))
    light("AREA", (1.2, 1.4, 2.6), 600, (0.55, 0.7, 1.0), 1.2, (-130, -20, 20))
    light("AREA", (0.8, -1.6, 2.4), 8, (0.5, 0.6, 0.9), 2.0, (55, 0, 25))
    for f in range(0, N + 3, 3):
        key.data.energy = 220 * (0.88 + 0.12 * random.random()); key.data.keyframe_insert("energy", frame=f)

def xmas_tree(loc, M, h=0.9):
    for i, (r, z) in enumerate(((0.32, 0.0), (0.25, 0.28), (0.16, 0.52))):
        bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=r * h, depth=0.45 * h, location=(loc[0], loc[1], loc[2] + z * h + 0.2 * h))
        bpy.context.object.data.materials.append(M["tree"])
    for j in range(9):
        a = random.random() * 6.28; zz = random.uniform(0.15, 0.75) * h; rr = (0.3 - zz / h * 0.3) * h + 0.02
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.018, location=(loc[0] + rr * math.cos(a), loc[1] + rr * math.sin(a), loc[2] + zz))
        bpy.context.object.data.materials.append(M["candle"])
    bpy.ops.object.light_add(type="POINT", location=(loc[0], loc[1] - 0.3, loc[2] + 0.5 * h))
    p = bpy.context.object; p.data.energy = 60; p.data.color = (1.0, 0.65, 0.3); p.data.shadow_soft_size = 0.4

def set_parapet(M):
    """British trench: sandbag wall in front of the cast (camera on the enemy side), planks behind"""
    for row in range(5):
        for i in range(-6, 7):
            x = i * 0.25 + (0.125 if row % 2 else 0) + random.uniform(-0.02, 0.02)
            sandbag((x, -0.42 + random.uniform(-0.02, 0.02) + row * 0.01, 0.62 + row * 0.115),
                    (random.uniform(-.05, .05), random.uniform(-.06, .06), random.uniform(-.08, .08)), m=M["bag"])
    for i in range(-10, 11):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(i * 0.16, 0.85, 1.2)); p = bpy.context.object
        p.scale = (0.075, 0.04, 1.4); p.rotation_euler = (random.uniform(-.04, .04), 0, random.uniform(-.03, .03)); p.data.materials.append(M["wood"])
    for i in range(-8, 9): sandbag((i * 0.27, 0.85, 1.98), (0, 0, random.uniform(-.1, .1)), m=M["bag"])
    bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0.2, 0.0)); bpy.context.object.data.materials.append(M["mud"])
    sky(); night_lights()

def set_german_parapet(M):
    """German side seen from no man's land: low sandbag line with candle trees on top, singers behind"""
    for row in range(3):
        for i in range(-14, 15):
            sandbag((i * 0.27 + (0.13 if row % 2 else 0), 2.2, 0.06 + row * 0.115), (0, 0, random.uniform(-.1, .1)), m=M["bag"])
    for x in (-2.2, -0.6, 1.1, 2.6): xmas_tree((x, 2.25, 0.36), M, h=random.uniform(0.7, 0.95))
    nml_ground(M); sky(); night_lights(key_from=(-1.0, -0.6, 2.2))

def nml_ground(M):
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 4, 0)); g = bpy.context.object
    s = g.modifiers.new("sub", "SUBSURF"); s.subdivision_type = "SIMPLE"; s.levels = s.render_levels = 6
    d = g.modifiers.new("disp", "DISPLACE"); d.strength = 0.25
    tx = bpy.data.textures.new("ground", "CLOUDS"); tx.noise_scale = 0.9; d.texture = tx
    g.data.materials.append(M["mud"])
    for x in range(-12, 13, 2):   # barbed-wire posts far away
        bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=1.0, location=(x * 0.5, 6.5, 0.45), rotation=(random.uniform(-.2, .2), random.uniform(-.2, .2), 0))
        bpy.context.object.data.materials.append(M["wood"])

def set_nomansland(M):
    nml_ground(M)
    for x in (-3.0, -1.2, 0.8, 2.7): xmas_tree((x, 7.5, 0.3), M, h=0.8)
    sky(); night_lights(key_from=(-1.5, -1.8, 2.0))

SETS = {"parapet": set_parapet, "german_parapet": set_german_parapet, "nomansland": set_nomansland}

def snow(n=160):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); src = bpy.context.object
    src.data.materials.append(C.mat("snowfl", (1, 1, 1), rough=0.4, emit=(0.8, 0.85, 1.0), estr=0.6)); src.hide_render = True
    for i in range(n):
        o = bpy.data.objects.new("flake", src.data); sc.collection.objects.link(o)
        r = random.uniform(0.004, 0.011); o.scale = (r, r, r)
        x0, y0, z0 = random.uniform(-1.5, 1.5), random.uniform(-1.0, 2.0), random.uniform(0.6, 3.2)
        sp = random.uniform(0.12, 0.25); ph = random.random() * 6
        for f in (0, N):
            t = f / FPS; o.location = (x0 + 0.04 * math.sin(t * 1.3 + ph), y0, z0 - sp * t); o.keyframe_insert("location", frame=f)

# ------------------------------------------------------------ build
M = mats_set(); SETS[shot.get("set", "parapet")](M)
if "snow" in shot.get("fx", ["snow"]): snow()
RIGS = {}
for c in shot.get("cast", []):
    R = C.build_character(c["who"], plan["cast"][c["who"]])
    x, y = c.get("pos", [0, 0]); R["root"].location = (x, y, c.get("z", 0))
    R["root"].rotation_euler = (0, 0, math.radians(c.get("turn", 0)))
    RIGS[c["who"]] = R
    C.set_expr(R, 0, c.get("expr", "neutral")); C.mouth(R, 0, "X"); C.look(R, 0, 0, 0); C.head(R, 0); C.body(R, 0)
    for s_ in ("L", "R"): C.arm(R, 0, s_, "down")

# acting keys (t in seconds from shot start)
lidlog = {w: [(0, C.EXPR[c.get("expr", "neutral")][2])] for w, c in ((c["who"], c) for c in shot.get("cast", []))}
for kf in sorted(shot.get("keys", []), key=lambda k: k["t"]):
    R = RIGS[kf["who"]]; f = round(kf["t"] * FPS)
    if "expr" in kf: C.set_expr(R, f, kf["expr"]); lidlog[kf["who"]].append((f, C.EXPR[kf["expr"]][2]))
    if "look" in kf: C.look(R, f, *kf["look"])
    if "head" in kf: C.head(R, f, *kf["head"])
    if "body" in kf: C.body(R, f, *kf["body"])
    for side, pose in kf.get("arm", {}).items(): C.arm(R, f, side, pose)
    if "lids" in kf: C.lids(R, f, kf["lids"]); lidlog[kf["who"]].append((f, kf["lids"]))
for w, R in RIGS.items():   # blinks every 2-3 s, resting on the lid value active at that frame
    rnd = random.Random(w); f = rnd.randint(12, 40)
    while f < N - 6:
        rest = [v for ff, v in lidlog[w] if ff <= f][-1]; C.blink(R, f, rest); f += rnd.randint(60, 95)
for t in shot.get("tears", []):
    C.tear(RIGS[t["who"]], round(t["t"] * FPS), min(N - 1, round(t["t"] * FPS) + 45))
for ln in shot.get("lines", []):
    C.lipsync(RIGS[ln["who"]], round(ln["t"] * FPS), ln["cues"])

# ------------------------------------------------------------ camera
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cd = shot["cam"]; cam.data.lens = cd.get("lens", 50); cam.data.sensor_width = 36
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = cd.get("fstop", 2.0)
tgt = C.empty("camtgt", (0, 0, 0)); tr = cam.constraints.new("TRACK_TO"); tr.target = tgt
tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
foc = cd.get("focus")
if foc and foc in RIGS: cam.data.dof.focus_object = RIGS[foc]["head"]
else: cam.data.dof.focus_object = tgt
for f, a, b in ((0, "from", "look"), (N - 1, "to", "look_to")):
    cam.location = cd.get(a, cd["from"]); cam.keyframe_insert("location", frame=f)
    tgt.location = cd.get(b, cd.get("look", [0, 0, 1.5])); tgt.keyframe_insert("location", frame=f)

# ------------------------------------------------------------ render
try: sc.render.engine = "BLENDER_EEVEE_NEXT"
except TypeError: sc.render.engine = "BLENDER_EEVEE"
for a, v in (("use_raytracing", True), ("taa_render_samples", SAMPLES), ("use_shadows", True)):
    try: setattr(sc.eevee, a, v)
    except Exception: pass
sc.view_settings.view_transform = "AgX"
try: sc.view_settings.look = "AgX - High Contrast"
except Exception: pass
W, H = plan.get("res", [1080, 1920]); sc.render.resolution_x = int(W * RES); sc.render.resolution_y = int(H * RES)
sc.render.image_settings.file_format = "PNG"; os.makedirs(OUT, exist_ok=True)
if STILL is not None:
    sc.frame_set(int(STILL)); sc.render.filepath = os.path.join(OUT, f"{SID}_still_{STILL}.png"); bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = os.path.join(OUT, f"{SID}_"); bpy.ops.render.render(animation=True)
