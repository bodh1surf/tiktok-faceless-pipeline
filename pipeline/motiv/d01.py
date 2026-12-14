"""d01 "Nobody else is locked in. Except you." (trend piece, our script). A dark street: grey neighbours, YOU = the one lit house."""
import math
from engine import *
from m01 import qmark, coin_stack, star, xmark, card, paper
from m02 import clockface, chair
from m03 import building
from m04 import moon, phone
from m09 import house, dumbbell
from m10 import stairs, step_pos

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

STREET = (380, 760, 1140)
YX = 1560

def street(t, lit_you=1.0, dim=1.0, xs=True, t_x=0.4):
    for i, x in enumerate(STREET):
        house(x, FLOOR, 1.0, 0.7 * dim, 0)
        pawn(x - 150, FLOOR, 200, 'grey', dim)
        if xs: xmark(x - 150, FLOOR - 285, 60, 60, seg(t, t_x + 0.15 * i, t_x + 0.15 * i + 0.2) * dim)
    house(YX, FLOOR, 1.0, 1, lit_you)
    pawn(YX - 210, FLOOR, 300, 'you', 1)

def s0(t):
    street(t, seg(t, 1.2, 1.4))
    ring(YX - 210, FLOOR - 150, 180, t, 0.05)
    qmark(YX, 300 - 8 * math.sin(t * 5), 70, 1)
    ring(YX, FLOOR - 100, 150, t, 1.2)

def s1(t):
    tt = wt(1, 'town'); ty = wt(1, 'you')
    street(t, 1, 0.8, True, -9)
    ring(YX - 210, FLOOR - 150, 200, t, ty)

def s2(t):
    to = wt(2, 'odd'); tf = wt(2, 'fine')
    for i, x in enumerate((1000, 1170, 1340, 1510, 1680)): pawn(x, FLOOR, 220, 'grey', 0.9)
    pawn(620, FLOOR, 330, 'you', 1)
    pill('ODD ONE OUT', 880, 300, t, to - 0.05, 34, BLUE_L, glow=True, out=tf)
    ring(620, FLOOR - 170, 200, t, tf)

def s3(t):
    ts = wt(3, 'saves')
    pawn(1000, FLOOR, 260, 'grey', 1)
    k, a = pop(t, ts - 0.2)
    with at(1180, 420, k):
        card(1180, 420, 130, 80, a); line([(1120, 400), (1240, 400)], WHITE, a * 0.6, 6)
    for j in range(4):
        u = ((t - ts) * 1.3 + j / 4) % 1
        if t > ts: P.c.new_path(); P.c.arc(1180 + 260 * u, 420 + 200 * u * u, 13, 0, 2 * math.pi); rgba(CYAN_E, 0.9 * (1 - u)); P.c.fill()
    xmark(1000, 280, 60, 60, seg(t, ts, ts + 0.25))
    pawn(520, FLOOR, 300, 'you', 1)

def s4(t):
    tt = wt(4, 'trains')
    chair(1050, FLOOR, 1.3, 1); pawn(1080, FLOOR - 40, 210, 'grey', 1)
    k, a = pop(t, S(4) + 0.05)
    with at(1350, 560, k): dumbbell(1350, 560, 1.0, a * 0.6)
    xmark(1350, 560, 160, 80, seg(t, tt, tt + 0.25))
    pawn(520, FLOOR, 300, 'you', 1)

def s5(t):
    tr = wt(5, 'reads'); tb = wt(5, 'builds'); te = wt(5, 'early')
    for i, (t0, kind) in enumerate(((tr, 'book'), (tb, 'build'), (te, 'clock'))):
        x = 950 + i * 300; k, a = pop(t, t0 - 0.1)
        with at(x, 360, k):
            if kind == 'book': paper(x, 360, 110, 140, a)
            elif kind == 'build': building(x, 440, 120, 160, 1, 0, a)
            else: clockface(x, 360, 65, t * 6, a)
        xmark(x, 360, 120, 120, seg(t, t0 + 0.25, t0 + 0.5))
    pawn(520, FLOOR, 300, 'you', 1)

def s6(t):
    tt = wt(6, 'two'); tn = wt(6, 'noon'); tw = wt(6, 'weekend')
    for i, (t0, lb) in enumerate(((tt, '2 AM'), (tn, '12 PM'), (tw, 'SAT'))):
        x = 900 + i * 330
        pawn(x, FLOOR, 220, 'grey', 0.9, hdy=-8 * abs(math.sin(t * 7)) * (i == 2))
        k, a = pop(t, t0 - 0.15)
        with at(x, 300, k):
            if i == 0: phone(x + 110, 330, 50, 90, a)
            text(lb, x, 300, 36, BLUE_L if i == 0 else WHITE, a, 0.08, glow=i == 0)
    pawn(480, FLOOR, 280, 'you', 1)

def s7(t):
    tm = wt(7, 'monday'); td = wt(7, 'different')
    for i in range(4):
        k, a = pop(t, tm - 0.1 + 0.18 * i)
        with at(900 + i * 220, 360, k):
            card(900 + i * 220, 360, 180, 140, a); text('MON', 900 + i * 220, 340, 40, WHITE, a, 0.08)
            text('THIS WEEK', 900 + i * 220, 395, 22, BLUE_L, a, 0.08, glow=True)
    pawn(480, FLOOR, 300, 'you', 1)
    ring(1230, 360, 220, t, td)

def s8(t):
    tn = wt(8, 'never')
    for i in range(4):
        x = 900 + i * 220
        card(x, 360, 180, 140, 1); text('MON', x, 360, 40, WHITE, 1, 0.08)
        xmark(x, 360, 140, 110, seg(t, tn - 0.1 + 0.06 * i, tn + 0.15 + 0.06 * i))
    pawn(480, FLOOR, 300, 'you', 1)

def s9(t):
    tl = wt(9, 'light'); tm = wt(9, 'midnight')
    street(t, seg(t, tl - 0.1, tl + 0.2), 0.5, False)
    k, a = pop(t, tm - 0.1)
    with at(1000, 260, k): moon(1000, 260, 45, a)

def s10(t):
    tl = wt(10, 'lonely'); tr = wt(10, 'right')
    for x in (1100, 1300, 1500): pawn(x, FLOOR, 220, 'dim', 0.6)
    for i in range(40):
        rx = (i * 97) % 1700 + 120; ry = ((t * 700 + i * 53) % 700) - 60
        line([(rx, ry + 200), (rx - 8, ry + 236)], BLUE_L, 0.35, 2)
    pawn(640, FLOOR, 330, 'you', 1, hdx=6 * math.sin(t * 1.5))
    ring(640, FLOOR - 170, 200, t, tr)

def s11(t):
    ts = wt(11, 'supposed'); th = wt(11, 'have')
    for i in range(6): pawn(300 + i * 110, FLOOR, 190, 'grey', 0.9)
    stairs(1050, 5, 1, 1.0)
    u = 3.8 * eio(seg(t, S(11) + 0.2, th + 0.3))
    x, yf = step_pos(1050, u); pawn(x, yf, 210, 'you', 1)

def s12(t):
    tp = wt(12, 'price'); tr = wt(12, 'reward')
    pawn(900, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(12) + 0.1)
    with at(560, 360, k):
        card(560, 360, 240, 120, a); text('ALONE', 560, 360, 42, WHITE, a, 0.1)
    ring(560, 360, 120, t, tp)
    k2, a2 = pop(t, tr - 0.1)
    with at(1300, 340, k2): star(1300, 340, 70, a2)
    ring(1300, 340, 110, t, tr)

def s13(t):
    tl = wt(13, 'light'); tk = wt(13, 'locked')
    street(t, 1, 0.7, True, tk)

def s14(t):
    te = wt(14, 'except')
    street(t, 1, 1 - 0.85 * seg(t, S(14), te + 0.2), False)
    ring(YX - 210, FLOOR - 150, 200, t, te)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
TR_A, TR_B = 0.22, 0.23

def _cam(i, t):
    if i == len(SCENES): return 1.0, (960, 470)
    s, e = S(i), E(i)
    u = seg(t, s - 0.25, e + 0.25); d = 1 if i % 2 else -1
    return 1.0 + 0.12 * u, (960 + d * 140 * (u - 0.5) - 45 * math.sin(t * 1.6 + i), 470 - 22 * math.sin(t * 1.1 + i))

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
