"""m03 "First million with your detention friend" (beats of @motivxmab's 266K video, our words, our own pictures).
Script: ../v2/m03/script.json. YOU = glowing cyan, FRIEND = warm white pawn, everyone else grey."""
import math
from engine import *
from m01 import qmark, paper, coin_stack, star, door, desk, xmark
from m02 import clockface

TAIL = 1.0
LOOP_AT = 0.5
T = {}

def init(cfg, words, timing):
    T['w'] = words; T['st'] = [x['start'] for x in timing]; T['end'] = timing[-1]['end']

def wt(li, w, n=0):
    k = 0
    for x in T['w'][li]:
        if x['w'].strip('.,?!:"').lower() == w:
            if k == n: return x['s']
            k += 1
    return T['st'][li]

def S(li): return T['st'][li]
def E(li): return T['st'][li + 1] if li + 1 < len(T['st']) else T['end'] + 1.0

# ---------- props ----------
def tray(x, y, eaten, a=1.0):
    c = P.c; rrect(x - 110, y - 40, 220, 80, 14)
    if not P.glow: rgba((0.10, 0.10, 0.10), a); c.fill_preserve()
    rgba(WHITE, a * 0.85); c.set_line_width(3); c.stroke()
    # sandwich: a full blue circle that gets bitten down to a half
    c.new_path(); c.move_to(x - 40, y); c.arc(x - 40, y, 28, math.pi * 0.5, math.pi * (0.5 + 2 * (1 - 0.5 * eaten))); c.close_path()
    if not P.glow: rgba(BLUE, a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(2.5); c.stroke()
    c.new_path(); c.arc(x + 50, y, 18, 0, 2 * math.pi); rgba(WHITE, a * 0.8); c.set_line_width(2.5); c.stroke()

def building(x, yf, w, h, u, lit, a=1.0):
    """building rises from the floor (u 0..1); lit 0..1 switches windows on row by row."""
    if u <= 0: return
    c = P.c; hh = h * eo(u); c.rectangle(x - w / 2, yf - hh, w, hh)
    if not P.glow: rgba((0.04, 0.06, 0.08), a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
    rows = int(hh // 46)
    for r in range(rows):
        for k in range(3):
            on = lit * rows > r
            c.rectangle(x - w / 2 + 18 + k * (w - 36) / 3 + 4, yf - 40 - r * 46, (w - 36) / 3 - 8, 24)
            if on and not P.glow: rgba(CYAN_E, 0.75 * a); c.fill()
            elif on: rgba(CYAN_E, 0.5 * a); c.fill()
            else: rgba(WHITE, 0.25 * a); c.set_line_width(1.5); c.stroke()

def bulb(x, y, r, a=1.0, on=1.0, t=0.0):
    c = P.c; c.new_path(); c.arc(x, y, r, math.pi * 0.8, math.pi * 2.2)
    c.line_to(x + r * 0.45, y + r * 1.15); c.line_to(x - r * 0.45, y + r * 1.15); c.close_path()
    if not P.glow: rgba(BLUE, a * (0.25 + 0.75 * on)); c.fill_preserve()
    elif on > 0: rgba(CYAN_E, a * on); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
    line([(x - r * 0.4, y + r * 1.35), (x + r * 0.4, y + r * 1.35)], WHITE, a, 3)
    if on > 0.5:
        for i in range(7):
            q = -math.pi / 2 + (i - 3) * 0.42; d = r * (1.45 + 0.12 * math.sin(t * 8 + i))
            line([(x + math.cos(q) * d, y + math.sin(q) * d), (x + math.cos(q) * (d + 22), y + math.sin(q) * (d + 22))], BLUE_L, a * on, 3, glow=True)

def checkbox(x, y, s, u, a=1.0):
    c = P.c; c.rectangle(x - s / 2, y - s / 2, s, s); rgba(WHITE, a); c.set_line_width(3); c.stroke()
    if u > 0:
        p = [(x - s * 0.3, y), (x - s * 0.05, y + s * 0.25), (x + s * 0.35, y - s * 0.3)]
        if u < 0.5: p = [p[0], (lerp(p[0][0], p[1][0], u * 2), lerp(p[0][1], p[1][1], u * 2))]
        else: p = [p[0], p[1], (lerp(p[1][0], p[2][0], u * 2 - 1), lerp(p[1][1], p[2][1], u * 2 - 1))]
        line(p, BLUE_L, a, 6, glow=True)

def gear(x, y, r, rot, a=1.0, crack=0.0):
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); c.new_path()
    for i in range(20):
        q = i * math.pi / 10; rr = r if i % 2 == 0 else r * 0.8
        q2 = q + math.pi / 10
        c.line_to(math.cos(q) * rr, math.sin(q) * rr); c.line_to(math.cos(q2) * rr, math.sin(q2) * rr)
    c.close_path()
    if not P.glow: rgba(BLUE, a * 0.8); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
    c.new_path(); c.arc(0, 0, r * 0.3, 0, 2 * math.pi)
    if not P.glow: rgba((0, 0, 0), a); c.fill_preserve()
    rgba(BLUE_L, a); c.stroke()
    c.restore()
    if crack > 0:
        pts = [(x - r * 0.1, y - r), (x + r * 0.15, y - r * 0.45), (x - r * 0.12, y - r * 0.05), (x + r * 0.2, y + r * 0.5), (x, y + r)]
        n = max(2, int(len(pts) * crack + 0.999)); line(pts[:n], WHITE, a, 6)

def table(x, y, w, a=1.0):
    """long boardroom table in perspective, with chairs."""
    c = P.c; c.move_to(x - w * 0.32, y - 60); c.line_to(x + w * 0.32, y - 60); c.line_to(x + w / 2, y + 40); c.line_to(x - w / 2, y + 40); c.close_path()
    if not P.glow: rgba((0.06, 0.08, 0.10), a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
    for i in range(5):
        u = (i + 0.5) / 5
        for sgn in (-1, 1):
            cx = x + sgn * lerp(w * 0.34, w * 0.52, u); cy = lerp(y - 50, y + 30, u)
            line([(cx, cy - 46 + 14 * u), (cx, cy + 10)], (0.5, 0.5, 0.5), a * 0.8, 4)

def bars_up(x, y, w, h, u, a=1.0):
    """screen with a rising line chart; u 0..1 draws it."""
    c = P.c; c.rectangle(x - w / 2, y - h / 2, w, h)
    if not P.glow: rgba((0.03, 0.05, 0.07), a); c.fill_preserve()
    rgba(WHITE, a * 0.8); c.set_line_width(3); c.stroke()
    pts = [(x - w * 0.42 + i * w * 0.84 / 7, y + h * 0.35 - h * 0.7 * ((i / 7) ** 1.7) + (14 if i % 2 else 0)) for i in range(8)]
    n = 1 + u * 7; k = int(n); fr = n - k
    p = pts[:k + 1]
    if k < 7: p = p + [(lerp(pts[k][0], pts[k + 1][0], fr), lerp(pts[k][1], pts[k + 1][1], fr))]
    if len(p) > 1: line(p, BLUE_L, a, 5, glow=True)

def frost(x, yf, h, u):
    if u <= 0 or P.glow: return
    for j in range(16):
        r = (j * 53 % 100) / 100; q = j * 2.4
        px = x + math.cos(q) * h * (0.32 + 0.1 * r); py = yf - h * (0.15 + 0.8 * r)
        line([(px - 7, py), (px + 7, py)], WHITE, 0.8 * u, 2); line([(px, py - 7), (px, py + 7)], WHITE, 0.8 * u, 2)

def duo(xy, xf, h, t, kid=False, ay=1.0, af=1.0, **kw):
    """YOU and FRIEND side by side; FRIEND bobs as if laughing."""
    pawn(xf, FLOOR, h * (0.92 if not kid else 0.9), 'white', af, hdx=4 * math.sin(t * 6))
    pawn(xy, FLOOR, h, 'you', ay, **kw)

# ---------- scenes ----------
def s0(t):
    tm = wt(0, 'million'); td = wt(0, 'detention')
    k = 0.94 + 0.06 * eb(seg(t, 0.15, 0.45))
    with at(760, FLOOR, k): pawn(760, FLOOR, 340, 'you', 1)
    ring(760, FLOOR - 170, 200, t, 0.15)
    pawn(1160, FLOOR, 310, 'white', 1, hdx=4 * math.sin(t * 6), arm=eo(seg(t, td, td + 0.3)) * 0.7, arm_side=-1)
    n = int(3 + 9 * eo(seg(t, tm - 0.2, tm + 0.6)))
    coin_stack(960, FLOOR, n)
    val = int(1000000 * eo(seg(t, tm - 0.2, tm + 0.6)))
    if t > tm - 0.2: text(f'${val:,}', 960, FLOOR - n * 16 - 60, 34, BLUE_L, 1, 0.04, glow=True)
    k2, a2 = pop(t, td)
    if a2 > 0:
        with at(1160, 250, k2): clockface(1160, 250, 70, -math.pi / 2 + (t - td) * 3, a2)

def s1(t):
    tb = wt(1, 'borrowed'); s = S(1)
    desk(760, FLOOR, 380); desk(1160, FLOOR, 380)
    pawn(760, FLOOR, 320, 'you', 1)
    lean = eo(seg(t, tb - 0.2, tb + 0.2))
    pawn(1160, FLOOR, 300, 'white', 1, hdx=-26 * lean)
    u = eio(seg(t, tb, tb + 0.6))
    paper(lerp(880, 1010, u), FLOOR - 150 - 60 * math.sin(math.pi * u), 110, 140, 1, 0.1 - 0.3 * u)
    k, a = pop(t, s + 0.05)
    with at(960, 250, k): text('A+', lerp(880, 1010, u), 280, 44, BLUE_L, a * (1 - u), 0.02, glow=True)

def s2(t):
    tl = wt(2, 'lunch'); tb = wt(2, 'blamed')
    pawn(630, FLOOR, 320, 'you', 1, hdy=-8 * eo(seg(t, tb, tb + 0.15)) * (1 - seg(t, tb + 0.3, tb + 0.6)))
    pawn(1120, FLOOR, 300, 'white', 1, hdx=5 * math.sin(t * 7), arm=eo(seg(t, tb + 0.05, tb + 0.3)), arm_side=-1)
    desk(875, FLOOR, 300); tray(875, FLOOR - 125, eo(seg(t, tl, tl + 0.5)))
    pawn(1480, FLOOR, 360, 'grey', 1, arm=eo(seg(t, tb, tb + 0.3)), arm_side=-1)   # teacher points at YOU
    k, a = pop(t, tb + 0.1)
    with at(630, FLOOR - 400, k): text('!', 630, FLOOR - 400, 80, BLUE_L, a, 0, glow=True)
    ring(630, FLOOR - 160, 190, t, tb + 0.1)

def s3(t):
    tc = wt(3, 'chaos'); tco = wt(3, 'company'); s = S(3)
    morph = eo(seg(t, tco - 0.25, tco + 0.35))
    if morph < 1 and not P.glow:   # scribble cloud = chaos
        c = P.c; c.new_path()
        for i in range(60):
            q = i * 0.9 + t * 4; r = 120 + 50 * math.sin(i * 1.7 + t * 3)
            c.line_to(1180 + math.cos(q) * r * (1 - morph), 330 + math.sin(q) * r * 0.6 * (1 - morph))
        rgba(WHITE, 0.75 * (1 - morph) * seg(t, s, tc + 0.2)); c.set_line_width(2.5); c.stroke()
    building(1100, FLOOR, 170, 330, morph, seg(t, tco + 0.2, E(3)))
    building(1290, FLOOR, 150, 250, morph * seg(t, tco, tco + 0.3) ** 0.5, seg(t, tco + 0.35, E(3)))
    duo(600, 830, 320, t)

def s4(t):
    tp = wt(4, 'partners'); s = S(4)
    xy, xf = 620, 830
    duo(xy, xf, 320, t)
    pulse = 0.6 + 0.4 * math.sin(t * 6)
    line([(xy + 40, FLOOR - 200), (xf - 40, FLOOR - 190)], CYAN_E, pulse, 5, glow=True)
    # other "partners": grey pairs that drift apart
    for i, x in enumerate((1180, 1460)):
        gap = 40 + 110 * eo(seg(t, tp + 0.05 * i, tp + 0.6))
        pawn(x - gap / 2 - 30, FLOOR, 230, 'grey', 1); pawn(x + gap / 2 + 30, FLOOR, 230, 'grey', 1)
        if t > tp: line([(x - gap / 2 + 10, FLOOR - 140), (x + gap / 2 - 10, FLOOR - 140)], GREY, 0.7 * (1 - seg(t, tp, tp + 0.5)), 3)
    ring((xy + xf) / 2, FLOOR - 170, 260, t, s + 0.1)

def s5(t):
    tw = wt(5, 'wild')
    pawn(700, FLOOR, 320, 'you', 0.9)
    pawn(1100, FLOOR, 320, 'white', 1, hdy=-10 * abs(math.sin(t * 8)) * (t > tw))
    k, a = pop(t, S(5) + 0.05)
    with at(1100, 190, k * (1 + 0.04 * math.sin(t * 7))): bulb(1100, 190, 54, a, seg(t, tw - 0.1, tw + 0.2), t)

def s6(t):
    tdn = wt(6, 'done'); s = S(6)
    pawn(1100, FLOOR, 300, 'white', 0.9)
    pawn(700, FLOOR, 330, 'you', 1, arm=0.6 + 0.4 * math.sin(t * 9) * (t < tdn + 0.6), arm_side=1)
    for i in range(3):
        y = 230 + i * 90; t0 = lerp(s + 0.15, tdn + 0.1, i / 2)
        k, a = pop(t, t0 - 0.2)
        with at(930, y, k):
            checkbox(930, y, 54, seg(t, t0, t0 + 0.25), a)
            line([(985, y), (985 + 160 - 30 * i, y)], WHITE, a * 0.5, 6)
    ring(700, FLOOR - 165, 190, t, tdn)

def s7(t):
    tf = wt(7, 'freezes'); tb = wt(7, 'breaks')
    crack = seg(t, tb, tb + 0.3)
    rot = (t - S(7)) * 2.5 if t < tb else (tb - S(7)) * 2.5 + 0.05 * math.sin(t * 30) * (1 - seg(t, tb, tb + 0.4))
    gear(1250, 330, 110, rot, 1, crack)
    if crack > 0.99: line([(1180, 470), (1180 + 30, 540)], WHITE, 1 - seg(t, tb + 0.3, tb + 0.9), 4)
    fz = eo(seg(t, tf, tf + 0.35))
    shiver = 5 * math.sin(t * 40) * fz
    pawn(850 + shiver, FLOOR, 310, 'white', 1 - 0.35 * fz)
    frost(850, FLOOR, 310, fz)
    pawn(520, FLOOR, 320, 'you', 1, hdx=12 * fz)

def s8(t):
    ty = wt(8, 'years'); ttr = wt(8, 'trust'); s = S(8)
    walk = seg(t, s, E(8))
    xs = (560, 760, 960, 1160, 1360, 1560)
    wx = lerp(400, 1650, walk)
    for i, x in enumerate(xs):
        pawn(x, FLOOR, 230, 'dim', 1)
        if wx > x + 40: xmark(x, FLOOR - 290, 40, 40, seg(t, s + (x + 40 - 400) / 1250 * (E(8) - s), s + (x + 40 - 400) / 1250 * (E(8) - s) + 0.2))
    pawn(wx, FLOOR, 260, 'grey', 1, hdy=-6 * abs(math.sin(t * 9)))
    yr = 1 + int(6 * walk)
    k, a = pop(t, ty - 0.1)
    if a > 0: text(f'YEAR {yr}', 960, 230, 40, BLUE_L, a, 0.12, glow=True)

def s9(t):
    tt = wt(9, 'twelve'); s = S(9)
    grow = eo(seg(t, tt + 0.1, E(9) + 0.1))
    h = lerp(170, 320, grow)
    duo(780, 1060, h, t, kid=True)
    line([(820, FLOOR - h * 0.55), (1020, FLOOR - h * 0.55)], CYAN_E, 0.4 + 0.3 * math.sin(t * 6), 4, glow=True)
    k, a = pop(t, tt - 0.15)
    age = int(lerp(12, 24, grow))
    if a > 0:
        with at(920, 250, k): text(f'AGE {age}', 920, 250, 40, BLUE_L, a, 0.12, glow=True)

def s10(t):
    tw = wt(10, 'work'); tm = wt(10, 'money'); twin = wt(10, 'win')
    xy, xf = 600, 1320
    pawn(xy, FLOOR, 320, 'you', 1, hdy=-10 * abs(math.sin(t * 9)) * (t > twin))
    pawn(xf, FLOOR, 300, 'white', 1, hdy=-10 * abs(math.sin(t * 9 + 1)) * (t > twin))
    # work: boxes slide to each side
    for i in range(4):
        u = eio(seg(t, tw + 0.08 * i, tw + 0.08 * i + 0.4)); side = -1 if i % 2 == 0 else 1
        bx = lerp(960, 960 + side * 230, u); by = FLOOR - 40 - 70 * (i // 2)
        P.c.rectangle(bx - 35, by - 30, 70, 60)
        if not P.glow: rgba((0.2, 0.2, 0.2), 1 - seg(t, tm, tm + 0.3)); P.c.fill_preserve()
        rgba(WHITE, 1 - seg(t, tm, tm + 0.3)); P.c.set_line_width(2.5); P.c.stroke()
    # money: one stack splits in two
    sp = eio(seg(t, tm, tm + 0.5))
    if t > tm - 0.3:
        a = seg(t, tm - 0.3, tm)
        coin_stack(960 - 200 * sp, FLOOR, 5, a); coin_stack(960 + 200 * sp, FLOOR, 5, a)
    k, a = pop(t, twin)
    if a > 0:
        star(960, 260, 70, a, k)
    ring(960, 260, 90, t, twin)

def s11(t):
    tb = wt(11, 'boardroom'); s = S(11)
    k, a = pop(t, s + 0.05)
    with at(960, 500, k): table(960, 500, 900, a)
    rise = eo(seg(t, tb, tb + 0.4))
    pawn(820, FLOOR - 140 + 20 * (1 - rise), 240, 'you', 1)
    pawn(1100, FLOOR - 140 + 20 * (1 - rise), 225, 'white', 1, hdx=3 * math.sin(t * 6))
    k2, a2 = pop(t, s + 0.05)
    with at(960, 220, k2): qmark(960, 220, 70, a2 * (1 - seg(t, tb, tb + 0.3)))

def s12(t):
    tm = wt(12, 'million'); s = S(12)
    table(960, 560, 820, 1)
    bars_up(960, 310, 480, 190, seg(t, s, E(12)))
    pawn(820, FLOOR - 60, 220, 'you', 1, arm=eb(seg(t, tm, tm + 0.3)) * 0.8, arm_side=1)
    pawn(1100, FLOOR - 60, 205, 'white', 1)
    pill('$1,000,000', 960, 690, t, tm, 28, BLUE_L, glow=True)

def s13(t):
    ti = wt(13, 'idiot'); tc = wt(13, 'class')
    # flashback: two kids walk out of a classroom door
    op = eo(seg(t, tc - 0.4, tc))
    door(1380, 150, 300, 0.9, op)
    wk = seg(t, tc - 0.1, E(13))
    kx = lerp(1380, 1600, wk)
    if op > 0.3:
        a = seg(t, tc - 0.2, tc + 0.1)
        pawn(kx - 40, FLOOR, 160, 'you', 0.6 * a); pawn(kx + 40, FLOOR, 150, 'white', 0.6 * a)
    pawn(600, FLOOR, 320, 'you', 1)
    laugh = t > ti
    pawn(880, FLOOR, 300, 'white', 1, hdy=-9 * abs(math.sin(t * 11)) * laugh, hdx=6 * math.sin(t * 5))
    if laugh and not P.glow:
        for j in range(2):
            u = ((t - ti) * 2 + j / 2) % 1; c = P.c
            rgba(WHITE, 0.7 * (1 - u)); c.set_line_width(2.5); c.new_path()
            c.arc(880, FLOOR - 270, 24 + 40 * u, math.pi * 1.2, math.pi * 1.8); c.stroke()

def s14(t):
    td = wt(14, 'detention'); tr = wt(14, 'rich')
    cross = eio(seg(t, tr - 0.3, tr + 0.3))
    # left: grey detention room fades, right: coins rise
    for x in (430, 650):
        desk(x, FLOOR, 330, 1 - 0.6 * cross)
    clockface(540, 270, 60, -math.pi / 2 + t * 2, 1 - 0.6 * cross)
    for i, x in enumerate((1250, 1410, 1570)):
        coin_stack(x, FLOOR, int(1 + 7 * eo(seg(t, tr + 0.05 * i, tr + 0.5 + 0.05 * i))), seg(t, tr - 0.1, tr + 0.1))
    x = lerp(540, 1330, cross)
    pawn(x - 110, FLOOR, 320, 'you', 1, hdy=-7 * abs(math.sin(t * 10)) * (0 < cross < 1))
    pawn(x + 110, FLOOR, 300, 'white', 1, hdy=-7 * abs(math.sin(t * 10 + 1)) * (0 < cross < 1))
    ring(x, FLOOR - 160, 280, t, tr + 0.3)

def s15(t):
    tk = wt(15, 'keeping'); s = S(15)
    walk = seg(t, s, E(15) + 0.5)
    # walking away together toward the horizon (shrinking)
    sc = 1 - 0.35 * eio(walk)
    pawn(900, FLOOR - 40 * walk, 320 * sc, 'you', 1, hdy=-6 * abs(math.sin(t * 8)))
    pawn(1060, FLOOR - 40 * walk, 300 * sc, 'white', 1, hdy=-6 * abs(math.sin(t * 8 + 1)))
    line([(960 - 30, FLOOR - 40 * walk - 160 * sc), (1060 - 40, FLOOR - 40 * walk - 150 * sc)], CYAN_E, 0.5 + 0.3 * math.sin(t * 6), 4, glow=True)
    ring(980, FLOOR - 40 * walk - 160 * sc, 230, t, tk)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15]
TR_A, TR_B = 0.22, 0.23

def _cam(i, t):
    if i == len(SCENES): return 1.0, (960, 470)
    s, e = S(i), E(i)
    u = seg(t, s - 0.25, e + 0.25); d = 1 if i % 2 else -1
    return 1.0 + 0.12 * u, (960 + d * 140 * (u - 0.5) - 22 * math.sin(t * 1.3 + i), 470 - 12 * math.sin(t * 0.9 + i))

def _draw(i, t, dx):
    c = P.c; z, (fx, fy) = _cam(i, t)
    c.save(); c.translate(dx, 0); c.translate(960, 470); c.scale(z, z); c.translate(-fx, -fy)
    floor()
    if i == len(SCENES): s0(0.5)
    else: SCENES[i](t)
    c.restore()

def _starts(): return [S(i) for i in range(len(SCENES))] + [T['end'] + LOOP_AT + TR_A]

def _k(t):
    k = 0
    for i, s in enumerate(_starts()):
        if t >= s - TR_A: k = i
    return k

def draw_scenes(t):
    st = _starts(); k = _k(t)
    if k > 0 and t < st[k] + TR_B:
        u = eio(seg(t, st[k] - TR_A, st[k] + TR_B)); _draw(k - 1, t, -W * u); _draw(k, t, W * (1 - u))
    else: _draw(k, t, 0)

def camera_x(t):
    st = _starts(); k = _k(t)
    u = eio(seg(t, st[k] - TR_A, st[k] + TR_B)) if k > 0 else 1
    return 400 * (k - 1 + u)
