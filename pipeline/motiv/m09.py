"""m09 "Don't count the quiet friend out" (his 43.5K hook, our script, our pictures). YOU = the quiet friend (glowing cyan), loud friends = white."""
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

LOUD = (1000, 1190, 1380, 1570)

def loud(t, a=1.0, talk=True, hdx=0.0, bounce=0.0):
    for i, x in enumerate(LOUD):
        pawn(x, FLOOR, 250, 'white', a, hdx=(4 * math.sin(t * 11 + i) if talk else 0) + hdx, hdy=-bounce * abs(math.sin(t * 9 + i)))

def s0(t):
    tq = wt(0, 'quiet'); tg = wt(0, 'group')
    loud(t)
    for i in range(2):
        k, a = pop(t, tg - 0.2 + 0.15 * i)
        bubble(1100 + 330 * i, 260 + 60 * i, ('ME ME ME', 'BLAH BLAH')[i], a, k)
    pawn(620, FLOOR, 340, 'you', 1)
    ring(620, FLOOR - 170, 200, t, tq)

def s1(t):
    tb = wt(1, 'brags'); tpo = wt(1, 'posts'); tp = wt(1, 'plans')
    loud(t)
    pawn(600, FLOOR, 330, 'you', 1)
    for i, (lb, t0) in enumerate((('NO BRAGGING', tb), ('NO POSTS', tpo), ('NO PLANS SHARED', tp))):
        pill(lb, 600, 690, t, t0 - 0.05, 30, WHITE, out=(tpo if i == 0 else tp if i == 1 else 1e9) - 0.05)

def s2(t):
    tan = wt(2, 'announces'); td = wt(2, 'disappear')
    loud(t, bounce=6 * (t > tan))
    for i, x in enumerate(LOUD[:3]):
        k, a = pop(t, tan + 0.1 * i)
        bubble(x + 60, 250 + 40 * (i % 2), ('GOAL!', 'NEW PLAN!', 'WATCH ME!')[i], a, k)
    fade = 1 - 0.85 * eo(seg(t, td, td + 0.5))
    pawn(600, FLOOR, 330, 'you', fade)

def s3(t):
    tse = wt(3, 'selfies'); tn = wt(3, 'notes'); s = S(3)
    k, a = pop(t, s + 0.05)
    with at(1200, 420, k):
        phone(1200, 420, 280, 380, a)
        for i in range(4):
            on = t > tn + 0.12 * i
            checkbox(1110, 300 + i * 66, 34, seg(t, tn + 0.12 * i, tn + 0.12 * i + 0.25), a)
            line([(1150, 300 + i * 66), (1290 - 30 * (i % 2), 300 + i * 66)], WHITE if on else GREY, a * 0.7, 5)
    pawn(620, FLOOR, 330, 'you', 1)

def s4(t):
    tu = wt(4, 'updates'); th = wt(4, 'hype'); s = S(4)
    k, a = pop(t, s + 0.05)
    with at(1200, 360, k):
        card(1200, 360, 360, 240, a)
        text('0 UPDATES', 1200, 320, 40, WHITE, a * seg(t, tu - 0.1, tu + 0.1), 0.08)
        text('0 HYPE', 1200, 400, 40, BLUE_L, a * seg(t, th - 0.1, th + 0.1), 0.08, glow=True)
    pawn(620, FLOOR, 330, 'you', 0.5 + 0.5 * seg(t, th, E(4)))

def s5(t):
    th = wt(5, 'house'); s = S(5)
    k, a = pop(t, S(5) + 0.1, 0.35)
    with at(1200, FLOOR, k): house(1200, FLOOR, 1.5, a, seg(t, th, th + 0.3))
    pawn(760, FLOOR, 330, 'you', 1, arm=eo(seg(t, th + 0.1, th + 0.4)), arm_side=1)
    ring(1200, FLOOR - 160, 230, t, th + 0.1)

def s6(t):
    tb = wt(6, 'business'); tt = wt(6, 'ten'); s = S(6)
    building(1250, FLOOR, 300, 380, eo(seg(t, tb - 0.2, tb + 0.4)), seg(t, tb, tt + 0.4))
    for i in range(10):
        x = 640 + i * 50
        k, a = pop(t, tt - 0.1 + 0.05 * i)
        if a > 0: pawn(x, FLOOR, 100, 'grey', a)
    pawn(420, FLOOR, 320, 'you', 1)
    text('TEAM OF 10', 865, 690, 34, BLUE_L, seg(t, tt, tt + 0.2), 0.1, glow=True)

def s7(t):
    tc = wt(7, 'coming'); tau = wt(7, 'audience'); s = S(7)
    loud(t, talk=False, hdx=0, bounce=10 * (tc < t < tc + 0.4))
    for i, x in enumerate(LOUD):
        k, a = pop(t, tc + 0.05 * i)
        if a > 0: text('?', x, FLOOR - 300, 50, BLUE_L, a, 0, glow=True)
    pawn(600, FLOOR, 340, 'you', 1)
    ring(600, FLOOR - 170, 200, t, tau)

def s8(t):
    ta = wt(8, 'applause'); s = S(8)
    for i, x in enumerate((1250, 1450)):
        pawn(x, FLOOR, 240, 'grey', 0.8)
        if t > ta:
            for j in range(3):
                u = ((t - ta) * 2 + j / 3) % 1
                q = -math.pi / 2 + (j - 1) * 0.6
                line([(x + math.cos(q) * (60 + 40 * u), FLOOR - 280 + math.sin(q) * (60 + 40 * u)), (x + math.cos(q) * (80 + 40 * u), FLOOR - 280 + math.sin(q) * (80 + 40 * u))], WHITE, 0.7 * (1 - u), 3)
    u = eio(seg(t, s, E(8)))
    pawn(lerp(520, 900, u), FLOOR, 320, 'you', 1, hdy=-6 * abs(math.sin(t * 9)))
    pill('APPLAUSE', 1350, 690, t, ta, 28, GREY)

def s9(t):
    tw = wt(9, 'watching'); twk = wt(9, 'working'); s = S(9)
    k, a = pop(t, S(9) + 0.1)
    with at(1000, 340, k): eye(1000, 340, 110, a)
    xmark(1000, 340, 100, 80, seg(t, tw + 0.15, tw + 0.5))
    k2, a2 = pop(t, twk - 0.15)
    with at(1420, 340, k2): gear(1420, 340, 90, t * 2, a2)
    pawn(560, FLOOR, 330, 'you', 1)
    ring(1420, 340, 120, t, twk)

def s10(t):
    tl = wt(10, 'learn'); ts = wt(10, 'save'); tb = wt(10, 'build'); tk = wt(10, 'talking')
    loud(t, a=0.35)
    k, a = pop(t, tl - 0.1)
    with at(460, 330, k): paper(460, 330, 120, 150, a)
    k, a = pop(t, ts - 0.1)
    if a > 0: coin_stack(640, 420, int(1 + 4 * eo(seg(t, ts, ts + 0.4))), a)
    k, a = pop(t, tb - 0.1)
    if a > 0: building(820, 420, 110, 180, 1, seg(t, tb, tb + 0.4), a)
    pawn(640, FLOOR, 200, 'you', 1)

def s11(t):
    tl = wt(11, 'least'); tm = wt(11, 'most'); s = S(11)
    pawn(620, FLOOR, 330, 'you', 1)
    k, a = pop(t, tl - 0.1)
    bubble(780, 280, '...', a, k)
    k2, a2 = pop(t, S(11) + 0.2, 0.35)
    with at(1250, 360, k2):
        card(1250, 360, 480, 300, a2, 0.18)
        for i in range(5): line([(1050 + i * 100, 240), (1050 + i * 100, 480)], BLUE_L, a2 * 0.35, 1.5)
        for j in range(3): line([(1030, 280 + j * 80), (1470, 280 + j * 80)], BLUE_L, a2 * 0.35, 1.5)
        building(1250, 470, 160, 200 * seg(t, tm, tm + 0.5), 1, 1, a2)
    ring(1250, 360, 260, t, tm + 0.1)

def s12(t):
    tan = wt(12, 'announce'); tar = wt(12, 'arrive'); s = S(12)
    pawn(560, FLOOR, 300, 'white', 1 - 0.5 * seg(t, tar, tar + 0.3), hdx=4 * math.sin(t * 11))
    k, a = pop(t, tan - 0.1)
    bubble(690, 300, 'I WILL!', a * (1 - 0.5 * seg(t, tar, tar + 0.3)), k)
    for i in range(4):
        sx = 1050 + i * 110; sy = FLOOR - i * 60
        line([(sx, sy), (sx, sy - 60), (sx + 110, sy - 60)], WHITE, 0.8, 3)
    u = eio(seg(t, tan, tar + 0.3))
    i = u * 3.4
    pawn(1100 + i * 110, FLOOR - 60 * int(i + 0.5), 260, 'you', 1)
    k2, a2 = pop(t, tar)
    with at(1660, 300, k2): star(1660, 300, 40, a2)
    ring(1480, FLOOR - 330, 200, t, tar)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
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
