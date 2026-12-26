"""Posed people + real places for the bold look. In a scenes file: from people import *   (after from bkit import *)
person(x, FLOOR, 420, 'walk', kind='you')          one pose (feet or seat on y)
person(x, FLOOR, 420, 'stand', to='cheer', u=seg(t, t0, t0 + .4))   blend two poses on a word = show the verb
Poses: """
from bkit import *
import bkit

# angles in degrees from straight down, + = towards the facing side: (torso lean, head nod, R upper arm, R forearm, L upper arm, L forearm, R thigh, R shin, L thigh, L shin)
POSES = {
 'stand':  (2, 0, 10, 14, -10, -4, 5, 3, -5, -3),
 'walk':   (6, 4, 34, 60, -30, -8, 28, 6, -24, -40),
 'run':    (18, 6, 60, 140, -50, 30, 62, -10, -30, -85),
 'sit':    (4, 6, 26, 70, 18, 60, 88, 2, 84, -4),
 'slump':  (24, 34, 14, 22, 8, 14, 6, -2, -4, -8),
 'cheer':  (-3, -8, 132, 160, -132, -160, 12, 4, -12, -4),
 'point':  (2, 0, 88, 90, -12, 10, 8, 2, -8, -4),
 'phone':  (6, 24, 30, 140, -8, 4, 5, 2, -5, -3),
 'think':  (4, 10, 22, 158, 20, 80, 5, 2, -5, -3),
 'carry':  (-6, 0, 62, 88, 56, 84, 14, 0, -12, -10),
 'push':   (26, 4, 82, 88, 76, 84, 34, -4, -34, -44),
 'refuse': (-8, -4, 84, 170, 70, 160, 8, 2, -8, -4),
 'kneel':  (10, 8, 40, 60, 20, 40, 88, 0, 6, -88),
 'huddle': (30, 30, 42, 74, 30, 70, 122, -8, 116, -14),
 'write':  (16, 26, 40, 82, 20, 66, 88, 2, 84, -4),
 'talk':   (3, 0, 48, 100, -8, 10, 6, 3, -6, -3),
}
__doc__ += ', '.join(POSES) + ". 'lie' = asleep on (x, y).  Places: bedroom, shop, classroom, office, street, kitchen, livingroom, diner."
SEG = dict(torso=.30, ua=.155, fa=.15, th=.225, sh=.225, head=.105)   # lengths as a share of height
SKIN = {'you': (CYAN_C, CYAN_E), 'white': ((.95, .95, .92), (.95, .95, .92)), 'grey': ((.52, .53, .55), (.52, .53, .55)), 'dim': ((.30, .31, .33), (.30, .31, .33)), 'gold': (GOLD, GOLD), 'red': (RED, RED)}

# clothes + hair, so two people in one story are never mistaken for each other. (top, trousers, hair, hair style)
LOOKS = {
 'mom':    ((.86, .38, .36), (.33, .30, .42), (.36, .20, .12), 'bun'),
 'dad':    ((.27, .45, .66), (.36, .33, .29), (.22, .16, .12), 'short'),
 'gran':   ((.62, .50, .74), (.42, .38, .46), (.80, .80, .82), 'bun'),
 'grandad':((.48, .52, .36), (.36, .33, .29), (.80, .80, .82), 'sides'),
 'friend': ((.24, .62, .42), (.28, .32, .42), (.88, .62, .20), 'cap'),
 'woman':  ((.90, .62, .22), (.30, .34, .46), (.16, .12, .12), 'long'),
 'man':    ((.72, .46, .26), (.28, .32, .42), (.40, .26, .14), 'short'),
 'boss':   ((.20, .24, .34), (.20, .24, .34), (.24, .20, .18), 'suit'),
 'chef':   ((.93, .93, .90), (.28, .32, .42), (.42, .27, .16), 'toque'),
 'cook':   ((.30, .50, .74), (.36, .33, .44), (.42, .27, .16), 'long'),
 'waitress':((.36, .68, .66), (.30, .34, .46), (.62, .26, .14), 'bun'),
 'student':((.34, .42, .70), (.40, .36, .32), (.20, .15, .12), 'short'),
 'student2':((.70, .30, .34), (.28, .32, .42), (.62, .44, .22), 'short'),
 'poor':   ((.36, .35, .30), (.30, .28, .25), (.34, .30, .26), 'short'),
 'nurse':  ((.38, .62, .80), (.38, .62, .80), (.20, .14, .12), 'bun'),
 'worker': ((.93, .55, .18), (.26, .32, .44), (.95, .80, .20), 'hat'),
 'driver': ((.48, .52, .36), (.30, .28, .26), (.20, .26, .20), 'cap'),
 'captain':((.14, .19, .34), (.14, .19, .34), (.12, .15, .26), 'cap'),
 'janitor':((.33, .47, .55), (.33, .47, .55), (.72, .72, .74), 'sides'),
 'grad':   ((.17, .27, .50), (.17, .27, .50), (.10, .15, .30), 'grad'),
 'cleaner':((.33, .47, .55), (.33, .47, .55), (.40, .26, .14), 'short'),
 'ranger': ((.62, .56, .36), (.34, .38, .26), (.50, .38, .22), 'hat'),
 'pilot':  ((.24, .44, .78), (.24, .44, .78), (.72, .48, .22), 'bun'),
 'granny': ((.24, .44, .78), (.24, .44, .78), (.86, .86, .88), 'bun'),
 'engineer':((.90, .92, .95), (.26, .30, .42), (.10, .09, .10), 'short'),
 'major':  ((.44, .40, .52), (.28, .26, .32), (.74, .74, .76), 'sides'),
 'soldier':((.44, .50, .30), (.36, .40, .26), (.34, .38, .22), 'cap'),
 'police': ((.20, .32, .56), (.16, .22, .38), (.12, .18, .34), 'cap'),
 'girl':   ((.80, .42, .58), (.34, .36, .54), (.30, .18, .12), 'bun'),
 'kid':    ((.95, .76, .22), (.30, .46, .62), (.46, .28, .14), 'short'),
}
LOW = ('sit', 'write', 'kneel', 'huddle'); UPRIGHT = ('stand', 'walk', 'run')
def person(x, y, h, pose='stand', kind='white', a=1.0, face=1, to=None, u=0.0, bob=True, swing=0.0, look=None, mood=None):
    """x = hips, y = ground under the feet. face 1 right, -1 left. to/u blends into a second pose.
    look = clothes and hair (LOOKS); 'you' is always plain cyan, so leave look out for the viewer's own figure.
    walk/run cycle the limbs by themselves. Returns hand points ((rx, ry), (lx, ly)) and the head centre, to attach props."""
    if a <= 0.01: return
    t = P.t
    def ang(p):
        v = list(POSES[p])
        if p in ('walk', 'run'):
            s = math.sin(t * (7 if p == 'walk' else 12) + x * 0); k = (1 + s) / 2; w = list(v)
            for i, j in ((2, 4), (3, 5), (6, 8), (7, 9)): w[i], w[j] = lerp(v[i], v[j], k), lerp(v[j], v[i], k)
            v = w
        elif bob:
            b = math.sin(t * 3.0 + x * .01); v[0] += 2.2 * b; v[2] += 4.5 * b; v[4] -= 4 * b; v[1] += 3 * math.sin(t * 2.1 + x)
        return v
    A = ang(pose)
    if to:
        B = ang(to); q = eio(u)
        if pose in LOW and to not in UPRIGHT: B[6:] = A[6:]      # someone sitting stays seated: only the arms and back change
        A = [lerp(m, n, q) for m, n in zip(A, B)]
    def step(p, deg, L): r = math.radians(deg); return p[0] + face * math.sin(r) * L * h, p[1] + math.cos(r) * L * h
    # hips at origin first, then drop so the lowest foot touches y
    hip = (0.0, 0.0); k1 = step(hip, A[6], SEG['th']); f1 = step(k1, A[7], SEG['sh']); k2 = step(hip, A[8], SEG['th']); f2 = step(k2, A[9], SEG['sh'])
    oy = y - max(f1[1], f2[1], 0) - .028 * h
    mv = lambda p: (p[0] + x, p[1] + oy)
    r = math.radians(A[0]); neck = (face * math.sin(r) * SEG['torso'] * h, -math.cos(r) * SEG['torso'] * h)
    sh = (neck[0] * .90, neck[1] * .90); e1 = step(sh, A[2], SEG['ua']); h1 = step(e1, A[3], SEG['fa']); e2 = step(sh, A[4], SEG['ua']); h2 = step(e2, A[5], SEG['fa'])
    rn = math.radians(A[0] + A[1]); head = (neck[0] + face * math.sin(rn) * .115 * h, neck[1] - math.cos(rn) * .115 * h)
    c = P.c; shadow(x, y, h * .42, a)
    if P.glow and kind != 'you': return mv(h1), mv(h2), mv(head)
    col = SKIN[kind][1 if P.glow else 0]; back = tuple(v * .72 for v in col)
    def limb(pts, w, cc):
        c.new_path(); c.move_to(*mv(pts[0]))
        for p in pts[1:]: c.line_to(*mv(p))
        rgba(cc, a * (.7 if P.glow else 1)); c.set_line_width(w * h); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    lk = LOOKS[look] if look and kind != 'you' else None; dk = lambda v: tuple(q * .70 for q in v); foot = lambda f: (f[0] + face * .05 * h, f[1])
    limb((sh, e2, h2), .058, back); limb((hip, k2, f2, foot(f2)), .070, back)      # far side, darker
    if lk: limb((sh, e2), .066, dk(lk[0])); limb((hip, k2, f2), .074, dk(lk[1]))
    limb((hip, k1, f1, foot(f1)), .070, col)
    if lk: limb((hip, k1, f1), .074, lk[1])
    if lk and lk[3] in ('bun', 'long'):                                             # hair behind the head
        q = SEG['head'] * h; hx, hy = mv(head); c.new_path()
        if lk[3] == 'bun': c.arc(hx - face * q * .95, hy - q * .55, q * .48, 0, 7)
        else: rrect(hx - (q * 1.18 if face > 0 else -q * .02), hy - q * .5, q * 1.16, q * 2.0, q * .5)
        rgba(lk[2], a); c.fill()
    limb((hip, (neck[0], neck[1])), .135, lk[0] if lk else col)
    if lk and lk[3] == 'suit': limb(((neck[0] + face * .035 * h, neck[1] - .01 * h), (neck[0] * .45 + face * .035 * h, neck[1] * .45)), .030, RED)
    c.new_path(); c.arc(*mv(head), SEG['head'] * h, 0, 7); rgba(col, a * (.7 if P.glow else 1)); c.fill()
    if lk:
        q = SEG['head'] * h; c.save(); c.translate(*mv(head)); c.rotate(rn * face); c.scale(face, 1); rgba(lk[2], a); c.new_path()
        if lk[3] == 'cap': c.arc(0, -q * .12, q * 1.04, math.pi, 0); c.close_path(); c.fill(); rrect(q * .55, -q * .26, q * 1.0, q * .22, q * .1); c.fill()
        elif lk[3] == 'hat': c.arc(0, -q * .12, q * 1.06, math.pi, 0); c.close_path(); c.fill(); rrect(-q * 1.25, -q * .26, q * 2.6, q * .20, q * .1); c.fill()
        elif lk[3] == 'toque': rrect(-q * .92, -q * 1.35, q * 1.84, q * 1.05, q * .12); rgba((.96, .96, .94), a); c.fill(); [(c.arc(q * xx, -q * 1.45, q * .55, 0, 7), c.fill()) for xx in (-.55, .05, .60)]
        elif lk[3] == 'grad': c.arc(0, -q * .10, q * 1.04, math.pi, 0); c.close_path(); c.fill(); c.move_to(-q * 1.5, -q * .92); c.line_to(0, -q * 1.35); c.line_to(q * 1.5, -q * .92); c.line_to(0, -q * .50); c.close_path(); rgba((.20, .30, .54), a); c.fill(); rgba(GOLD, a); c.set_line_width(q * .10); c.move_to(0, -q * .92); c.line_to(-q * 1.05, -q * .78); c.line_to(-q * (1.05 + .12 * math.sin(t * 5)), -q * .05); c.stroke()
        elif lk[3] == 'sides': c.arc(-q * .82, q * .02, q * .36, 0, 7); c.fill()
        else: c.arc(0, 0, q * 1.05, math.radians(150), math.radians(322)); c.curve_to(q * .30, -q * .30, -q * .30, -q * .25, -q * .91, q * .52); c.close_path(); c.fill()
        m = mood if mood is not None else 1 if (to or pose) in ('cheer', 'talk') else -1 if (to or pose) in ('slump', 'think') else 0; sq = .12 if (t + x * .013) % 3.1 < .12 else 1      # eyes (they blink) and a mouth that fits the pose
        for ex in (.34, .72): c.save(); c.translate(q * ex, q * .10); c.scale(1, sq); c.new_path(); c.arc(0, 0, q * .085, 0, 7); rgba((.12, .11, .13), a); c.fill(); c.restore()
        c.new_path(); c.set_line_width(q * .075); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if m > 0: c.arc(q * .54, q * .38, q * .20, .25, math.pi - .25)
        elif m < 0: c.arc(q * .54, q * .66, q * .20, math.pi + .45, -.45)
        else: c.move_to(q * .42, q * .48); c.line_to(q * .68, q * .48)
        c.stroke(); c.restore()
    limb((sh, e1, h1), .058, tuple(min(1, v * 1.0) for v in col) if kind == 'you' else tuple(min(1, v * 1.08) for v in col))
    if lk: limb((sh, e1), .066, lk[0])
    if P.log is not None:
        hx, hy = mv(head); q = SEG['head'] * h; P.log.append(('pawn', kind, bkit._dev(hx - q, hy - q, hx + q, hy + q), a, h))
    return mv(h1), mv(h2), mv(head)

def lie(x, y, h, kind='you', a=1.0, zzz=True):
    """asleep on a surface at y, head to the left."""
    c = P.c; b = 1 + .03 * math.sin(P.t * 2)
    if a <= .01 or (P.glow and kind != 'you'): return
    col = SKIN[kind][1 if P.glow else 0]; rgba(col, a * (.7 if P.glow else 1))
    c.new_path(); c.arc(x - .36 * h, y - .11 * h, .105 * h, 0, 7); c.fill()
    rrect(x - .24 * h, y - .19 * h * b, .74 * h, .17 * h * b, .08 * h); c.fill()
    if zzz and not P.glow:
        for i in range(3):
            q = (P.t * .5 + i / 3) % 1; text('Z', x - .22 * h + 90 * q, y - .30 * h - 150 * q, 40 + 34 * q, WHITE, a * math.sin(q * math.pi), outline=5)

# ---- places: dark, low-contrast sets that fill the frame behind the action ----
WALL, EDGE = (.075, .09, .115), (.23, .27, .33)
def _wall(col=WALL, a=1.0):
    y0 = TOP - 40
    if P.glow: return
    c = P.c                                        # a pool of light in the middle of the room, falling off to the corners
    for yy, hh, k in ((y0, FLOOR - y0, 1.0), (FLOOR, H - FLOOR + 40, .72)):
        g = cairo.RadialGradient(CX, FLOOR - 220, 60, CX, FLOOR - 220, max(W * .62, 700)); g.add_color_stop_rgba(0, *[min(1, v * 2.3 * k) for v in col], a); g.add_color_stop_rgba(.55, *[v * 1.25 * k for v in col], a); g.add_color_stop_rgba(1, *[v * .55 * k for v in col], a)
        c.set_source(g); c.rectangle(-60, yy, W + 120, hh); c.fill()
    ln(-40, FLOOR, W + 40, FLOOR, EDGE, a, 6)
def _panel(x, y, w, h, fill, a=1.0, r=10, edge=EDGE, lw=6): box(x, y, w, h, edge, a, lw, fill, r)

@place
def bedroom(a=1.0, bed_x=None, night=True):
    _wall((.06, .075, .12) if night else (.12, .115, .10), a); wx = W * .80
    _panel(wx, TOP + 110, 230, 230, (.03, .05, .11) if night else (.42, .55, .62), a); ln(wx, TOP, wx, TOP + 220, EDGE, a, 6); circle(wx + 50, TOP + 70, 28, (.92, .92, .82) if night else GOLD, a)
    bx = W * .42 if bed_x is None else bed_x; bw = min(760, W * .72)
    _panel(bx - bw / 2 + 12, FLOOR - 150, 34, 300, (.24, .17, .11), a); _panel(bx, FLOOR - 70, bw, 110, (.18, .24, .38), a, 26); _panel(bx - bw * .36, FLOOR - 140, 170, 56, (.75, .77, .80), a, 24)
    return bx, FLOOR - 125        # lie() here
@place
def shop(name='SHOP', a=1.0, x=None):
    _wall(a=a); x = W * .64 if x is None else x; w = min(760, W * .78); h = FLOOR - TOP - 20
    _panel(x, FLOOR - h / 2, w, h, (.11, .13, .16), a, 6); _panel(x - w * .20, FLOOR - h * .32, w * .46, h * .46, (.62, .48, .24), a, 6, EDGE); lampglow(x - w * .2, FLOOR - h * .4, w * .42, a)
    for i, c in enumerate(((.80, .30, .26), (.24, .52, .50), (.93, .72, .30), (.36, .42, .66), (.80, .30, .26))): bx = x - w * .365 + w * .083 * i; bh = h * (.13 + .05 * (i % 2)); frect(bx - w * .028, FLOOR - h * .12 - bh, w * .056, bh, 6, c, a); frect(bx - w * .013, FLOOR - h * .12 - bh - h * .03, w * .026, h * .035, 3, (.92, .90, .84), a)
    frect(x - w * .42, FLOOR - h * .12, w * .44, h * .03, 3, (.36, .23, .14), a); _panel(x + w * .29, FLOOR - h * .30, w * .24, h * .60, (.05, .06, .07), a, 6)
    n = 8
    for i in range(n):
        q = x - w / 2 + w * i / n; poly([(q, FLOOR - h * .74), (q + w / n, FLOOR - h * .74), (q + w / n, FLOOR - h * .60), (q, FLOOR - h * .60)], EDGE, a, 0, (.80, .20, .18) if i % 2 else (.90, .89, .85))
    text(name, x, FLOOR - h * .87, fit(name, w * .9, h * .20), WHITE, a)
    lampglow(x, FLOOR - h * .87, w * .5, a * .6)
    return x + w * .29            # door x
@place
def classroom(board='', a=1.0):
    _wall((.10, .11, .12), a); bw = min(900, W * .8); cy = TOP + 120
    _panel(CX, cy, bw, 250, (.07, .19, .14), a, 6, (.45, .33, .20), 14)
    if board: text(board, CX, cy, fit(board, bw - 80, 120), (.90, .94, .90), a)
    return FLOOR
@noglow
def desk(x, y=None, w=330, a=1.0, laptop=False):
    y = FLOOR if y is None else y; ln(x - w * .42, y - 130, x - w * .42, y, (.42, .31, .20), a, 16); ln(x + w * .42, y - 130, x + w * .42, y, (.42, .31, .20), a, 16); frect(x - w / 2, y - 152, w, 26, 8, (.62, .45, .28), a)
    if laptop: poly([(x - 80, y - 152), (x - 60, y - 270), (x + 90, y - 270), (x + 80, y - 152)], (.75, .78, .82), a, 6, (.16, .30, .38))
@noglow
def chair(x, y=None, a=1.0, face=1):
    y = FLOOR if y is None else y
    for d in (-45, 45): ln(x + d, y - 105, x + d, y, EDGE, a, 14)
    frect(x - 62, y - 118, 124, 22, 8, (.34, .39, .47), a); ln(x - face * 58, y - 110, x - face * 72, y - 290, (.34, .39, .47), a, 20)
@place
def office(a=1.0):
    _wall((.085, .10, .125), a); n = 5 if not VERT else 3
    for i in range(n): _panel(W * (i + .5) / n, TOP + 95, W / n - 50, 210, (.09, .13, .20), a, 4)
    for i in range(18):
        r = random.Random(i); circle(r.uniform(40, W - 40), TOP + r.uniform(15, 180), 5, GOLD, a * .55)
@place
def street(a=1.0):
    y0 = TOP - 40; frect(-40, y0, W + 80, FLOOR - y0, 0, (.045, .055, .085), a); r = random.Random(4); x = -60
    while x < W + 60:
        w = r.uniform(150, 270); h = r.uniform(.45, .98) * (FLOOR - TOP); frect(x, FLOOR - h, w - 10, h, 0, (.09, .105, .135), a)
        for i in range(int((w - 50) // 46)):
            for j in range(int((h - 60) // 62)):
                if r.random() < .38: frect(x + 26 + i * 46, FLOOR - h + 30 + j * 62, 22, 30, 2, GOLD, a * r.uniform(.25, .7))
        x += w
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.055, .06, .07), a); ln(-40, FLOOR, W + 40, FLOOR, EDGE, a, 8)
    for i in range(9): frect(((i * 260 - P.t * 0) % (W + 260)) - 130, FLOOR + (H - FLOOR) * .55, 130, 14, 4, (.45, .43, .33), a)
@place
def farm(a=1.0, night=0.0):
    """open fields, a farmhouse and a fence, sunset or night."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgba(0, .05, .06, .12, a); g.add_color_stop_rgba(1, lerp(.42, .10, night), lerp(.22, .11, night), lerp(.14, .20, night), a); c.set_source(g); c.rectangle(-60, y0, W + 120, FLOOR - y0); c.fill()
    lampglow(W * .72, FLOOR - 130, 420, a * (1 - night)); circle(W * .72, FLOOR - 130, 62, (.98, .72, .36), a * (1 - .9 * night))
    for x, q, col in ((W * .25, 620, (.16, .20, .14)), (W * .85, 760, (.13, .17, .12))): c.new_path(); c.save(); c.translate(x, FLOOR + 40); c.scale(q, 170); c.arc(0, 0, 1, math.pi, 0); c.restore(); rgba(col, a); c.fill()
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.15, .13, .08), a); [ln(CX + (i - 4) * 60, FLOOR, CX + (i - 4) * 330, H + 40, (.21, .17, .10), a, 10) for i in range(9)]
    for i in range(12): x = i * 175 - 20; ln(x, FLOOR - 78, x, FLOOR, (.34, .27, .19), a, 13)
    for yy in (62, 30): ln(-40, FLOOR - yy, W + 40, FLOOR - yy, (.34, .27, .19), a, 9)
    return FLOOR
@place
def campus(a=1.0, dx=None):
    """old university front: brick wall, tall arched windows with bars, a wooden double door under a stone arch at dx, lanterns, ivy. Returns the doorway middle."""
    _wall((.20, .115, .095), a); dx = W * .68 if dx is None else dx; n = 7 if not VERT else 4; y0 = TOP - 40
    if P.glow: return dx
    for j in range(11):
        yy = y0 + 20 + j * 42; ln(-40, yy, W + 40, yy, (.15, .085, .07), a, 4)
        for i in range(17): xx = i * 124 + (62 if j % 2 else 0) - 40; ln(xx, yy, xx, yy + 42, (.15, .085, .07), a, 4)
    def arch(x, w, h, col, base):
        c = P.c; c.new_path(); c.move_to(x - w / 2, base); c.line_to(x - w / 2, base - h + w / 2); c.arc(x, base - h + w / 2, w / 2, math.pi, 0); c.line_to(x + w / 2, base); c.close_path(); rgba(col, a); c.fill()
    for i in range(n):
        x = W * (i + .5) / n; on = i % 3 == 0
        if abs(x - dx) < 230: continue
        arch(x, 156, 300, (.55, .49, .40), FLOOR - 120); arch(x, 126, 280, (.96, .78, .42) if on else (.12, .16, .22), FLOOR - 126); ln(x, FLOOR - 126, x, FLOOR - 404, (.55, .49, .40), a, 8); [ln(x - 62, FLOOR - 126 - q, x + 62, FLOOR - 126 - q, (.55, .49, .40), a, 7) for q in (75, 150, 215)]; frect(x - 92, FLOOR - 124, 184, 16, 3, (.62, .56, .46), a)
    arch(dx, 330, 440, (.58, .52, .43), FLOOR); arch(dx, 262, 400, (.40, .25, .14), FLOOR); ln(dx, FLOOR, dx, FLOOR - 398, (.22, .13, .07), a, 8); [frect(dx + q - 40, FLOOR - 250, 80, 110, 6, (.32, .19, .10), a) for q in (-64, 64)]; [frect(dx + q - 40, FLOOR - 115, 80, 90, 6, (.32, .19, .10), a) for q in (-64, 64)]; [circle(dx + q, FLOOR - 128, 9, GOLD, a) for q in (-14, 14)]
    for q in (-215, 215): lampglow(dx + q, FLOOR - 330, 210, a * .8); frect(dx + q - 14, FLOOR - 350, 28, 42, 4, (1.0, .84, .50), a)
    frect(dx - 215, FLOOR - 14, 430, 26, 4, (.55, .49, .40), a); return dx
@place
def hall(a=1.0, seats=True):
    """stage with a curtain, for talks, prizes and shows."""
    _wall((.13, .055, .06), a)
    for i in range(16 if not VERT else 9): frect(i * 122 - 20, TOP - 40, 74, FLOOR - TOP + 40, 26, (.36, .09, .10), a)
    lampglow(CX, TOP + 60, 620, a); frect(-40, FLOOR, W + 80, 26, 0, (.40, .27, .16), a)
    return FLOOR
@place
def hospital(a=1.0):
    _wall((.10, .135, .145), a)
    for i in range(3 if not VERT else 2): _panel(W * (.2 + .3 * i), TOP + 95, 250, 200, (.10, .16, .24), a, 8, (.45, .55, .58))
    frect(-40, FLOOR - 150, W + 80, 12, 0, (.40, .52, .54), a); return FLOOR
@place
def park(a=1.0, night=0.0):
    farm(a, night)
    for x, k in ((W * .10, 1.0), (W * .90, 1.15)): ln(x, FLOOR - 190 * k, x, FLOOR, (.30, .20, .13), a, 34); [circle(x + q, FLOOR - yy * k, r * k, (.17, .33, .22), a) for q, yy, r in ((-70, 270, 90), (70, 280, 95), (0, 350, 105))]
    return FLOOR
@place
def kitchen(a=1.0):
    _wall((.15, .125, .10), a)
    for i in range(4 if not VERT else 2): _panel(W * .14 + i * 270, TOP + 70, 245, 160, (.27, .20, .14), a, 6, (.36, .27, .18)); ln(W * .14 + i * 270 + 90, TOP + 95, W * .14 + i * 270 + 90, TOP + 130, (.62, .56, .46), a, 7)
    lx = W * .82; ln(lx, TOP - 40, lx, TOP + 30, (.34, .30, .26), a, 7); lampglow(lx, TOP + 70, 440, a * .8); poly([(lx - 75, TOP + 80), (lx + 75, TOP + 80), (lx + 28, TOP + 25), (lx - 28, TOP + 25)], GOLD, a, 0, (.80, .30, .24))
    frect(-40, FLOOR - 170, W + 80, 26, 0, (.66, .60, .52), a); frect(-40, FLOOR - 144, W + 80, 144, 0, (.21, .16, .12), a)
    for i in range(8): ln(i * 270 + 40, FLOOR - 130, i * 270 + 40, FLOOR - 10, (.28, .21, .15), a, 6)
    return FLOOR - 170            # worktop y

def lampglow(x, y, r, a=1.0, col=(1.0, .80, .48)):
    if P.glow or a <= .01: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, .34 * a); g.add_color_stop_rgba(.4, *col, .12 * a); g.add_color_stop_rgba(1, *col, 0); P.c.set_source(g); P.c.new_path(); P.c.arc(x, y, r, 0, 7); P.c.fill()
@place
def diner(a=1.0, name='DINER', nx=None):
    """red booths, checkered floor, neon sign, two hanging lamps."""
    _wall((.19, .10, .095), a); n = 4 if not VERT else 2
    frect(-40, FLOOR - 250, W + 80, 18, 0, (.85, .80, .70), a)
    for i in range(int(W / 120) + 1): frect(i * 120 - 30, FLOOR + 6, 60, 22, 0, (.72, .68, .60), a * .5); frect(i * 120 + 30, FLOOR + 28, 60, 26, 0, (.72, .68, .60), a * .5)
    for lx in ((W * .26, W * .74) if not VERT else (W * .5,)): ln(lx, TOP - 40, lx, TOP + 10, (.4, .34, .3), a, 7); lampglow(lx, TOP + 50, 460, a); poly([(lx - 70, TOP + 60), (lx + 70, TOP + 60), (lx + 26, TOP + 5), (lx - 26, TOP + 5)], GOLD, a, 0, (.90, .30, .26))
    if name: nx = nx or CX; lampglow(nx, TOP - 70, 330, a, (1.0, .25, .22)); text(name, nx, TOP - 84, 125, (1.0, .42, .38), a)
    return FLOOR
@place
def livingroom(a=1.0, night=0.0, window=True):
    _wall((.17, .13, .105) if night < .5 else (.13, .105, .115), a)
    lx = W - 150 if not VERT else W - 110; ln(lx, FLOOR, lx, TOP + 90, (.34, .27, .20), a, 12); lampglow(lx, TOP + 90, 420, a * (.55 + .35 * night)); poly([(lx - 62, TOP + 110), (lx + 62, TOP + 110), (lx + 38, TOP + 10), (lx - 38, TOP + 10)], GOLD, a, 0, (.93, .76, .45))
    for px, pw, ph, pc in ((W * .40, 150, 110, (.26, .34, .36)), (W * .49, 90, 120, (.38, .27, .24))): _panel(px, TOP + 60, pw, ph, pc, a, 4, (.36, .28, .20), 8)
    frect(W * .18, FLOOR + 24, W * .64, 40, 20, (.25, .13, .13), a)
    if window:
        wx = 230; _panel(wx, TOP + 190, 260, 260, (.42 - .36 * night, .55 - .46 * night, .62 - .44 * night), a, 8); ln(wx, TOP + 60, wx, TOP + 320, EDGE, a, 6)
    return FLOOR

# ---- camera: wrap a scene body so it moves with a purpose. with shot(t, t0, t1, z0=1, z1=1.25, at_=(x, y)): ... ----
class shot:
    """push in on (z1 > z0), pull back from (z1 < z0) or follow (pan=(dx, dy)) a point between t0 and t1."""
    def __init__(s, t, t0, t1, z0=1.0, z1=1.25, at_=None, pan=(0, 0)):
        s.u = eio(seg(t, t0, t1)); s.z = lerp(z0, z1, s.u); s.p = at_ or (CX, FLOOR); s.pan = pan
    def __enter__(s):
        c = P.c; c.save(); c.translate(s.p[0] + s.pan[0] * s.u, s.p[1] + s.pan[1] * s.u); c.scale(s.z, s.z); c.translate(-s.p[0], -s.p[1])
    def __exit__(s, *e): P.c.restore()
@place
def lot(a=1.0, night=0.0, store=True):
    """empty car park behind a closed store: painted bays, a lamp post, evening sky."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .08, .09, .17); g.add_color_stop_rgb(1, *(lerp(p, q, night) for p, q in zip((.42, .24, .20), (.10, .11, .20)))); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    if store: frect(W * .52, FLOOR - 270, W * .40, 270, 4, (.16, .17, .21), a); frect(W * .52, FLOOR - 270, W * .40, 46, 0, (.24, .25, .30), a); [frect(W * .55 + i * W * .12, FLOOR - 190, W * .09, 190, 4, (.10, .11, .14), a) for i in range(3)]
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.10, .105, .12), a)
    for i in range(9): x = W * (i + .5) / 9; poly([(x - 6, FLOOR + 8), (x + 6, FLOOR + 8), (x + (x - CX) * .28 + 12, FLOOR + 150), (x + (x - CX) * .28 - 12, FLOOR + 150)], (.62, .62, .58), a * .8, 0, (.62, .62, .58))
    lx = W * .08; ln(lx, FLOOR, lx, TOP + 10, (.34, .36, .40), a, 12); ln(lx, TOP + 12, lx + 80, TOP + 12, (.34, .36, .40), a, 10); lampglow(lx + 80, TOP + 30, 380, a); return FLOOR
@place
def bareroom(a=1.0, dark=0.0):
    """empty test room: one swinging bulb, nothing else."""
    _wall(tuple(v * (1 - .6 * dark) for v in (.15, .16, .17)), a); q = CX + 95 * math.sin(P.t * 1.9); ln(CX, TOP - 40, q, TOP + 40, (.36, .38, .42), a, 6); lampglow(q, TOP + 60, 640, a * (1 - dark)); circle(q, TOP + 56, 20, (.98, .92, .72), a * (1 - .8 * dark)); frect(-40, FLOOR - 26, W + 80, 26, 0, (.20, .21, .23), a); return FLOOR
@place
def lake(a=1.0, day=.5, dock=.56, mist=.5):
    """quiet lake at dawn with a wooden dock on the left; people stand or sit on it at FLOOR, the water is beyond x = W * dock. day 0 night, 1 sunrise."""
    y0 = TOP - 40; hy = FLOOR - 95; c = P.c
    if P.glow: return W * dock
    g = cairo.LinearGradient(0, y0, 0, hy); g.add_color_stop_rgb(0, .07, .09, .18); g.add_color_stop_rgb(1, *(lerp(p, q, day) for p, q in zip((.14, .16, .28), (.92, .55, .36)))); c.rectangle(-40, y0, W + 80, hy - y0); c.set_source(g); c.fill()
    sx, sy = W * .80, hy - 40 - 60 * day; lampglow(sx, sy, 420, a * day, (1.0, .76, .46)); circle(sx, sy, 62, (.99, .82, .50), a * min(1, day * 1.6))
    for x, w, h, col in ((W * .10, 760, 150, (.13, .17, .23)), (W * .55, 900, 105, (.11, .15, .20)), (W * .98, 640, 165, (.13, .17, .23))): poly([(x - w / 2, hy), (x - w * .22, hy - h * .8), (x, hy - h), (x + w * .24, hy - h * .7), (x + w / 2, hy)], col, a, 0, col)
    g = cairo.LinearGradient(0, hy, 0, H); g.add_color_stop_rgb(0, *(lerp(p, q, day) for p, q in zip((.10, .15, .26), (.46, .38, .42)))); g.add_color_stop_rgb(.45, .09, .15, .24); g.add_color_stop_rgb(1, .03, .05, .09); c.rectangle(-40, hy, W + 80, H - hy + 40); c.set_source(g); c.fill()
    for i in range(16): r = random.Random(i); yy = hy + 14 + r.random() ** 1.5 * 260; x = r.random() * W + 40 * math.sin(P.t * .9 + i); ln(x - 60, yy, x + 60, yy, (.72, .66, .66), a * .5 * (.6 + .4 * math.sin(P.t * 2.4 + i * 2)), 6)
    for i in range(3): x = (i * W * .42 + P.t * 26) % (W * 1.3) - W * .15; g = cairo.RadialGradient(x, 0, 0, x, 0, 330); g.add_color_stop_rgba(0, .8, .82, .88, .16 * mist); g.add_color_stop_rgba(1, .8, .82, .88, 0); c.save(); c.translate(0, hy - 8); c.scale(1, .16); c.set_source(g); c.arc(x, 0, 330, 0, 7); c.fill(); c.restore()
    for i in range(3): bx = (i * 260 + P.t * 70) % (W + 300) - 150; by = TOP + 30 + 46 * i + 12 * math.sin(P.t * 2 + i); q = 15 * math.sin(P.t * 9 + i * 2); [ln(bx, by, bx + s * 28, by - 9 - q, (.10, .11, .16), a, 7) for s in (-1, 1)]
    dx = W * dock
    for x in (dx * .25, dx * .62, dx - 40): ln(x, FLOOR + 20, x, FLOOR + 190, (.24, .17, .12), a, 26)
    frect(-40, FLOOR, dx + 40, 30, 4, (.50, .36, .24), a); [ln(x * 74, FLOOR + 2, x * 74, FLOOR + 28, (.32, .22, .15), a, 4) for x in range(1, int(dx / 74) + 1)]; return dx
@place
def daycare(a=1.0, dx=None, name='DAY CARE'):
    """bright front of a day care with a coloured door at dx."""
    _wall((.20, .17, .13), a); dx = W * .70 if dx is None else dx; w = 250; h = 430
    for i in range(int(W / 150) + 1): circle(i * 150 + 30, TOP + 4, 46, ((.85, .34, .30), (.93, .72, .30), (.30, .62, .50), (.32, .52, .78))[i % 4], a)
    frect(-40, TOP - 46, W + 80, 50, 0, (.30, .24, .18), a); _panel(dx, FLOOR - h / 2, w, h, (.30, .52, .72), a, 12, (.90, .84, .70), 14); _panel(dx, FLOOR - h * .68, w * .56, h * .30, (.98, .86, .54), a, 10, (.90, .84, .70), 8); circle(dx + w * .34, FLOOR - h * .42, 13, GOLD, a); lampglow(dx, FLOOR - h * .7, 330, a)
    if name: text(name, dx, FLOOR - h - 42, fit(name, 380, 84), (.98, .92, .78), a, outline=8)
    return dx
@place
def canteen(a=1.0):
    """school lunch hall: big windows and a menu board."""
    _wall((.17, .165, .13), a)
    for i in range(3 if not VERT else 2): x = W * (.18 + .32 * i); _panel(x, TOP + 105, 330, 210, (.40, .52, .58), a, 6, (.60, .54, .42), 12); ln(x, TOP + 5, x, TOP + 205, (.60, .54, .42), a, 8); lampglow(x, TOP + 110, 330, a * .5, (.85, .92, 1.0))
    frect(-40, FLOOR - 96, W + 80, 14, 0, (.44, .36, .24), a); return FLOOR
@place
def hallway(a=1.0):
    """empty school corridor: tiled wall, ceiling lights, shiny floor. Put lockers() on it."""
    _wall((.14, .155, .15), a)
    for i in range(3 if not VERT else 2): x = W * (.2 + .3 * i); frect(x - 130, TOP - 34, 260, 20, 6, (.92, .95, .90), a); lampglow(x, TOP - 10, 340, a * .7, (.92, 1.0, .94))
    for i in range(9): x = W * (i + .5) / 9; ln(x, FLOOR + 6, x + (x - CX) * .3, FLOOR + 150, (.17, .19, .19), a, 5)
    return FLOOR
@place
def airport(a=1.0, plane=True):
    """departure gate: tall windows with a parked plane outside."""
    _wall((.10, .12, .16), a)
    for i in range(5 if not VERT else 3): x = W * (i + .5) / (5 if not VERT else 3); _panel(x, TOP + 140, W / (5 if not VERT else 3) - 24, 330, (.16, .24, .38), a, 4, (.44, .48, .54), 10)
    if plane: y = TOP + 215; x = W * .42; frect(x - 330, y - 44, 640, 82, 41, (.82, .85, .88), a); poly([(x - 320, y - 30), (x - 250, y - 30), (x - 300, y - 130), (x - 345, y - 130)], (.80, .30, .28), a, 0, (.80, .30, .28)); poly([(x - 60, y + 10), (x + 70, y + 10), (x - 120, y + 84)], (.62, .66, .72), a, 0, (.62, .66, .72)); [circle(x - 200 + 48 * i, y - 14, 10, (.20, .28, .40), a) for i in range(9)]
    frect(-40, FLOOR - 60, W + 80, 10, 0, (.34, .38, .44), a); return FLOOR
@place
def beach(a=1.0, sea=.55):
    """Florida beach at sunset: sea on the right from x = W * sea, sand on the left, a palm, a low sun. Returns the water line x."""
    y0 = TOP - 40; hy = FLOOR - 150; c = P.c
    if P.glow: return W * sea
    g = cairo.LinearGradient(0, y0, 0, hy); g.add_color_stop_rgb(0, .10, .14, .30); g.add_color_stop_rgb(1, .93, .56, .40); c.rectangle(-40, y0, W + 80, hy - y0); c.set_source(g); c.fill()
    lampglow(W * .80, hy - 60, 460, a, (1.0, .74, .42)); circle(W * .80, hy - 50, 74, (.99, .80, .46), a)
    g = cairo.LinearGradient(0, hy, 0, H); g.add_color_stop_rgb(0, .20, .44, .56); g.add_color_stop_rgb(1, .05, .16, .26); c.rectangle(-40, hy, W + 80, H - hy); c.set_source(g); c.fill()
    for i in range(22): r = random.Random(i); yy = hy + 12 + r.random() * 290; x = r.random() * W + 46 * math.sin(P.t * 1.4 + i); ln(x - 60, yy, x + 60, yy, (.92, .80, .70), a * .45 * (.6 + .4 * math.sin(P.t * 2.6 + i * 2)), 5)
    q = 16 * math.sin(P.t * 1.6); sx = W * sea; c.new_path(); c.move_to(-40, hy + 24); c.line_to(sx * .55, hy + 40); c.curve_to(sx * .85, hy + 60, sx * .85 + q, FLOOR - 10, sx + q, FLOOR + 30); c.curve_to(sx + 40 + q, FLOOR + 80, sx + 90, H - 60, sx + 120, H + 40); c.line_to(-40, H + 40); c.close_path(); rgba((.93, .92, .88), a * .7); c.set_line_width(12); c.stroke_preserve(); rgba((.80, .64, .42), a); c.fill(); return sx
def palm(x, y, h, a=1.0):
    """palm tree standing on y, its leaves sway."""
    c = P.c
    if P.glow: return
    c.new_path(); c.move_to(x, y); c.curve_to(x + h * .06, y - h * .4, x - h * .02, y - h * .7, x + h * .12, y - h * .92); rgba((.42, .29, .18), a); c.set_line_width(h * .055); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); tx, ty = x + h * .12, y - h * .92
    for i, d in enumerate((-165, -140, -95, -45, -12, 18)): r = math.radians(d + 4 * math.sin(P.t * 1.8 + i)); ex, ey = tx + math.cos(r) * h * .36, ty + math.sin(r) * h * .26 + h * .10; c.new_path(); c.move_to(tx, ty); c.curve_to(tx + (ex - tx) * .35, ty + math.sin(r) * h * .30, ex, ey - h * .12, ex, ey); c.curve_to(ex - (ex - tx) * .2, ey - h * .06, tx + (ex - tx) * .4, ty + math.sin(r) * h * .12, tx, ty); rgba((.20, .50, .32) if i % 2 else (.16, .42, .28), a); c.fill()
@place
def whitehouse(a=1.0):
    """the White House on its lawn at dusk: columns, triangle roof, flag."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .08, .11, .22); g.add_color_stop_rgb(1, .30, .32, .46); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); by = FLOOR - 70; w = (.86, .87, .90); d = (.62, .65, .72)
    frect(CX - 640, by - 250, 1280, 250, 0, w, a); frect(CX - 660, by - 268, 1320, 22, 0, d, a)
    for i in range(12):
        x = CX - 590 + i * 107
        if abs(x - CX) > 215: [frect(x - 24, by - yy, 48, 78, 4, (.98, .84, .52) if (i + j) % 3 else (.22, .28, .38), a) for j, yy in enumerate((222, 112))]
    frect(CX - 210, by - 290, 420, 290, 0, (.74, .76, .82), a); [frect(CX - 200 + i * 92, by - 280, 32, 280, 4, (.97, .97, .98), a) for i in range(5)]; frect(CX - 45, by - 130, 90, 130, 4, (.30, .26, .24), a); c.new_path(); c.move_to(CX - 235, by - 285); c.line_to(CX, by - 380); c.line_to(CX + 235, by - 285); c.close_path(); rgba((.95, .95, .97), a); c.fill()
    ln(CX, by - 380, CX, by - 480, (.8, .82, .86), a, 6); q = 6 * math.sin(P.t * 5); c.new_path(); c.move_to(CX, by - 478); c.curve_to(CX + 30, by - 490 + q, CX + 55, by - 466 - q, CX + 88, by - 478); c.line_to(CX + 88, by - 430); c.curve_to(CX + 55, by - 418 - q, CX + 30, by - 442 + q, CX, by - 430); c.close_path(); rgba((.80, .26, .26), a); c.fill(); frect(CX, by - 476, 36, 24, 0, (.22, .34, .62), a)
    frect(-40, by, W + 80, 80, 0, (.16, .30, .18), a); frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.10, .105, .12), a); [ln(x * 60, FLOOR - 74, x * 60, FLOOR, (.10, .11, .13), a, 6) for x in range(0, 33)]; ln(-40, FLOOR - 62, W + 40, FLOOR - 62, (.10, .11, .13), a, 7); return FLOOR
def swimmer(x, y, h, look='driver', t=0.0, a=1.0):
    """someone swimming towards the right, y = water surface: arms turn, only the top half shows."""
    c = P.c; c.save(); c.rectangle(x - h * 2, y - h * 3, h * 4, h * 3); c.clip(); th = t * 4.5
    for k in (math.pi, 0):
        sx, sy = x - h * .1, y - h * .12; ex, ey = sx + math.cos(th + k) * h * .62, sy + math.sin(th + k) * h * .62; ln(sx, sy, ex, ey, SKIN['white'][0], a, h * .17)
    c.restore(); q = h * .30; hx, hy = x + h * .30, y - h * .34 + 6 * math.sin(t * 4)
    circle(hx, hy, q, SKIN['white'][0], a)
    if P.glow: return
    c.new_path(); c.arc(hx, hy, q * 1.04, math.radians(180), math.radians(330)); c.close_path(); rgba((.30, .22, .16), a); c.fill()
    for ex in (.30, .68): c.new_path(); c.arc(hx + q * ex, hy + q * .1, q * .09, 0, 7); rgba((.12, .11, .13), a); c.fill()
    c.new_path(); c.arc(hx + q * .5, hy + q * .36, q * .22, .2, math.pi - .2); c.set_line_width(q * .09); c.stroke()
    for i in range(3): ln(x - h * (1.0 + .3 * i), y + 10 + 12 * i, x + h * (.3 - .2 * i), y + 10 + 12 * i, (.95, .96, .97), a * .8, 8)
@place
def jungle(a=1.0, dusk=.4):
    """thick jungle: far hills, trunks, vines, big leaves that sway at both sides."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .05, .11, .12); g.add_color_stop_rgb(1, .20, .34, .24); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); lampglow(W * .62, TOP + 90, 420, a * .8, (.86, .92, .60))
    for i in range(12): r = random.Random(i + 5); x = W * (i + .5) / 12 + r.uniform(-40, 40); w = r.uniform(26, 58); frect(x, y0, w, FLOOR - y0, 0, (.10, .15, .12) if i % 2 else (.13, .19, .14), a)
    for i in range(6): x = W * (i + .7) / 6.4; c.new_path(); c.move_to(x, y0); c.curve_to(x + 30, y0 + 90, x + 120, y0 + 130 + 34 * math.sin(P.t * 2.1 + i), x + 170, y0); rgba((.16, .32, .18), a); c.set_line_width(9); c.stroke()
    for i in range(16): r = random.Random(i + 70); circle((r.random() * W + 60 * math.sin(P.t * 1.1 + i)) % W, y0 + 60 + r.random() * 380 + 26 * math.sin(P.t * 1.7 + i * 2), 5, (.96, .92, .50), a * (.35 + .6 * abs(math.sin(P.t * 2.6 + i))))
    def leaf(x, y, L, d, col):
        q = math.radians(d + 8 * math.sin(P.t * 2.2 + x * .01)); ex, ey = x + math.cos(q) * L, y + math.sin(q) * L; nx, ny = -math.sin(q) * L * .20, math.cos(q) * L * .20; mx, my = (x + ex) / 2, (y + ey) / 2
        c.new_path(); c.move_to(x, y); c.curve_to(mx + nx, my + ny, mx + nx, my + ny, ex, ey); c.curve_to(mx - nx, my - ny, mx - nx, my - ny, x, y); rgba(col, a); c.fill(); ln(x, y, ex, ey, shade_(col, 1.3), a, 4)
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.08, .12, .08), a)
    for i in range(16): r = random.Random(i + 40); leaf(r.random() * W, FLOOR + 6, r.uniform(50, 110), -90 + r.uniform(-50, 50), (.14, .28, .16))
    for i, d in enumerate((-80, -58, -36, -16, 6)): leaf(-30, FLOOR + 20, 330 - 20 * i, d, ((.18, .42, .22), (.14, .34, .20))[i % 2]); leaf(W + 30, FLOOR + 20, 330 - 20 * i, 180 - d, ((.18, .42, .22), (.14, .34, .20))[i % 2])
    return FLOOR
def shade_(col, k): return tuple(min(1, v * k) for v in col)
@place
def storm(a=1.0, flash=0.0):
    """mountain forest under a black storm cloud, rain; flash 0-1 lights the sky."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .09 + .4 * flash, .10 + .4 * flash, .17 + .4 * flash); g.add_color_stop_rgb(1, .24 + .3 * flash, .28 + .3 * flash, .36 + .3 * flash); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for x, w, h, col in ((W * .20, 900, 300, (.15, .19, .26)), (W * .78, 1100, 340, (.13, .17, .24)), (W * .50, 800, 210, (.11, .15, .20))): poly([(x - w / 2, FLOOR), (x - w * .15, FLOOR - h * .8), (x, FLOOR - h), (x + w * .20, FLOOR - h * .7), (x + w / 2, FLOOR)], col, a, 0, col)
    for i in range(15):
        r = random.Random(i + 9); x = W * (i + .5) / 15 + r.uniform(-30, 30); h = r.uniform(90, 170)
        for k in range(3): poly([(x - h * (.30 - .06 * k), FLOOR - h * .26 * k), (x, FLOOR - h * (.52 + .24 * k)), (x + h * (.30 - .06 * k), FLOOR - h * .26 * k)], (.08, .16, .13), a, 0, (.08, .16, .13))
    for row, (dy, k) in enumerate(((66, .8), (10, 1.0))):
        for i in range(16): x = W * i / 15 + 26 * math.sin(P.t * .8 + row * 2); circle(x, y0 + dy + 10 * (i * 7 % 3), 84 + 16 * (i * 5 % 3), tuple((v + .3 * flash) * k for v in (.15, .16, .21)), a)
    frect(-40, y0 - 60, W + 80, 90, 0, tuple(v + .3 * flash for v in (.15, .16, .21)), a)
    for i in range(46): r = random.Random(i); q = (P.t * 1.5 + r.random()) % 1; x = r.random() * (W + 80); yy = lerp(y0 + 60, FLOOR, q); ln(x, yy, x - 9, yy + 34, (.62, .70, .82), a * .45, 3)
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.10, .14, .11), a); return FLOOR
@place
def launchpad(a=1.0, sky=.5):
    """desert launch site at dawn: mesas, a gantry tower, ground lights."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .07, .09, .22); g.add_color_stop_rgb(1, .30 + .5 * sky, .24 + .22 * sky, .30 + .06 * sky); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i in range(34): r = random.Random(i + 3); circle(r.random() * W, y0 + r.random() * 190, 2.4, (.95, .95, 1), a * (.4 + .5 * abs(math.sin(P.t * 2 + i))))
    for x, w, h in ((W * .12, 420, 130), (W * .45, 520, 90), (W * .90, 480, 150)): poly([(x - w / 2, FLOOR), (x - w * .36, FLOOR - h), (x + w * .34, FLOOR - h), (x + w / 2, FLOOR)], (.26, .15, .16), a, 0, (.26, .15, .16))
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.17, .12, .12), a); [circle(W * (i + .5) / 9, FLOOR + 14, 7, GOLD, a * (.5 + .5 * math.sin(P.t * 4 + i))) for i in range(9)]; return FLOOR
@place
def space(a=1.0):
    """deep space with drifting stars; the floor stays empty."""
    y0 = TOP - 40
    if P.glow: return FLOOR
    frect(-40, y0, W + 80, H - y0 + 40, 0, (.03, .035, .08), a)
    for i in range(90): r = random.Random(i); circle((r.random() * W - P.t * (8 + 20 * r.random())) % W, y0 + r.random() * (H - y0), 1.5 + 2.2 * r.random(), (.95, .95, 1), a * (.4 + .5 * abs(math.sin(P.t * 2 + i))))
    return FLOOR
@place
def lab(a=1.0):
    """workshop: shelves with parts, blueprint, bench lamps."""
    _wall((.10, .14, .17), a); _panel(W * .20, TOP + 130, 360, 190, (.12, .28, .50), a, 4, (.60, .68, .76), 8)
    if not P.glow:
        [ln(W * .20 - 160, TOP + 60 + 34 * i, W * .20 + 160, TOP + 60 + 34 * i, (.34, .52, .74), a, 2) for i in range(5)]; circle(W * .17, TOP + 130, 46, (.12, .28, .50), a); ln(W * .17 - 46, TOP + 130, W * .17 + 150, TOP + 130, (.80, .88, .95), a, 5)
        for j in (0, 1):
            yy = TOP + 80 + 120 * j; frect(W * .60, yy, W * .36, 14, 0, (.46, .34, .22), a)
            for i in range(7): r = random.Random(i + 9 * j); w = r.uniform(34, 70); h = r.uniform(30, 74); frect(W * .61 + i * W * .05, yy - h, w, h, 6, ((.76, .40, .30), (.36, .60, .56), (.80, .66, .34), (.44, .50, .62))[(i + j) % 4], a)
    lampglow(W * .5, TOP - 20, 420, a); return FLOOR
