# hs-motion: Blender character + set library (imported by shot.py inside Blender).
# Characters are built at the origin facing -Y, then moved by their root empty.
import bpy, bmesh, math, random
from mathutils import Vector

FPS = 30

# ------------------------------------------------------------ basics
def scene():
    return bpy.context.scene

def parent_keep(o, p):
    bpy.context.view_layer.update()
    o.parent = p; o.matrix_parent_inverse = p.matrix_world.inverted()

def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); scene().collection.objects.link(o); o.location = loc
    if parent: parent_keep(o, parent)
    return o

def smooth(o, levels=2):
    for p in o.data.polygons: p.use_smooth = True
    if levels:
        s = o.modifiers.new("sub", "SUBSURF"); s.levels = levels; s.render_levels = levels
    return o

def sphere(name, loc, r, scale=(1, 1, 1), m=None, seg=32, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc)
    o = bpy.context.object; o.name = name; o.scale = scale
    smooth(o, 1)
    if m: o.data.materials.append(m)
    if parent: parent_keep(o, parent)
    return o

def cut(o, keep):  # delete vertices where keep(co) is False
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not keep(v.co)], context="VERTS")
    bm.to_mesh(o.data); bm.free()

def sculpt_sphere(name, center, radii, bumps, jaw=0.0, seg=64):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=center)
    o = bpy.context.object; o.name = name
    for v in o.data.vertices:
        d = v.co.normalized(); r = 1.0
        for bd, amt, wid in bumps:
            bd = Vector(bd).normalized(); r += amt * math.exp(-((d - bd).length ** 2) / (wid * wid))
        x, y, z = d.x * radii[0] * r, d.y * radii[1] * r, d.z * radii[2] * r
        if d.z < 0:
            k = -d.z
            x *= 1 + jaw * 0.35 * k * (1 - k)
            if d.y < 0: y *= 1 + jaw * 0.5 * k * (-d.y)
        v.co = (x, y, z)
    return o

# ------------------------------------------------------------ materials
_MATS = {}
def mat(name, color, rough=0.5, sss=0.0, metal=0.0, emit=None, estr=0.0, coat=0.0, trans=0.0):
    if name in _MATS: return _MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (1.0, 0.35, 0.2)
        b.inputs["Subsurface Scale"].default_value = 0.03
    if coat: b.inputs["Coat Weight"].default_value = coat
    if trans: b.inputs["Transmission Weight"].default_value = trans
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = estr
    _MATS[name] = m
    return m

def noise_bump(m, scale=40.0, strength=0.25, color_mix=None):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 6
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength; bp.inputs["Distance"].default_value = 0.02
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    if color_mix:
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
        mx.inputs["A"].default_value = (*color_mix[0], 1); mx.inputs["B"].default_value = (*color_mix[1], 1)
        nt.links.new(nz.outputs["Fac"], mx.inputs["Factor"]); nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
    return m

def snow_top(m, snow=(0.92, 0.95, 1.0)):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    src = b.inputs["Base Color"].links[0].from_socket if b.inputs["Base Color"].is_linked else None
    geo = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Normal"], sep.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.55; ramp.color_ramp.elements[1].position = 0.75
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
    if src: nt.links.new(src, mx.inputs["A"])
    else: mx.inputs["A"].default_value = b.inputs["Base Color"].default_value[:]
    mx.inputs["B"].default_value = (*snow, 1)
    nt.links.new(ramp.outputs["Color"], mx.inputs["Factor"]); nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
    return m

def common_mats():
    M = {}
    M["eyewhite"] = mat("eyewhite", (0.93, 0.92, 0.9), rough=0.04, sss=0.2, coat=1.0)
    M["pupil"] = mat("pupil", (0.01, 0.01, 0.01), rough=0.05)
    M["mouth"] = mat("mouth", (0.07, 0.01, 0.015), rough=0.8)
    M["teeth"] = mat("teeth", (0.95, 0.93, 0.88), rough=0.3)
    M["tongue"] = mat("tongue", (0.7, 0.25, 0.28), rough=0.4)
    M["tear"] = mat("tear", (0.85, 0.92, 1.0), rough=0.02, coat=1.0, emit=(0.6, 0.75, 1.0), estr=0.6, trans=0.6)
    M["brass"] = mat("brass", (0.7, 0.55, 0.2), 0.3, metal=1.0)
    M["strap"] = mat("strap", (0.25, 0.17, 0.09), rough=0.7)
    return M

# ------------------------------------------------------------ character
# cfg keys: skin, nose, iris, hair, brow, coat [(dark),(light)], scarf (or null), webbing, hat: brodie|cap|none,
#           hat_color, height (scale), head_w (head width factor)
def build_character(name, cfg):
    M = common_mats()
    S = cfg.get("height", 1.0)
    SKIN = noise_bump(mat(name + "_skin", tuple(cfg["skin"]), rough=0.42, sss=0.3), scale=300, strength=0.04)
    NOSE = mat(name + "_nose", tuple(cfg.get("nose", cfg["skin"])), rough=0.4, sss=0.3)
    IRIS = mat(name + "_iris", tuple(cfg.get("iris", (0.22, 0.38, 0.52))), rough=0.1)
    HAIR = noise_bump(mat(name + "_hair", tuple(cfg.get("hair", (0.09, 0.055, 0.03))), rough=0.7), scale=200, strength=0.6)
    BROW = mat(name + "_brow", tuple(cfg.get("brow", cfg.get("hair", (0.18, 0.11, 0.07)))), rough=0.8)
    cd, cl = cfg.get("coat", [(0.12, 0.1, 0.05), (0.17, 0.14, 0.07)])
    COAT = noise_bump(mat(name + "_coat", tuple(cd), rough=0.95), scale=120, strength=0.35, color_mix=(tuple(cd), tuple(cl)))
    HZ = 1.62; hw = cfg.get("head_w", 1.0)
    R = {"name": name}

    head = sculpt_sphere(name + "_head", (0, 0, HZ), (0.19 * hw, 0.18, 0.215),
        [((0.62, -0.7, -0.28), 0.09, 0.35), ((-0.62, -0.7, -0.28), 0.09, 0.35),
         ((0, -0.8, -0.6), 0.05, 0.3), ((0, -0.6, 0.55), -0.04, 0.5)], jaw=cfg.get("jaw", 0.6))
    smooth(head, 1); head.data.materials.append(SKIN)
    def front_y(x, z):
        dg = bpy.context.evaluated_depsgraph_get()
        hit, loc, _, _ = head.ray_cast(Vector((x, -1.0, z - HZ)), Vector((0, 1, 0)), depsgraph=dg)
        return loc.y if hit else -0.15

    torso = empty(name + "_torso", (0, 0.03, 1.0))
    neck = empty(name + "_neck", (0, 0.02, 1.4), parent=torso)
    hp = empty(name + "_headpivot", (0, 0.0, 1.47), parent=neck)
    parent_keep(head, hp)
    R.update(torso=torso, neck=neck, head=hp)

    ny = front_y(0, HZ - 0.045)
    nose = sphere(name + "_nosem", (0, ny - 0.012, HZ - 0.045), 0.036 * cfg.get("nose_size", 1.0), (1.0, 0.9, 0.85), NOSE, parent=hp)
    for s in (-1, 1):
        sphere(name + "_ear", (s * 0.205 * hw, 0.03, HZ - 0.01), 0.055, (0.4, 0.65, 1.0), SKIN, parent=hp)
    sphere(name + "_hairm", (0, 0.035, HZ + 0.05), 0.2, (1.02 * hw, 0.98, 0.75), HAIR, parent=hp)

    EYE_R = 0.05; R["gaze"], R["lids"], R["brows"], R["brow0"] = [], [], [], []
    for s in (-1, 1):
        ex, ez = s * 0.072 * hw, HZ + 0.03
        ey = front_y(ex, ez) + EYE_R * 0.42
        sphere(name + "_eye", (ex, ey, ez), EYE_R, m=M["eyewhite"], parent=hp)
        g = empty(name + "_gaze", (ex, ey, ez), parent=hp); R["gaze"].append(g)
        sphere(name + "_iris", (ex, ey - EYE_R * 0.9, ez), EYE_R * 0.5, (1, 0.3, 1), IRIS, parent=g)
        sphere(name + "_pupil", (ex, ey - EYE_R * 1.035, ez), EYE_R * 0.24, (1, 0.25, 1), M["pupil"], seg=48, parent=g)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=EYE_R * 1.07, location=(ex, ey, ez))
        lid = bpy.context.object; lid.name = name + "_lid"
        cut(lid, lambda c: c.z >= -0.002); smooth(lid, 1)
        lid.modifiers.new("sol", "SOLIDIFY").thickness = 0.006; lid.data.materials.append(SKIN)
        lp = empty(name + "_lidpiv", (ex, ey, ez), parent=hp); parent_keep(lid, lp); R["lids"].append(lp)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=EYE_R * 1.05, location=(ex, ey, ez))
        ll = bpy.context.object; ll.name = name + "_llid"
        cut(ll, lambda c: c.z <= -EYE_R * 0.55); smooth(ll, 1); ll.data.materials.append(SKIN); parent_keep(ll, hp)
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.017, depth=0.095, rotation=(0, math.pi / 2, 0))
        br = bpy.context.object; br.name = name + "_brow"
        sd = br.modifiers.new("bend", "SIMPLE_DEFORM"); sd.deform_method = "BEND"; sd.angle = math.radians(35); sd.deform_axis = "Y"
        smooth(br, 1); br.data.materials.append(BROW)
        by = front_y(ex, ez + 0.075)
        br.location = (ex, by - 0.006, ez + 0.068); br.rotation_euler = (0, math.pi / 2, math.pi)
        bpv = empty(name + "_browpiv", (ex, by, ez + 0.068), parent=hp); parent_keep(br, bpv)
        R["brows"].append(bpv); R["brow0"].append(bpv.location.copy())

    MZ = HZ - 0.115; my = front_y(0, MZ)
    mp = empty(name + "_mouthpiv", (0, my, MZ), parent=hp)
    sphere(name + "_mouth", (0, my + 0.004, MZ), 0.062, (1.0, 0.35, 0.36), M["mouth"], parent=mp)
    sphere(name + "_teeth", (0, my - 0.004, MZ + 0.014), 0.05, (0.85, 0.3, 0.08), M["teeth"], parent=mp)
    sphere(name + "_tongue", (0, my + 0.012, MZ - 0.01), 0.035, (0.85, 0.35, 0.1), M["tongue"], parent=mp)
    R["mouth"] = mp
    tear = sphere(name + "_tear", (0.07, front_y(0.07, HZ - 0.025) - 0.004, HZ - 0.025), 0.011, (0.8, 0.6, 1.2), M["tear"], parent=hp)
    tear.scale = (0, 0, 0); R["tear"] = tear; R["tear0"] = tear.location.copy()

    hat = cfg.get("hat", "brodie")
    if hat != "none":
        HAT = noise_bump(mat(name + "_hat", tuple(cfg.get("hat_color", (0.11, 0.13, 0.08))), rough=0.55,
                             metal=0.4 if hat == "brodie" else 0.0), scale=25, strength=0.2)
        snow_top(HAT)
        hel = empty(name + "_hatpiv", (0, 0, HZ + 0.12), parent=hp)
        if hat == "brodie":
            dome = sphere(name + "_dome", (0, 0.01, HZ + 0.12), 0.225, (1.0, 1.05, 0.62), HAT, seg=48, parent=hel)
            cut(dome, lambda c: c.z >= -0.01); dome.modifiers.new("sol", "SOLIDIFY").thickness = 0.01
            bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.3, depth=0.012, location=(0, 0.01, HZ + 0.115))
            brim = bpy.context.object; brim.data.materials.append(HAT)
            bv = brim.modifiers.new("bev", "BEVEL"); bv.width = 0.005; bv.segments = 3
            for p in brim.data.polygons: p.use_smooth = True
            parent_keep(brim, hel); hel.rotation_euler = (math.radians(-8), 0, 0)
        elif hat == "cap":   # soft field cap with a band (German Feldmütze-like, no insignia)
            top = sphere(name + "_cap", (0, 0.01, HZ + 0.13), 0.215, (1.0, 1.02, 0.42), HAT, seg=48, parent=hel)
            cut(top, lambda c: c.z >= -0.02)
            bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.205, depth=0.06, location=(0, 0.01, HZ + 0.11))
            band = bpy.context.object; smooth(band, 1)
            band.data.materials.append(mat(name + "_band", tuple(cfg.get("band_color", (0.45, 0.08, 0.07))), rough=0.8))
            parent_keep(band, hel); hel.rotation_euler = (math.radians(-6), 0, 0)
        if cfg.get("chin_strap", hat == "brodie"):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.2, minor_radius=0.006, location=(0, 0.01, HZ - 0.02), rotation=(math.pi / 2, 0, 0))
            st = bpy.context.object; st.scale = (1, 1, 1.12); st.data.materials.append(M["strap"]); parent_keep(st, hp)
    if cfg.get("moustache"):
        mu = sphere(name + "_moustache", (0, my - 0.012, MZ + 0.035), 0.05, (1.2, 0.35, 0.28), HAIR, parent=hp)

    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.075, depth=0.2, location=(0, 0.02, 1.42))
    nk = bpy.context.object; nk.data.materials.append(SKIN); smooth(nk, 1); parent_keep(nk, neck)
    body = sculpt_sphere(name + "_body", (0, 0.04, 1.02), (0.34, 0.2, 0.36), [((0.8, 0, 0.55), 0.12, 0.4), ((-0.8, 0, 0.55), 0.12, 0.4)])
    smooth(body, 1); body.data.materials.append(COAT); parent_keep(body, torso)
    if cfg.get("scarf"):
        SC = noise_bump(mat(name + "_scarf", tuple(cfg["scarf"]), rough=0.95), scale=150, strength=0.5)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.1, minor_radius=0.055, location=(0, 0.01, 1.37))
        sc_ = bpy.context.object; sc_.scale = (1.15, 1.0, 0.8); smooth(sc_, 1); sc_.data.materials.append(SC); parent_keep(sc_, torso)
    else:
        bpy.ops.mesh.primitive_torus_add(major_radius=0.1, minor_radius=0.045, location=(0, 0.02, 1.35))
        co = bpy.context.object; co.scale = (1.2, 1.05, 0.7); smooth(co, 1); co.data.materials.append(COAT); parent_keep(co, torso)
    WEB = noise_bump(mat(name + "_web", tuple(cfg.get("webbing", (0.32, 0.28, 0.18))), rough=0.9), scale=200, strength=0.3)
    for sg in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.018, depth=0.7, location=(sg * 0.12, -0.165, 1.08),
                                            rotation=(math.radians(-6), math.radians(-sg * 9), 0))
        wb = bpy.context.object; wb.scale = (1.6, 0.5, 1); wb.data.materials.append(WEB); smooth(wb, 1); parent_keep(wb, torso)
    for z, yy in ((1.18, -0.175), (1.05, -0.19)):
        sphere(name + "_btn", (0.0, yy, z), 0.014, (1, 0.5, 1), M["brass"], parent=torso)
    # arms: simple sleeves hanging from the shoulders (posable by rotating the shoulder empties)
    R["arms"] = []
    for sg in (-1, 1):
        sh = empty(name + "_shoulder", (sg * 0.3, 0.04, 1.28), parent=torso)
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.075, depth=0.55, location=(sg * 0.31, 0.04, 1.02))
        arm = bpy.context.object; smooth(arm, 1); arm.data.materials.append(COAT); parent_keep(arm, sh)
        sphere(name + "_hand", (sg * 0.31, 0.04, 0.72), 0.06, (0.9, 0.8, 1.1), SKIN, parent=sh)
        R["arms"].append(sh)

    # legs: trousers + puttees + boots, planted (children of the root, not the torso, so lean does not lift the feet)
    legs = []
    BOOT = mat("boot", (0.06, 0.04, 0.03), rough=0.5)
    for sg in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.095, depth=0.42, location=(sg * 0.12, 0.04, 0.5))
        th = bpy.context.object; smooth(th, 1); th.data.materials.append(COAT); legs.append(th)
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.07, depth=0.3, location=(sg * 0.12, 0.04, 0.2))
        sh_ = bpy.context.object; smooth(sh_, 1); sh_.data.materials.append(WEB); legs.append(sh_)
        bt = sphere(name + "_boot", (sg * 0.12, -0.02, 0.05), 0.09, (0.85, 1.4, 0.6), BOOT); legs.append(bt)
    root = empty(name + "_root", (0, 0, 0)); parent_keep(torso, root)
    for l in legs: parent_keep(l, root)
    root.scale = (S, S, S); R["root"] = root
    return R

# ------------------------------------------------------------ acting (keys are absolute frames)
VIS = {"A": (0.95, 0.22), "B": (1.0, 0.6), "C": (1.05, 0.95), "D": (1.12, 1.35), "E": (0.8, 1.05),
       "F": (0.6, 0.75), "G": (1.0, 0.45), "H": (1.0, 0.8), "X": (0.9, 0.2)}
EXPR = {  # brows (inner_up, up), lids, smile
    "neutral": (0.0, 0.0, 0.3, 0.0), "sad": (1.0, 0.01, 0.38, 0.0), "moved": (0.8, 0.012, 0.3, 0.5),
    "happy": (0.15, 0.02, 0.25, 0.9), "surprised": (0.3, 0.035, 0.02, 0.0), "afraid": (0.9, 0.03, 0.05, 0.0),
    "angry": (-0.8, -0.01, 0.35, 0.0), "tired": (0.2, -0.005, 0.55, 0.0), "warm": (0.3, 0.015, 0.3, 0.6),
}
def k(o, path, f): o.keyframe_insert(path, frame=f)

def set_expr(R, f, name):
    inner, up, lid, smile = EXPR[name]
    for i, s in enumerate((-1, 1)):
        b = R["brows"][i]; L = R["brow0"][i]
        b.location = (L.x, L.y, L.z + up); k(b, "location", f)
        b.rotation_euler = (0, math.radians(-s * inner * 18), 0); k(b, "rotation_euler", f)
    lids(R, f, lid); R["_smile"] = smile

def lids(R, f, close):
    for l in R["lids"]:
        l.rotation_euler = (math.radians(-60 + close * 95), 0, 0); k(l, "rotation_euler", f)

def blink(R, f, rest=0.3):
    lids(R, f - 1, rest); lids(R, f + 2, 1.0); lids(R, f + 5, rest)

def look(R, f, x, z):
    for g in R["gaze"]:
        g.rotation_euler = (math.radians(z), 0, math.radians(-x)); k(g, "rotation_euler", f)

def head(R, f, pitch=0, roll=0, yaw=0):
    R["neck"].rotation_euler = (math.radians(pitch), math.radians(roll), math.radians(yaw)); k(R["neck"], "rotation_euler", f)

def body(R, f, lean=0, turn=0, lift=0.0):
    t = R["torso"]; t.rotation_euler = (math.radians(lean), 0, math.radians(turn)); k(t, "rotation_euler", f)
    t.location = (0, 0.03, 1.0 + lift); k(t, "location", f)

ARM = {"down": (0, 0, 0), "wave": (0, -150, 0), "reach": (-75, -10, 0), "hug": (-70, 35, 0), "raise": (0, -170, 0),
       "chest": (-60, 40, 0), "hold": (-55, 15, 0)}
def arm(R, f, side, pose):   # side: "L" (screen right, -x) or "R"
    sh = R["arms"][0 if side == "L" else 1]; s = -1 if side == "L" else 1
    x, y, z = ARM[pose]
    sh.rotation_euler = (math.radians(x), math.radians(s * -y), math.radians(z)); k(sh, "rotation_euler", f)

def mouth(R, f, v):
    sx, sz = VIS.get(v, VIS["X"]); smile = R.get("_smile", 0.0)
    R["mouth"].scale = (sx * (1 + 0.25 * smile), 1, max(sz, 0.1)); k(R["mouth"], "scale", f)

def lipsync(R, f0, cues):
    for c in cues:
        f = f0 + round(c["start"] * FPS); mouth(R, f, c["value"])
        if (c["end"] - c["start"]) * FPS > 3: mouth(R, f0 + round(c["end"] * FPS) - 1, c["value"])

def tear(R, f_start, f_end):
    t = R["tear"]; t.scale = (0, 0, 0); k(t, "scale", 0); k(t, "scale", f_start)
    t.scale = (0.8, 0.6, 1.2); k(t, "scale", f_start + 12)
    t0 = R["tear0"]; t.location = t0; k(t, "location", f_start + 16)
    t.location = (t0.x + 0.01, t0.y - 0.012, t0.z - 0.085); k(t, "location", f_end)

def idle(R, f0, f1, seed=0):
    """life layer: breath + tiny head drift + blinks every ~2.5 s"""
    rnd = random.Random(seed)
    f = f0 + rnd.randint(10, 40)
    while f < f1 - 6:
        blink(R, f, rest=EXPR["neutral"][2]); f += rnd.randint(55, 95)
