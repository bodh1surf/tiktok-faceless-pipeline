"""m04 "Getting rich alone is the dumb way" (beats of @motivxmab's 185K video, our words, our own pictures).
Script: ../v2/m04/script.json. YOU = glowing cyan, friends = warm white pawns, everyone else grey."""
import math
from engine import *
from m01 import qmark, coin_stack, star, xmark, card
from m03 import checkbox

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
def padlock(x, y, s, shut, a=1.0):
    """padlock; shut 0..1 drops the shackle closed."""
    if a <= 0.01: return
    c = P.c; lift = 26 * s * (1 - eo(shut))
    c.new_path(); c.arc(x, y - 30 * s - lift, 26 * s, math.pi, 2 * math.pi)
    c.line_to(x + 26 * s, y - 30 * s - lift + 18 * s); c.move_to(x - 26 * s, y - 30 * s - lift); c.line_to(x - 26 * s, y - 30 * s)
    rgba(BLUE_L, a); c.set_line_width(8 * s); c.stroke()
    rrect(x - 44 * s, y - 32 * s, 88 * s, 70 * s, 10 * s)
    if not P.glow: rgba(BLUE, a); c.fill_preserve()
    elif shut > 0.99: rgba(CYAN_E, 0.6 * a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()

def bubble(x, y, label, a=1.0, k=1.0, grey=False):
    """chat bubble with a short caps label."""
    if a <= 0.01: return
    w = text_w(label, 30, 0.08) + 50; h = 66
    with at(x, y, k):
        rrect(x - w / 2, y - h / 2, w, h, 18)
        col = GREY if grey else WHITE
        if not P.glow: rgba((0.08, 0.08, 0.08), a); P.c.fill_preserve()
        rgba(col, a); P.c.set_line_width(2.5); P.c.stroke()
        line([(x - w / 2 + 22, y + h / 2), (x - w / 2 + 10, y + h / 2 + 16), (x - w / 2 + 40, y + h / 2)], col, a, 2.5)
        text(label, x, y, 30, col, a, 0.08)

def mountains(x, yf, s=1.0, a=1.0):
    for dx, h, w in ((-260, 330, 300), (0, 430, 360), (250, 300, 280)):
        px = x + dx * s; top = yf - h * s
        line([(px - w * s, yf), (px, top), (px + w * s, yf)], WHITE, a * 0.85, 3, close=True, fill=((0.05, 0.06, 0.08), 1.0))
        line([(px - w * s * 0.28, top + h * s * 0.28), (px - w * s * 0.1, top + h * s * 0.2), (px + w * s * 0.05, top + h * s * 0.3),
              (px + w * s * 0.28, top + h * s * 0.28), (px, top)], WHITE, a, 3, close=True, fill=(WHITE, 0.8))

def chalet(x, yf, s, a=1.0, lit=1.0):
    if a <= 0.01: return
    w, h = 220 * s, 150 * s
    line([(x - w / 2, yf), (x - w / 2, yf - h), (x + w / 2, yf - h), (x + w / 2, yf)], BLUE_L, a, 3, close=True, fill=((0.04, 0.06, 0.08), 1.0))
    line([(x - w * 0.62, yf - h + 6), (x, yf - h - 120 * s), (x + w * 0.62, yf - h + 6)], BLUE_L, a, 4, glow=True)
    for dx in (-0.25, 0.25):
        c = P.c; c.rectangle(x + dx * w - 22 * s, yf - h * 0.72, 44 * s, 44 * s)
        if lit > 0: rgba(CYAN_E, (0.75 if not P.glow else 0.5) * a * lit); c.fill_preserve()
        rgba(BLUE_L, a); c.set_line_width(2); c.stroke()

def moon(x, y, r, a=1.0):
    c = P.c; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.new_sub_path(); c.arc_negative(x + r * 0.45, y - r * 0.2, r * 0.85, 2 * math.pi, 0)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); rgba(WHITE, a * (0.9 if not P.glow else 0.4)); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)

def yacht(x, yw, s, a=1.0):
    pts = [(x - 300 * s, yw - 60 * s), (x + 330 * s, yw - 60 * s), (x + 230 * s, yw + 10 * s), (x - 260 * s, yw + 10 * s)]
    line(pts, BLUE_L, a, 4, glow=True, close=True, fill=(BLUE, 0.85))
    line([(x - 170 * s, yw - 60 * s), (x - 130 * s, yw - 120 * s), (x + 160 * s, yw - 120 * s), (x + 200 * s, yw - 60 * s)], WHITE, a, 3, fill=((0.06, 0.06, 0.06), 1.0))
    for i in range(4): line([(x - 90 * s + i * 70 * s, yw - 100 * s), (x - 50 * s + i * 70 * s, yw - 100 * s)], CYAN_E, a, 6, glow=True)

def waves(yw, t, a=1.0, x0=200, x1=1720):
    for j in range(3):
        pts = [(x, yw + 30 + j * 28 + 8 * math.sin(x * 0.02 + t * 3 + j)) for x in range(x0, x1 + 1, 30)]
        line(pts, BLUE_L if j == 0 else GREY, a * (0.9 - 0.25 * j), 3 - j * 0.6)

def phone(x, y, w, h, a=1.0):
    rrect(x - w / 2, y - h / 2, w, h, 28)
    if not P.glow: rgba((0.04, 0.04, 0.04), a); P.c.fill_preserve()
    rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
    line([(x - 30, y - h / 2 + 18), (x + 30, y - h / 2 + 18)], GREY, a, 5)

def sparkle(x, y, r, a=1.0):
    line([(x - r, y), (x + r, y)], CYAN_E, a, 3, glow=True); line([(x, y - r), (x, y + r)], CYAN_E, a, 3, glow=True)

def group(xs, h, t, bounce=0.0, a=1.0, you_i=None):
    for i, x in enumerate(xs):
        kind = 'you' if i == you_i else 'white'
        pawn(x, FLOOR, h * (1.0 if kind == 'you' else 0.92), kind, a, hdy=-bounce * abs(math.sin(t * 9 + i * 1.3)))

# ---------- scenes ----------
def s0(t):
    to = wt(0, 'own'); td = wt(0, 'dumbest')
    n = int(4 + 8 * eo(seg(t, 0.0, to + 0.6)))
    coin_stack(1150, FLOOR, n)
    val = int(1000000 * eo(seg(t, 0.0, to + 0.6)))
    text(f'${val:,}', 1150, FLOOR - n * 16 - 60, 34, BLUE_L, 1, 0.04, glow=True)
    pawn(800, FLOOR, 360, 'you', 1, hdx=-10 * eo(seg(t, td, td + 0.3)))
    ring(800, FLOOR - 180, 210, t, 0.15)
    pill('ALONE', 560, 330, t, to, 34)
    xmark(560, 330, 110, 36, seg(t, td, td + 0.35))

def s1(t):
    tg = wt(1, 'group'); tl = wt(1, 'locked'); tt = wt(1, 'time'); s = S(1)
    xs = (520, 700, 1220, 1400)
    for i, x in enumerate(xs):
        k, a = pop(t, s + 0.1 + 0.12 * i if i < 2 else tg + 0.08 * (i - 2))
        with at(x, FLOOR, k): pawn(x, FLOOR, 290, 'white', a)
    pawn(960, FLOOR, 330, 'you', 1)
    shut = seg(t, tl + 0.1, tl + 0.35)
    k, a = pop(t, tl - 0.25)
    with at(960, 255, k): padlock(960, 255, 1.1, shut, a)
    if shut >= 1: line([(520, FLOOR - 190), (1400, FLOOR - 190)], CYAN_E, 0.35 + 0.25 * math.sin(t * 6), 4, glow=True)
    ring(960, 255, 120, t, tt)

def s2(t):
    tn = wt(2, 'never'); ts = wt(2, 'summer'); s = S(2)
    dead = eo(seg(t, tn, tn + 0.3))
    for i, (x, y) in enumerate(((1160, 250), (1360, 350), (1180, 450))):
        k, a = pop(t, s + 0.1 + 0.35 * i)
        bubble(x, y, 'WE SHOULD GO!' if i < 2 else 'NEXT SUMMER?', a, k, grey=dead > 0.5)
    k, a = pop(t, ts)
    if a > 0:
        c = P.c; c.new_path(); c.arc(1500, 250, 34 * k, 0, 2 * math.pi)
        if not P.glow: rgba(BLUE, a * (1 - 0.7 * dead)); c.fill_preserve()
        rgba(BLUE_L, a * (1 - 0.7 * dead)); c.set_line_width(3); c.stroke()
    xmark(1220, 330, 200, 140, seg(t, tn + 0.05, tn + 0.4))
    group((560, 760), 300, t, a=1 - 0.3 * dead, you_i=0)

def s3(t):
    tc = wt(3, 'chalet'); ta = wt(3, 'alps'); s = S(3)
    k, a = pop(t, s + 0.05, 0.35)
    with at(1250, FLOOR, k): mountains(1250, FLOOR, 0.85, a)
    k2, a2 = pop(t, tc)
    with at(1250, FLOOR, k2): chalet(1250, FLOOR, 1.0, a2, seg(t, ta, ta + 0.3))
    group((470, 620, 770), 280, t, bounce=6 * (t > ta), you_i=1)
    k3, a3 = pop(t, tc + 0.2)
    with at(620, 290, k3):
        checkbox(530, 290, 54, seg(t, ta, ta + 0.3), a3); text('BOOKED', 660, 290, 36, WHITE, a3, 0.1)

def s4(t):
    ty = wt(4, 'yacht'); s = S(4)
    yw = FLOOR - 40
    waves(yw, t)
    x = lerp(1500, 1000, eo(seg(t, s, E(4))))
    yacht(x, yw + 4 * math.sin(t * 3), 1.15)
    for i in range(3):
        pawn(x - 110 + i * 110, yw - 138 + 4 * math.sin(t * 3), 120, 'you' if i == 1 else 'white', 1)
    ring(x, yw - 200, 200, t, ty)

def s5(t):
    tn = wt(5, 'nobody'); tm = wt(5, 'maths'); s = S(5)
    pawn(620, FLOOR, 330, 'you', 1)
    for i, x in enumerate((1220, 1400, 1580)):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=-14 * eo(seg(t, tn + 0.08 * i, tn + 0.3 + 0.08 * i)))
    k, a = pop(t, tm - 0.1)
    with at(960, 300, k):
        card(960, 300, 260, 200, a)
        for j, sym in enumerate(('÷', '=', '$')):
            text(sym, 880 + j * 80, 300, 54, BLUE_L if j == 2 else WHITE, a, 0, glow=j == 2)
    ring(960, 300, 150, t, tm)

def s6(t):
    ts = wt(6, 'six'); tn = wt(6, 'night'); s = S(6)
    mountains(1300, FLOOR, 0.6, 0.6)
    chalet(1180, FLOOR, 1.2, 1, 1)
    k, a = pop(t, tn - 0.1)
    with at(1560, 200, k): moon(1560, 200, 50, a)
    v = int(6000 * eo(seg(t, ts - 0.1, ts + 0.6)))
    k2, a2 = pop(t, ts - 0.15)
    with at(1180, 260, k2): text(f'${v:,}', 1180, 230, 64, BLUE_L, a2, 0.03, glow=True); text('A NIGHT', 1180, 290, 26, WHITE, a2 * seg(t, tn, tn + 0.2), 0.15)
    pawn(620, FLOOR, 330, 'you', 1, hdy=-8 * eo(seg(t, ts, ts + 0.15)) * (1 - seg(t, ts + 0.3, ts + 0.6)))
    ring(1180, 230, 140, t, ts + 0.4)

def s7(t):
    tt = wt(7, 'twelve'); tf = wt(7, 'five'); s = S(7)
    sp = eio(seg(t, tt - 0.1, tt + 0.6))
    xs = [lerp(960, 330 + i * 114.5, sp) for i in range(12)]
    for i, x in enumerate(xs):
        if sp > 0.02:
            pawn(x, FLOOR, 170, 'you' if i == 5 else 'white', seg(t, tt - 0.1, tt + 0.2))
    if sp < 0.98:
        coin_stack(960, FLOOR - 40, int(12 * (1 - sp)) + 1, 1 - sp)
    k, a = pop(t, S(7) + 0.05)
    with at(960, 250, k): text('$6,000', 960, 250 - 10 * sp, 50 - 14 * seg(t, tf - 0.2, tf), WHITE if t < tf else GREY, a * (1 - seg(t, tf - 0.2, tf)), 0.03)
    pill('$500 EACH', 960, 250, t, tf, 40, BLUE_L, glow=True)
    ring(960, 250, 160, t, tf)

def s8(t):
    tf = wt(8, 'feed'); tr = wt(8, 'reach'); s = S(8)
    k, a = pop(t, s + 0.05)
    out = eo(seg(t, tr - 0.1, tr + 0.5))
    with at(1150, 420, k * (1 + 0.5 * out)):
        phone(1150, 420, 300, 440, a * (1 - out))
        mountains(1150, 470, 0.32, a)
        chalet(1150, 470, 0.45, a, 1)
        for i in range(3):
            line([(1050, 530 + i * 26), (1250 - 50 * i, 530 + i * 26)], GREY, a * (1 - out), 4)
    if t > tf: sparkle(1300, 200, 18 + 6 * math.sin(t * 8), seg(t, tf, tf + 0.2) * (1 - out))
    pawn(620, FLOOR, 330, 'you', 1, arm=eo(seg(t, tr - 0.2, tr + 0.2)), arm_side=1)
    ring(1150, 420, 200, t, tr + 0.2)

def s9(t):
    tm = wt(9, 'millionaires'); s = S(9)
    yacht(1360, FLOOR - 140, 0.6, 0.8); waves(FLOOR - 140, t, 0.5, 1000, 1720)
    group((520, 680, 840, 1000), 270, t, bounce=8 * (t > tm), you_i=1)
    for i in range(6):
        u = ((t - s) * 0.9 + i / 6) % 1
        sparkle(420 + i * 120, 180 + 60 * math.sin(i * 2.1), 12 * (1 - u) + 4, (1 - u) * seg(t, tm, tm + 0.2))
    pill('MILLIONAIRES', 760, 230, t, tm, 34, BLUE_L, glow=True)

def s10(t):
    tn = wt(10, 'nothing'); tk = wt(10, 'knew'); s = S(10)
    back = eo(seg(t, tk, tk + 0.6))
    h = lerp(290, 170, back)
    xs = (560, 760, 960, 1160, 1360)
    for i, x in enumerate(xs):
        pawn(x, FLOOR, h * (1.0 if i == 2 else 0.92), 'you' if i == 2 else 'white', 1 - 0.35 * back * (i != 2))
    k, a = pop(t, tn - 0.05)
    with at(960, 260, k): text('$0', 960, 260, 80, BLUE_L, a, 0.02, glow=True)
    ring(960, FLOOR - h * 0.5, 160, t, tn)

def s11(t):
    tr = wt(11, 'rich'); s = S(11)
    coin_stack(1150, FLOOR, 12)
    pawn(800, FLOOR, 340, 'you', 1)
    k, a = pop(t, s + 0.1)
    with at(990, 300, k * (1 + 0.05 * math.sin(t * 7))): qmark(990, 300, 110, a)
    ring(1150, FLOOR - 120, 160, t, tr)

def s12(t):
    tp = wt(12, 'people'); s = S(12)
    xs = (560, 760, 1160, 1360)
    for i, x in enumerate(xs):
        k, a = pop(t, s + 0.15 + 0.1 * i)
        with at(x, FLOOR, k): pawn(x, FLOOR, 290, 'white', a, hdy=-8 * abs(math.sin(t * 9 + i)) * (t > tp))
        k2, a2 = pop(t, tp + 0.06 * i)
        with at(x, FLOOR - 340, k2): text('$', x, FLOOR - 340 - 20 * seg(t, tp, E(12)), 54, BLUE_L, a2, 0, glow=True)
    pawn(960, FLOOR, 340, 'you', 1, hdy=-8 * abs(math.sin(t * 9)) * (t > tp))
    ring(960, FLOOR - 170, 300, t, tp)

def s13(t):
    tc = wt(13, 'chat'); tl = wt(13, 'lock'); tg = wt(13, 'together'); s = S(13)
    k, a = pop(t, s + 0.05)
    with at(620, 420, k):
        phone(620, 420, 330, 420, a)
        text('THE GROUP', 620, 250, 26, WHITE, a, 0.12)
        for i in range(3):
            bubble(610 + (24 if i % 2 else -14), 320 + i * 80, ('LOCK IN?', 'WE GO', 'LET\'S GO')[i], a * seg(t, tc + 0.25 * i, tc + 0.25 * i + 0.15), 0.8)
    shut = seg(t, tl + 0.05, tl + 0.3)
    k2, a2 = pop(t, tl - 0.25)
    with at(1260, 330, k2): padlock(1260, 330, 1.2, shut, a2)
    group((1080, 1260, 1440), 230, t, bounce=7 * (t > tg), you_i=1)
    ring(1260, 330, 130, t, tg)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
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
