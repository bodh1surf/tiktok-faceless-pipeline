"""m20 "The smartest kid you know is probably broke" (our script; flip of @motivxmab 480K beat). YOU = the smart kid (cyan)."""
from mkit import *

def startline(x, a=1.0, lab='START'):
    line([(x, FLOOR), (x, FLOOR - 260)], WHITE, a, 5); text(lab, x, FLOOR - 290, 30, WHITE, a, 0.12)

def flag(x, a=1.0):
    line([(x, FLOOR), (x, FLOOR - 300)], WHITE, a, 5)
    for r in range(3):
        for c in range(4):
            if (r + c) % 2 == 0: P.c.rectangle(x + c * 30, FLOOR - 300 + r * 30, 30, 30); rgba(WHITE, a); P.c.fill()
    text('FINISH', x + 60, FLOOR - 330, 30, BLUE_L, a, 0.12, glow=True)

def stall(x, u, a=1.0, broken=0.0):
    if u <= 0: return
    h = 200 * eo(u)
    line([(x - 110, FLOOR), (x - 110, FLOOR - h), (x + 110, FLOOR - h), (x + 110, FLOOR)], WHITE, a * (1 - 0.6 * broken), 3, fill=((0.06, 0.08, 0.1), 1.0))
    if u > 0.6:
        for i in range(4):
            line([(x - 110 + 55 * i, FLOOR - h), (x - 82 + 55 * i, FLOOR - h - 40), (x - 55 + 55 * i, FLOOR - h)], BLUE_L, a * (1 - broken), 3)

def s0(t):
    pawn(560, FLOOR, 370, 'you', 1)
    stamp('A+', 800, 330, t, -0.5, BLUE_L, 48)
    k, a = pop(t, -0.3)
    g = 1.4 + 0.5 * eo(seg(t, 0.4, 0.65))
    with at(1250, 400, g * k): wallet(1250, 400, 1.0, a)
    text('EMPTY', 1250, 550, 40, WHITE, a, 0.12)
    ring(560, FLOOR - 185, 210, t, 1.2)

def s1(t):
    pawn(440, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(1))
    with at(1050, 380, k):
        card(1050, 380, 420, 300, a); text('REPORT', 1050, 270, 30, WHITE, a, 0.15)
    for i in range(3):
        stamp('A', 910 + 140 * i, 400, t, S(1) + 0.35 + 0.3 * i, BLUE_L, 52)
    pill("TEACHER'S PET", 1050, 560, t, wt(1, 'favourite') - 0.1, 28, WHITE)

def s2(t):
    ts = wt(2, 'sure')
    startline(820)
    pawn(600, FLOOR, 330, 'you', 1, hdx=6 * math.sin(t * 2))
    k, a = pop(t, ts - 0.2)
    with at(1150, 380, 1.5 * k): hourglass(1150, 380, a)
    pill('WAITING', 1150, 520, t, ts, 30, WHITE)

def s3(t):
    pawn(400, FLOOR, 330, 'you', 1, hdx=6 * math.sin(t * 2))
    startline(580)
    with at(1450, 440, 1.2): hourglass(1450, 440, 1)
    pill('WAITING', 1450, 570, t, -9, 30, WHITE)
    labs = ['IDEA PERFECT', 'TIMING RIGHT', 'NOBODY LAUGHS']
    for i in range(3):
        t0 = wt(3, 'sure', i) - 0.1; k, a = pop(t, t0); y = 290 + 110 * i
        with at(760, y, k):
            line([(730, y - 32), (790, y - 32), (790, y + 32), (730, y + 32)], WHITE, a, 4, close=True)
            text(labs[i], 830, y, 36, WHITE, a, 0.1, anchor='l')
            qmark(760, y, 44, a * (0.6 + 0.4 * math.sin(t * 5 + i)))

def s4(t):
    tb = wt(4, 'business')
    pawn(480, FLOOR, 300, 'you', 0.8)
    pawn(1000, FLOOR, 260, 'grey', 1)
    stall(1300, seg(t, tb - 0.2, tb + 0.4))
    pill('AGE 16', 1000, 300, t, wt(4, 'sixteen') - 0.1, 30, WHITE)
    stamp('F', 760, 330, t, wt(4, 'maths') - 0.1, WHITE, 52)

def s5(t):
    tf = wt(5, 'flopped'); ta = wt(5, 'another')
    pawn(900, FLOOR, 260, 'grey', 1, hdy=-6 * abs(math.sin(t * 9)) * seg(t, ta, ta + 0.3))
    u = 1 - seg(t, tf, tf + 0.3)
    stall(560, max(u, 0.01) if t < tf + 0.3 else 0, 1, seg(t, tf, tf + 0.2))
    if t > tf + 0.2: line([(450, FLOOR - 8), (680, FLOOR - 8)], GREY, 0.8, 10)
    xmark(560, FLOOR - 140, 50, 50, seg(t, tf, tf + 0.3))
    stall(1300, seg(t, ta - 0.1, ta + 0.5))
    for i, x in enumerate((1550, 1680)):
        k, a = pop(t, wt(5, 'laughed') + 0.1 * i)
        bubble(x, 300, 'HA', a, k, grey=True)

def s6(t):
    tr = wt(6, 'right')
    pawn(460, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(6) + 0.1)
    with at(950, 330, k):
        card(950, 330, 200, 160, a); line([(905, 335), (940, 370), (1000, 295)], BLUE_L, a, 7, glow=True)
    coin_stack(950, FLOOR, int(4 * seg(t, tr, tr + 0.5)), 1)
    k2, a2 = pop(t, tr - 0.1)
    with at(1350, 330, k2):
        card(1350, 330, 200, 160, a2); xmark(1350, 330, 40, 40, a2)
    text('0', 1350, 520, 50, GREY, a2, 0.1)

def s7(t):
    tt = wt(7, 'trying')
    pawn(1000, FLOOR, 300, 'grey', 1)
    n = int(2 + 10 * seg(t, S(7), E(7)))
    coin_stack(1300, FLOOR, n, 1)
    for i in range(3):
        k, a = pop(t, S(7) + 0.4 * i)
        with at(700, 280 + 110 * i, k): card(700, 280 + 110 * i, 220, 80, a); text('TRY', 700, 280 + 110 * i, 32, BLUE_L, a, 0.12)
    ring(1300, FLOOR - 140, 150, t, tt)

def s8(t):
    tp = wt(8, 'planning')
    pawn(560, FLOOR, 330, 'you', 0.9)
    for i in range(int(1 + 7 * seg(t, S(8), E(8)))):
        paper(900 + 6 * (i % 2), FLOOR - 40 - 28 * i, 180, 50, 1)
    pill('PLAN v' + str(int(1 + 8 * seg(t, S(8), E(8)))), 900, 260, t, tp - 0.2, 30, WHITE)
    calendar(1350, 360, '10 YRS', pop(t, S(8))[1])

def s9(t):
    th = wt(9, 'hiring')
    pawn(700, FLOOR, 330, 'grey', 1)
    pill('HIRING', 700, 250, t, th - 0.1, 40, BLUE_L, glow=True)
    for i, x in enumerate((1050, 1230, 1410, 1590)):
        xx = lerp(x + 250, x, eo(seg(t, th + 0.1 * i, th + 0.5 + 0.1 * i)))
        pawn(xx, FLOOR, 220, 'dim' if i else 'you', 0.9 if i else 0.75)

def s10(t):
    tf = wt(10, 'finish')
    startline(700); flag(1350, pop(t, tf - 0.2)[1])
    pawn(560, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(10))
    if a > 0: line([(760, FLOOR - 130), (1300, FLOOR - 130)], GREY, a * 0.6, 3)
    text('?', 1030, FLOOR - 190, 80, WHITE, a * (0.6 + 0.4 * math.sin(t * 4)), 0.1)

def s11(t):
    ts = wt(11, 'start'); tr = wt(11, 'ready')
    startline(820, 1 - 0.5 * seg(t, ts, ts + 0.5))
    x = lerp(600, 1060, eo(seg(t, ts - 0.2, ts + 0.6)))
    pawn(x, FLOOR - 8 * abs(math.sin(t * 7)) * (seg(t, ts - 0.2, ts + 0.6) < 1) * (t > ts - 0.2), 360, 'you', 1)
    ring(1060, FLOOR - 180, 210, t, tr)
    flag(1500, 0.5)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
