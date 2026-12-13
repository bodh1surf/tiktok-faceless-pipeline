"""m10 "Or we can go up" (his 151.5K hook, our script, our pictures). YOU = glowing cyan; a staircase is the running picture of "going up"."""
import math
from engine import *
from m01 import qmark, coin_stack, star, xmark, card, paper
from m02 import clockface
from m03 import bulb, building, checkbox, bars_up
from m04 import bubble, moon, phone
from m09 import dumbbell, loop_arrow, eye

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

SW, SH = 130, 55   # stair step width / height

def stairs(x0, n=5, a=1.0, lit=0.0):
    """staircase rising to the right from (x0, FLOOR); lit 0..1 glows the outline."""
    pts = [(x0, FLOOR)]
    for i in range(n):
        pts += [(x0 + i * SW, FLOOR - (i + 1) * SH), (x0 + (i + 1) * SW, FLOOR - (i + 1) * SH)]
    line(pts, BLUE_L if lit > 0.5 else WHITE, a * (0.6 + 0.4 * lit), 4, glow=lit > 0.5)

def step_pos(x0, u, n=5):
    """position on stairs at progress u (0 bottom .. n top): returns (x, yf)."""
    i = int(min(u, n - 0.001)); f = u - i
    if u <= 0: return x0 - 60, FLOOR
    return x0 + i * SW + SW * 0.5 * eo(min(1, f * 1.4)), FLOOR - (i + 1) * SH * eio(min(1, f * 2.5)) - i * SH * (1 - eio(min(1, f * 2.5)))

def arrow_up(x, y, s, a=1.0, glow=True):
    line([(x, y + 60 * s), (x, y - 60 * s)], BLUE_L, a, 8 * s, glow=glow)
    line([(x - 40 * s, y - 20 * s), (x, y - 60 * s), (x + 40 * s, y - 20 * s)], BLUE_L, a, 8 * s, glow=glow)

def car(x, yf, s, a=1.0):
    c = P.c; w, h = 150 * s, 50 * s
    rrect(x - w / 2, yf - h - 16 * s, w, h, 12 * s); rgba(GREY, a * 0.5); c.fill_preserve(); rgba(WHITE, a * 0.8); c.set_line_width(2); c.stroke()
    for dx in (-0.3, 0.3):
        c.new_path(); c.arc(x + dx * w, yf - 14 * s, 14 * s, 0, 2 * math.pi); rgba(WHITE, a); c.fill()

def crowd(x0, x1, n, h, kind='grey', a=1.0, t=0.0):
    for i in range(n):
        x = lerp(x0, x1, i / max(1, n - 1)); pawn(x, FLOOR, h * (0.9 + 0.1 * ((i * 7) % 3)), kind, a, hdx=2 * math.sin(t * 3 + i))

X0 = 1050   # stairs start

def s0(t):
    ts = wt(0, 'stay'); tu = wt(0, 'up')
    stairs(X0, 5, 1, seg(t, tu - 0.1, tu + 0.2))
    pawn(520, FLOOR, 300, 'white', 1)
    pawn(760, FLOOR, 330, 'you', 1, arm=eo(seg(t, tu - 0.1, tu + 0.3)), arm_side=1)
    arrow_up(1560, 320 - 10 * math.sin(t * 4), 0.9, 1)
    ring(760, FLOOR - 170, 200, t, 0.05)
    k, a = pop(t, 0.35)
    if a > 0: qmark(520, 250, 80, a)
    ring(1560, 320, 90, t, min(tu, 1.4))

def s1(t):
    tj = wt(1, 'job'); te = wt(1, 'excuses'); tw = wt(1, 'weekend')
    k, a = pop(t, tj - 0.1)
    with at(1250, FLOOR, k): building(1250, FLOOR, 220, 300, 1, 0.4, a)
    pawn(640, FLOOR, 320, 'you', 1)
    k2, a2 = pop(t, te - 0.1)
    if a2 > 0: loop_arrow(880, 360, 70, t, a2)
    pill('SAME WEEKEND', 1250, 690, t, tw - 0.05, 28, WHITE)

def s2(t):
    tl = wt(2, 'life')
    crowd(1050, 1650, 4, 240, 'grey', 1, t)
    for i, lb in enumerate(("THAT'S LIFE", 'BE REALISTIC')):
        k, a = pop(t, S(2) + 0.25 + 0.35 * i)
        bubble(1150 + 330 * i, 250 + 50 * i, lb, a, k, grey=True)
    pawn(600, FLOOR, 320, 'you', 1, hdy=4 * seg(t, tl, tl + 0.4))

def s3(t):
    tb = wt(3, 'bills'); ttr = wt(3, 'traffic'); tf = wt(3, 'friday')
    for i in range(3):
        k, a = pop(t, tb - 0.1 + 0.1 * i)
        with at(1000 + i * 40, 300 + i * 20, k): paper(1000 + i * 40, 300 + i * 20, 110, 140, a, rot=0.1 * (i - 1))
    for i in range(3):
        k, a = pop(t, ttr - 0.1 + 0.1 * i)
        if a > 0: car(1120 + i * 240 - 20 * math.sin(t * 2 + i), FLOOR, 1.3, a)
    k, a = pop(t, tf - 0.1)
    with at(1450, 230, k):
        card(1450, 230, 240, 110, a); text('FRIDAY?', 1450, 230, 38, BLUE_L, a, 0.08, glow=True)
    pawn(560, FLOOR, 320, 'you', 1)

def s4(t):
    tf = wt(4, 'five'); ta = wt(4, 'age')
    u = seg(t, tf, ta)
    k, a = pop(t, S(4) + 0.05)
    with at(1250, 390, k): clockface(1250, 390, 120, t * 6 * (0.3 + u), a)
    text('+5 YEARS', 1250, 560, 40, WHITE, seg(t, tf + 0.2, tf + 0.5), 0.08)
    pawn(620, FLOOR, 320, 'you', 1)
    ring(620, FLOOR - 170, 200, t, ta)

def s5(t):
    tm = wt(5, 'made')
    stairs(X0 - 150, 5, 1, 0.0)
    for i, dx in enumerate((-40, 50)):
        x, yf = X0 - 150 + 5 * SW + dx - 60, FLOOR - 5 * SH
        k, a = pop(t, S(5) + 0.2 + 0.15 * i)
        if a > 0: pawn(x, yf, 170, 'white', a)
    k, a = pop(t, tm)
    with at(X0 + 620, 250, k): star(X0 + 620, 250, 34, a)
    pawn(560, FLOOR, 320, 'you', 1)
    ring(X0 + 440, FLOOR - 5 * SH - 85, 140, t, tm)

def s6(t):
    tsm = wt(6, 'smarter'); tc = wt(6, 'climb')
    k, a = pop(t, tsm - 0.1)
    with at(1650, 300, k): bulb(1650, 300, 60, a, 1.0, t)
    xmark(1650, 300, 90, 90, seg(t, tsm + 0.5, tsm + 0.9))
    stairs(X0 - 300, 5, 1, seg(t, tc - 0.1, tc + 0.1))
    x, yf = step_pos(X0 - 300, 4.0 * eio(seg(t, tc - 0.2, E(6) + 0.2)))
    pawn(x, yf, 260, 'you', 1)

def s7(t):
    th = wt(7, 'hour'); tsk = wt(7, 'skill')
    k, a = pop(t, th - 0.1)
    with at(1150, 360, k): clockface(1150, 360, 110, t * 2, a)
    text('+1 HOUR', 1150, 520, 36, WHITE, seg(t, th + 0.1, th + 0.4), 0.08)
    for i in range(3):
        checkbox(1450, 280 + i * 90, 50, seg(t, tsk + 0.15 * i, tsk + 0.15 * i + 0.3), seg(t, tsk - 0.1, tsk + 0.1))
    pawn(600, FLOOR, 320, 'you', 1)

def s8(t):
    tg = wt(8, 'gym'); tb = wt(8, 'building'); u = seg(t, tb - 0.3, tb + 0.1)
    k, a = pop(t, tg - 0.1)
    if a * (1 - u) > 0:
        with at(1200, 330, k): dumbbell(1200, 330, 1.6, a * (1 - u))
    k2, a2 = pop(t, tb - 0.05)
    with at(1200, 330, k2):
        if a2 > 0: phone(1200, 360, 200, 280, a2); moon(1450, 230, 45, a2)
    pawn(620, FLOOR, 320, 'you', 1, hdy=-5 * abs(math.sin(t * 8)) * (1 - u))

def s9(t):
    ts = wt(9, 'saving'); tm = wt(9, 'make')
    if t > ts - 0.1: coin_stack(1150, FLOOR, int(1 + 6 * eo(seg(t, ts, tm))), seg(t, ts - 0.1, ts + 0.1))
    k, a = pop(t, wt(9, 'spending') - 0.1)
    with at(1450, 320, k):
        card(1450, 320, 220, 140, a); text('SPEND', 1450, 320, 34, GREY, a, 0.08)
    xmark(1450, 320, 150, 100, seg(t, tm - 0.1, tm + 0.3))
    pawn(600, FLOOR, 320, 'you', 1)

def s10(t):
    tl = wt(10, 'laugh'); tf = wt(10, 'fine')
    crowd(1150, 1600, 3, 240, 'grey', 1, t)
    for i in range(2):
        k, a = pop(t, tl - 0.1 + 0.2 * i)
        bubble(1250 + 300 * i, 260 + 40 * i, ('GOOD LUCK', 'SURE...')[i], a * (1 - 0.6 * seg(t, tf, tf + 0.3)), k, grey=True)
    pawn(600, FLOOR, 320, 'you', 1)
    ring(600, FLOOR - 170, 200, t, tf)

def s11(t):
    tm = wt(11, 'matter'); tc = wt(11, 'climb')
    stairs(X0 - 350, 5, 1, 1.0)
    u = 3.6 * eio(seg(t, tc - 0.3, tc + 1.0))
    v = max(0, u - 1.7)
    x2, yf2 = step_pos(X0 - 350, v); pawn(x2 - 110 * (v <= 0), yf2, 220, 'white', seg(t, tm - 0.1, tm + 0.2))
    x, yf = step_pos(X0 - 350, u); pawn(x, yf, 230, 'you', 1)

def s12(t):
    tw = wt(12, 'watch'); tb = wt(12, 'bottom')
    stairs(X0 - 350, 5, 1, 1.0)
    pawn(X0 - 350 + 4.5 * SW, FLOOR - 5 * SH, 165, 'you', 1)
    pawn(X0 - 350 + 3.5 * SW, FLOOR - 4 * SH, 160, 'white', 1)
    crowd(260, 560, 3, 220, 'grey', 1, t)
    k, a = pop(t, tw - 0.1)
    with at(410, 340, k): eye(410, 340, 80, a)
    ring(410, FLOOR - 110, 180, t, tb)

def s13(t):
    tc = wt(13, 'crowded'); tr = wt(13, 'room')
    stairs(X0 - 150, 5, 1, seg(t, tr - 0.1, tr + 0.1))
    k, a = pop(t, S(13) + 0.05)
    crowd(260, 860, 7, 200, 'grey', a, t)
    xt, yt = X0 - 150 + 4.5 * SW, FLOOR - 5 * SH
    pawn(xt, yt, 165, 'you', seg(t, S(13) + 0.2, S(13) + 0.5))
    ring(xt, yt - 110, 160, t, tr)

def s14(t):
    ts = wt(14, 'stay'); tu = wt(14, 'up')
    stairs(X0, 5, 1, seg(t, tu - 0.1, tu + 0.2))
    pawn(520, FLOOR, 300, 'white', 1)
    u = 2.0 * eio(seg(t, tu, tu + 0.9))
    if u > 0: x, yf = step_pos(X0, u)
    else: x, yf = 760, FLOOR
    pawn(x, yf, 330 - 40 * min(1, u), 'you', 1, arm=eo(seg(t, tu - 0.1, tu + 0.3)) * (u < 0.3))
    k, a = pop(t, tu - 0.05)
    with at(1560, 320, k): arrow_up(1560, 320, 0.9, a)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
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
