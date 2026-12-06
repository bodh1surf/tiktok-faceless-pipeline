"""Neon-outline 3D kit (v2 3D look, 2026-12-06).

Look (research/3d/README.md, @richardknows22 style): near-black objects with glowing outline edges,
a glossy black mirror floor, a star void, compositor bloom, data as 3D objects (bars, glass slabs,
year gates, a rising chart). Detail comes from light, not polygons.

Rules that fix the o09-3d problems:
- Outlines come from a Wireframe modifier that KEEPS the faces (material 0 = dark glossy body,
  material 1 = emission edge). So every object reads as a clean line drawing with depth.
- Bars/charts grow by moving mesh vertices (set_bar_height), never by scaling, so edge thickness
  stays constant and a bar that hasn't started is hidden (no flat glowing slabs).
- Figures use a rim-light shader (dark body + glowing silhouette edge), not grey clay.
"""
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_ANTON = os.path.join(HERE, "..", "v2", "fonts", "Anton-Regular.ttf")
R = math.radians

def srgb(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)
def hexc(h):
    h = h.lstrip("#"); return srgb(tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))

# Theme: black + gold, white for "you"/neutral, red for loss. (Owner: test many colour themes.)
THEMES = {
    "gold":  dict(accent=hexc("FFC94A"), neutral=hexc("F4F1E8"), loss=hexc("FF3B30"), gain=hexc("FFC94A"), bg=hexc("030304")),
    "white": dict(accent=hexc("FFFFFF"), neutral=hexc("9A9A9A"), loss=hexc("FF3B30"), gain=hexc("FFFFFF"), bg=hexc("020202")),
    "red":   dict(accent=hexc("FF2E2E"), neutral=hexc("F2F2F2"), loss=hexc("FF2E2E"), gain=hexc("F2F2F2"), bg=hexc("030202")),
}

def clamp01(x): return max(0.0, min(1.0, x))
def ease(t):
    t = clamp01(t); return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
def ease_out(t):
    t = clamp01(t); return 1 - (1 - t) ** 3
def ease_out_back(t, k=1.70158):
    t = clamp01(t); return 1 + (k + 1) * (t - 1) ** 3 + k * (t - 1) ** 2
def lerp(a, b, u): return a + (b - a) * u
def vlerp(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))
def curve(keys, t, fn=ease):
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            u = fn((t - t0) / max(1e-6, t1 - t0))
            return vlerp(v0, v1, u) if isinstance(v0, tuple) else lerp(v0, v1, u)
    return keys[-1][1]
def pop(t, t_in, t_out=1e9, d_in=0.45, d_out=0.35):
    if t < t_in or t > t_out + d_out: return 0.0
    s = ease_out_back((t - t_in) / d_in)
    if t > t_out: s *= 1 - ease((t - t_out) / d_out)
    return max(0.0, s)

def show(o, on):
    """Hide/show an object and all its children for render."""
    for x in [o] + list(o.children_recursive):
        x.hide_render = not on; x.hide_viewport = not on

# ---------------- scene ----------------
def setup(W, H, FPS, total, theme="gold", samples=16, engine=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    T = THEMES[theme]
    engine = engine or os.environ.get("ENGINE", "EEVEE")
    sc.render.resolution_x, sc.render.resolution_y = W, H
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 1, int(round(total * FPS))
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    if engine == "CYCLES":
        sc.render.engine = "CYCLES"; sc.cycles.samples = samples; sc.cycles.use_denoising = True
        sc.cycles.max_bounces = 4; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 4
        sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
    else:
        sc.render.engine = "BLENDER_EEVEE"
        ee = sc.eevee; ee.taa_render_samples = samples
        if hasattr(ee, "use_raytracing"):
            ee.use_raytracing = True
            ro = ee.ray_tracing_options
            if hasattr(ro, "resolution_scale"): ro.resolution_scale = "2"
            if hasattr(ro, "screen_trace_quality"): ro.screen_trace_quality = 0.5
        if hasattr(ee, "use_shadows"): ee.use_shadows = True
    world = bpy.data.worlds.new("W"); sc.world = world; world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (*T["bg"], 1); bg.inputs[1].default_value = 1.0
    bloom(sc)
    return sc, T

def bloom(sc, threshold=0.9, strength=0.55, size=0.75):
    """Compositor glare (bloom) so emissive edges glow like neon."""
    ng = bpy.data.node_groups.new("Comp", "CompositorNodeTree")
    ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    N = ng.nodes; L = ng.links
    rl = N.new("CompositorNodeRLayers")
    gl = N.new("CompositorNodeGlare")
    gl.inputs["Type"].default_value = "Bloom"
    gl.inputs["Quality"].default_value = "High"
    gl.inputs["Threshold"].default_value = threshold
    gl.inputs["Strength"].default_value = strength
    gl.inputs["Size"].default_value = size
    out = N.new("NodeGroupOutput")
    L.new(rl.outputs["Image"], gl.inputs["Image"]); L.new(gl.outputs["Image"], out.inputs[0])
    sc.compositing_node_group = ng

# ---------------- materials ----------------
def mat_body(name, tint=(0.008, 0.008, 0.01), rough=0.18, metal=0.0, coat=0.6):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*tint, 1)
    p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
    if "Coat Weight" in p.inputs: p.inputs["Coat Weight"].default_value = coat
    return m

def mat_emit(name, color, strength=6.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N):
        if n.type == "BSDF_PRINCIPLED": N.remove(n)
    e = N.new("ShaderNodeEmission"); e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = strength
    L.new(e.outputs[0], N["Material Output"].inputs[0])
    return m

def emit_strength(m): return m.node_tree.nodes["Emission"].inputs[1]
def emit_color(m): return m.node_tree.nodes["Emission"].inputs[0]

def mat_glass(name, tint, alpha=0.18, emit=0.15):
    """Dark tinted glass for data slabs (see-through, faint inner glow)."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*tint, 1)
    p.inputs["Roughness"].default_value = 0.08
    p.inputs["Alpha"].default_value = alpha
    p.inputs["Emission Color"].default_value = (*tint, 1); p.inputs["Emission Strength"].default_value = emit
    if hasattr(m, "surface_render_method"): m.surface_render_method = "BLENDED"
    return m

def mat_rim(name, rim, core=(0.01, 0.01, 0.012), rim_str=5.0, power=0.25):
    """Figure material: dark body, glowing silhouette edge (Layer Weight facing)."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    p = N["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*core, 1); p.inputs["Roughness"].default_value = 0.35
    lw = N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = power
    ramp = N.new("ShaderNodeMapRange"); ramp.inputs[1].default_value = 0.35; ramp.inputs[2].default_value = 0.95
    ramp.inputs[3].default_value = 0.0; ramp.inputs[4].default_value = rim_str
    L.new(lw.outputs["Facing"], ramp.inputs[0])
    p.inputs["Emission Color"].default_value = (*rim, 1)
    L.new(ramp.outputs[0], p.inputs["Emission Strength"])
    m["rim_node"] = ramp.name
    return m

def rim_strength(m): return m.node_tree.nodes[m["rim_node"]].inputs[4]

# ---------------- neon outline ----------------
def neon(o, edge_mat, body_mat=None, thick=0.022):
    """Keep faces (body) + add glowing edges with a Wireframe modifier (material slot 1)."""
    o.data.materials.clear()
    o.data.materials.append(body_mat or mat_body(o.name + "_body"))
    o.data.materials.append(edge_mat)
    w = o.modifiers.new("neon", "WIREFRAME")
    w.thickness = thick; w.use_replace = False; w.material_offset = 1
    w.use_even_offset = True; w.use_boundary = True
    return o

def link(o, parent=None):
    bpy.context.collection.objects.link(o); o.parent = parent; return o

def empty(name, parent=None, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); link(e, parent); e.location = loc; return e

def mesh_from_bm(name, bm, parent=None, loc=(0, 0, 0)):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); link(o, parent); o.location = loc
    return o

def box_mesh(name, dims, parent=None, loc=(0, 0, 0), base=True):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector((v.co.x * dims[0], v.co.y * dims[1], (v.co.z + (0.5 if base else 0)) * dims[2]))
    return mesh_from_bm(name, bm, parent, loc)

def prism(name, profile_xz, depth, parent=None, loc=(0, 0, 0)):
    """Extrude a side profile [(x, z)...] along Y (depth). Wire = profile outline + one line per corner."""
    bm = bmesh.new()
    a = [bm.verts.new((x, -depth / 2, z)) for x, z in profile_xz]
    b = [bm.verts.new((x, depth / 2, z)) for x, z in profile_xz]
    bm.faces.new(a[::-1]); bm.faces.new(b)
    n = len(a)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.normal_update()
    return mesh_from_bm(name, bm, parent, loc)

def ring(name, r, minor, parent, loc, rot, m, seg=48):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=minor, major_segments=seg, minor_segments=8,
                                     location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); o.parent = parent
    bpy.ops.object.shade_smooth(); return o

def disc(name, r, depth, parent, loc, rot, m, seg=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); o.parent = parent
    return o

# ---------------- environment ----------------
def mirror_floor(T, size=600, grid=2.0, grid_alpha=0.035):
    """Glossy black floor with mirror reflections and a faint accent grid that fades with distance."""
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, 0))
    fl = bpy.context.object; fl.name = "floor"
    m = bpy.data.materials.new("Floor"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    p = N["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.004, 0.004, 0.005, 1)
    p.inputs["Roughness"].default_value = 0.07
    p.inputs["Specular IOR Level"].default_value = 0.65
    # subtle roughness variation (wet asphalt look)
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35
    rr = N.new("ShaderNodeMapRange"); rr.inputs[3].default_value = 0.04; rr.inputs[4].default_value = 0.16
    L.new(nz.outputs[0], rr.inputs[0]); L.new(rr.outputs[0], p.inputs["Roughness"])
    # grid lines
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
    def line(o):
        d = N.new("ShaderNodeMath"); d.operation = "DIVIDE"; d.inputs[1].default_value = grid; L.new(o, d.inputs[0])
        fr = N.new("ShaderNodeMath"); fr.operation = "PINGPONG"; fr.inputs[1].default_value = 0.5; L.new(d.outputs[0], fr.inputs[0])
        lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = 0.008; L.new(fr.outputs[0], lt.inputs[0])
        return lt.outputs[0]
    mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
    L.new(line(sep.outputs[0]), mx.inputs[0]); L.new(line(sep.outputs[1]), mx.inputs[1])
    cdat = N.new("ShaderNodeCameraData")
    fade = N.new("ShaderNodeMapRange"); fade.inputs[1].default_value = 4; fade.inputs[2].default_value = 38
    fade.inputs[3].default_value = 1; fade.inputs[4].default_value = 0
    L.new(cdat.outputs["View Distance"], fade.inputs[0])
    mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; L.new(mx.outputs[0], mul.inputs[0]); L.new(fade.outputs[0], mul.inputs[1])
    gs = N.new("ShaderNodeMath"); gs.operation = "MULTIPLY"; gs.inputs[1].default_value = grid_alpha * 8
    L.new(mul.outputs[0], gs.inputs[0])
    p.inputs["Emission Color"].default_value = (*T["accent"], 1)
    L.new(gs.outputs[0], p.inputs["Emission Strength"])
    fl.data.materials.append(m)
    return fl

def stars(n=500, r=(60, 110), seed=7, strength=3.0):
    random.seed(seed)
    m = mat_emit("star", (1, 1, 1), strength)
    bm = bmesh.new()
    for _ in range(n):
        th = random.uniform(0, 2 * math.pi); ph = random.uniform(R(4), R(70)); rad = random.uniform(*r)
        c = Vector((rad * math.cos(th) * math.cos(ph), rad * math.sin(th) * math.cos(ph), rad * math.sin(ph)))
        s = random.uniform(0.05, 0.16)
        g = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=s)
        bmesh.ops.translate(bm, vec=c, verts=g["verts"])
    o = mesh_from_bm("stars", bm); o.data.materials.append(m)
    return o

def light(kind, name, loc, energy, color=(1, 1, 1), size=1.0, rot=(0, 0, 0)):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    if kind == "AREA": ld.size = size
    o = bpy.data.objects.new(name, ld); link(o); o.location = loc; o.rotation_euler = rot
    if hasattr(o, "visible_glossy"): o.visible_glossy = False
    return o

# ---------------- props ----------------
def text(name, body, size, m, parent=None, loc=(0, 0, 0), extrude=0.02, upright=True, align="CENTER"):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body
    cu.font = bpy.data.fonts.load(FONT_ANTON, check_existing=True)
    cu.size = size; cu.extrude = extrude; cu.align_x = align; cu.align_y = "CENTER"
    o = bpy.data.objects.new(name, cu); link(o, parent); o.location = loc
    if upright: o.rotation_euler = (R(90), 0, 0)
    o.data.materials.append(m)
    return o

CAR_PROFILES = {
    # side profiles (x forward, z up), metres; wheel centres x, radius
    "sedan": dict(p=[(-2.3, 0.32), (2.25, 0.32), (2.35, 0.62), (2.2, 0.78), (0.95, 0.88), (0.35, 1.38),
                     (-1.05, 1.40), (-1.75, 0.95), (-2.35, 0.88)], w=(1.45, -1.45), r=0.36, depth=1.8,
                 win=[(0.78, 0.92), (0.30, 1.30), (-0.30, 1.32), (-0.30, 0.92)],
                 win2=[(-0.42, 0.92), (-0.42, 1.32), (-1.0, 1.32), (-1.55, 0.94)]),
    "suv":   dict(p=[(-2.45, 0.42), (2.4, 0.42), (2.5, 0.78), (2.35, 1.05), (1.25, 1.18), (0.75, 1.82),
                     (-2.35, 1.86), (-2.5, 1.25)], w=(1.55, -1.6), r=0.46, depth=1.95,
                 win=[(1.05, 1.24), (0.62, 1.72), (-0.35, 1.74), (-0.35, 1.24)],
                 win2=[(-0.5, 1.24), (-0.5, 1.74), (-2.15, 1.76), (-2.15, 1.24)]),
    "old":   dict(p=[(-1.9, 0.30), (1.85, 0.30), (1.92, 0.70), (1.0, 0.76), (0.55, 1.30), (-1.25, 1.30),
                     (-1.88, 0.80)], w=(1.2, -1.2), r=0.32, depth=1.6,
                 win=[(0.85, 0.80), (0.48, 1.22), (-0.25, 1.22), (-0.25, 0.80)],
                 win2=[(-0.38, 0.80), (-0.38, 1.22), (-1.12, 1.22), (-1.12, 0.80)]),
}

def car(name, kind, edge_m, loc=(0, 0, 0), yaw=0.0, paint=None):
    """Neon outline car: extruded body, glass windows, glowing wheel rims, lit head/tail lights."""
    P = CAR_PROFILES[kind]
    root = empty(name, None, loc); root.rotation_euler[2] = yaw
    body = prism(name + "_body", P["p"], P["depth"], root)
    neon(body, edge_m, paint or mat_body(name + "_paint", rough=0.12, coat=1.0))
    glass = mat_glass(name + "_glass", (0.25, 0.28, 0.32), alpha=0.35, emit=0.0)
    for k in ("win", "win2"):
        for side in (-1, 1):
            w = prism(f"{name}_{k}{side}", P[k], 0.02, root, (0, side * (P["depth"] / 2 + 0.006), 0))
            w.data.materials.append(glass)
    tyre = mat_body(name + "_tyre", (0.003, 0.003, 0.003), rough=0.6, coat=0)
    hub = mat_body(name + "_hub", (0.25, 0.25, 0.27), rough=0.25, metal=1.0, coat=0)
    wheels = []
    for wx in P["w"]:
        for side in (-1, 1):
            y = side * (P["depth"] / 2 - 0.12)
            wh = empty(f"{name}_wh{wx}{side}", root, (wx, y, P["r"]))
            disc(f"{name}_tyre{wx}{side}", P["r"], 0.3, wh, (0, 0, 0), (R(90), 0, 0), tyre)
            ring(f"{name}_rim{wx}{side}", P["r"] * 0.92, 0.018, wh, (0, side * 0.16, 0), (R(90), 0, 0), edge_m)
            ring(f"{name}_hubring{wx}{side}", P["r"] * 0.5, 0.012, wh, (0, side * 0.16, 0), (R(90), 0, 0), edge_m)
            d = disc(f"{name}_hub{wx}{side}", P["r"] * 0.48, 0.02, wh, (0, side * 0.15, 0), (R(90), 0, 0), hub, 6)
            wheels.append(wh)
    head = mat_emit(name + "_head", (1, 0.95, 0.85), 18)
    tail = mat_emit(name + "_tail", srgb((1.0, 0.08, 0.05)), 14)
    fx = max(x for x, z in P["p"]); bx = min(x for x, z in P["p"])
    hz = [z for x, z in P["p"] if x == fx][0] + 0.18
    for side in (-1, 1):
        y = side * (P["depth"] / 2 - 0.25)
        b = box_mesh(f"{name}_hl{side}", (0.05, 0.3, 0.07), root, (fx + 0.08, y, hz), base=False); b.data.materials.append(head)
        b = box_mesh(f"{name}_tl{side}", (0.05, 0.32, 0.06), root, (bx - 0.02, y, hz + 0.18), base=False); b.data.materials.append(tail)
    root["wheels"] = [w.name for w in wheels]; root["r"] = P["r"]
    return root

def spin_wheels(root, dist):
    for n in root["wheels"]:
        bpy.data.objects[n].rotation_euler[1] = dist / root["r"]

def bar(name, w, d, edge_m, body_m=None, parent=None, loc=(0, 0, 0)):
    o = box_mesh(name, (w, d, 1.0), parent, loc, base=True)
    neon(o, edge_m, body_m or mat_glass(name + "_g", (0.6, 0.45, 0.1), 0.12, 0.25))
    o["top"] = [v.index for v in o.data.vertices if v.co.z > 0.5]
    return o

def set_bar_height(o, h):
    """Grow by moving the top vertices (keeps edge thickness constant). h<=0 hides the bar."""
    show(o, h > 0.004)
    h = max(h, 0.004)
    for i in o["top"]: o.data.vertices[i].co.z = h
    o.data.update()

def slab(name, w, h, label, edge_m, text_m, tint, parent=None, loc=(0, 0, 0), size=None, d=0.12):
    """Glass data slab with neon edge and a label on its front face (like Richard's 'TAXABLE INCOME')."""
    g = empty(name, parent, loc)
    s = box_mesh(name + "_slab", (w, d, h), g, (0, 0, -h / 2), base=True)
    neon(s, edge_m, mat_glass(name + "_glass", tint, 0.10, 0.05), thick=0.02)
    if label:
        text(name + "_t", label, size or h * 0.5, text_m, g, (0, -d / 2 - 0.02, -size * 0.05 if size else 0), 0.005)
    return g

def coin(name, r, edge_m, parent=None, loc=(0, 0, 0)):
    g = empty(name, parent, loc)
    gold = mat_body(name + "_gold", srgb((0.5, 0.36, 0.08)), rough=0.2, metal=1.0, coat=0)
    disc(name + "_d", r, r * 0.18, g, (0, 0, 0), (R(90), 0, 0), gold, 40)
    for s in (-1, 1):
        ring(name + f"_r{s}", r * 0.97, r * 0.035, g, (0, s * r * 0.09, 0), (R(90), 0, 0), edge_m)
        ring(name + f"_i{s}", r * 0.7, r * 0.02, g, (0, s * r * 0.09, 0), (R(90), 0, 0), edge_m)
    return g

def house(name, edge_m, parent=None, loc=(0, 0, 0), w=2.4, d=2.4, h=1.7, roof=1.0):
    g = empty(name, parent, loc)
    p = [(-w / 2, 0), (w / 2, 0), (w / 2, h), (0, h + roof), (-w / 2, h)]
    b = prism(name + "_b", p, d, g); b.rotation_euler[2] = R(90)
    neon(b, edge_m)
    win = mat_emit(name + "_win", srgb((1.0, 0.82, 0.5)), 2.5)
    for x in (-0.55, 0.55):
        q = box_mesh(f"{name}_w{x}", (0.42, 0.04, 0.42), g, (-d / 2 - 0.01, x, 0.95), base=False)
        q.rotation_euler[2] = R(90); q.data.materials.append(win)
    door = box_mesh(name + "_door", (0.04, 0.45, 0.85), g, (-d / 2 - 0.01, 0, 0), base=True); door.data.materials.append(edge_m)
    return g

# ---------------- camera ----------------
def camera(lens=32):
    cd = bpy.data.cameras.new("cam"); cd.lens = lens; cd.clip_end = 400
    cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.8
    cam = bpy.data.objects.new("cam", cd); link(cam)
    tgt = empty("cam_tgt")
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    cd.dof.focus_object = tgt
    bpy.context.scene.camera = cam
    return cam, tgt

def orbit(center, radius, height, ang_deg):
    a = R(ang_deg)
    return (center[0] + radius * math.sin(a), center[1] - radius * math.cos(a), center[2] + height)
