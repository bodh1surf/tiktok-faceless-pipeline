"""b02-01 "Your car payment costs a million" as a 3D neon video (v2 3D look, neon3d.py).

Clearly different from the 2D b02-01 (owner rule: same script twice only if it looks very different).
Sets (hard cut between sets, camera never stops):
  A  x=0    hero SUV, $1,000,000 slab, then -$500/MONTH       0.0 - 6.25   (and the ending 62.2 - end)
  B  x=30   a street: every house has a car and a -$500 tag     6.25 - 16.3
  C  x=60   the loop: car on a ring track, payment counter      16.3 - 21.4
  D  x=90   cheap old car + coins dropping into INVESTED box    21.4 - 29.8
  E  x=120  HERO: 40 growing bars, year gates 10/20/30/40, line  29.8 - 47.8
  F  x=150  two identical lives: houses, "=", SUV vs coin tower  47.8 - 56.4
  G  x=180  car value bar falls, invested bar rises             56.4 - 62.2
Timing from pipeline/v2/b02_01/words.json. Captions + voice come from finish_video.py.

Run:  blender -b -P b02_01_car_3d.py -- OUT_DIR [W H FPS]     (or python with the bpy module)
Env:  ENGINE=CYCLES|EEVEE, SAMPLES, THEME=gold|white|red, ONLY="1.0,9.5" (seconds -> stills), FS/FE frames
"""
import bpy, sys, os, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neon3d import *
import kit3d

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
OUT = args[0]
W, H, FPS = (int(a) for a in (args[1:4] if len(args) >= 4 else (1920, 1080, 60)))
V2 = os.path.join(HERE, "..", "v2", "b02_01")
WORDS = json.load(open(os.path.join(V2, "words.json")))
TIM = json.load(open(os.path.join(V2, "timing.json")))
TOTAL = TIM[-1]["end"] + 1.2

def wt(line, word, nth=1):
    k = 0
    for x in WORDS[line]:
        if x["w"].lower().strip(".,'") == word:
            k += 1
            if k == nth: return x["s"]
    raise KeyError((line, word))
def ls(i): return TIM[i]["start"]

sc, T = setup(W, H, FPS, TOTAL, os.environ.get("THEME", "gold"), int(os.environ.get("SAMPLES", 16)))
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 95
sc.render.filepath = OUT.rstrip("/\\") + "/f_"
mirror_floor(T)
STARS = stars()

# ---------------- materials ----------------
E = mat_emit("edge_gold", T["accent"], 7)          # hero edges
EW = mat_emit("edge_white", T["neutral"], 4)       # neutral edges
ER = mat_emit("edge_red", T["loss"], 7)            # loss
EH = mat_emit("edge_hero", T["accent"], 7)         # hero SUV edge (animated colour)
TX = mat_emit("txt", T["neutral"], 5)
TA = mat_emit("txt_gold", T["accent"], 7)
TR = mat_emit("txt_red", T["loss"], 7)
GOLD_T, RED_T = T["accent"], T["loss"]

AX, BX, CX, DX, EX, FX, GX = 0, 30, 60, 90, 120, 150, 180
SETS = {}
def set_root(k, x):
    SETS[k] = empty("set_" + k, None, (x, 0, 0)); return SETS[k]

# lights: one soft key that follows the camera set (only lights the dark paint a little)
KEY = light("AREA", "key", (0, -6, 8), 500, size=8, rot=(R(40), 0, 0))
RIM = light("AREA", "rim", (0, 6, 5), 300, color=T["accent"], size=6, rot=(R(-50), 0, 0))

# ================= SET A: hero SUV =================
A = set_root("A", AX)
suv = car("suvA", "suv", EH, (0, 0, 0)); suv.parent = A
turntable = ring("turn", 3.6, 0.03, A, (0, 0, 0.01), (0, 0, 0), E, 96)
turn2 = ring("turn2", 3.9, 0.012, A, (0, 0, 0.01), (0, 0, 0), E, 96)
slab_m = slab("slab_million", 5.6, 1.4, "$1,000,000", E, TA, GOLD_T, A, (0, 0.2, 3.9), size=1.0)
slab_pay = slab("slab_pay", 3.6, 0.9, "-$500 / MONTH", ER, TR, RED_T, A, (0, -1.6, 2.5), size=0.6)
slab_q = slab("slab_q", 6.2, 1.4, "$1,000,000?", E, TA, GOLD_T, A, (0, 0.2, 3.9), size=1.0)
qmark = text("qmark", "?", 3.2, TA, A, (0, 2.5, 3.2), 0.12)

# ================= SET B: the street =================
B = set_root("B", BX)
street = []
random.seed(11)
for i in range(7):
    x = i * 6.0
    house(f"hB{i}", EW, B, (x, 6.5, 0))
    kind = ("sedan", "suv", "sedan", "suv", "sedan", "sedan", "suv")[i]
    c = car(f"carB{i}", kind, EW, (x + 0.2, 1.2, 0), R(0)); c.parent = B; c.location = (x + 0.9, 1.6, 0)
    tag = slab(f"tagB{i}", 2.0, 0.75, "-$500", ER, TR, RED_T, B, (x + 0.9, 1.6, 3.1), size=0.56)
    fm = mat_rim(f"figB{i}", T["neutral"], rim_str=3.5)
    J = kit3d.figure(f"figB{i}", (BX + x - 1.9, 0.2, 0), fm, random.uniform(0.95, 1.05), R(random.uniform(-15, 15)))
    J["root"].parent = B; J["root"].location = (x - 2.2, 0.0, 0)
    street.append(dict(tag=tag, J=J, seed=random.uniform(0, 6), t_in=wt(3, "five") + 0.12 * i))

# ================= SET C: the loop =================
C = set_root("C", CX)
ring("track", 5.0, 0.025, C, (0, 0, 0.01), (0, 0, 0), E, 128)
ring("track2", 3.2, 0.015, C, (0, 0, 0.01), (0, 0, 0), EW, 128)
carC1 = car("carC1", "sedan", EW); carC1.parent = C
carC2 = car("carC2", "suv", E); carC2.parent = C
cnt = slab("counter", 5.2, 1.3, None, EW, TX, T["neutral"], C, (0, 0, 3.2))
cnt_txt = text("counter_t", "PAYMENT 58/60", 0.85, TX, cnt, (0, -0.1, -0.03), 0.005)
cnt_txt_m = cnt_txt.data.materials

# ================= SET D: cheap car + invest =================
D = set_root("D", DX)
old = car("oldD", "old", EW, (0, 0, 0), R(-15)); old.parent = D; old.location = (0, 0, 0)
you_m = mat_rim("you", T["accent"], rim_str=5.5)
YOU = kit3d.figure("youD", (DX - 1.2, -1.9, 0), you_m, 1.0, R(-10)); YOU["root"].parent = D; YOU["root"].location = (-1.2, -1.9, 0)
jar = box_mesh("jar", (1.5, 1.5, 1.6), D, (4.0, -0.4, 0)); neon(jar, E, mat_glass("jar_g", GOLD_T, 0.1, 0.1))
jar_lbl = text("jar_lbl", "INVESTED", 0.4, TA, D, (4.0, -1.2, 0.0), 0.005, upright=False)
slab_d = slab("slab_d", 3.0, 0.8, "+$500 / MONTH", E, TA, GOLD_T, D, (4.0, -0.4, 3.7), size=0.48)
coinsD = [coin(f"coinD{i}", 0.52, E, D, (4.0, -0.4, 6)) for i in range(12)]

# ================= SET E: the hero chart =================
E_ = set_root("E", EX)
r_m = 0.07 / 12
def fv(years): m = years * 12; return 500 * ((1 + r_m) ** m - 1) / r_m
HMAX = 9.0; TOPV = fv(40)
def bh(y): return fv(y) / TOPV * HMAX
SP = 0.5
bars = []
for y in range(1, 41):
    b = bar(f"barE{y}", 0.36, 0.9, E, mat_glass(f"barg{y}", GOLD_T, 0.1, 0.18 + 0.4 * y / 40), E_, (y * SP, 0, 0))
    set_bar_height(b, 0); bars.append(b)
# line along the bar tops (glowing), grows with the reveal
cu = bpy.data.curves.new("lineE", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.045; cu.bevel_resolution = 3
sp_ = cu.splines.new("POLY"); sp_.points.add(40)
for y in range(41):
    sp_.points[y].co = (y * SP, -0.5, bh(y) + 0.05, 1)
LINE = bpy.data.objects.new("lineE", cu); link(LINE, E_); cu.materials.append(mat_emit("line_m", (1, 1, 1), 9))
if hasattr(cu, "bevel_factor_mapping_end"): cu.bevel_factor_mapping_end = "SPLINE"
GATES = {}
for y, val in ((10, "$87K"), (20, "$260K"), (30, "$610K"), (40, "$1.3M")):
    g = empty(f"gate{y}", E_, (y * SP, 0, 0))
    gh = bh(y) + 1.6
    bm = bmesh.new()
    vs = [bm.verts.new(c) for c in ((0, -0.8, 0), (0, 0.8, 0), (0, 0.8, gh), (0, -0.8, gh))]
    bm.faces.new(vs)
    fr = mesh_from_bm(f"gate{y}_f", bm, g)
    wmod = fr.modifiers.new("w", "WIREFRAME"); wmod.thickness = 0.05; wmod.use_replace = True
    fr.data.materials.append(EW)
    lab = slab(f"gate{y}_s", 2.2, 0.9, val, E, TA, GOLD_T, g, (0, -1.3, gh + 0.95), size=0.6)
    yr = text(f"gate{y}_y", f"YEAR {y}", 0.36, TX, g, (0, -1.3, gh + 0.2), 0.005)
    GATES[y] = dict(g=g, lab=lab, yr=yr, fr=fr)
seven = slab("seven", 2.6, 0.8, "7% / YEAR", EW, TX, T["neutral"], E_, (-1.2, -0.8, 1.6), size=0.5)
# reveal schedule (year -> time)
KN = [(0, 30.3), (10, wt(7, "ten") + 0.2), (20, wt(8, "twenty") + 0.2), (30, wt(9, "thirty") + 0.2),
      (40, wt(10, "forty") + 0.35)]
GATE_T = {10: wt(7, "eighty"), 20: wt(8, "two"), 30: wt(9, "six"), 40: wt(10, "one")}
def reveal_year(t):
    if t <= KN[0][1]: return 0.0
    for (y0, t0), (y1, t1) in zip(KN, KN[1:]):
        if t <= t1: return y0 + (y1 - y0) * ((t - t0) / (t1 - t0))
    return 40.0

# ================= SET F: two identical lives =================
F = set_root("F", FX)
house("hF0", EW, F, (-3.4, 6.5, 0)); house("hF1", EW, F, (3.4, 6.5, 0))
fa_m = mat_rim("figFa", T["neutral"], rim_str=4.5); fb_m = mat_rim("figFb", T["neutral"], rim_str=4.5)
FA = kit3d.figure("figFa", (FX - 2.0, 0, 0), fa_m, 1.0, R(8)); FA["root"].parent = F; FA["root"].location = (-2.0, 0, 0)
FB = kit3d.figure("figFb", (FX + 2.0, 0, 0), fb_m, 1.0, R(-8)); FB["root"].parent = F; FB["root"].location = (2.0, 0, 0)
eq = empty("eq", F, (0, 0, 1.1))
for dz in (-0.14, 0.14):
    b = box_mesh(f"eq{dz}", (0.7, 0.06, 0.08), eq, (0, 0, dz), base=False); b.data.materials.append(E)
suvF = car("suvF", "suv", E, (0, 0, 0)); suvF.parent = F
towerF = [coin(f"coinF{i}", 0.62, E, F, (4.6, 1.0, 0)) for i in range(22)]

slab_f = slab("slab_f", 2.8, 0.9, "$1.3M", E, TA, GOLD_T, F, (4.3, 1.0, 3.8), size=0.62)
slab_same = []
for k, lab in enumerate(("INCOME", "JOB", "NEIGHBORHOOD")):
    pair = [slab(f"same{k}{s}", 2.6, 0.55, lab, EW, TX, T["neutral"], F, (s * 2.0, -0.2, 2.6 + 0.0), size=0.34) for s in (-1, 1)]
    slab_same.append((pair, [wt(11, "income"), wt(11, "job"), wt(11, "neighborhood")][k]))

# ================= SET G: value vs invested =================
G = set_root("G", GX)
barR = bar("barR", 1.4, 1.4, ER, mat_glass("barRg", RED_T, 0.12, 0.3), G, (-1.6, 0, 0))
barG = bar("barG", 1.4, 1.4, E, mat_glass("barGg", GOLD_T, 0.12, 0.3), G, (1.6, 0, 0))
carG = car("carG", "sedan", EW, (-1.6 - 1.0, 3.2, 0), R(200)); carG.parent = G; carG.location = (-6.5, 2.0, 0)
coinG = coin("coinG", 0.5, E, G, (1.6, 0, 0))
lblR = text("lblR", "CAR VALUE", 0.5, TR, G, (-1.6, -1.2, 0.02), 0.005, upright=False)
lblG = text("lblG", "INVESTED", 0.5, TA, G, (1.6, -1.2, 0.02), 0.005, upright=False)
pctR = text("pctR", "100%", 0.7, TR, G, (-1.6, -0.75, 3.0), 0.01)
pctG = text("pctG", "$500", 0.7, TA, G, (1.6, -0.75, 3.0), 0.01)

# ================= camera =================
cam, tgt = camera(30)
cam.data.dof.aperture_fstop = 4.0

SCHED = [("A", 0.0, ls(2)), ("B", ls(2), ls(4)), ("C", ls(4), ls(5)), ("D", ls(5), ls(7)),
         ("E", ls(7), ls(11)), ("F", ls(11), ls(13)), ("G", ls(13), ls(14)), ("A2", ls(14), TOTAL + 1)]
def active(t):
    for k, t0, t1 in SCHED:
        if t0 - 0.2 <= t < t1 - 0.2: return k, t0, t1
    return SCHED[-1]

def cam_shot(k, t, t0, t1):
    u = (t - t0) / (t1 - t0)
    if k == "A":
        p = orbit((0, 0, 0.9), curve([(0, 8.2), (6.2, 6.4)], t), curve([(0, 0.1), (6.2, 1.2)], t), curve([(0, -62), (6.2, -12)], t, lambda x: x))
        return p, (0, 0, curve([(0, 1.0), (2.0, 1.8), (6, 2.0)], t))
    if k == "B":
        x = lerp(-4, 30, ease(u) * 0.4 + u * 0.6)
        return (BX + x, -9.0, 2.0 + 0.8 * u), (BX + x + 3.0, 2.5, 1.6)
    if k == "C":
        a = lerp(-30, 45, u)
        p = orbit((CX, 0, 0), 14.5, 7.0 - 2.0 * u, a)
        ca = (t - t0) * 1.25 + 0.6
        return p, (CX + 2.2 * math.cos(ca), 2.2 * math.sin(ca), 1.6)
    if k == "D":
        p = (DX + curve([(t0, -5.5), (t0 + 4, -2.0), (t1, 1.0)], t), curve([(t0, -10.0), (t1, -11.5)], t), curve([(t0, 1.0), (t1, 2.4)], t))
        tg = (DX + curve([(t0, -0.2), (t0 + 3.8, 0.2), (t0 + 5.0, 2.0), (t1, 2.6)], t), -0.5, curve([(t0, 0.9), (t1, 1.6)], t))
        return p, tg
    if k == "E":
        yr = reveal_year(t); hx = EX + max(yr, 1.5) * SP; hz = bh(max(yr, 1))
        near = (hx - 2.8 - 0.25 * hz, -6.2 - 0.95 * hz, 1.2 + 0.75 * hz)
        neart = (hx + 0.6, 0, 0.5 + 0.62 * hz)
        wide = (EX + 11, -27, 8.5); widet = (EX + 10.5, 0, 3.6)
        w = ease((t - (wt(10, "million") - 0.4)) / 1.6)
        return vlerp(near, wide, w), vlerp(neart, widet, w)
    if k == "F":
        return (FX + lerp(-1.5, 1.2, u), lerp(-11.5, -8.8, ease(u)), lerp(2.4, 2.0, u)), (FX + lerp(-0.4, 0.8, u), 0, lerp(1.3, 1.7, u))
    if k == "G":
        hz = max(barG["h"] if "h" in barG else 2.5, 2.5)
        return (GX + lerp(-4.5, 2.0, u), lerp(-9.0, -10.5, u) - 0.8 * hz, lerp(1.4, 2.0, u) + 0.35 * hz), (GX + lerp(-1.6, 0.4, u), 0, 0.8 + 0.5 * hz)
    if k == "A2":
        p = orbit((0, 0, 0.9), lerp(13.5, 10.0, ease(u)), lerp(2.6, 0.6, ease(u)), lerp(-35, -8, u))
        return p, (0, 0, lerp(1.8, 2.5, u))

def grow(o, h):
    o["h"] = h; set_bar_height(o, h)

def update(t):
    k, t0, t1 = active(t)
    for name, root in SETS.items():
        show(root, (k[0] == name))
    p, tg = cam_shot(k, t, t0, t1)
    cam.location = p; tgt.location = tg
    STARS.location = (p[0], p[1], 0)
    KEY.location = (p[0] + 2, p[1] + 1.0, 8); KEY.rotation_euler = (R(35), 0, R(10))
    RIM.location = (tg[0], tg[1] + 7, 5); RIM.rotation_euler = (R(-50), 0, 0)

    # ---- A ----
    if k == "A":
        dim = ease((t - (wt(1, "car") + 0.1)) / 0.5)
        emit_color(EH).default_value = (*vlerp(GOLD_T, (0.25, 0.25, 0.27), dim), 1)
        emit_strength(EH).default_value = lerp(7, 3, dim)
        s = pop(t, wt(0, "million") - 0.1, wt(1, "the", 2) - 0.2)
        slab_m.scale = (s,) * 3; slab_m.location.z = 3.9 + 0.8 * ease((t - wt(1, "car")) / 0.6)
        sp = pop(t, wt(1, "payment") - 0.12, d_in=0.3)
        slab_pay.scale = (sp,) * 3; slab_pay.location.z = 2.5 + 1.5 * (1 - ease_out((t - wt(1, "payment") + 0.12) / 0.3))
        slab_q.scale = (0,) * 3; qmark.scale = (0,) * 3
        suv.rotation_euler[2] = 0
    if k == "A2":
        emit_color(EH).default_value = (*GOLD_T, 1); emit_strength(EH).default_value = 7
        slab_m.scale = (0,) * 3; slab_pay.scale = (0,) * 3
        suv.rotation_euler[2] = R(12 * (t - t0))
        qs = pop(t, wt(14, "question") - 0.1, wt(15, "car") - 0.1)
        qmark.scale = (qs,) * 3; qmark.rotation_euler[2] = R(15 * math.sin(t * 1.5))
        slab_q.scale = (pop(t, wt(15, "worth") - 0.1),) * 3
        slab_q.location.z = 3.9 + 0.08 * math.sin(t * 2)

    # ---- B ----
    if k == "B":
        for i, s in enumerate(street):
            sc_ = pop(t, s["t_in"])
            s["tag"].scale = (sc_,) * 3
            s["tag"].location.z = 3.0 + 0.06 * math.sin(t * 2.2 + i)
            kit3d.pose(s["J"], t, s["seed"], look=(0, 8 if t > wt(3, "everyone") else 0))

    # ---- C ----
    if k == "C":
        a = (t - t0) * 1.25 + 0.6
        swap = wt(4, "new")
        for cobj, on in ((carC1, t < swap), (carC2, t >= swap)):
            s = 1.0 if (on and t0 >= 0) else 0.0
            if cobj is carC2: s = pop(t, swap - 0.05, d_in=0.4)
            if cobj is carC1: s = 1 - ease((t - (swap - 0.3)) / 0.25)
            cobj.scale = (max(s, 0.0),) * 3
            cobj.location = (5.0 * math.cos(a), 5.0 * math.sin(a), 0)
            cobj.rotation_euler[2] = a + R(90)
            spin_wheels(cobj, -a * 5.0)
        pay_off, restart = wt(4, "off") - 0.1, wt(4, "starts")
        if t < pay_off:
            n = min(60, 58 + int((t - t0) / 0.35)); body, mm = f"PAYMENT {n}/60", TX
        elif t < restart:
            body, mm = "PAID OFF", TA
        else:
            n = 1 + int((t - restart) / 0.3); body, mm = f"PAYMENT {min(n, 60)}/60", TR
        cnt_txt.data.body = body
        if cnt_txt.data.materials[0] != mm: cnt_txt.data.materials[0] = mm
        bump = max(0, 1 - (t - pay_off) / 0.25) if t >= pay_off else 0
        bump = max(bump, max(0, 1 - (t - restart) / 0.25) if t >= restart else 0)
        cnt.scale = (1 + 0.12 * bump,) * 3

    # ---- D ----
    if k == "D":
        kit3d.pose(YOU, t, 1.0, look=(25 if t > wt(6, "invest") else 0, 0))
        old.rotation_euler[2] = R(-15)
        slab_d.scale = (pop(t, wt(6, "five") - 0.1),) * 3
        t_c = wt(6, "invest") - 0.2
        for i, c in enumerate(coinsD):
            ts = t_c + i * 0.27; land = 0.1 + i * 0.105
            if t < ts: c.scale = (0,) * 3; continue
            c.scale = (1,) * 3
            f = clamp01((t - ts) / 0.55)
            c.location = (4.0 + 0.05 * math.sin(i * 2.1), -0.4 + 0.05 * math.cos(i * 1.7), lerp(6.0, land, f * f))
            c.rotation_euler = (R(90) * ease(f), 0, R(360) * (1 - f) + i * 0.6)
        jar_lbl.scale = (pop(t, t_c + 0.2),) * 3

    # ---- E ----
    if k == "E":
        yr = reveal_year(t)
        for y, b in enumerate(bars, start=1):
            f = ease_out((yr - (y - 1)) / 1.2)
            set_bar_height(b, bh(y) * f if yr > y - 1 else 0)
        if hasattr(LINE.data, "bevel_factor_end"):
            LINE.data.bevel_factor_end = clamp01(yr / 40.0)
            show(LINE, yr > 0.3)
        for y, g in GATES.items():
            s = pop(t, GATE_T[y] - 0.15)
            g["lab"].scale = (s,) * 3; g["yr"].scale = (s,) * 3
            show(g["fr"], yr >= y - 0.6)
        seven.scale = (pop(t, wt(7, "seven") - 0.1, wt(7, "ten") - 0.2),) * 3

    # ---- F ----
    if k == "F":
        nic, ret = wt(12, "nicer"), wt(12, "retired")
        kit3d.pose(FA, t, 0.3, look=(-20 if t > nic + 0.6 else 0, 0), slump=0.0)
        kit3d.pose(FB, t, 2.1, look=(20 if t > ret + 0.4 else 0, -5 if t > ret else 0))
        ends = [x[1] - 0.3 for x in slab_same[1:]] + [wt(12, "one") - 0.3]
        for (pair, ti), te in zip(slab_same, ends):
            for s in pair: s.scale = (pop(t, ti - 0.1, te),) * 3
        eq.scale = (pop(t, ls(11) + 0.2, ret - 0.1),) * 3
        drive = ease_out((t - (nic - 0.25)) / 1.1)
        suvF.location = (lerp(-14, -5.6, drive), 1.6, 0); spin_wheels(suvF, lerp(-14, -5.6, drive))
        show(suvF, t > nic - 0.3)
        rise = clamp01((t - (ret - 0.1)) / 1.2)
        n = int(rise * len(towerF) + 0.999)
        for i, c in enumerate(towerF):
            c.scale = (1 if i < n else 0,) * 3
            c.location = (4.6, 1.0, 0.12 + i * 0.12 + (0.6 * (1 - clamp01((rise * len(towerF) - i) * 1.5)) if i < n else 0))
            c.rotation_euler = (R(90), 0, i * 0.4)
        slab_f.scale = (pop(t, wt(12, "millionaire") - 0.1),) * 3
        rim_strength(fb_m).default_value = 4.5
        fb_m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*vlerp(T["neutral"], GOLD_T, ease((t - ret) / 0.4)), 1)
        rim_strength(fa_m).default_value = lerp(4.5, 1.6, ease((t - ret) / 0.5))

    # ---- G ----
    if k == "G":
        lo, op = wt(13, "loses"), wt(13, "opposite")
        r_ = lerp(2.6, 0.9, ease((t - lo) / 1.6)); grow(barR, r_)
        pctR.data.body = f"{int(round(100 * r_ / 2.6))}%"; pctR.location.z = r_ + 0.7
        g_ = lerp(2.6, 6.2, ease((t - (wt(13, "money") - 0.1)) / 1.9)); grow(barG, g_)
        pctG.location.z = g_ + 0.7
        coinG.location.z = g_ + 1.8; coinG.rotation_euler = (0, 0, t * 2.0)
        pctG.data.body = "$1.3M" if t > op - 0.2 else "$500"
        pctG.scale = (1 + 0.15 * max(0, 1 - abs(t - op) / 0.25),) * 3

def handler(scene, *_):
    update((scene.frame_current - 1) / FPS)
bpy.app.handlers.frame_change_pre.append(handler)

only = os.environ.get("ONLY")
if only:
    os.makedirs(OUT, exist_ok=True)
    for s in only.split(","):
        f = int(round(float(s) * FPS)) + 1
        sc.frame_set(f); update(float(s))
        sc.render.filepath = os.path.join(OUT, f"still_{float(s):06.2f}.jpg")
        bpy.ops.render.render(write_still=True)
else:
    sc.render.use_overwrite = False; sc.render.use_placeholder = True   # resume: skip frames already on disk
    if os.environ.get("FS"): sc.frame_start = int(os.environ["FS"])
    if os.environ.get("FE"): sc.frame_end = int(os.environ["FE"])
    bpy.ops.render.render(animation=True)
