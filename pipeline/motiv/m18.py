"""m18 "The broke kid who walked like he owned the place" (our script; hook beat from @motivxmab 43.7K "Larp until you live it").
YOU = the kid (glowing cyan); FUTURE = a taller dashed cyan outline of who he becomes; others grey."""
import math
from engine import *
from m01 import card, xmark
from m02 import clockface
from m04 import bubble
from m08 import dumbbell
from m11 import sun
from m12 import wallet
from m13 import book
from m17 import jar

TAIL = 1.0
LOOP_AT = 0.5
T = {}

def init(cfg, words, timing):
    T['w'] = words; T['st'] = [x['start'] for x in timing]; T['end'] = timing[-1]['end']

def wt(li, w, n=0):
    k = 0
    for x in T['w'][li]:
        if x['w'].strip('.,?!:"\'').lower() == w:
            if k == n: return x['s']
            k += 1
    return T['st'][li]

def S(li): return T['st'][li]
def E(li): return T['st'][li + 1] if li + 1 < len(T['st']) else T['end'] + 1.0

def future(x, h=420, a=1.0, t=0.0):
    """dashed glowing outline: the person he is acting like."""
    if a <= 0.01: return
    c = P.c; pawn_path(x, FLOOR, h)
    c.set_dash([18, 12], t * 30); rgba(CYAN_E, a * 0.9); c.set_line_width(4); c.stroke(); c.set_dash([])

def walker(x, h, t, a=1.0):
    pawn(x, FLOOR - 6 * abs(math.sin(t * 6)), h, 'you', a, hdy=-4)

def opening(t):
    future(1150, 430, 1, t)
    walker(620, 330, t)

def s0(t):
    opening(t)
    ring(620, FLOOR - 165, 200, t, 0.05)
    ring(1150, FLOOR - 215, 240, t, 0.4)
    k, a = pop(t, 1.2)
    if a > 0: line([(780, 420), (960, 420)], BLUE_L, a, 6, glow=True); line([(930, 395), (965, 420), (930, 445)], BLUE_L, a, 6, glow=True)

def school(x, a=1.0):
    line([(x - 300, FLOOR), (x - 300, FLOOR - 220), (x + 300, FLOOR - 220), (x + 300, FLOOR)], WHITE, a * 0.7, 3,
         fill=((0.05, 0.06, 0.07), 1.0))
    line([(x - 330, FLOOR - 220), (x, FLOOR - 300), (x + 330, FLOOR - 220)], WHITE, a * 0.7, 3)
    text('SCHOOL', x, FLOOR - 255, 26, WHITE, a * 0.8, 0.2)
    for i in range(4):
        P.c.rectangle(x - 240 + i * 130, FLOOR - 180, 70, 60); rgba(BLUE_L, 0.5 * a); P.c.set_line_width(2); P.c.stroke()

def s1(t):
    tb = wt(1, 'broke'); to = wt(1, 'owned')
    school(1250)
    for x in (1050, 1450):
        pawn(x, FLOOR, 200, 'grey', 1, hdx=-10)
    walker(lerp(380, 760, seg(t, S(1), E(1))), 320, t)
    pill('BROKE', 560, 260, t, tb - 0.1, 34, WHITE, out=to - 0.2)
    k, a = pop(t, to - 0.1)
    with at(760, 250, k): text('OWNER', 760, 250, 44, BLUE_L, a, 0.12, glow=True)

def shoe(x, y, a=1.0):
    line([(x - 70, y + 20), (x - 70, y - 30), (x - 20, y - 30), (x + 10, y), (x + 70, y + 5), (x + 70, y + 20)], WHITE, a, 4, close=True,
         fill=((0.15, 0.15, 0.15), 1.0))
    line([(x - 40, y + 2), (x + 40, y + 25)], GREY, a, 3)

def passcard(x, y, a=1.0):
    line([(x - 75, y - 45), (x + 75, y - 45), (x + 75, y + 45), (x - 75, y + 45)], WHITE, a, 3, close=True, fill=((0.08, 0.10, 0.12), 1.0))
    text('BUS', x, y - 10, 30, BLUE_L, a, 0.1); line([(x - 50, y + 22), (x + 50, y + 22)], GREY, a, 3)

def s2(t):
    tsh = wt(2, 'shoes'); tb = wt(2, 'bus'); tw = wt(2, 'wallet')
    pawn(420, FLOOR, 320, 'you', 1)
    for i, (tt, x) in enumerate(((tsh, 800), (tb, 1110), (tw, 1420))):
        k, a = pop(t, tt - 0.2)
        with at(x, 380, 1.5 * k):
            if i == 0: shoe(x, 380, a)
            elif i == 1: passcard(x, 380, a)
            else: wallet(x, 380, 1.0, a)
    if t > tw + 0.2:
        for i in range(3):
            q = (t * 0.7 + i / 3) % 1
            P.c.new_path(); P.c.arc(1420 + 30 * math.sin(t * 3 + i), 340 - 70 * q, 5, 0, 2 * math.pi); rgba(GREY, 1 - q); P.c.fill()

def openbook(x, y, a=1.0):
    for sg in (-1, 1):
        line([(x, y + 10), (x + sg * 110, y - 5), (x + sg * 110, y - 85), (x, y - 70)], WHITE, a, 3, close=True, fill=((0.06, 0.08, 0.10), 1.0))
        for i in range(3):
            yy = y - 55 + 18 * i; line([(x + sg * 20, yy + 3), (x + sg * 90, yy - 6)], BLUE_L, a, 2)

def briefcase(x, y, a=1.0):
    line([(x - 80, y - 45), (x + 80, y - 45), (x + 80, y + 55), (x - 80, y + 55)], WHITE, a, 4, close=True, fill=((0.08, 0.10, 0.12), 1.0))
    line([(x - 30, y - 45), (x - 30, y - 75), (x + 30, y - 75), (x + 30, y - 45)], WHITE, a, 4)
    line([(x - 80, y), (x + 80, y)], CYAN_E, a, 3, glow=True)

def s3(t):
    tc = wt(3, 'ceo'); ta = wt(3, 'athlete')
    pawn(500, FLOOR, 340, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    with at(680, FLOOR - 120, 1.2 * k): openbook(680, FLOOR - 120, a)
    k1, a1 = pop(t, tc - 0.15)
    with at(950, 330, 1.3 * k1): briefcase(950, 330, a1)
    pill('CEO', 950, 450, t, tc - 0.1, 40, BLUE_L, glow=True)
    k2, a2 = pop(t, ta - 0.3)
    with at(1300, 340, 1.2 * k2): clockface(1300, 340, 70, t * 2, a2)
    text('5:30', 1300, 450, 40, BLUE_L, a2, 0.08, glow=True)
    k3, a3 = pop(t, ta - 0.1)
    with at(1550, 560, 1.3 * k3): shoe(1550, 560, a3)

def s4(t):
    tl = wt(4, 'laughed')
    walker(560, 320, t)
    for i, x in enumerate((1100, 1320, 1540)):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=-12, hdy=-5 * abs(math.sin(t * 10 + i)) * seg(t, tl, tl + 0.2))
        k, a = pop(t, tl - 0.1 + 0.1 * i)
        with at(x - 30, 300, 1.4 * k): bubble(x - 30, 300, 'HA', a, 1, grey=True)

def s5(t):
    tp = wt(5, 'pretending'); tpr = wt(5, 'practising')
    future(1150, 430, seg(t, S(5), S(5) + 0.3), t)
    u = 0.5 + 0.5 * math.sin(t * 3)
    pawn(620, FLOOR, 330, 'you', 1, arm=0.5 * u * seg(t, tpr - 0.2, tpr + 0.2), arm_side=1)
    xmark(880, 300, 60, 40, seg(t, tp, tp + 0.3) * (1 - seg(t, tpr - 0.3, tpr)))
    pill('PRACTICE', 880, 300, t, tpr - 0.1, 36, BLUE_L, glow=True)

def ballot_box(x, a=1.0):
    line([(x - 120, FLOOR), (x - 120, FLOOR - 170), (x + 120, FLOOR - 170), (x + 120, FLOOR)], WHITE, a, 4, fill=((0.06, 0.08, 0.10), 1.0))
    line([(x - 50, FLOOR - 170), (x + 50, FLOOR - 170)], CYAN_E, a, 8, glow=True)
    text('FUTURE YOU', x, FLOOR - 90, 26, BLUE_L, a, 0.1, glow=True)

def s6(t):
    th = wt(6, 'habit'); tv = wt(6, 'vote')
    pawn(480, FLOOR, 320, 'you', 1)
    ballot_box(1100)
    for i in range(6):
        t0 = th + i * 0.35
        if t < t0: continue
        q = seg(t, t0, t0 + 0.6)
        x, y = lerp(700, 1100, q), lerp(330, FLOOR - 180, q) - 120 * math.sin(math.pi * q)
        if q < 1:
            line([(x - 30, y - 20), (x + 30, y - 20), (x + 30, y + 20), (x - 30, y + 20)], WHITE, 1, 3, close=True, fill=((0.9, 0.9, 0.9), 0.3))
            line([(x - 15, y), (x - 3, y + 10), (x + 18, y - 12)], BLUE_L, 1, 3)
    n = sum(1 for i in range(6) if t > th + i * 0.35 + 0.6)
    k, a = pop(t, tv - 0.2)
    with at(1450, 330, k):
        card(1450, 330, 220, 110, a); text(f'+{n}', 1450, 330, 56, BLUE_L, a, 0.04, glow=True)

def s7(t):
    tr = wt(7, 'twenty'); tt = wt(7, 'thirty'); tf = wt(7, 'first')
    pawn(380, FLOOR, 300, 'you', 1)
    for i, (t0, x, lab) in enumerate(((tr, 760, '20 MIN'), (tt, 1100, '30 MIN'), (tf, 1440, 'FIRST'))):
        k, a = pop(t, t0 - 0.25)
        with at(x, 380, k):
            card(x, 380, 280, 260, a)
            if i == 0: book(x, 340, 0.7, a)
            elif i == 1: dumbbell(x, 340, 0.9, a)
            else: jar(x, 345, 0.35, a)
            text(lab, x, 470, 32, WHITE, a, 0.1)

def s8(t):
    tl = wt(8, 'laughing')
    pawn(560, FLOOR, 380, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    with at(950, 320, k):
        card(950, 320, 300, 100, a); text('10 YEARS', 950, 320, 44, WHITE, a, 0.1)
    for i, x in enumerate((1250, 1450, 1650)):
        pawn(x, FLOOR, 230, 'grey', 1, hdx=-10)
        with at(x - 30, 300, 1.3): bubble(x - 30, 300, 'HA', 1 - seg(t, tl - 0.3, tl + 0.1), 1, grey=True)

def s9(t):
    te = wt(9, 'exactly'); tw = wt(9, 'walk')
    for i, x in enumerate((840, 1060, 1280)):
        pawn(x, FLOOR - 30, 210, 'grey', 0.8, hdx=14 * seg(t, tw + 0.1 * i, tw + 0.4 + 0.1 * i) - 14 * seg(t, tw - 0.3, tw - 0.1))
    u = eio(seg(t, S(9), te + 0.4)); st = eo(seg(t, tw - 0.3, tw + 0.8))
    future(lerp(820, 1350, st), 430, 1 - seg(t, te + 0.3, tw), t)
    x = lerp(lerp(420, 620, u), 1350, st)
    pawn(x, FLOOR - 10 * abs(math.sin(t * 7)) * (st > 0) * (st < 1), lerp(330, 400, seg(t, te + 0.2, tw)), 'you', 1, hdy=-8 * st)
    ring(x, FLOOR - 200, 230, t, tw + 0.8)

def s10(t):
    tb = wt(10, 'become'); tf = wt(10, 'first')
    pawn(420, FLOOR, 330, 'you', 1)
    flip = eio(seg(t, tf - 0.4, tf + 0.1))
    xa, xb = lerp(850, 1350, flip), lerp(1350, 850, flip)
    k, a = pop(t, tb - 0.2)
    with at(xb, 360, k): pill('BECOME', xb, 360, t, tb - 0.2, 40, WHITE)
    with at(xa, 360, k): pill('ACT', xa, 360, t, tb - 0.2, 40, BLUE_L, glow=True)
    if a > 0:
        line([(1040, 360), (1160, 360)], WHITE, a, 5); line([(1135, 340), (1162, 360), (1135, 380)], WHITE, a, 5)
    ring(850, 360, 120, t, tf)

def s11(t):
    tt = wt(11, 'tonight'); tb = wt(11, 'be')
    P.c.new_path(); P.c.arc(1550, 260, 46, 0, 2 * math.pi); rgba(WHITE, 0.85 * seg(t, tt - 0.2, tt + 0.2)); P.c.fill()
    P.c.new_path(); P.c.arc(1570, 248, 42, 0, 2 * math.pi); rgba((0, 0, 0), seg(t, tt - 0.2, tt + 0.2)); P.c.fill()
    opening(t)
    ring(620, FLOOR - 165, 200, t, tb)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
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
