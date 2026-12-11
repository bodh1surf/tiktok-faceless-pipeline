"""m07 "Talk to her" (beats of @motivxmab's 114K video, clean, our words, our own pictures).
YOU = glowing cyan, HER = warm white pawn with a sparkle, others grey."""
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


def her(x, h, t, a=1.0, sp=True, **kw):
    pawn(x, FLOOR, h, 'white', a, **kw)
    if sp: sparkle(x + h * 0.32, FLOOR - h * 0.98, 12 + 5 * math.sin(t * 6), a * 0.9)

def thought(x, y, label, a=1.0, k=1.0):
    bubble(x, y, label, a, k)

def globe(x, y, r, t, a=1.0):
    c = P.c; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
    if not P.glow: rgba(BLUE, 0.25 * a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
    for i in range(3):
        w = r * abs(math.cos(t * 0.8 + i * 1.05))
        c.save(); c.translate(x, y); c.scale(max(w, 1) / r, 1); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        rgba(BLUE_L, a * 0.6); c.set_line_width(2); c.stroke()
    for dy in (-0.45, 0, 0.45):
        hw = r * math.sqrt(1 - dy * dy); line([(x - hw, y + dy * r), (x + hw, y + dy * r)], BLUE_L, a * 0.5, 2)

def chain(x0, x1, y, broken, a=1.0):
    n = 7
    for i in range(n):
        cx = lerp(x0, x1, i / (n - 1)); off = (broken * 40) * (1 if i >= n // 2 else -1)
        c = P.c; c.save(); c.translate(cx + off, y + broken * 20 * (1 if i >= n // 2 else 0)); c.scale(1, 0.6 if i % 2 else 1)
        c.new_path(); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore()
        rgba(GREY, a); c.set_line_width(6); c.stroke()

# ---------- scenes ----------
def s0(t):
    tt = wt(0, 'talk'); td = wt(0, 'today')
    pawn(620, FLOOR, 350, 'you', 1)
    ring(620, FLOOR - 175, 210, t, 0.15)
    her(1300, 320, t)
    u = eo(seg(t, tt, td + 0.3))
    for i in range(int(9 * u)):
        x = 820 + i * 50; line([(x, FLOOR - 160), (x + 26, FLOOR - 160)], BLUE_L, 0.9, 4, glow=True)
    pill('TODAY', 960, 690, t, td, 34, BLUE_L, glow=True)

def s1(t):
    tst = wt(1, 'stopping'); s = S(1)
    pawn(620, FLOOR, 340, 'you', 1)
    her(1340, 300, t, 0.9)
    k, a = pop(t, s + 0.1)
    with at(960, 340, k * (1 + 0.05 * math.sin(t * 7))): qmark(960, 340, 130, a)
    wall = seg(t, tst, tst + 0.3)
    for i in range(5):
        line([(1080, FLOOR - i * 70), (1080, FLOOR - i * 70 - 50)], WHITE, 0.25 * wall + 0.3 * wall * (i % 2), 3)

def s2(t):
    tc = wt(2, 'confidence'); tg = wt(2, 'gone'); s = S(2)
    val = 0.95 - 0.85 * eio(seg(t, tc, tg + 0.3))
    k, a = pop(t, s + 0.05)
    with at(1200, 470, k): gauge(1200, 480, 170, val, 'CONFIDENCE', a)
    pawn(620, FLOOR, 340 - 70 * seg(t, tc, tg + 0.3), 'you', 1)
    her(380, 260, t, 0.7)

def s3(t):
    te = wt(3, 'excuses'); s = S(3)
    pawn(760, FLOOR, 330, 'you', 1)
    for i, (x, y, lb) in enumerate(((1130, 300, 'LATER'), (1330, 400, 'NOT TODAY'), (1120, 500, 'BAD TIMING'))):
        k, a = pop(t, s + 0.2 + 0.28 * i)
        thought(x, y, lb, a, k)
    ring(760, FLOOR - 165, 190, t, te)

def s4(t):
    tl = wt(4, 'league'); tla = wt(4, 'laughs'); tn = wt(4, 'no'); s = S(4)
    pawn(600, FLOOR, 330, 'you', 1, hdx=-8 * seg(t, tn, tn + 0.3))
    for i, (x, y, lb, t0) in enumerate(((1100, 260, 'OUT OF MY LEAGUE', tl), (1300, 370, 'SHE\'LL LAUGH', tla), (1100, 480, 'SHE\'LL SAY NO', tn))):
        k, a = pop(t, t0 - 0.1)
        thought(x, y, lb, a, k)

def s5(t):
    tw = wt(5, 'walk'); ty = wt(5, 'yourself'); s = S(5)
    u = eio(seg(t, tw - 0.1, ty))
    x = lerp(480, 1020, u)
    pawn(x, FLOOR, 320, 'you', 1, hdy=-7 * abs(math.sin(t * 9)) * (0.02 < u < 0.98), arm=eo(seg(t, ty, ty + 0.25)) * 0.8, arm_side=1)
    her(1320, 310, t)
    k, a = pop(t, ty + 0.05)
    if a > 0: bubble(x + 200, 300, 'HEY, I\'M...', a, k)

def s6(t):
    tn = wt(6, 'not'); s = S(6)
    pawn(780, FLOOR, 320, 'you', 1, hdy=6 * eo(seg(t, tn, tn + 0.3)))
    her(1180, 310, t)
    k, a = pop(t, tn - 0.1)
    bubble(1420, 300, 'NOT INTERESTED', a, k)

def s7(t):
    ts = wt(7, 'smile'); ta = wt(7, 'away'); s = S(7)
    her(1260, 300, t, 0.85)
    u = eio(seg(t, ta - 0.2, E(7)))
    x = lerp(860, 520, u)
    pawn(x, FLOOR, 320, 'you', 1, hdy=-6 * abs(math.sin(t * 9)) * (0.02 < u < 0.98))
    k, a = pop(t, ts)
    bubble(x + 210, 300, 'NO WORRIES', a * (1 - seg(t, ta + 0.3, ta + 0.6)), k)
    ring(x, FLOOR - 160, 190, t, ts)

def s8(t):
    taw = wt(8, 'awkward'); tf = wt(8, 'five'); s = S(8)
    pawn(680, FLOOR, 320, 'you', 1, hdx=6 * math.sin(t * 4))
    for i in range(3):
        u = ((t - s) * 1.5 + i / 3) % 1
        text('.', 760 + i * 26, FLOOR - 330 - 6 * math.sin(t * 8 + i), 60, WHITE, 0.8, 0)
    k, a = pop(t, tf - 0.2)
    with at(1220, 360, k):
        sweep = -math.pi / 2 + 2 * math.pi * eo(seg(t, tf, E(8))) * (5 / 60)
        clockface(1220, 360, 120, -math.pi / 2 + (t - tf) * 2.5 if t > tf else -math.pi / 2, a)
        text('5 MIN', 1220, 530, 36, BLUE_L, a, 0.12, glow=True)

def s9(t):
    tr = wt(9, 'replay'); tn = wt(9, 'night'); s = S(9)
    k, a = pop(t, tn - 0.2)
    with at(1450, 220, k): moon(1450, 230, 52, a)
    pawn(800, FLOOR, 320, 'you', 0.85)
    if t > tr - 0.1:
        c = P.c; q = (t - tr) * 5
        c.new_path(); c.arc(1080, 330, 70, q, q + math.pi * 1.6); rgba(BLUE_L, seg(t, tr - 0.1, tr + 0.1)); c.set_line_width(6); c.stroke()
        ex, ey = 1080 + math.cos(q + math.pi * 1.6) * 70, 330 + math.sin(q + math.pi * 1.6) * 70
        c.new_path(); c.arc(ex, ey, 10, 0, 2 * math.pi); rgba(CYAN_E, seg(t, tr - 0.1, tr + 0.1)); c.fill()
    pill('REPLAY', 1080, 690, t, tr, 32)

def s10(t):
    tn = wt(10, 'nothing'); s = S(10)
    z = eo(seg(t, tn - 0.2, E(10)))
    pawn(960, FLOOR, 340 + 40 * z, 'you', 1)
    ring(960, FLOOR - 180, 230, t, tn)
    ring(960, FLOOR - 180, 320, t, tn + 0.25)
    pill('NOTHING HAPPENED', 960, 690, t, tn + 0.05, 34, BLUE_L, glow=True)

def s11(t):
    te = wt(11, 'end'); tt = wt(11, 'tomorrow'); s = S(11)
    k, a = pop(t, s + 0.05)
    with at(640, 340, k): globe(640, 340, 120, t, a)
    pawn(640, FLOOR, 160, 'you', 1)
    for i, x in enumerate((1100, 1300, 1500)):
        wx = x - 120 * seg(t, tt - 0.4, E(11))
        pawn(wx, FLOOR, 230, 'grey', 1, hdy=-5 * abs(math.sin(t * 9 + i)))
    k2, a2 = pop(t, tt - 0.1)
    if a2 > 0:
        with at(1300, 280, k2):
            card(1300, 280, 220, 120, a2); text('TOMORROW', 1300, 280, 30, WHITE, a2, 0.1)
    ring(640, 340, 150, t, te)

def s12(t):
    tsc = wt(12, 'scared'); s = S(12)
    val = 0.8 - 0.45 * eio(seg(t, s + 0.2, tsc + 0.3))
    k, a = pop(t, s + 0.05)
    with at(1220, 470, k): gauge(1220, 480, 170, val, 'FEAR', a)
    u = eio(seg(t, s, E(12)))
    pawn(lerp(500, 760, u), FLOOR, 330, 'you', 1, hdy=-7 * abs(math.sin(t * 10)))

def s13(t):
    tr = wt(13, 'rejection'); tav = wt(13, 'avoiding'); tk = wt(13, 'take'); s = S(13)
    hide = eo(seg(t, tav - 0.2, tav + 0.2)) * (1 - eo(seg(t, tk - 0.6, tk - 0.2)))
    P.c.rectangle(820, FLOOR - 260, 40, 260)
    if not P.glow: rgba((0.2, 0.2, 0.2), hide); P.c.fill_preserve()
    rgba(GREY, hide); P.c.set_line_width(3); P.c.stroke()
    grow = eo(seg(t, tk, tk + 0.5))
    pawn(lerp(700, 760, 1 - hide), FLOOR, 300 - 60 * hide + 50 * grow, 'you', 1)
    for i in range(3):
        t0 = tr + 0.25 * i if t < tk - 0.4 else tk - 0.3 + 0.2 * i
        u = seg(t, t0, t0 + 0.6)
        if 0 < u < 1:
            bx = lerp(1500, 900, min(u * 1.6, 1)) + (300 * max(0, u * 1.6 - 1) if t > tk - 0.4 else 0)
            text('NO', bx, 300 + i * 90, 64, WHITE, 1 - seg(u, 0.8, 1), 0.06)
    ring(760, FLOOR - 170, 220, t, tk)

def s14(t):
    tn = wt(14, 'no'); tsn = wt(14, 'sentence'); s = S(14)
    pawn(560, FLOOR, 330, 'you', 1)
    pill('NO', 560, 230, t, tn - 0.05, 40)
    k, a = pop(t, wt(14, 'life') - 0.2)
    br = eo(seg(t, tsn + 0.1, tsn + 0.5))
    if a > 0:
        chain(1000, 1520, 380, br, a)
        text('LIFE SENTENCE', 1260, 260, 36, WHITE, a * (1 - 0.5 * br), 0.1)
    xmark(1260, 260, 170, 40, seg(t, tsn + 0.05, tsn + 0.4))
    ring(1260, 380, 200, t, tsn + 0.1)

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
