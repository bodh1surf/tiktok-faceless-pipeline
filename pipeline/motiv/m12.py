"""m12 "The kid who sold sweets at school" (our script). YOU = the sweets kid (glowing cyan); other kids grey, teacher white."""
import math
from engine import *
from m01 import qmark, coin_stack, star, xmark, card, paper, door
from m03 import building, checkbox
from m04 import bubble, padlock, sparkle
from m05 import test
from m06 import box
from m07 import thought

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

def backpack(x, y, s, a=1.0, full=1.0, t=0.0):
    c = P.c; w, h = 120 * s, 140 * s
    rrect(x - w / 2, y - h / 2, w, h, 22 * s)
    if not P.glow: rgba(BLUE, 0.35 * a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
    line([(x - w / 2, y - h * 0.1), (x + w / 2, y - h * 0.1)], BLUE_L, a * 0.8, 2.5)
    if full > 0:
        for i in range(5):
            sx = x - 40 * s + i * 20 * s; sy = y - h / 2 - 10 * s - 8 * s * math.sin(t * 4 + i)
            c.new_path(); c.arc(sx, sy, 11 * s, 0, 2 * math.pi); rgba(WHITE if i % 2 else CYAN_E, a * full); c.fill()

def wallet(x, y, s, a=1.0):
    """near-white folded wallet with a card slot (reads as a wallet at phone size)."""
    c = P.c; w, h = 130 * s, 90 * s
    rrect(x - w / 2, y - h / 2, w, h, 12 * s)
    if not P.glow: rgba((0.22, 0.22, 0.22), a); c.fill_preserve()
    rgba(WHITE, a); c.set_line_width(4); c.stroke()
    line([(x - w / 2, y - h * 0.12), (x + w / 2, y - h * 0.12)], WHITE, a * 0.8, 3)          # fold
    rrect(x + w * 0.12, y - h * 0.05, w * 0.42, h * 0.32, 6 * s); rgba(WHITE, a); c.set_line_width(3); c.stroke()  # clasp
    c.new_path(); c.arc(x + w * 0.33, y + h * 0.11, 5 * s, 0, 2 * math.pi); rgba(WHITE, a); c.fill()

def tag(x, y, label, a=1.0, k=1.0, col=WHITE):
    with at(x, y, k):
        card(x, y, 130, 100, a); text(label, x, y, 54, col, a, 0, glow=col != WHITE)

def arrow_r(x0, x1, y, a=1.0):
    line([(x0, y), (x1, y)], BLUE_L, a, 6, glow=True)
    line([(x1 - 26, y - 20), (x1, y), (x1 - 26, y + 20)], BLUE_L, a, 6, glow=True)

def locker(x, a=1.0):
    c = P.c; c.rectangle(x - 70, FLOOR - 300, 140, 300)
    if not P.glow: rgba((0.06, 0.08, 0.1), a); c.fill_preserve()
    rgba(BLUE_L, a * 0.8); c.set_line_width(3); c.stroke()
    for i in range(3): line([(x - 40, FLOOR - 270 + i * 16), (x + 40, FLOOR - 270 + i * 16)], BLUE_L, a * 0.5, 2)

def shop(x, a=1.0, lit=1.0):
    c = P.c; c.rectangle(x - 130, FLOOR - 200, 260, 200)
    if not P.glow: rgba((0.04, 0.06, 0.08), a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
    line([(x - 150, FLOOR - 200), (x - 120, FLOOR - 250), (x + 120, FLOOR - 250), (x + 150, FLOOR - 200)], BLUE_L, a, 4, glow=True)
    c.rectangle(x - 90, FLOOR - 160, 100, 70); rgba(CYAN_E, 0.6 * a * lit); c.fill()
    text('SHOP', x, FLOOR - 225, 30, WHITE, a, 0.12)

def counter(x, y, val, a=1.0):
    text(f'£{int(val):,}', x, y, 52, BLUE_L, a, 0.04, glow=True)

def kids(xs, h=220, a=1.0, t=0.0, nod=0.0):
    for i, x in enumerate(xs): pawn(x, FLOOR, h, 'grey', a, hdy=nod * 8 * abs(math.sin(t * 5 + i)))

def opening(t, t0=0.0):
    pawn(600, FLOOR, 330, 'you', 1)
    backpack(800, 470, 1.0, 1, 1, t)
    pawn(1250, FLOOR, 260, 'grey', 1, arm=0.35, arm_side=1)
    wallet(1450, 470, 1.0, 1)

def s0(t):
    opening(t)
    ring(600, FLOOR - 170, 200, t, 0.05)
    k, a = pop(t, 0.4)
    if a > 0: coin_stack(980, FLOOR, int(1 + 5 * eo(seg(t, 0.4, 2.0))), a)
    xmark(1450, 470, 140, 100, seg(t, 1.2, 1.45))

def s1(t):
    tt = wt(1, 'trouble')
    pawn(1250, FLOOR, 300, 'white', 1, arm=0.8 + 0.2 * math.sin(t * 10), arm_side=-1)
    k, a = pop(t, tt - 0.1)
    if a > 0: text('!', 1400, 320, 70, BLUE_L, a, 0, glow=True)
    pawn(600, FLOOR, 320, 'you', 1)
    backpack(800, 470, 1.0, 1, 1, t)

def s2(t):
    to = wt(2, 'one'); tw = wt(2, 'two')
    k, a = pop(t, to - 0.1); tag(1000, 380, '£1', a, k)
    if t > tw - 0.3: arrow_r(1090, 1240, 380, seg(t, tw - 0.3, tw))
    k2, a2 = pop(t, tw - 0.05); tag(1350, 380, '£2', a2, k2, BLUE_L)
    ring(1350, 380, 90, t, tw)
    pawn(560, FLOOR, 320, 'you', 1)

def s3(t):
    tb = wt(3, 'break'); tq = wt(3, 'queue'); tl = wt(3, 'locker')
    k, a = pop(t, tl - 0.2, 0.3)
    with at(480, FLOOR, k): locker(480, a)
    pawn(680, FLOOR, 300, 'you', 1)
    backpack(860, 500, 0.7, 1, 0, t)
    for i in range(5):
        k2, a2 = pop(t, tq - 0.1 + 0.08 * i)
        if a2 > 0: pawn(1040 + i * 150, FLOOR, 210, 'grey', a2)
    for j in range(3):
        u = ((t - tb) * 1.2 + j / 3) % 1
        if t > tb: P.c.new_path(); P.c.arc(lerp(1040, 860, u), 440 - 90 * math.sin(math.pi * u), 14, 0, 2 * math.pi); rgba(CYAN_E, 0.9); P.c.fill()

def s4(t):
    tt = wt(4, 'teachers'); td = wt(4, 'detention'); tc = wt(4, 'confiscated')
    pawn(600, FLOOR, 320, 'you', 1)
    u = eio(seg(t, tc - 0.2, tc + 0.5))
    pawn(1150, FLOOR, 320, 'white', seg(t, tt - 0.2, tt + 0.1), arm=0.6 * u, arm_side=-1)
    backpack(lerp(800, 1000, u), 470, 1.0, 1, 1 - u, t)
    xmark(lerp(800, 1000, u), 470, 130, 150, seg(t, tc + 0.3, tc + 0.6))
    pill('DETENTION', 1500, 300, t, td - 0.05, 34, WHITE)

def s5(t):
    tg = wt(5, 'grades'); tf = wt(5, 'fine')
    kids((1050, 1250, 1450, 1650), t=t, nod=seg(t, S(5), tg))
    k, a = pop(t, tg - 0.1)
    if a > 0: test(800, 380, 'A', a, -0.05, k)
    pawn(560, FLOOR, 240, 'you', 1)
    ring(1350, FLOOR - 120, 260, t, tf)

def s6(t):
    tl = wt(6, 'lesson'); tt = wt(6, 'told'); tw = wt(6, 'waves')
    for r in range(2):
        for i in range(6):
            pawn(560 + i * 170, FLOOR - 120 + r * 120, 160, 'grey' if r == 0 else 'dim', seg(t, S(6) + 0.05 * i, S(6) + 0.3 + 0.05 * i))
    pill("DO AS YOU'RE TOLD", 980, 300, t, tt - 0.05, 32, WHITE)

def s7(t):
    td = wt(7, 'different')
    pawn(700, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(7) + 0.1)
    with at(1200, 360, k):
        card(1200, 360, 340, 170, a)
        if a > 0:
            P.c.new_path(); P.c.arc(1100, 360, 34, 0, 2 * math.pi); rgba(CYAN_E, a); P.c.fill()
            arrow_r(1160, 1300, 360, a)
    ring(700, FLOOR - 170, 200, t, td)

def s8(t):
    tp = wt(8, 'pay'); tw = wt(8, 'want'); tb = wt(8, 'brings')
    kids((1250, 1400, 1550, 1700), 200)
    k, a = pop(t, tw - 0.1)
    with at(1000, 450, k): box(1000, 450, 110, a)
    for j in range(3):
        u = ((t - tp) * 1.2 + j / 3) % 1
        if t > tp: P.c.new_path(); P.c.arc(lerp(1250, 790, u), 470 - 90 * math.sin(math.pi * u), 14, 0, 2 * math.pi); rgba(CYAN_E, 0.9); P.c.fill()
    pawn(600, FLOOR, 320, 'you', 1)
    ring(1000, 450, 90, t, tb)

def s9(t):
    ta = wt(9, 'answers'); tl = wt(9, 'life'); tp = wt(9, 'problems')
    k, a = pop(t, S(9) + 0.05)
    if a > 0: test(560, 360, 'A', a, -0.04, k)
    k2, a2 = pop(t, tl - 0.1)
    if a2 > 0:
        padlock(1300, 380, 1.4, 1 - seg(t, tp, tp + 0.3), a2)
        if t > tp: coin_stack(1480, FLOOR - 120, int(1 + 4 * eo(seg(t, tp, tp + 0.5))), a2)
    text('GRADES', 560, 560, 34, WHITE, a, 0.1)
    text('PAY', 1300, 560, 34, BLUE_L, a2, 0.1, glow=True)

def s10(t):
    tp = wt(10, 'permission')
    k, a = pop(t, S(10) + 0.05)
    with at(1150, FLOOR, k): door(1150, 150, 300, a)
    pill('PERMISSION?', 1150, 280, t, tp - 0.1, 32, WHITE)
    pawn(880, FLOOR, 260, 'grey', 1, hdy=-3 * math.sin(t * 2))
    pawn(500, FLOOR, 300, 'you', 1)

def s11(t):
    tw = wt(11, 'waited'); tn = wt(11, 'no'); ts = wt(11, 'selling')
    door(1150, 150, 300, 1)
    pawn(880, FLOOR, 260, 'grey', 0.8)
    u = eio(seg(t, tw, ts + 0.4))
    x = lerp(500, 1550, u)
    pawn(x, FLOOR, 280, 'you', 1)
    box(x + 120, 470, 70, 1)
    k, a = pop(t, tn - 0.1)
    bubble(1150, 250, 'NO', a * (1 - seg(t, ts, ts + 0.3)), k, grey=True)

def s12(t):
    tg = wt(12, 'grades'); tb = wt(12, 'business')
    for i, x in enumerate((480, 640, 800)):
        pawn(x, FLOOR, 200, 'grey', 1)
        k, a = pop(t, tg - 0.1 + 0.1 * i)
        if a > 0: text('A+', x, FLOOR - 250, 40, WHITE, a, 0)
    k, a = pop(t, tb - 0.3, 0.35)
    with at(1350, FLOOR, k): shop(1350, a, seg(t, tb, tb + 0.3))
    pawn(1120, FLOOR, 280, 'you', 1)
    ring(1350, FLOOR - 120, 200, t, tb)

def s13(t):
    tl = wt(13, 'laugh'); tn = wt(13, 'notes')
    opening(t)
    ring(600, FLOOR - 170, 200, t, tl)
    k, a = pop(t, tn - 0.1)
    with at(1450, 330, k): paper(1450, 330, 110, 140, a)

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
