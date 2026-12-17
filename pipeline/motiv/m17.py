"""m17 "The guy who went quiet for a year" (our script; hook beat from @motivxmab 21.3K "Focus on yourself only").
YOU = the one who went quiet (glowing cyan) under his own spotlight; everyone else grey in the dark."""
import math
from engine import *
from m01 import qmark, card, xmark, door, hourglass
from m02 import spotlight, clockface
from m04 import bubble, phone
from m08 import dumbbell, eye
from m11 import note, sun
from m13 import book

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

def greys(xs, t, a=1.0, h=230, look=0.0):
    for i, x in enumerate(xs):
        pawn(x, FLOOR, h, 'grey', a, hdx=look * 12 + 2 * math.sin(t * 2 + i))

def counter(x, y, val, label, a=1.0, glow=True):
    card(x, y, 300, 150, a); text(f'{val}', x, y - 15, 64, BLUE_L, a, 0.04, glow=glow); text(label, x, y + 45, 26, WHITE, a, 0.12)

def jar(x, y, fill, a=1.0):
    line([(x - 50, y - 70), (x - 50, y + 70), (x + 50, y + 70), (x + 50, y - 70)], WHITE, a, 4)
    P.c.rectangle(x - 46, y + 68 - 136 * fill, 92, 136 * fill); rgba(CYAN_E, 0.6 * a); P.c.fill()
    text('$', x, y + 20, 40, WHITE, a, 0)

def pin(x, y, a=1.0):
    P.c.new_path(); P.c.arc(x, y - 20, 26, math.pi, 0); P.c.line_to(x, y + 30); P.c.close_path()
    rgba(BLUE_L, a); P.c.set_line_width(4); P.c.stroke()
    P.c.new_path(); P.c.arc(x, y - 20, 9, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.fill()

def opening(t, dim=1.0, look=0.0):
    spotlight(900, 1)
    pawn(900, FLOOR, 350, 'you', 1)
    greys((300, 480, 1320, 1500), t, 0.25 + 0.75 * dim, 220, look)

def s0(t):
    opening(t, 1 - seg(t, 0.5, 1.3))
    ring(900, FLOOR - 175, 210, t, 0.05)
    ring(900, FLOOR - 175, 260, t, 0.4)

def s1(t):
    tq = wt(1, 'quiet'); td = wt(1, 'disappear')
    c = P.c; lit = seg(t, tq - 0.2, tq + 0.3)
    c.rectangle(380, 250, 440, 390)
    if not P.glow: rgba(CYAN_E, 0.08 * lit); c.fill_preserve()
    rgba(BLUE_L, 0.4 + 0.6 * lit); c.set_line_width(4); c.stroke()
    pawn(600, FLOOR, 320, 'you', 1)
    door(1000, 150, 280, 1)
    greys((1350, 1550), t, 0.6, 220)
    k, a = pop(t, td - 0.2)
    with at(1180, 300, k): counter(1180, 300, '365', 'DAYS', a)

def s2(t):
    tp = wt(2, 'parties'); td = wt(2, 'drama'); tw = wt(2, 'was')
    pawn(380, FLOOR, 320, 'you', 1)
    for i, (tt, x) in enumerate(((tp, 760), (td, 1080), (wt(2, 'posting'), 1400))):
        k, a = pop(t, tt - 0.2)
        with at(x, 380, 1.4 * k):
            if i == 0: note(x - 12, 400, a); note(x + 30, 390, a)
            elif i == 1: bubble(x, 380, 'DRAMA', a, 1, grey=True)
            else: pin(x, 380, a)
        xmark(x, 380, 70, 70, seg(t, tt + 0.15, tt + 0.45))

def s3(t):
    tc = wt(3, 'changed'); tb = wt(3, 'boring')
    pawn(500, FLOOR, 320, 'you', 1)
    greys((1050, 1300, 1550), t, 1, 230, -1)
    k, a = pop(t, tc - 0.15)
    with at(1100, 320, 1.4 * k): bubble(1100, 320, 'HE CHANGED', a, 1, grey=True)
    k2, a2 = pop(t, tb - 0.15)
    with at(1480, 300, 1.4 * k2): bubble(1480, 300, 'BORING', a2, 1, grey=True)

def s4(t):
    ts = wt(4, 'six'); te = wt(4, 'every')
    sun(1350, 420 - 120 * eo(seg(t, S(4), te + 0.6)), 60, seg(t, S(4), S(4) + 0.4), t)
    pawn(600, FLOOR, 330, 'you', 1, hdy=-6 * seg(t, ts, ts + 0.3))
    k, a = pop(t, ts - 0.2)
    sh = 5 * math.sin(t * 50) * (1 - seg(t, ts + 0.6, ts + 0.9))
    with at(950 + sh, 360, 1.2 * k): clockface(950 + sh, 360, 70, -math.pi / 2 + math.pi, a)
    text('6:00', 950, 470, 38, BLUE_L, a, 0.08, glow=True)

def s5(t):
    ttr = wt(5, 'training'); tr = wt(5, 'reading'); th = wt(5, 'half')
    pawn(560, FLOOR, 330, 'you', 1)
    k, a = pop(t, ttr - 0.15)
    with at(950, 330, 1.4 * k): dumbbell(950, 330, 1.0, a)
    k2, a2 = pop(t, tr - 0.15)
    with at(1220, 360, k2): book(1220, 360, 1.0, a2)
    k3, a3 = pop(t, th - 0.4)
    with at(1480, 380, k3): jar(1480, 380, 0.5 * eo(seg(t, th - 0.2, th + 0.4)), a3)

def s6(t):
    td = wt(6, 'days'); tc = wt(6, 'clapping')
    pawn(560, FLOOR, 320, 'you', 1)
    v = int(365 * eo(seg(t, S(6), td + 0.2)))
    k, a = pop(t, S(6) + 0.05)
    with at(950, 330, k): counter(950, 330, v, 'DAYS', a)
    for i in range(4):   # empty seats
        x = 1250 + i * 110
        line([(x - 35, FLOOR - 70), (x + 35, FLOOR - 70)], GREY, seg(t, tc - 0.3, tc), 4)
        line([(x - 35, FLOOR - 70), (x - 35, FLOOR - 150)], GREY, seg(t, tc - 0.3, tc), 4)
        line([(x - 30, FLOOR - 70), (x - 30, FLOOR)], GREY, seg(t, tc - 0.3, tc), 3)

def s7(t):
    tb = wt(7, 'back'); tbo = wt(7, 'body'); tba = wt(7, 'bank'); tm = wt(7, 'mind')
    o = eo(seg(t, S(7), tb))
    door(1250, 170, 300, 1, openu=o)
    x = lerp(1250, 700, eio(seg(t, tb - 0.1, tb + 0.8)))
    pawn(x, FLOOR, 300 + 60 * seg(t, tb, tb + 0.8), 'you', 1)
    for i, (tt, lab) in enumerate(((tbo, 'BODY'), (tba, 'BANK'), (tm, 'MIND'))):
        pill(lab, 1560, 280 + i * 100, t, tt - 0.1, 40, BLUE_L if i == 2 else WHITE, glow=i == 2)

def s8(t):
    ts = wt(8, 'secret')
    pawn(560, FLOOR, 350, 'you', 1)
    u = eio(seg(t, S(8), ts))
    for i, x in enumerate((1250, 1430, 1610)):
        px = x - 280 * u
        pawn(px, FLOOR, 240, 'grey', 1, hdx=-12)
        k, a = pop(t, ts - 0.3 + 0.1 * i)
        with at(px, 330, k): qmark(px, 330, 60, a)

def s9(t):
    ts = wt(9, 'secret'); tw = wt(9, 'watching')
    pawn(500, FLOOR, 330, 'you', 1)
    greys((1150, 1350, 1550), t, 0.8)
    k, a = pop(t, S(9) + 0.1)
    cl = seg(t, tw, tw + 0.35)
    with at(850, 330, 1.3 * k):
        eye(850, 330, 80 * 1, a * (1 - cl))
        line([(770, 330), (930, 330)], WHITE, a * cl, 5)
        xmark(850, 330, 90, 60, seg(t, tw + 0.3, tw + 0.6))

def s10(t):
    th = wt(10, 'hour'); ts = wt(10, 'stolen')
    pawn(480, FLOOR, 320, 'you', 1)
    k, a = pop(t, th - 0.2)
    with at(820, 360, 1.6 * k, 0.05 * math.sin(t * 2)): hourglass(820, 360, a)
    u = seg(t, th, E(10))
    for i in range(7):
        q = (t * 1.3 + i / 7) % 1
        x = lerp(870, 1300, q); y = 360 - 90 * math.sin(math.pi * q)
        P.c.new_path(); P.c.arc(x, y, 6, 0, 2 * math.pi); rgba(CYAN_E, 0.9 * a); P.c.fill()
    k2, a2 = pop(t, th + 0.2)
    with at(1350, 380, k2): phone(1350, 380, 120, 200, a2)
    pawn(1600, FLOOR, 240, 'grey', 1)
    ring(820, 360, 140, t, ts)

def s11(t):
    tq = wt(11, 'quiet'); tw = wt(11, 'work'); tr = wt(11, 'results')
    opening(t, 1.0)
    ring(900, FLOOR - 175, 210, t, tr)
    k, a = pop(t, tw - 0.15)
    with at(1150, 330, 1.2 * k): dumbbell(1150, 330, 1.0, a)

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
