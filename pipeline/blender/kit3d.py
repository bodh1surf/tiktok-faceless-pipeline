"""Shared 3D kit for Blender videos: green theme, mannequin figures, poses, props, text.

Figures are built from smooth ellipsoids on joint empties (no armature) and posed each frame
from Python (frame_change_pre handler), so choreography is plain maths, not keyframes.
"""
import bpy, math, os
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_ANTON = os.path.join(HERE, "..", "v2", "fonts", "Anton-Regular.ttf")

def srgb(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

GREEN = srgb((0x2B / 255, 0xD9 / 255, 0x7C / 255))
RED = srgb((0xE5 / 255, 0x32 / 255, 0x2D / 255))
OFFWHITE = srgb((0.95, 0.95, 0.95))
GREY = srgb((0.33, 0.35, 0.34))
BG = srgb((0x07 / 255, 0x0A / 255, 0x08 / 255))

def clamp01(x): return max(0.0, min(1.0, x))
def ease(t):
    t = clamp01(t); return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
def ease_out_back(t):
    t = clamp01(t); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2
def lerp(a, b, u): return a + (b - a) * u
def vlerp(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))

def curve(keys, t):
    """keys: [(time, value)], eased between keys, held outside."""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            u = ease((t - t0) / max(1e-6, t1 - t0))
            return vlerp(v0, v1, u) if isinstance(v0, tuple) else lerp(v0, v1, u)
    return keys[-1][1]

def pop(t, t_in, t_out=1e9, d_in=0.35, d_out=0.3):
    """Scale for a prop that pops in (overshoot) at t_in and shrinks away at t_out."""
    if t < t_in: return 0.0001
    s = ease_out_back((t - t_in) / d_in)
    if t > t_out: s *= 1 - ease((t - t_out) / d_out)
    return max(0.0001, s)

# ---------------- scene setup ----------------
def setup_scene(W, H, FPS, total, samples=16, raytrace=True):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 1, int(round(total * FPS))
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    ee = sc.eevee
    ee.taa_render_samples = samples
    if hasattr(ee, "use_raytracing"): ee.use_raytracing = raytrace
    if hasattr(ee, "use_shadows"): ee.use_shadows = True
    world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (*BG, 1); bg.inputs[1].default_value = 1.0
    return sc

def mat(name, color, rough=0.45, emit=None, emit_str=0.0, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1)
        p.inputs["Emission Strength"].default_value = emit_str
    return m

def emission_input(m):
    return m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]

def grid_floor(size=120, fade_y=(2.0, 22.0), glow=0.9):
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, 0))
    floor = bpy.context.object
    fm = bpy.data.materials.new("Floor"); fm.use_nodes = True
    nt = fm.node_tree; N = nt.nodes; L = nt.links
    p = N["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*srgb((0.045, 0.06, 0.05)), 1)
    p.inputs["Roughness"].default_value = 0.42
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    def line(out):
        mod = N.new("ShaderNodeMath"); mod.operation = "FLOORED_MODULO"; mod.inputs[1].default_value = 1.0
        L.new(out, mod.inputs[0])
        inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
        L.new(mod.outputs[0], inv.inputs[1])
        mn = N.new("ShaderNodeMath"); mn.operation = "MINIMUM"
        L.new(mod.outputs[0], mn.inputs[0]); L.new(inv.outputs[0], mn.inputs[1])
        lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 0.012
        L.new(mn.outputs[0], lt.inputs[0]); return lt.outputs[0]
    mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
    L.new(line(sep.outputs[0]), mx.inputs[0]); L.new(line(sep.outputs[1]), mx.inputs[1])
    mr = N.new("ShaderNodeMapRange"); mr.inputs[1].default_value = fade_y[0]; mr.inputs[2].default_value = fade_y[1]
    mr.inputs[3].default_value = 1; mr.inputs[4].default_value = 0
    L.new(sep.outputs[1], mr.inputs[0])
    mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
    L.new(mx.outputs[0], mul.inputs[0]); L.new(mr.outputs[0], mul.inputs[1])
    gs = N.new("ShaderNodeMath"); gs.operation = "MULTIPLY"; gs.inputs[1].default_value = glow
    L.new(mul.outputs[0], gs.inputs[0])
    p.inputs["Emission Color"].default_value = (*GREEN, 1)
    L.new(gs.outputs[0], p.inputs["Emission Strength"])
    floor.data.materials.append(fm)
    return floor

def light(kind, name, loc, energy, color=(1, 1, 1), size=1.0, rot=None, spot_deg=30):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    if kind == "AREA": ld.size = size
    if kind == "SPOT":
        ld.spot_size = math.radians(spot_deg); ld.spot_blend = 0.35; ld.shadow_soft_size = 0.2
    o = bpy.data.objects.new(name, ld); bpy.context.collection.objects.link(o)
    o.location = loc
    if rot: o.rotation_euler = rot
    if kind == "AREA" and hasattr(o, "visible_glossy"):
        o.visible_glossy = False   # don't mirror the big light panels in the glossy floor
    return o

def empty(name, parent=None, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e)
    e.parent = parent; e.location = loc; e.rotation_mode = "XYZ"
    return e

def track(obj, target):
    c = obj.constraints.new("TRACK_TO"); c.target = target
    c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"; return c

# ---------------- primitives ----------------
def _finish(o, name, parent, m, smooth=True):
    o.name = name
    if smooth: bpy.ops.object.shade_smooth()
    if m: o.data.materials.append(m)
    o.parent = parent
    return o

def ellipsoid(name, parent, loc, scale, m, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=loc)
    o = bpy.context.object; o.scale = scale
    return _finish(o, name, parent, m)

def box(name, parent, loc, dims, m, bevel=0.0, base=False):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
    o = bpy.context.object
    if base: o.data.transform(Matrix.Translation((0, 0, 0.5)))
    o.scale = dims; o.location = loc
    if bevel:
        bm = o.modifiers.new("bev", "BEVEL"); bm.width = bevel; bm.segments = 4
        bm.use_clamp_overlap = True; bm.affect = "EDGES"
    return _finish(o, name, parent, m, smooth=bool(bevel))

def cylinder(name, parent, loc, r, depth, m, rot=(0, 0, 0), verts=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object
    return _finish(o, name, parent, m, smooth=False)

def text(name, parent, body, loc, size, m, extrude=0.03, upright=True):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body
    cu.font = bpy.data.fonts.load(FONT_ANTON, check_existing=True)
    cu.size = size; cu.extrude = extrude; cu.align_x = "CENTER"; cu.align_y = "CENTER"
    o = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(o)
    o.location = loc
    if upright: o.rotation_euler = (math.radians(90), 0, 0)
    o.data.materials.append(m); o.parent = parent
    return o

# ---------------- mannequin ----------------
def figure(name, loc, m, height=1.0, yaw=0.0):
    root = empty(name, None, loc); root.scale = (height,) * 3; root.rotation_euler[2] = yaw
    J = {"root": root, "name": name}
    pel = empty(name + "_pelvis", root, (0, 0, 0.95)); J["pelvis"] = pel
    ellipsoid(name + "_hipmesh", pel, (0, 0, 0), (0.16, 0.10, 0.11), m)
    sp = empty(name + "_spine", pel, (0, 0, 0.05)); J["spine"] = sp
    ellipsoid(name + "_waist", sp, (0, 0, 0.13), (0.13, 0.09, 0.12), m)
    ellipsoid(name + "_chest", sp, (0, 0, 0.36), (0.20, 0.12, 0.17), m)
    ellipsoid(name + "_neck", sp, (0, 0, 0.54), (0.045, 0.045, 0.06), m, 16)
    hd = empty(name + "_head", sp, (0, 0, 0.6)); J["head"] = hd
    ellipsoid(name + "_skull", hd, (0, -0.01, 0.1), (0.095, 0.11, 0.125), m)
    for s, sx in (("L", 1), ("R", -1)):
        hip = empty(f"{name}_hip{s}", pel, (0.09 * sx, 0, -0.03)); J["hip" + s] = hip
        ellipsoid(f"{name}_thigh{s}", hip, (0, 0, -0.22), (0.075, 0.075, 0.24), m)
        kn = empty(f"{name}_knee{s}", hip, (0, 0, -0.44)); J["knee" + s] = kn
        ellipsoid(f"{name}_kneeball{s}", kn, (0, 0, 0), (0.058, 0.058, 0.058), m, 16)
        ellipsoid(f"{name}_shin{s}", kn, (0, 0, -0.21), (0.06, 0.06, 0.23), m)
        an = empty(f"{name}_ankle{s}", kn, (0, 0, -0.43)); J["ankle" + s] = an
        ellipsoid(f"{name}_foot{s}", an, (0, -0.05, -0.03), (0.05, 0.11, 0.035), m, 16)
        sh = empty(f"{name}_shoulder{s}", sp, (0.22 * sx, 0, 0.44)); J["sh" + s] = sh
        ellipsoid(f"{name}_shball{s}", sh, (0, 0, 0), (0.06, 0.06, 0.06), m, 16)
        ellipsoid(f"{name}_uarm{s}", sh, (0, 0, -0.15), (0.05, 0.05, 0.16), m)
        el = empty(f"{name}_elbow{s}", sh, (0, 0, -0.30)); J["el" + s] = el
        ellipsoid(f"{name}_farm{s}", el, (0, 0, -0.13), (0.043, 0.043, 0.15), m)
        ellipsoid(f"{name}_hand{s}", el, (0, 0, -0.30), (0.04, 0.03, 0.06), m, 16)
    return J

R = math.radians
def pose(J, t, seed=0.0, walk=0.0, run=0.0, phase=0.0, cheer=0.0, sit=0.0, slump=0.0, look=(0.0, 0.0)):
    """Set every joint for time t. Blends: walk/run (0..1, with phase radians), cheer, sit, slump."""
    b = math.sin(t * 2.2 + seed) * 0.5
    mov = max(walk, run)
    amp_h, amp_a = lerp(28, 48, run / max(mov, 1e-6) if mov else 0), lerp(24, 55, run / max(mov, 1e-6) if mov else 0)
    for s, sx, off in (("L", 1, 0.0), ("R", -1, math.pi)):
        q = phase + off
        hip = mov * R(-amp_h * math.sin(q))
        knee = mov * R(8 + lerp(50, 95, run) * max(0.0, math.sin(q - 1.2)) ** 1.5 + 6 * max(0.0, -math.sin(q)))
        ank = mov * R(-10 * math.sin(q + 0.6))
        sh_x = R(2 * b) * (1 - mov) + mov * R(amp_a * math.sin(q))
        el = R(-8) - mov * R(lerp(22, 80, run) + 12 * math.sin(q))
        # sitting on the floor
        hip = lerp(hip, R(-88), sit); knee = lerp(knee, R(95), sit); ank = lerp(ank, R(-20), sit)
        sh_x = lerp(sh_x, R(-35), sit); el = lerp(el, R(-35), sit)
        # cheering: arms up and out
        sh_x = lerp(sh_x, R(-155 + 10 * math.sin(t * 9 + seed + off)), cheer)
        el = lerp(el, R(-15), cheer)
        J["hip" + s].rotation_euler = (hip, 0, 0)
        J["knee" + s].rotation_euler = (knee, 0, 0)
        J["ankle" + s].rotation_euler = (ank, 0, 0)
        J["sh" + s].rotation_euler = (sh_x, R(-6 * sx) - cheer * R(22 * sx), 0)
        J["el" + s].rotation_euler = (el, 0, 0)
    bob = mov * (0.035 * abs(math.cos(phase)) - 0.02) * (1 + run)
    J["pelvis"].location = (0, 0, lerp(0.95 - bob, 0.30, sit))
    J["pelvis"].rotation_euler = (lerp(0, R(-10), sit), mov * R(3 * math.sin(phase)), mov * R(6 * math.sin(phase)))
    lean = R(1.5 * b) * (1 - mov) + mov * R(lerp(3, 12, run)) + slump * R(22) + sit * R(18)
    J["spine"].rotation_euler = (lean, R(1.2 * math.sin(t * 0.9 + seed)) * (1 - mov), mov * R(-9 * math.sin(phase)))
    J["head"].rotation_euler = (R(4 + 2 * b) + slump * R(18) + R(look[1]), 0,
                                R(3 * math.sin(t * 0.7 + seed)) * (1 - mov) + R(look[0]))

# ---------------- props ----------------
def speech_bubble(name, parent, loc, m, dots_m=None, scale=1.0):
    g = empty(name, parent, loc); g.scale = (scale,) * 3
    ellipsoid(name + "_b", g, (0, 0, 0), (0.32, 0.06, 0.2), m)
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.07, depth=0.18, location=(-0.17, 0, -0.2),
                                    rotation=(0, R(150), 0))
    _finish(bpy.context.object, name + "_tail", g, m)
    if dots_m:
        for i in (-1, 0, 1):
            ellipsoid(f"{name}_d{i}", g, (i * 0.11, -0.065, 0), (0.035, 0.02, 0.035), dots_m, 12)
    return g
