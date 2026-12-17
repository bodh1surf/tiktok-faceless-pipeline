"""m15 "The guy who ran past his whole street" (our script; hook beat from @motivxmab 32.5K "Their opinions mean nothing").
YOU = the runner (glowing cyan); the laughing neighbours grey on a sofa."""
import math
from engine import *
from m01 import qmark, card, xmark, paper
from m02 import clockface
from m04 import bubble
from m08 import house
from m11 import sun, zzz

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

def road(t, speed=420, a=0.6):
    """dashes sliding left under the runner: he is moving."""
    for i in range(12):
        lx = 160 + ((i * 140 - t * speed) % 1680)
        line([(lx, FLOOR + 30), (lx + 60, FLOOR + 30)], BLUE_L, a, 4)

def runner(x, h=330, t=0.0, a=1.0):
    """YOU jogging: bob + lean + one arm pumping."""
    b = abs(math.sin(t * 9)); arm = 0.35 + 0.25 * math.sin(t * 9)
    pawn(x, FLOOR - 10 * b, h, 'you', a, hdx=8, arm=arm, arm_side=1)
    for i in range(3):   # speed lines behind him
        y = FLOOR - h * (0.3 + 0.15 * i)
        line([(x - h * 0.45 - 70, y), (x - h * 0.45 - 10, y)], CYAN_E, a * 0.6, 4, glow=True)

def sofa(x, a=1.0, w=520):
    c = P.c
    line([(x - w / 2, FLOOR), (x - w / 2, FLOOR - 170), (x + w / 2, FLOOR - 170), (x + w / 2, FLOOR)], GREY, a, 4,
         fill=((0.12, 0.12, 0.13), 1.0))
    line([(x - w / 2 - 30, FLOOR), (x - w / 2 - 30, FLOOR - 110), (x - w / 2 + 20, FLOOR - 110)], GREY, a, 6)
    line([(x + w / 2 + 30, FLOOR), (x + w / 2 + 30, FLOOR - 110), (x + w / 2 - 20, FLOOR - 110)], GREY, a, 6)

def couch_crowd(x, t, a=1.0, turn=0.0, h=230):
    sofa(x, a)
    for i, dx in enumerate((-160, 0, 160)):
        pawn(x + dx, FLOOR - 60, h, 'grey', a, hdx=turn * 12 + 3 * math.sin(t * 2 + i))

def takeaway(x, y, s=1.0, a=1.0):
    line([(x - 50 * s, y - 40 * s), (x + 50 * s, y - 40 * s), (x + 38 * s, y + 45 * s), (x - 38 * s, y + 45 * s)], WHITE, a, 3, close=True,
         fill=((0.15, 0.15, 0.15), 1.0))
    line([(x - 50 * s, y - 40 * s), (x - 20 * s, y - 70 * s), (x + 20 * s, y - 70 * s), (x + 50 * s, y - 40 * s)], WHITE, a, 3)
    line([(x - 15 * s, y - 70 * s), (x - 5 * s, y - 95 * s), (x + 5 * s, y - 95 * s), (x + 15 * s, y - 70 * s)], GREY, a, 3)

def street(t, lit=1.0, heads=0.0):
    for i, x in enumerate((900, 1150, 1400, 1650)):
        house(x, FLOOR, 1.0, 1, lit)
        if heads > 0:   # neighbours peeking from the door
            k, a = pop(t, heads + 0.1 * i)
            if a > 0: pawn(x, FLOOR, 90 * k, 'grey', a)

def opening(t, t0=0.0):
    road(t)
    runner(620, 340, t)
    for i, x in enumerate((1250, 1450, 1650)):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=-10)

def s0(t):
    opening(t)
    ring(620, FLOOR - 170, 200, t, 0.05)
    for i, x in enumerate((1250, 1450, 1650)):
        k, a = pop(t, 0.35 + 0.1 * i)
        u = seg(t, 1.2, 1.6)
        with at(x - 40, 290, 1.7 * k * (1 - 0.3 * u)): bubble(x - 40, 290, '...', a * (1 - 0.6 * u), 1, grey=True)

def s1(t):
    tr = wt(1, 'running'); tl = wt(1, 'laughed'); ts = wt(1, 'street')
    road(t)
    street(t, 0.4, heads=tl - 0.2)
    runner(lerp(300, 520, seg(t, S(1), E(1))), 300, t)
    k, a = pop(t, S(1) + 0.1)
    with at(680, 270, k): clockface(680, 270, 58, t * 3, a)
    text('6:00 AM', 680, 370, 34, BLUE_L, a, 0.08, glow=True)
    for i, x in enumerate((1150, 1650)):
        k2, a2 = pop(t, tl + 0.1 * i)
        with at(x, 270, 1.5 * k2): bubble(x, 270, 'HA', a2, 1, grey=True)

def s2(t):
    tq = wt(2, 'quit'); tw = wt(2, 'week')
    runner(560, 320, t); road(t)
    for i, x in enumerate((1250, 1450, 1650)):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=-10)
    k, a = pop(t, S(2) + 0.1)
    with at(1300, 330, 1.4 * k): bubble(1300, 330, 'WHO IS HE?', a, 1, grey=True)
    k2, a2 = pop(t, tq - 0.1)
    with at(1000, 260, k2):
        card(1000, 260, 280, 100, a2); text('7 DAYS', 1000, 260, 44, WHITE, a2, 0.1)

def calendar(x, y, label, a=1.0, s=1.0):
    if a <= 0.01: return
    with at(x, y, s):
        c = P.c; c.rectangle(x - 130, y - 90, 260, 180)
        if not P.glow: rgba((0.08, 0.08, 0.09), a); c.fill_preserve()
        rgba(WHITE, a); c.set_line_width(3); c.stroke()
        c.rectangle(x - 130, y - 90, 260, 44); rgba(BLUE, 0.8 * a); c.fill()
        for dx in (-70, 70): line([(x + dx, y - 105), (x + dx, y - 75)], WHITE, a, 5)
        text(label, x, y + 25, 40, WHITE, a, 0.08)

def s3(t):
    tw = wt(3, 'week'); tm = wt(3, 'month'); tg = wt(3, 'going')
    road(t, 600)
    runner(560, 330, t)
    u = seg(t, tm - 0.2, tm)
    calendar(1200, 390 - 200 * u, '1 WEEK', 1 - u, 1.2)
    calendar(1200, 390 + 200 * (1 - u), '1 MONTH', u, 1.2)
    ring(560, FLOOR - 170, 200, t, tg)

def s4(t):
    ts = wt(4, 'sofa'); tt = wt(4, 'takeaway'); tc = wt(4, 'complaints')
    couch_crowd(1100, t)
    k, a = pop(t, tt - 0.1)
    with at(1500, 560, k): takeaway(1500, 560, 1.0, a)
    k2, a2 = pop(t, tc - 0.1)
    with at(1100, 290, 1.4 * k2): bubble(1100, 290, 'UGH...', a2, 1, grey=True)
    pill('SAME SOFA', 1100, 275, t, ts - 0.05, 36, WHITE, out=tt - 0.1)
    runner(420, 280, t, 0.9)

def s5(t):
    tm = wt(5, 'mile')
    couch_crowd(900, t)
    k, a = pop(t, S(5) + 0.1)
    with at(1450, 330, k):
        card(1450, 330, 320, 140, a); text('0.0 MI', 1450, 330, 60, WHITE, a, 0.06)
    xmark(1450, 330, 170, 80, seg(t, tm - 0.1, tm + 0.25))

def s6(t):
    ty = wt(6, 'year'); tt = wt(6, 'ten'); tw = wt(6, 'wake')
    road(t, 700)
    sun(1550, 250, 60 * eo(seg(t, S(6), S(6) + 0.6)) + 1, seg(t, S(6), S(6) + 0.4), t)
    runner(520, 340, t)
    v = 10 * eo(seg(t, tt - 0.4, tt + 0.4))
    k, a = pop(t, S(6) + 0.1)
    with at(1000, 300, k):
        card(1000, 300, 340, 140, a); text(f'{v:.1f} MI', 1000, 300, 60, BLUE_L, a, 0.06, glow=True)
    for x in (1250, 1500):
        house(x, FLOOR, 1.0, seg(t, tw - 0.3, tw), 0)
        zzz(x + 40, 450, t, seg(t, tw - 0.1, tw + 0.2))

def s7(t):
    th = wt(7, 'how')
    runner(560, 330, t * 0.4)
    for i, x in enumerate((1150, 1380, 1610)):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=-14 * eo(seg(t, S(7), S(7) + 0.4)))
        k, a = pop(t, th - 0.2 + 0.1 * i)
        with at(x - 30, 330, k): qmark(x - 30, 330, 64, a)

def s8(t):
    tj = wt(8, 'judging'); ta = wt(8, 'anything')
    road(t)
    runner(520, 330, t)
    couch_crowd(1250, t)
    k, a = pop(t, ta - 0.15)
    with at(1250, 270, 1.4 * k): bubble(1250, 270, 'DOING: NOTHING', a, 1, grey=True)
    ring(520, FLOOR - 170, 200, t, tj)

def bill(x, y, a=1.0):
    paper(x, y, 160, 200, a)
    text('BILL', x, y - 60, 32, WHITE, a, 0.1)
    text('$', x + 40, y + 55, 40, BLUE_L, a, 0, glow=True)

def s9(t):
    tb = wt(9, 'bills'); tl = wt(9, 'life')
    pawn(520, FLOOR, 330, 'you', 1)
    for i, x in enumerate((1450, 1650)):
        pawn(x, FLOOR, 230, 'grey', 0.8)
    k, a = pop(t, tb - 0.2)
    with at(840, 340, 1.4 * k): bill(840, 340, a)
    k2, a2 = pop(t, tl - 0.2)
    with at(1150, 640, k2):
        house(1150, FLOOR, 1.2, a2, 1.0)

def pan(x, y, a=1.0):
    line([(x, y), (x - 110, y + 110)], GREY, a, 3); line([(x, y), (x + 110, y + 110)], GREY, a, 3)
    P.c.new_path(); P.c.arc(x, y + 110, 120, 0.15, math.pi - 0.15); rgba(WHITE, a); P.c.set_line_width(5); P.c.stroke()

def s10(t):
    tn = wt(10, 'nothing'); te = wt(10, 'everything')
    cx, cy = 900, 300
    tilt = 0.30 * eo(seg(t, te - 0.3, te + 0.3)) - 0.12 * (1 - seg(t, te - 0.3, te)) + 0.03 * math.sin(t * 3)
    dx, dy = 330 * math.cos(tilt), 330 * math.sin(tilt)
    line([(cx, FLOOR), (cx, cy)], WHITE, 1, 6); line([(cx - 80, FLOOR), (cx + 80, FLOOR)], WHITE, 1, 6)
    (lx, ly), (rx, ry) = (cx - dx, cy - dy), (cx + dx, cy + dy)
    line([(lx, ly), (rx, ry)], WHITE, 1, 6)
    pan(lx, ly); pan(rx, ry)
    k, a = pop(t, S(10) + 0.1)
    with at(lx, ly + 175, 1.2 * k): bubble(lx, ly + 175, 'OPINION', a, 1, grey=True)
    k2, a2 = pop(t, te - 0.25)
    with at(rx, ry + 170, k2): sun(rx, ry + 170, 40, a2, t)
    pawn(1580, FLOOR, 330, 'you', 1)
    ring(rx, ry + 170, 120, t, te)

def s11(t):
    tt = wt(11, 'talk'); tl = wt(11, 'lace'); tg = wt(11, 'go')
    road(t, 420 + 600 * seg(t, tg, tg + 0.4))
    x = lerp(620, 1300, eio(seg(t, tg, tg + 1.2)))
    runner(x, 340, t)
    for i, px in enumerate((1250, 1450, 1650)):
        pawn(px, FLOOR, 240, 'grey', 1 - 0.5 * seg(t, tg, tg + 0.6), hdx=-10)
        s = 1.3 * (1 - eo(seg(t, tt, tt + 0.6)))
        if s > 0.05:
            with at(px - 40, 320, s): bubble(px - 40, 320, '...', 1, 1, grey=True)
    ring(x, FLOOR - 170, 200, t, tg)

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
