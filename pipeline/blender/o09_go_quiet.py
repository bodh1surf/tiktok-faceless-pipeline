"""o09 "Stop telling people your plans" as a full 3D Blender video (hype, grid world).

Three sets on one endless green grid; the camera glides between them (no hard cuts):
  A (x=0)    the "you" figure + crowd: hook, gym/business/book, applause, reward, talkers, go quiet, pedestal
  B (x=12)   study bars: told people 28 min vs kept quiet 39 min
  C (x=-10)  the doer: post the result, run, first sale, laptop, walks off to work
Timing comes from pipeline/v2/o09/words.json (Ava voice). Captions/audio are added by finish_video.py.

Run in Blender:  blender -b -P o09_go_quiet.py -- OUT_DIR [W H FPS] [FS FE]
or with the bpy module:  python o09_go_quiet.py OUT_DIR ...
Env: SAMPLES (Eevee TAA, default 16), RT=0 to switch raytracing off, ONLY="t1,t2" seconds -> stills.
"""
import bpy, math, sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3d import *

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
OUT = args[0]
W, H, FPS = (int(a) for a in (args[1:4] if len(args) >= 4 else (1920, 1080, 60)))
V2 = os.path.join(HERE, "..", "v2", "o09")
SCRIPT = json.load(open(os.path.join(V2, "script.json")))
WORDS = json.load(open(os.path.join(V2, "words.json")))
TOTAL = SCRIPT.get("total", 61.4)

def wt(line, word, nth=1):
    """Start time of a spoken word in a script line (nth match)."""
    k = 0
    for x in WORDS[line]:
        if x["w"].lower().strip(".,'") == word:
            k += 1
            if k == nth: return x["s"]
    raise KeyError((line, word))

sc = setup_scene(W, H, FPS, TOTAL, int(os.environ.get("SAMPLES", 16)), os.environ.get("RT", "1") == "1")
sc.eevee.light_threshold = 0.001 if hasattr(sc.eevee, "light_threshold") else 0
if os.environ.get("ENGINE") == "CYCLES":
    sc.render.engine = "CYCLES"; sc.cycles.samples = int(os.environ.get("SAMPLES", 16)); sc.cycles.use_denoising = True
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 95
sc.render.filepath = OUT.rstrip("/\\") + "/f_"

grid_floor()
AX, BX, CX = 0.0, 12.0, -10.0

# ---------------- materials ----------------
M_crowd = mat("crowd", GREY, 0.6)
M_heroA = mat("heroA", OFFWHITE, 0.35, emit=GREEN, emit_str=0.5)
M_hero = mat("hero", OFFWHITE, 0.35, emit=GREEN, emit_str=0.55)
M_glow = mat("glow", OFFWHITE, 0.3, emit=GREEN, emit_str=2.5)
M_icon = mat("icon", OFFWHITE, 0.3, emit=srgb((0.75, 1.0, 0.87)), emit_str=1.2)
M_bubble = mat("bubble", OFFWHITE, 0.4, emit=OFFWHITE, emit_str=0.35)
M_dots = mat("dots", srgb((0.05, 0.07, 0.06)), 0.5)
M_dark = mat("dark", srgb((0.03, 0.04, 0.035)), 0.25, metal=0.3)
M_greybar = mat("greybar", GREY, 0.5)
M_greenbar = mat("greenbar", GREEN, 0.35, emit=GREEN, emit_str=1.6)
M_screen = mat("screen", srgb((0.02, 0.05, 0.03)), 0.3, emit=GREEN, emit_str=0.0)
M_text = mat("text", OFFWHITE, 0.4, emit=OFFWHITE, emit_str=1.0)
M_textg = mat("textg", GREEN, 0.4, emit=GREEN, emit_str=2.0)
E_heroA = emission_input(M_heroA); E_screen = emission_input(M_screen)

# ---------------- set A ----------------
heroA = figure("heroA", (AX, 0, 0), M_heroA)
random.seed(3)
crowd_spots = [(-3.0, 1.6), (-1.8, 1.9), (1.8, 1.9), (3.0, 1.6),
               (-3.8, 3.0), (-2.4, 3.2), (-0.9, 3.0), (0.9, 3.1), (2.4, 3.2), (3.8, 3.0),
               (-5.2, 4.8), (-3.2, 5.0), (-1.4, 4.7), (0.6, 5.1), (2.4, 4.9), (4.2, 4.8), (6.0, 5.0)]
crowd = []
for i, (x, y) in enumerate(crowd_spots):
    x += random.uniform(-0.2, 0.2); y += random.uniform(-0.2, 0.2)
    J = figure(f"c{i}", (AX + x, y, 0), M_crowd, random.uniform(0.94, 1.05), R(random.uniform(-10, 10)))
    J["seed"] = random.uniform(0, 6); J["yaw0"] = J["root"].rotation_euler[2]
    J["bubble"] = speech_bubble(f"cb{i}", None, (AX + x + 0.35, y, 2.15), M_bubble, M_dots, 0.85) if i < 10 else None
    J["b_in"] = wt(7, "most") + 0.15 + i * 0.22 if i < 10 else 0
    crowd.append(J)
hero_bubble = speech_bubble("hb", None, (AX + 0.45, 0, 2.15), M_bubble, M_dots, 1.0)

# icons: dumbbell, briefcase, book
ic_gym = empty("ic_gym", None, (AX - 1.15, 0, 2.25))
cylinder("db_bar", ic_gym, (0, 0, 0), 0.025, 0.55, M_icon, rot=(0, R(90), 0))
for sx in (-1, 1):
    cylinder(f"db_w{sx}", ic_gym, (0.22 * sx, 0, 0), 0.11, 0.07, M_icon, rot=(0, R(90), 0))
ic_biz = empty("ic_biz", None, (AX, 0, 2.6))
box("bc_body", ic_biz, (0, 0, 0), (0.5, 0.14, 0.34), M_icon, bevel=0.03)
bpy.ops.mesh.primitive_torus_add(major_radius=0.08, minor_radius=0.018, location=(0, 0, 0.19), rotation=(R(90), 0, 0))
torus = bpy.context.object; torus.data.materials.append(M_icon); torus.parent = ic_biz
ic_book = empty("ic_book", None, (AX + 1.15, 0, 2.25))
for sx in (-1, 1):
    box(f"bk_p{sx}", ic_book, (0.13 * sx, 0, 0), (0.26, 0.03, 0.34), M_icon, bevel=0.01).rotation_euler = (0, 0, R(-18 * sx))
for _ic in (ic_gym, ic_biz, ic_book): _ic["s0"] = 1.4
icons = [(ic_gym, wt(1, "gym")), (ic_biz, wt(1, "business")), (ic_book, wt(1, "book"))]

orb = empty("orb", None, (AX, 0, 4.5))
ellipsoid("orb_m", orb, (0, 0, 0), (0.16, 0.16, 0.16), M_glow)
pedestal = box("pedestal", None, (AX, 0, 0), (1.3, 1.3, 1.0), M_dark, bevel=0.03, base=True)

# set A spotlight cone (fake volume)
def light_cone(name, loc, r1=1.35, h=6.8):
    bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=r1, radius2=0.08, depth=h, end_fill_type="NOTHING",
                                    location=(loc[0], loc[1], h / 2))
    cone = bpy.context.object; cone.name = name; bpy.ops.object.shade_smooth()
    cm = bpy.data.materials.new(name + "_m"); cm.use_nodes = True
    cn = cm.node_tree.nodes; cl = cm.node_tree.links
    for n in list(cn):
        if n.type == "BSDF_PRINCIPLED": cn.remove(n)
    out = cn["Material Output"]
    em = cn.new("ShaderNodeEmission"); em.inputs[0].default_value = (*srgb((0.85, 1.0, 0.92)), 1)
    trn = cn.new("ShaderNodeBsdfTransparent"); mix = cn.new("ShaderNodeMixShader")
    lw = cn.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = 0.6
    inv = cn.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1
    cl.new(lw.outputs["Facing"], inv.inputs[1])
    tc = cn.new("ShaderNodeTexCoord"); sp = cn.new("ShaderNodeSeparateXYZ"); cl.new(tc.outputs["Generated"], sp.inputs[0])
    fz = cn.new("ShaderNodeMapRange"); fz.inputs[3].default_value = 1.0; fz.inputs[4].default_value = 0.25
    cl.new(sp.outputs[2], fz.inputs[0])
    fb = cn.new("ShaderNodeMapRange"); fb.inputs[2].default_value = 0.3; fb.inputs[3].default_value = 0; fb.inputs[4].default_value = 1
    cl.new(sp.outputs[2], fb.inputs[0])
    m1 = cn.new("ShaderNodeMath"); m1.operation = "MULTIPLY"; cl.new(fz.outputs[0], m1.inputs[0]); cl.new(fb.outputs[0], m1.inputs[1])
    m2 = cn.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; cl.new(inv.outputs[0], m2.inputs[0]); cl.new(m1.outputs[0], m2.inputs[1])
    amt = cn.new("ShaderNodeMath"); amt.operation = "MULTIPLY"; amt.inputs[1].default_value = 0.12
    cl.new(m2.outputs[0], amt.inputs[0]); cl.new(amt.outputs[0], mix.inputs[0])
    cl.new(trn.outputs[0], mix.inputs[1]); cl.new(em.outputs[0], mix.inputs[2]); cl.new(mix.outputs[0], out.inputs[0])
    if hasattr(cm, "surface_render_method"): cm.surface_render_method = "BLENDED"
    cone.data.materials.append(cm); cone.visible_shadow = False
    return cone, amt.inputs[1]
coneA, coneA_amt = light_cone("coneA", (AX, 0.1))

spotA = light("SPOT", "spotA", (AX, 0.5, 6.8), 2400, (1, 1, 1)); track(spotA, heroA["pelvis"])
fillA = light("AREA", "fillA", (AX, -3, 6), 260, srgb((0.75, 0.9, 0.82)), 10, (R(25), 0, 0))
light("AREA", "rimA", (AX, 11, 3.5), 550, GREEN, 8, (R(-70), 0, 0))

# ---------------- set B: study bars ----------------
figL = figure("figL", (BX - 2.1, -0.6, 0), M_crowd)
figR = figure("figR", (BX + 0.5, -0.6, 0), M_hero)
barL = box("barL", None, (BX - 1.3, 1.0, 0), (0.9, 0.5, 1.0), M_greybar, bevel=0.02, base=True)
barR = box("barR", None, (BX + 1.3, 1.0, 0), (0.9, 0.5, 1.0), M_greenbar, bevel=0.02, base=True)
numL = text("numL", None, "0", (BX - 1.3, 0.9, 0), 0.95, M_text, extrude=0.05)
numR = text("numR", None, "0", (BX + 1.3, 0.9, 0), 0.95, M_textg, extrude=0.05)
minL = text("minL", None, "MIN", (BX - 1.3, 0.9, 0), 0.32, M_text)
minR = text("minR", None, "MIN", (BX + 1.3, 0.9, 0), 0.32, M_textg)
light("AREA", "keyB", (BX, -2.5, 6), 600, srgb((0.9, 1.0, 0.95)), 6, (R(30), 0, 0))
light("AREA", "rimB", (BX, 9, 3.5), 550, GREEN, 8, (R(-70), 0, 0))
B_UNIT = 0.06  # metres per minute
tL0, tR0 = wt(4, "twenty") - 0.8, wt(5, "thirty") - 0.8

# ---------------- set C: the doer ----------------
heroC = figure("heroC", (CX - 7.5, 0, 0), M_hero, yaw=R(90))
phone = empty("phone", None, (CX - 2.0, 0, 1.7))
box("ph_body", phone, (0, 0, 0), (0.95, 0.08, 1.85), M_dark, bevel=0.1)
box("ph_screen", phone, (0, -0.045, 0), (0.82, 0.01, 1.66), M_screen, bevel=0.06)
chk = empty("chk", phone, (0, -0.07, 0.05))
box("chk1", chk, (-0.125, 0, -0.05), (0.08, 0.02, 0.28), M_text).rotation_euler = (0, R(-45), 0)
box("chk2", chk, (0.10, 0, 0.05), (0.08, 0.02, 0.5), M_text).rotation_euler = (0, R(35), 0)
coin = empty("coin", None, (CX, 0, 2.6))
cylinder("coin_m", coin, (0, 0, 0), 0.32, 0.07, M_greenbar, rot=(R(90), 0, 0))
text("coin_d", coin, "$", (0, -0.045, 0), 0.42, M_text, extrude=0.015)
lap = empty("lap", None, (CX, -1.25, 0))
box("desk", lap, (0, 0, 0), (1.3, 0.75, 0.74), M_dark, bevel=0.02, base=True)
box("lap_base", lap, (0, 0, 0.755), (0.62, 0.44, 0.03), M_crowd, bevel=0.01)
hinge = empty("hinge", lap, (0, 0.22, 0.77))
box("lap_lid", hinge, (0, -0.215, 0.012), (0.62, 0.43, 0.022), M_crowd, bevel=0.01)
box("lap_scr", hinge, (0, -0.215, -0.001), (0.56, 0.38, 0.004), M_screen)
spotC = light("SPOT", "spotC", (CX, 0.4, 6.8), 2200, (1, 1, 1)); track(spotC, heroC["pelvis"])
light("AREA", "fillC", (CX, -3, 6), 200, srgb((0.75, 0.9, 0.82)), 10, (R(25), 0, 0))
light("AREA", "rimC", (CX, 11, 3.5), 550, GREEN, 8, (R(-70), 0, 0))
RUN_T0, RUN_T1 = wt(11, "don't") + 0.1, wt(12, "don't") - 0.1
RUN_X0, RUN_X1 = CX - 7.5, CX

# ---------------- camera ----------------
cd = bpy.data.cameras.new("cam"); cd.lens = 38
cam = bpy.data.objects.new("cam", cd); bpy.context.collection.objects.link(cam); sc.camera = cam
aim = empty("aim"); track(cam, aim)
cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.8; cd.dof.focus_object = aim
def C(x, y, z): return (x, y, z)
SHOTS = [  # (t, camera, aim) - eased between consecutive keys
    (0.0, C(AX + .6, -3.3, 1.55), C(AX, 0, 1.3)),
    (4.2, C(AX - .3, -4.0, 1.6), C(AX, 0, 1.45)),
    (4.7, C(AX, -4.5, 1.6), C(AX, 0, 1.85)),
    (7.6, C(AX + .3, -4.9, 1.6), C(AX, 0, 1.8)),
    (8.3, C(AX + 1.2, -6.8, 2.1), C(AX, 1.4, 1.3)),
    (11.1, C(AX + .6, -6.2, 1.9), C(AX, 1.2, 1.25)),
    (11.7, C(AX + .3, -4.6, 1.75), C(AX, 0, 1.6)),
    (13.4, C(AX, -4.2, 1.5), C(AX, 0, 1.35)),
    (15.7, C(AX - .5, -3.0, 1.0), C(AX, 0, 0.75)),
    (16.5, C(BX + .6, -7.2, 1.9), C(BX - .3, .5, 1.75)),
    (21.6, C(BX, -6.8, 1.85), C(BX - .3, .5, 1.8)),
    (24.6, C(BX - .4, -6.6, 1.9), C(BX - .1, .5, 1.85)),
    (25.2, C(BX + 2.3, -5.0, 1.3), C(BX, .5, 1.05)),
    (28.6, C(BX + 1.8, -4.6, 1.25), C(BX, .5, 1.0)),
    (29.3, C(AX, -7.6, 2.3), C(AX, 1.6, 1.4)),
    (36.1, C(AX, -6.2, 2.0), C(AX, 1.3, 1.4)),
    (37.2, C(AX, -3.2, 1.5), C(AX, 0, 1.35)),
    (37.5, C(AX, -3.1, 1.5), C(AX, 0, 1.35)),
    (38.1, C(CX - 2.0, -4.6, 1.7), C(CX - 2.0, 0, 1.7)),
    (40.1, C(CX - 2.2, -4.2, 1.7), C(CX - 2.0, 0, 1.7)),
    (45.4, C(CX + .5, -4.6, 1.8), C(CX, 0, 1.75)),
    (48.0, C(CX + .2, -4.3, 1.85), C(CX, 0, 1.85)),
    (48.7, C(AX + .4, -6.2, 0.9), C(AX, .8, 1.9)),
    (50.7, C(AX - .4, -6.0, 1.0), C(AX, .8, 2.0)),
    (51.3, C(BX, -7.0, 1.9), C(BX - .3, .5, 1.8)),
    (54.4, C(BX + .3, -6.6, 1.9), C(BX - .3, .5, 1.85)),
    (55.0, C(CX + .3, -4.6, 1.95), C(CX, -0.7, 1.4)),
    (57.0, C(CX - .2, -4.2, 1.9), C(CX, -0.7, 1.35)),
    (57.7, C(CX, -4.6, 1.55), C(CX, 2.0, 1.2)),
    (TOTAL, C(CX, -3.8, 1.45), C(CX, 3.0, 1.2)),
]
def camera_at(t):
    cl = curve([(s[0], s[1]) for s in SHOTS], t); al = curve([(s[0], s[2]) for s in SHOTS], t)
    # follow the runner during "run, every morning"
    hx = runner_x(t)
    w = ease((t - RUN_T0 - 0.1) / 0.6) * (1 - ease((t - RUN_T1 - 0.1) / 0.5))
    cl = vlerp(cl, (hx + 1.2, -4.4, 1.3), w); al = vlerp(al, (hx + 0.4, 0, 1.05), w)
    # gentle handheld drift so nothing is ever still
    d = (0.05 * math.sin(t * 0.7), 0.04 * math.sin(t * 0.53 + 1), 0.03 * math.sin(t * 0.9 + 2))
    return tuple(a + b for a, b in zip(cl, d)), al

def runner_x(t):
    u = clamp01((t - RUN_T0) / (RUN_T1 - RUN_T0))
    u = u * u * (1.6 - 0.6 * u) if u < 1 else 1.0  # quick start, gentle stop
    return lerp(RUN_X0, RUN_X1, min(1.0, u))

# ---------------- per-frame choreography ----------------
T_STOP = wt(0, "plans") + 0.55
T_CHEER0, T_CHEER1 = wt(2, "says"), wt(3, "that's") + 0.3
T_GREAT = wt(2, "great")
T_ORB, T_SIT = wt(3, "brain") - 0.4, wt(3, "without")
T_LQUIT, T_RGLOW = wt(6, "quit"), wt(6, "felt")
T_QUIET = wt(9, "go") - 0.1
T_POST, T_RESULT = wt(10, "post") , wt(10, "result")
T_SALE = wt(12, "make")
T_FIND, T_TURN = wt(13, "let"), wt(13, "find")
T_CLOSE, T_OPEN = wt(15, "close"), wt(15, "open")
T_WORK = wt(16, "and")

def update(scene, *_):
    t = (scene.frame_current - 1) / FPS
    # --- set A hero ---
    standing_again = 20.0  # off camera while we're at set B
    sit = ease((t - T_SIT) / 0.8) * (1 - ease((t - standing_again) / 0.5))
    slump = ease((t - T_SIT - 0.3) / 0.8) * (1 - ease((t - standing_again) / 0.5)) \
        + 0.6 * ease((t - wt(7, "most")) / 0.6) * (1 - ease((t - T_QUIET) / 0.4))
    cheerA = 0.0
    pose(heroA, t, 1.3, sit=sit, slump=min(1.0, slump), cheer=cheerA)
    rise = ease((t - T_FIND) / 0.9)
    heroA["root"].location = (AX, 0, rise * 0.6)
    pedestal.scale = ((1.3, 1.3, max(0.001, rise * 0.6)) if rise > 0.001 else (0.0001,) * 3)
    E_heroA.default_value = curve([(0, .55), (T_GREAT - .3, .55), (T_GREAT, 1.3), (T_ORB + .5, 1.3), (T_ORB + .8, 2.6),
                                   (T_SIT, .5), (T_SIT + 1.0, .08), (wt(7, "most"), .08), (T_QUIET, .08),
                                   (T_QUIET + .35, 1.6), (37.6, 1.2), (T_FIND, 1.2), (T_FIND + .8, 1.8)], t)
    hero_bubble.scale = (pop(t, 0.0, T_STOP, 0.2, 0.25),) * 3
    hero_bubble.location[2] = 2.15 + 0.03 * math.sin(t * 3)
    for ic, t_in in icons:
        s = pop(t, t_in - 0.05, 1e9, 0.35)
        fall = ease((t - (T_ORB - 0.2)) / 0.6)
        ic.scale = (1.4 * s * (1 - fall) + 0.0001,) * 3
        ic.rotation_euler = (0.15 * math.sin(t * 1.3), 0, 0.6 * math.sin(t * 0.8 + ic.location[0]))
    for ic, z0 in ((ic_gym, 2.25), (ic_biz, 2.6), (ic_book, 2.25)):
        ic.location[2] = z0 + 0.06 * math.sin(t * 2 + ic.location[0]) - 1.6 * ease((t - (T_ORB - 0.2)) / 0.6)
    o = clamp01((t - T_ORB) / 0.9)
    orb.location = (AX, 0, lerp(4.6, 1.72, o * o))
    orb.scale = (pop(t, T_ORB - 0.25, T_ORB + 0.9, 0.25, 0.2),) * 3
    coneA_amt.default_value = curve([(0, .10), (T_SIT, .10), (T_SIT + .8, .04), (T_QUIET, .04), (T_QUIET + .3, .16),
                                     (38, .12), (T_FIND, .12), (T_FIND + .8, .18)], t)
    fillA.data.energy = curve([(0, 260), (T_QUIET - .1, 260), (T_QUIET + .4, 25), (T_FIND, 25), (T_FIND + .8, 160)], t)
    spotA.data.energy = curve([(0, 2400), (T_SIT, 2400), (T_SIT + .8, 1200), (T_QUIET, 1200), (T_QUIET + .3, 3400),
                               (38, 2600)], t)
    # crowd
    for J in crowd:
        ch = ease((t - T_CHEER0 - J["seed"] * 0.05) / 0.4) * (1 - ease((t - T_CHEER1) / 0.5))
        turn = ease((t - T_TURN - J["seed"] * 0.08) / 0.6)
        rx, ry, _ = J["root"].location
        yaw_to = math.atan2(-(AX - rx), (0 - ry)) if True else 0
        J["root"].rotation_euler[2] = lerp(J["yaw0"], yaw_to + math.pi, turn) if turn > 0 else J["yaw0"]
        pose(J, t, J["seed"], cheer=ch, look=(0, -12 * turn))
        if J["bubble"]:
            J["bubble"].scale = (0.85 * pop(t, J["b_in"], T_QUIET - 0.15 + J["seed"] * 0.03, 0.3, 0.2),) * 3
            J["bubble"].location[2] = 2.15 + 0.03 * math.sin(t * 3 + J["seed"])
    # --- set B ---
    hL = 28 * ease((t - tL0) / 1.3); hR = 39 * ease((t - tR0) / 1.3)
    pulse = lambda tt: 1 + 0.12 * math.exp(-((t - tt) / 0.18) ** 2)
    pl, pr = pulse(wt(14, "twenty")), pulse(wt(14, "thirty"))
    barL.scale = (0.9, 0.5, max(0.001, hL * B_UNIT)); barR.scale = (0.9, 0.5, max(0.001, hR * B_UNIT))
    numL.data.body = str(int(round(hL))); numR.data.body = str(int(round(hR)))
    numL.location[2] = hL * B_UNIT + 0.75; numR.location[2] = hR * B_UNIT + 0.75
    minL.location[2] = hL * B_UNIT + 0.22; minR.location[2] = hR * B_UNIT + 0.22
    for o_, p_, t0 in ((numL, pl, tL0), (numR, pr, tR0), (minL, pl, tL0), (minR, pr, tR0)):
        o_.scale = (pop(t, t0, 1e9, 0.3) * p_,) * 3
    pose(figL, t, 0.4, sit=ease((t - T_LQUIT) / 0.8), slump=ease((t - T_LQUIT) / 0.8))
    pose(figR, t, 2.2)
    # --- set C ---
    hx = runner_x(t)
    running = t > RUN_T0 and t < RUN_T1 + 0.2
    walk_off = clamp01((t - T_WORK) / 0.4)
    yawC = R(90) if t < RUN_T1 + 0.3 else lerp(R(90), R(180), ease((t - (RUN_T1 + 0.3)) / 0.5))
    if t > T_WORK: yawC = R(180)
    heroC["root"].rotation_euler[2] = yawC
    dist_run = hx - RUN_X0
    if t >= T_WORK:
        tw = t - T_WORK; dist_walk = 1.15 * max(0.0, tw - 0.25 * (1 - ease(tw / 0.5)))
        heroC["root"].location = (CX, dist_walk, 0)
        pose(heroC, t, 0.7, walk=ease(tw / 0.5), phase=2 * math.pi * dist_walk / 1.25)
    else:
        heroC["root"].location = (hx, 0, 0)
        rn = ease((t - RUN_T0) / 0.3) * (1 - ease((t - RUN_T1 + 0.2) / 0.4))
        pose(heroC, t, 0.7, walk=rn, run=rn, phase=2 * math.pi * dist_run / 1.5,
             look=(0, 0))
    spotC.location = (heroC["root"].location[0], heroC["root"].location[1] + 0.4, 6.8)
    phone.scale = (pop(t, T_POST - 0.1, RUN_T0 - 0.1, 0.35, 0.3),) * 3
    phone.rotation_euler = (0, 0, R(-25) * (1 - ease((t - T_POST) / 1.0)) + 0.05 * math.sin(t))
    chk.scale = (pop(t, T_RESULT - 0.05, 1e9, 0.3),) * 3
    E_screen.default_value = curve([(0, 0), (T_RESULT - .1, 0.15), (T_RESULT + .2, 0.7), (RUN_T0, 0.7), (RUN_T0 + .1, 0),
                                    (T_OPEN, 0), (T_OPEN + .8, 1.6)], t)
    coin.scale = (pop(t, T_SALE - 0.1, T_FIND - 0.3, 0.35, 0.3),) * 3
    coin.rotation_euler = (0, 0, t * 4.0)
    coin.location = (CX, 0, 2.55 + 0.05 * math.sin(t * 3))
    lap.scale = (pop(t, T_CLOSE - 0.6, T_WORK + 0.05, 0.35, 0.3),) * 3
    hinge.rotation_euler = (R(-105) * ease((t - T_OPEN) / 0.7), 0, 0)
    # camera
    cl, al = camera_at(t)
    cam.location = cl; aim.location = al

bpy.app.handlers.frame_change_pre.append(update)

only = os.environ.get("ONLY")
if only:
    for ts in only.split(","):
        f = int(round(float(ts) * FPS)) + 1
        sc.frame_set(f); update(sc)
        sc.render.filepath = os.path.join(OUT, f"still_{float(ts):05.1f}.jpg")
        bpy.ops.render.render(write_still=True)
else:
    if len(args) >= 6:
        sc.frame_start, sc.frame_end = int(args[4]), int(args[5])
    bpy.ops.render.render(animation=True)
print("DONE")
