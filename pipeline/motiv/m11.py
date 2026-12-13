"""m11 "The one who leaves the party early" (our script). YOU = the friend who leaves (glowing cyan); party crowd = white, later grey."""
import math
from engine import *
from m01 import qmark, coin_stack, star, xmark, card, paper, door
from m02 import clockface
from m03 import building, checkbox
from m04 import bubble, moon, sparkle
from m09 import house, dumbbell, eye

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

PARTY = (1080, 1250, 1420, 1590)

def party(t, a=1.0, kind='white', dance=1.0):
    for i, x in enumerate(PARTY):
        pawn(x, FLOOR, 240 - 10 * (i % 2), kind, a, hdx=6 * dance * math.sin(t * 7 + i), hdy=-10 * dance * abs(math.sin(t * 6 + i * 1.3)))

def note(x, y, a=1.0):
    c = P.c; c.new_path(); c.arc(x, y, 11, 0, 2 * math.pi); rgba(BLUE_L, a); c.fill()
    line([(x + 10, y), (x + 10, y - 46), (x + 30, y - 36)], BLUE_L, a, 4)

def notes(t, a=1.0):
    for i in range(3):
        u = (t * 0.6 + i / 3) % 1
        note(1150 + i * 200 + 20 * math.sin(t * 2 + i), 330 - 90 * u, a * (1 - u) * 0.9)

def sun(x, y, r, a=1.0, t=0.0):
    c = P.c; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
    if not P.glow: rgba(BLUE, a * 0.5); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(4); c.stroke()
    for k in range(8):
        q = k * math.pi / 4 + t * 0.4
        line([(x + math.cos(q) * r * 1.3, y + math.sin(q) * r * 1.3), (x + math.cos(q) * r * 1.6, y + math.sin(q) * r * 1.6)], BLUE_L, a, 4, glow=True)

def zzz(x, y, t, a=1.0):
    for i in range(3):
        u = (t * 0.5 + i / 3) % 1
        text('Z', x + 30 * i, y - 60 * u, 30 + 6 * i, WHITE, a * (1 - u), 0)

def opening(t, t0, early=False):
    """loop picture: party on the right, YOU at the open door with the 11 PM clock."""
    party(t); notes(t)
    door(400, 130, 280, 1, 0.8)
    pawn(600, FLOOR, 330, 'you', 1)

def s0(t):
    opening(t, 0)
    ring(600, FLOOR - 170, 200, t, 0.05)
    k, a = pop(t, 0.4)
    if a > 0: qmark(760, 250, 80, a)
    ang = -math.pi / 2 + (math.pi / 3) * eo(seg(t, 1.2, 1.4))
    with at(870, 400, 1): clockface(870, 380, 55, ang, 1); text('11 PM', 870, 470, 34, BLUE_L, 1, 0.08, glow=True)
    ring(870, 380, 70, t, 1.2)

def s1(t):
    tm = wt(1, 'makes')
    party(t, a=0.5, kind='grey', dance=0.6)
    door(400, 130, 280, 1, 0.8)
    pawn(600, FLOOR, 340, 'you', 1)
    k, a = pop(t, tm)
    with at(780, 270, k): star(780, 270, 34, a)
    ring(600, FLOOR - 170, 200, t, tm)

def s2(t):
    tt = wt(2, 'three'); te = wt(2, 'eleven')
    party(t)
    k, a = pop(t, tt - 0.1)
    with at(1335, 280, k):
        clockface(1250, 280, 55, t * 3, a); text('3 AM', 1390, 280, 36, WHITE, a, 0.08)
    k2, a2 = pop(t, te - 0.1)
    with at(870, 360, k2):
        clockface(870, 330, 55, -1.0, a2); text('11 PM', 870, 430, 36, BLUE_L, a2, 0.08, glow=True)
    pawn(640, FLOOR, 320, 'you', 1)

def s3(t):
    tb = wt(3, 'boring'); tf = wt(3, 'fine')
    party(t, dance=0.4)
    for i in range(2):
        k, a = pop(t, tb - 0.1 + 0.15 * i)
        bubble(1150 + 330 * i, 260 + 50 * i, 'BORING', a * (1 - 0.5 * seg(t, tf, tf + 0.3)), k, grey=True)
    pawn(620, FLOOR, 320, 'you', 1)
    ring(620, FLOOR - 160, 200, t, tf)

def s4(t):
    tm = wt(4, 'misses'); th = wt(4, 'home')
    party(t); notes(t)
    k, a = pop(t, S(4) + 0.1)
    with at(640, FLOOR, k): door(640, 140, 280, a, eo(seg(t, tm, th + 0.3)))
    pawn(640 + 60 * eio(seg(t, th - 0.2, E(4))), FLOOR, 240, 'you', 1 - 0.7 * seg(t, th, E(4)))

def s5(t):
    ts = wt(5, 'see')
    k, a = pop(t, S(5) + 0.05)
    with at(1150, 340, k): eye(1150, 340, 130, a)
    ring(1150, 340, 160, t, ts)
    pawn(600, FLOOR, 330, 'you', 1)

def s6(t):
    ts = wt(6, 'six'); ta = wt(6, 'asleep')
    k, a = pop(t, ts - 0.15)
    with at(560, 280, k):
        sun(560, 300 - 40 * eo(seg(t, ts, ts + 0.8)), 50, a, t); text('6 AM', 720, 280, 36, BLUE_L, a, 0.08, glow=True)
    pawn(620, FLOOR, 300, 'you', 1)
    for i, x in enumerate((1150, 1350, 1550)):
        pawn(x, FLOOR, 220, 'grey', 0.8)
        if t > ta - 0.1: zzz(x + 50, FLOOR - 260, t + i * 0.3, seg(t, ta - 0.1, ta + 0.2))

def s7(t):
    ttr = wt(7, 'training'); tr = wt(7, 'reading'); tb = wt(7, 'building')
    k, a = pop(t, ttr - 0.1)
    with at(1050, 330, k): dumbbell(1050, 330, 1.3, a)
    k, a = pop(t, tr - 0.1)
    with at(1300, 330, k): paper(1300, 330, 120, 160, a)
    building(1560, FLOOR, 170, 330, eo(seg(t, tb - 0.1, tb + 0.5)), seg(t, tb, E(7)))
    pawn(600, FLOOR, 320, 'you', 1, hdy=-5 * abs(math.sin(t * 8)) * (t < tr))

def s8(t):
    to = wt(8, 'one'); tt = wt(8, 'two'); td = wt(8, 'does')
    k, a = pop(t, to - 0.1)
    with at(1000, 340, k):
        card(1000, 340, 260, 150, a); text('1 NIGHT', 1000, 310, 36, WHITE, a, 0.08); text('= SMALL', 1000, 370, 28, WHITE, a, 0.08)
    k2, a2 = pop(t, tt - 0.1)
    with at(1450, 340, k2):
        card(1450, 340, 320, 190, a2); text('200 NIGHTS', 1450, 300, 40, BLUE_L, a2, 0.08, glow=True)
        text('A YEAR', 1450, 360, 30, WHITE, a2, 0.08)
    xmark(1450, 340, 260, 150, seg(t, td, td + 0.3) * 0.0)
    pawn(560, FLOOR, 320, 'you', 1)

def s9(t):
    tt = wt(9, 'three'); tc = wt(9, 'changes')
    party(t, a=0.45, kind='grey', dance=0.5)
    pawn(700, FLOOR, 320, 'white', 1)
    k, a = pop(t, tt - 0.1)
    with at(470, 330, k): clockface(470, 330, 60, t * 2, a)
    k2, a2 = pop(t, tc - 0.15)
    if a2 > 0: qmark(900, 330, 90, a2)

def s10(t):
    ty = wt(10, 'years'); tr = wt(10, 'room'); tp = wt(10, 'people'); ts = wt(10, 'stories')
    k, a = pop(t, ty - 0.1)
    with at(640, 300, k): clockface(640, 300, 90, t * 14, a)
    text('YEARS LATER', 640, 450, 36, WHITE, seg(t, ty, ty + 0.3), 0.08)
    party(t, kind='grey', dance=0.6)
    for i, (lb, t0) in enumerate((('SAME ROOM', tr), ('SAME PEOPLE', tp), ('SAME STORIES', ts))):
        pill(lb, 1335, 300, t, t0 - 0.05, 30, WHITE, out=(tp if i == 0 else ts if i == 1 else 1e9) - 0.05)

def s11(t):
    tl = wt(11, 'left'); tf = wt(11, 'far')
    building(1250, FLOOR, 260, 250, eo(seg(t, S(11), tl + 0.4)), seg(t, tl, tf + 0.3))
    pawn(1250, FLOOR - 250 * eo(seg(t, S(11), tl + 0.4)), 120, 'you', seg(t, tl - 0.2, tl + 0.1))
    for i, x in enumerate((560, 700, 840)):
        pawn(x, FLOOR, 220, 'grey', 0.9, hdy=-4 * (t > tf))
    k, a = pop(t, tf)
    with at(1460, 300, k): star(1460, 300, 30, a)

def s12(t):
    tp = wt(12, 'problem'); tl = wt(12, 'leaving')
    party(t, a=1 - 0.5 * seg(t, tp, tp + 0.4), kind='white')
    notes(t, 1 - seg(t, tp, tp + 0.4))
    k, a = pop(t, S(12) + 0.1)
    with at(640, FLOOR, k): door(640, 150, 300, a, eo(seg(t, tl - 0.4, tl + 0.2)))
    pawn(640 - 160 + 160 * eio(seg(t, tl - 0.3, E(12))), FLOOR, 280, 'you', 1)

def s13(t):
    tl = wt(13, 'leaves'); te = wt(13, 'eventually')
    opening(t, 0)
    ring(600, FLOOR - 170, 200, t, tl)
    k, a = pop(t, te)
    with at(780, 270, k): star(780, 270, 34, a)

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
