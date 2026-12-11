"""m08 "What are you so afraid of?" (his 49.7K hook, our script, our pictures). YOU = glowing cyan, fear = big dark shadow."""
import math
from engine import *
from m01 import qmark, coin_stack, star, xmark, card, paper, door
from m02 import gauge, clockface
from m03 import bulb, gear, building, checkbox, bars_up
from m04 import bubble, padlock, sparkle, moon, phone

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



def house(x, yf, s, a=1.0, lit=1.0):
    w, h = 200 * s, 140 * s
    line([(x - w / 2, yf), (x - w / 2, yf - h), (x + w / 2, yf - h), (x + w / 2, yf)], BLUE_L, a, 3, close=True, fill=((0.04, 0.06, 0.08), 1.0))
    line([(x - w * 0.6, yf - h + 4), (x, yf - h - 110 * s), (x + w * 0.6, yf - h + 4)], BLUE_L, a, 4, glow=True)
    c = P.c; c.rectangle(x - 22 * s, yf - 70 * s, 44 * s, 70 * s)
    if lit > 0: rgba(CYAN_E, (0.7 if not P.glow else 0.45) * a * lit); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(2); c.stroke()

def eye(x, y, r, a=1.0):
    c = P.c; c.new_path(); c.move_to(x - r, y); c.curve_to(x - r * 0.4, y - r * 0.7, x + r * 0.4, y - r * 0.7, x + r, y)
    c.curve_to(x + r * 0.4, y + r * 0.7, x - r * 0.4, y + r * 0.7, x - r, y); c.close_path()
    rgba(WHITE, a); c.set_line_width(4); c.stroke()
    c.new_path(); c.arc(x, y, r * 0.28, 0, 2 * math.pi); rgba(BLUE_L, a); c.fill()

def dumbbell(x, y, s, a=1.0):
    line([(x - 60 * s, y), (x + 60 * s, y)], WHITE, a, 6)
    for dx in (-60, 60):
        P.c.rectangle(x + dx * s - 14 * s, y - 32 * s, 28 * s, 64 * s)
        if not P.glow: rgba(BLUE, a); P.c.fill_preserve()
        rgba(BLUE_L, a); P.c.set_line_width(2.5); P.c.stroke()

def loop_arrow(x, y, r, t, a=1.0, speed=5):
    c = P.c; q = t * speed
    c.new_path(); c.arc(x, y, r, q, q + math.pi * 1.6); rgba(BLUE_L, a); c.set_line_width(6); c.stroke()
    ex, ey = x + math.cos(q + math.pi * 1.6) * r, y + math.sin(q + math.pi * 1.6) * r
    c.new_path(); c.arc(ex, ey, 10, 0, 2 * math.pi); rgba(CYAN_E, a); c.fill()

def s0(t):
    ta = wt(0, 'afraid')
    grow = eo(seg(t, ta - 0.2, ta + 0.5))
    pawn(1080, FLOOR, 360 + 120 * grow, 'dim', 0.55 + 0.25 * grow, hdx=6 * math.sin(t * 2))
    pawn(820, FLOOR, 350, 'you', 1)
    ring(820, FLOOR - 175, 210, t, 0.15)
    k, a = pop(t, ta)
    with at(1330, 330, k): qmark(1330, 330, 110, a)

def s1(t):
    ti = wt(1, 'idea'); ty = wt(1, 'two'); s = S(1)
    pawn(700, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(1) + 0.1)
    with at(880, 300, k): bulb(880, 290, 50, a, 0.5 + 0.5 * math.sin(t * 9) * (t > ty), t)
    d = int(730 * eo(seg(t, ty - 0.3, E(1))))
    k2, a2 = pop(t, ty - 0.3)
    with at(1240, 360, k2):
        card(1240, 360, 360, 220, a2); text(f'DAY {d}', 1240, 330, 54, BLUE_L, a2, 0.04, glow=True); text('STILL THINKING', 1240, 410, 26, WHITE, a2, 0.12)

def s2(t):
    tb = wt(2, 'business'); tc = wt(2, 'channel'); tg = wt(2, 'gym'); tm = wt(2, 'move')
    xs = (520, 840, 1160, 1480)
    pawn(300, FLOOR, 250, 'you', 1)
    k, a = pop(t, tb - 0.1)
    with at(xs[0], 360, k): building(xs[0], 470, 120, 200, 1, 1, a)
    k, a = pop(t, tc - 0.1)
    with at(xs[1], 360, k): phone(xs[1], 380, 140, 230, a); text('▶', xs[1], 380, 50, BLUE_L, a, 0, glow=True)
    k, a = pop(t, tg - 0.1)
    with at(xs[2], 380, k): dumbbell(xs[2], 380, 1.3, a)
    k, a = pop(t, tm - 0.1)
    with at(xs[3], 380, k): house(xs[3], 470, 0.9, a)
    for x, t0 in zip(xs, (tb, tc, tg, tm)): ring(x, 380, 110, t, t0)

def s3(t):
    to = wt(3, 'out'); s = S(3)
    door(1400, 140, 280, 1, 0.3 * seg(t, s, to - 0.4) * (1 - seg(t, to - 0.2, to + 0.1)))
    fw = eio(seg(t, s, to - 0.3)); bk = eio(seg(t, to - 0.2, to + 0.5))
    x = lerp(lerp(560, 1100, fw), 640, bk)
    pawn(x, FLOOR, 320, 'you', 1, hdy=-6 * abs(math.sin(t * 9)) * (0.02 < fw < 0.98 or 0.02 < bk < 0.98))
    ring(1400, FLOOR - 140, 160, t, to)

def s4(t):
    tf = wt(4, 'fails'); tl = wt(4, 'laugh')
    pawn(640, FLOOR, 330, 'you', 1, hdx=-6 * seg(t, tl, tl + 0.3))
    k, a = pop(t, tf - 0.1); bubble(1120, 300, 'WHAT IF IT FAILS?', a, k)
    k, a = pop(t, tl - 0.1); bubble(1200, 430, 'WHAT IF THEY LAUGH?', a, k)

def s5(t):
    tn = wt(5, 'notice'); s = S(5)
    pawn(560, FLOOR, 320, 'you', 1)
    for i, x in enumerate((960, 1150, 1340, 1530)):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=14 * eo(seg(t, tn - 0.2 + 0.06 * i, tn + 0.2 + 0.06 * i)))
    xmark(1245, 300, 300, 50, 0)
    pill('NOBODY LOOKING', 1245, 690, t, tn, 30)

def s6(t):
    tt = wt(6, 'themselves'); s = S(6)
    for i, x in enumerate((560, 820, 1080, 1340)):
        pawn(x, FLOOR, 250, 'grey', 1, hdy=4 * math.sin(t * 3 + i))
        k, a = pop(t, s + 0.1 + 0.15 * i)
        with at(x, 300, k): phone(x, 300, 70, 110, a)
    pawn(1560, FLOOR, 280, 'you', 1)
    ring(950, 300, 300, t, tt)

def s7(t):
    tw = wt(7, 'watching'); tth = wt(7, 'think'); s = S(7)
    pawn(620, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(7) + 0.1)
    with at(1220, 360, k): eye(1220, 360, 130, a)
    xmark(1220, 360, 120, 90, seg(t, tth, tth + 0.35))

def s8(t):
    tw = wt(8, 'worst'); tm = wt(8, 'month'); s = S(8)
    pawn(520, FLOOR, 300, 'you', 1, hdy=8 * eo(seg(t, tw, tw + 0.2)) * (1 - seg(t, tw + 0.5, tw + 0.9)))
    xmark(520, 260, 40, 40, seg(t, tw + 0.1, tw + 0.4))
    hb = 40 + 260 * eo(seg(t, tm - 0.2, tm + 0.5)); hs = 40 + 20 * seg(t, tm, tm + 0.5)
    c = P.c
    c.rectangle(1020, FLOOR - hb, 120, hb)
    if not P.glow: rgba(BLUE, 0.9); c.fill_preserve()
    rgba(BLUE_L, 1); c.set_line_width(3); c.stroke()
    c.rectangle(1300, FLOOR - hs, 120, hs); rgba(GREY, 0.8); c.stroke()
    text('1 MONTH', 1080, 690, 28, BLUE_L, seg(t, S(8), S(8) + 0.3), 0.1, glow=True)
    text('2 YEARS THINKING', 1360, 690, 24, GREY, seg(t, S(8) + 0.2, S(8) + 0.5), 0.1)

def s9(t):
    tb = wt(9, 'best'); tc = wt(9, 'changes'); s = S(9)
    gro = eo(seg(t, tb, tc + 0.4))
    building(1250, FLOOR, 240, lerp(120, 420, gro), 1, gro)
    pawn(680, FLOOR, 320 + 30 * seg(t, tc, tc + 0.4), 'you', 1, hdy=-8 * abs(math.sin(t * 9)) * (t > tc))
    ring(1250, FLOOR - 200, 240, t, tc)

def s10(t):
    tst = wt(10, 'start'); s = S(10)
    pill('BEST CASE', 1200, 330, t, s + 0.05, 44, BLUE_L, glow=True, out=E(10) - 0.6)
    xmark(1200, 330, 190, 50, seg(t, E(10) - 0.9, E(10) - 0.6))
    door(1200, 140, 240, 0.6, 0)
    pawn(640, FLOOR, 330, 'you', 1)
    ring(640, FLOOR - 165, 200, t, tst)

def s11(t):
    tr = wt(11, 'repeat'); tt = wt(11, 'ten'); s = S(11)
    pawn(640, FLOOR, 320, 'you', 0.8)
    clockface(1180, 340, 120, -math.pi / 2 + (t - s) * (3 + 12 * seg(t, tr, tt)), 1)
    loop_arrow(1180, 340, 170, t, seg(t, tr - 0.1, tr + 0.1))
    y = int(10 * eo(seg(t, tt - 0.2, E(11))))
    text(f'YEAR {y}', 1180, 560, 40, BLUE_L, seg(t, tt - 0.2, tt), 0.1, glow=True)

def s12(t):
    tt = wt(12, 'today'); tt2 = wt(12, 'today', 1); s = S(12)
    k, a = pop(t, S(12) + 0.1)
    with at(1200, 360, k):
        card(1200, 360, 380, 240, a); text('TODAY', 1200, 300, 54, WHITE, a, 0.1)
        checkbox(1200, 400, 70, seg(t, tt2, tt2 + 0.35), a)
    pawn(640, FLOOR, 330, 'you', 1, arm=eo(seg(t, tt2 - 0.2, tt2 + 0.1)), arm_side=1)
    ring(1200, 400, 120, t, tt2 + 0.2)

def s13(t):
    tsf = wt(13, 'safe'); ta = wt(13, 'are'); s = S(13)
    c = P.c
    r = 230 - 40 * seg(t, ta - 0.4, ta + 0.2)
    c.new_path(); c.arc(760, FLOOR - 160, r, 0, 2 * math.pi); rgba(GREY, 0.7 * seg(t, tsf - 0.2, tsf + 0.2)); c.set_line_width(3); c.stroke()
    pawn(760, FLOOR, 320, 'you', 1)
    door(1450, 140, 280, 1, 0.6 + 0.2 * math.sin(t * 3))
    pill('SAFE', 760, 690, t, tsf, 30)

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
