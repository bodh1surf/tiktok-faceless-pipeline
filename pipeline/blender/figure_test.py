"""3D figure test (Blender via the free `bpy` module, Eevee).

5 s test: grey crowd stands still, the green "you" mannequin walks out toward
camera, spotlight snaps on at 2 s. Green theme from research/style-guide.md.

Usage: python figure_test.py OUT_DIR [width height fps step]
Renders PNG frames to OUT_DIR. Captions/glow/vignette are added by make_test.sh.
"""
import bpy, math, sys, random, os
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
OUT = args[0]
W, H, FPS, STEP = (int(a) for a in (args[1:5] if len(args) >= 5 else (1920, 1080, 60, 1)))
DUR = 5.0
NF = int(DUR * FPS)

GREEN = (0x2B / 255, 0xD9 / 255, 0x7C / 255)

def srgb(c):  # sRGB 0-1 -> linear
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

GREEN_L = srgb(GREEN)
OFFWHITE_L = srgb((0.95, 0.95, 0.95))
GREY_L = srgb((0.33, 0.35, 0.34))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, NF
sc.frame_step = STEP
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT.rstrip("/") + "/f_"
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
ee = sc.eevee
ee.taa_render_samples = int(os.environ.get("SAMPLES", 16))
if os.environ.get("ENGINE") == "CYCLES":
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
    sc.cycles.samples = int(os.environ.get("SAMPLES", 24)); sc.cycles.use_denoising = True
    sc.render.threads_mode = "AUTO"
for attr, val in (("use_shadows", True), ("use_raytracing", os.environ.get("RT") == "1")):
    if hasattr(ee, attr):
        setattr(ee, attr, val)
sc.render.film_transparent = False

# world: green-tinted near-black
world = bpy.data.worlds.new("W"); sc.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (*srgb((0x07 / 255, 0x0A / 255, 0x08 / 255)), 1)
bg.inputs[1].default_value = 1.0

def mat_principled(name, color, rough=0.45, emit=None, emit_str=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1)
        p.inputs["Emission Strength"].default_value = emit_str
    return m

def ease(t):  # cubic in-out
    t = max(0.0, min(1.0, t))
    return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2

# ---------------- floor with faint green grid ----------------
bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 10, 0))
floor = bpy.context.object
fm = bpy.data.materials.new("Floor"); fm.use_nodes = True
nt = fm.node_tree; N = nt.nodes; L = nt.links
p = N["Principled BSDF"]
p.inputs["Base Color"].default_value = (*srgb((0.045, 0.06, 0.05)), 1)
p.inputs["Roughness"].default_value = 0.32
tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ")
L.new(tc.outputs["Object"], sep.inputs[0])
def line(axis_out):
    mod = N.new("ShaderNodeMath"); mod.operation = "FLOORED_MODULO"; mod.inputs[1].default_value = 1.0
    L.new(axis_out, mod.inputs[0])
    inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    L.new(mod.outputs[0], inv.inputs[1])
    mn = N.new("ShaderNodeMath"); mn.operation = "MINIMUM"
    L.new(mod.outputs[0], mn.inputs[0]); L.new(inv.outputs[0], mn.inputs[1])
    lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 0.012
    L.new(mn.outputs[0], lt.inputs[0])
    return lt.outputs[0]
mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
L.new(line(sep.outputs[0]), mx.inputs[0]); L.new(line(sep.outputs[1]), mx.inputs[1])
# fade grid with distance from hero area
vl = N.new("ShaderNodeVectorMath"); vl.operation = "LENGTH"
sub = N.new("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"; sub.inputs[1].default_value = (0, 12, 0)
L.new(tc.outputs["Object"], sub.inputs[0]); L.new(sub.outputs[0], vl.inputs[0])
mr = N.new("ShaderNodeMapRange"); mr.inputs[1].default_value = 2; mr.inputs[2].default_value = 22
mr.inputs[3].default_value = 1; mr.inputs[4].default_value = 0
L.new(vl.outputs["Value"], mr.inputs[0])
mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
L.new(mx.outputs[0], mul.inputs[0]); L.new(mr.outputs[0], mul.inputs[1])
gs = N.new("ShaderNodeMath"); gs.operation = "MULTIPLY"; gs.inputs[1].default_value = 1.6
L.new(mul.outputs[0], gs.inputs[0])
p.inputs["Emission Color"].default_value = (*GREEN_L, 1)
L.new(gs.outputs[0], p.inputs["Emission Strength"])
floor.data.materials.append(fm)

# ---------------- mannequin ----------------
def ellipsoid(name, parent, loc, scale, mat, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1)
    o = bpy.context.object; o.name = name
    o.scale = scale; o.location = loc
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    o.parent = parent
    return o

def joint(name, parent, loc):
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    e.parent = parent; e.location = loc
    e.rotation_mode = "XYZ"
    return e

def figure(name, loc, mat, height=1.0):
    root = joint(name, None, loc); root.scale = (height,) * 3
    J = {"root": root}
    pel = joint(name + "_pelvis", root, (0, 0, 0.95)); J["pelvis"] = pel
    ellipsoid(name + "_hipmesh", pel, (0, 0, 0), (0.16, 0.10, 0.11), mat)
    sp = joint(name + "_spine", pel, (0, 0, 0.05)); J["spine"] = sp
    ellipsoid(name + "_waist", sp, (0, 0, 0.13), (0.13, 0.09, 0.12), mat)
    ellipsoid(name + "_chest", sp, (0, 0, 0.36), (0.20, 0.12, 0.17), mat)
    ellipsoid(name + "_neck", sp, (0, 0, 0.54), (0.045, 0.045, 0.06), mat, 16)
    hd = joint(name + "_head", sp, (0, 0, 0.6)); J["head"] = hd
    ellipsoid(name + "_skull", hd, (0, -0.01, 0.1), (0.095, 0.11, 0.125), mat)
    for s, sx in (("L", 1), ("R", -1)):
        hip = joint(f"{name}_hip{s}", pel, (0.09 * sx, 0, -0.03)); J["hip" + s] = hip
        ellipsoid(f"{name}_thigh{s}", hip, (0, 0, -0.22), (0.075, 0.075, 0.24), mat)
        kn = joint(f"{name}_knee{s}", hip, (0, 0, -0.44)); J["knee" + s] = kn
        ellipsoid(f"{name}_kneeball{s}", kn, (0, 0, 0), (0.058, 0.058, 0.058), mat, 16)
        ellipsoid(f"{name}_shin{s}", kn, (0, 0, -0.21), (0.06, 0.06, 0.23), mat)
        an = joint(f"{name}_ankle{s}", kn, (0, 0, -0.43)); J["ankle" + s] = an
        ellipsoid(f"{name}_foot{s}", an, (0, -0.05, -0.03), (0.05, 0.11, 0.035), mat, 16)
        sh = joint(f"{name}_shoulder{s}", sp, (0.22 * sx, 0, 0.44)); J["sh" + s] = sh
        ellipsoid(f"{name}_shball{s}", sh, (0, 0, 0), (0.06, 0.06, 0.06), mat, 16)
        sh.rotation_euler[1] = math.radians(-6 * sx)
        ellipsoid(f"{name}_uarm{s}", sh, (0, 0, -0.15), (0.05, 0.05, 0.16), mat)
        el = joint(f"{name}_elbow{s}", sh, (0, 0, -0.30)); J["el" + s] = el
        ellipsoid(f"{name}_farm{s}", el, (0, 0, -0.13), (0.043, 0.043, 0.15), mat)
        ellipsoid(f"{name}_hand{s}", el, (0, 0, -0.30), (0.04, 0.03, 0.06), mat, 16)
    return J

def key(o, path, frame):
    o.keyframe_insert(data_path=path, frame=frame)

def pose_idle(J, f, t, seed):
    """Subtle breathing sway so nothing is ever fully still."""
    b = math.sin(t * 2.2 + seed) * 0.5
    J["spine"].rotation_euler = (math.radians(1.5 * b), math.radians(1.2 * math.sin(t * 0.9 + seed)), 0)
    J["head"].rotation_euler = (math.radians(4 + 2 * b), 0, math.radians(3 * math.sin(t * 0.7 + seed)))
    for s in "LR":
        J["sh" + s].rotation_euler[0] = math.radians(2 * b)
        J["el" + s].rotation_euler[0] = math.radians(-8)
        J["hip" + s].rotation_euler[0] = 0; J["knee" + s].rotation_euler[0] = 0
    for k in ("spine", "head", "shL", "shR", "elL", "elR"):
        key(J[k], "rotation_euler", f)

def pose_walk(J, f, ph, blend):
    """Walk cycle. ph = phase radians, blend 0..1 eases in from idle."""
    a = blend
    for s, off in (("L", 0.0), ("R", math.pi)):
        q = ph + off
        J["hip" + s].rotation_euler[0] = a * math.radians(-28 * math.sin(q))
        knee = 8 + 50 * max(0.0, math.sin(q - 1.2)) ** 1.5 + 6 * max(0.0, -math.sin(q))
        J["knee" + s].rotation_euler[0] = a * math.radians(knee)
        J["ankle" + s].rotation_euler[0] = a * math.radians(-10 * math.sin(q + 0.6))
        J["sh" + s].rotation_euler[0] = a * math.radians(24 * math.sin(q))
        J["el" + s].rotation_euler[0] = math.radians(-8) - a * math.radians(22 + 12 * math.sin(q))
        for k in ("hip", "knee", "ankle", "sh", "el"):
            key(J[k + s], "rotation_euler", f)
    J["pelvis"].location[2] = 0.95 - a * (0.035 * abs(math.cos(ph)) - 0.02)
    J["pelvis"].rotation_euler = (0, a * math.radians(3 * math.sin(ph)), a * math.radians(6 * math.sin(ph)))
    J["spine"].rotation_euler = (math.radians(a * -4), 0, a * math.radians(-9 * math.sin(ph)))
    J["head"].rotation_euler = (math.radians(4), 0, a * math.radians(4 * math.sin(ph)))
    for k in ("pelvis",):
        key(J[k], "location", f); key(J[k], "rotation_euler", f)
    key(J["spine"], "rotation_euler", f); key(J["head"], "rotation_euler", f)

# materials
crowd_mat = mat_principled("Crowd", GREY_L, 0.6)
hero_mat = mat_principled("Hero", OFFWHITE_L, 0.35, emit=GREEN_L, emit_str=0.0)
hero_p = hero_mat.node_tree.nodes["Principled BSDF"]

# crowd: rows of grey figures facing camera
random.seed(4)
crowd = []
HERO_START = Vector((0.0, 5.0, 0))
spots = []
for row, (y, xs) in enumerate(((4.2, (-2.6, -1.3, 1.3, 2.6)), (5.0, (-3.4, -1.9, 1.9, 3.4)),
                                (6.4, (-4.2, -2.8, -1.4, 0.0, 1.4, 2.8, 4.2)),
                                (8.0, (-5.0, -3.3, -1.6, 0.6, 2.2, 3.9, 5.6)))):
    for x in xs:
        spots.append((x + random.uniform(-0.25, 0.25), y + random.uniform(-0.3, 0.3)))
for i, (x, y) in enumerate(spots):
    J = figure(f"c{i}", (x, y, 0), crowd_mat, random.uniform(0.93, 1.05))
    J["root"].rotation_euler[2] = math.radians(random.uniform(-12, 12))
    crowd.append((J, random.uniform(0, 6)))

hero = figure("hero", HERO_START, hero_mat, 1.0)

WALK_START, WALK_SPEED, CADENCE = 0.9, 1.05, 1.0 / 1.1  # s, m/s, cycles/s
STRIDE = WALK_SPEED / CADENCE
for f in range(1, NF + 1, max(1, STEP if STEP > 2 else 2)):
    t = (f - 1) / FPS
    for J, seed in crowd:
        pose_idle(J, f, t, seed)
    if t < WALK_START:
        pose_idle(hero, f, t, 1.3)
        dist = 0.0; ph = 0.0
        a = 0.0
    else:
        tw = t - WALK_START
        a = ease(tw / 0.6)
        # distance with eased start
        dist = WALK_SPEED * (tw - 0.3 * (1 - a)) if tw > 0.3 else WALK_SPEED * tw * tw / 0.6 * 0.5
        dist = max(0.0, dist)
        ph = 2 * math.pi * dist / STRIDE
        pose_walk(hero, f, ph, a)
    hero["root"].location = HERO_START - Vector((0, dist, 0))
    key(hero["root"], "location", f)

# hero lights up green at the spotlight snap
SNAP = 2.0
def hero_glow(t):
    return 0.0 if t < SNAP else 1.4 * ease((t - SNAP) / 0.25) - 0.4 * ease((t - SNAP - 0.25) / 0.6)
for f in range(1, NF + 1):
    t = (f - 1) / FPS
    hero_p.inputs["Emission Strength"].default_value = max(0.0, hero_glow(t))
    hero_p.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)

# ---------------- lights ----------------
def add_light(kind, name, loc, energy, color=(1, 1, 1), size=1.0, rot=None):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    if kind == "AREA": ld.size = size
    if kind == "SPOT":
        ld.spot_size = math.radians(30); ld.spot_blend = 0.35; ld.shadow_soft_size = 0.2
    o = bpy.data.objects.new(name, ld); bpy.context.collection.objects.link(o)
    o.location = loc
    if rot: o.rotation_euler = rot
    return o

# dim cool fill on the crowd
add_light("AREA", "fill", (0, -2, 6), 220, srgb((0.75, 0.9, 0.82)), 10, (math.radians(25), 0, 0))
# green rim from behind
rim = add_light("AREA", "rim", (0, 12, 3.5), 900, GREEN_L, 6, (math.radians(-70), 0, 0))
# key spotlight following the hero, snaps on
spot = add_light("SPOT", "spot", (0, 3.2, 6.8), 0, (1, 1, 1))
tr = spot.constraints.new("TRACK_TO"); tr.target = hero["pelvis"]
tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
spot.parent = hero["root"]; spot.location = (0, 0.5, 6.8)
for f in range(1, NF + 1):
    t = (f - 1) / FPS
    spot.data.energy = 0 if t < SNAP else 2600 * (1 + 0.6 * max(0, 1 - (t - SNAP) / 0.18))
    spot.data.keyframe_insert("energy", frame=f)

# fake volumetric light cone (cheap, no volumetrics)
bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=1.35, radius2=0.08, depth=6.8, end_fill_type="NOTHING",
                                location=(0, 0, 3.4))
cone = bpy.context.object; cone.parent = hero["root"]; cone.location = (0, 0.1, 3.4)
bpy.ops.object.shade_smooth()
cm = bpy.data.materials.new("Cone"); cm.use_nodes = True
cn = cm.node_tree.nodes; cl = cm.node_tree.links
for n in list(cn):
    if n.type == "BSDF_PRINCIPLED": cn.remove(n)
out = cn["Material Output"]
em = cn.new("ShaderNodeEmission"); em.inputs[0].default_value = (*srgb((0.85, 1.0, 0.92)), 1)
trn = cn.new("ShaderNodeBsdfTransparent")
mix = cn.new("ShaderNodeMixShader")
lw = cn.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = 0.6
inv = cn.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1
cl.new(lw.outputs["Facing"], inv.inputs[1])
tc2 = cn.new("ShaderNodeTexCoord"); sp2 = cn.new("ShaderNodeSeparateXYZ")
cl.new(tc2.outputs["Generated"], sp2.inputs[0])
fz = cn.new("ShaderNodeMapRange"); fz.inputs[1].default_value = 0; fz.inputs[2].default_value = 1
fz.inputs[3].default_value = 1.0; fz.inputs[4].default_value = 0.25
cl.new(sp2.outputs[2], fz.inputs[0])
fb = cn.new("ShaderNodeMapRange"); fb.inputs[1].default_value = 0.0; fb.inputs[2].default_value = 0.3
fb.inputs[3].default_value = 0.0; fb.inputs[4].default_value = 1.0
cl.new(sp2.outputs[2], fb.inputs[0])
fzz = cn.new("ShaderNodeMath"); fzz.operation = "MULTIPLY"
cl.new(fz.outputs[0], fzz.inputs[0]); cl.new(fb.outputs[0], fzz.inputs[1])
m1 = cn.new("ShaderNodeMath"); m1.operation = "MULTIPLY"
cl.new(inv.outputs[0], m1.inputs[0]); cl.new(fzz.outputs[0], m1.inputs[1])
amt = cn.new("ShaderNodeMath"); amt.operation = "MULTIPLY"; amt.inputs[1].default_value = 0.0
cl.new(m1.outputs[0], amt.inputs[0])
cl.new(amt.outputs[0], mix.inputs[0])
cl.new(trn.outputs[0], mix.inputs[1]); cl.new(em.outputs[0], mix.inputs[2])
cl.new(mix.outputs[0], out.inputs[0])
if hasattr(cm, "surface_render_method"): cm.surface_render_method = "BLENDED"
cone.data.materials.append(cm)
cone.visible_shadow = False
for f in range(1, NF + 1):
    t = (f - 1) / FPS
    amt.inputs[1].default_value = 0 if t < SNAP else 0.16 * ease((t - SNAP) / 0.12) - 0.08 * ease((t - SNAP - 0.15) / 0.5)
    amt.inputs[1].keyframe_insert("default_value", frame=f)

# drifting dust specks in the light
dust_mat = mat_principled("Dust", OFFWHITE_L, 0.5, emit=srgb((0.8, 1, 0.9)), emit_str=1.2)
random.seed(9)
for i in range(28):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(0.006, 0.014))
    d = bpy.context.object; d.data.materials.append(dust_mat); d.visible_shadow = False
    x0, y0, z0 = random.uniform(-1.6, 1.6), random.uniform(0.5, 5.5), random.uniform(0.3, 2.6)
    vx, vz = random.uniform(-0.08, 0.08), random.uniform(0.02, 0.1)
    for f in (1, NF):
        t = (f - 1) / FPS
        d.location = (x0 + vx * t, y0, z0 + vz * t); key(d, "location", f)

# ---------------- camera: slow push-in + drift ----------------
cd = bpy.data.cameras.new("cam"); cd.lens = 38
cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.2
cam = bpy.data.objects.new("cam", cd); bpy.context.collection.objects.link(cam); sc.camera = cam
aim = joint("aim", None, (0, 4, 1.05))
cd.dof.focus_object = hero["chest"] if "chest" in hero else hero["spine"]
cd.dof.focus_object = hero["spine"]
tc3 = cam.constraints.new("TRACK_TO"); tc3.target = aim; tc3.track_axis = "TRACK_NEGATIVE_Z"; tc3.up_axis = "UP_Y"
for f in range(1, NF + 1, 2):
    t = (f - 1) / FPS
    u = ease(t / DUR)
    cam.location = (0.9 - 1.5 * u, -5.2 + 1.3 * u, 1.05 + 0.15 * math.sin(t * 0.8))
    key(cam, "location", f)
    hy = hero["root"].location  # aim slightly ahead of crowd, follows hero
    aim.location = (0, 4.4 - 1.6 * ease((t - 0.9) / 4.1), 1.1 - 0.05 * u)
    key(aim, "location", f)
# depsgraph needs hero location per frame for aim; aim uses its own keys above
for f in range(1, NF + 1):
    pass

import os
if os.environ.get("ONLY"):
    sc.frame_set(int(os.environ["ONLY"])); sc.render.filepath = OUT.rstrip("/") + "/single.png"
    bpy.ops.render.render(write_still=True)
else:
    sc.frame_start = int(os.environ.get("FS", 1)); sc.frame_end = int(os.environ.get("FE", NF))
    bpy.ops.render.render(animation=True)
print("DONE", NF, "frames")
