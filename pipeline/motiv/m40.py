"""m40 "Be boring for five years". YOU cyan."""
from mkit import *

def tick(x, y, s, a=1.0, col=BLUE_L):
    line([(x - s, y), (x - s * .3, y + s * .7), (x + s, y - s * .7)], col, a, 8)

def desk(x, a=1.0):
    line([(x - 200, FLOOR - 120), (x + 200, FLOOR - 120), (x + 200, FLOOR - 100), (x - 200, FLOOR - 100)], WHITE, a, 5, close=True, fill=((0.08, 0.1, 0.14), 1.0))
    line([(x - 170, FLOOR - 100), (x - 170, FLOOR)], WHITE, a, 5); line([(x + 170, FLOOR - 100), (x + 170, FLOOR)], WHITE, a, 5)

def cal(x, y, lab, a=1.0, s=1.0):
    with at(x, y, s):
        card(x, y, 150, 170, a); text(lab, x, y + 6, 40, WHITE, a, 0.1)

def s0(t):
    pawn(560, FLOOR - 120, 300, 'you', 1)
    desk(560)
    for i in range(3): pawn(1200 + 170 * i, FLOOR, 230, 'grey', 0.7)
    line([(1050, 330), (1700, 330), (1700, FLOOR), (1050, FLOOR)], GREY, 0.5, 4, close=True)
    k, a = pop(t, 0.4)
    with at(1000, 330, 1.3 * k): pass
    u = seg(t, 0.4, 0.8)
    cal(880, 400, '5 YEARS' if u > 0.5 else '1', a, 1.0 + 0.1 * math.sin(u * 3.14))
    ring(880, 400, 150, t, 1.2)

def s1(t):
    tt = wt(1, 'trips'); tc = wt(1, 'car'); tn = wt(1, 'nights')
    for i, x in enumerate((700, 1100, 1500)):
        pawn(x, FLOOR, 250, 'grey', 0.9)
    for x, w, lab in ((700, tt, 'TRIPS'), (1100, tc, 'CAR'), (1500, tn, 'NIGHTS OUT')):
        k, a = pop(t, w - 0.1)
        with at(x, 280, k): pill(lab, x, 280, t, w - 0.1, 30, WHITE)

def s2(t):
    tf = wt(2, 'fine')
    pawn(560, FLOOR, 300, 'you', 1)
    u = seg(t, S(2), S(2) + 1.0)
    for i in range(14):
        a = 1 - u; ang = i * 0.45
        r = 40 + 330 * u
        x = 1250 + r * math.cos(ang); y = 380 + r * 0.7 * math.sin(ang)
        line([(x, y), (x + 14, y + 8)], [WHITE, BLUE_L, GREY][i % 3], a, 8)
    stamp("THAT'S FINE", 1250, 300, t, tf - 0.2, BLUE_L, 44)

def s3(t):
    tb = wt(3, 'real')
    pawn(520, FLOOR, 300, 'you', 1)
    u = eo(seg(t, tb - 0.2, tb + 0.8))
    line([(1000, FLOOR), (1000, FLOOR - 220 * u), (1200, FLOOR - 220 * u), (1200, FLOOR)], WHITE, 1, 6, close=True, fill=((0.08, 0.14, 0.2), 1.0))
    line([(1250, FLOOR), (1250, FLOOR - 400 * u), (1330, FLOOR - 400 * u - 40), (1450, FLOOR - 400 * u)], BLUE_L, 1, 5)
    line([(1250, FLOOR - 400 * u), (1450, FLOOR - 400 * u)], BLUE_L, 1, 6)
    text('BUILT', 1100, FLOOR - 120, 34, WHITE, u, 0.12)

def s4(t):
    tr = wt(4, 'routine'); ta = wt(4, 'alarm')
    pawn(400, FLOOR, 280, 'you', 1)
    n = 1 + int(5 * seg(t, S(4), E(4) - 0.5))
    for i in range(6):
        k, a = pop(t, S(4) + 0.3 * i)
        with at(760 + 160 * i, 420, k): card(760 + 160 * i, 420, 130, 150, a); text('6:00', 760 + 160 * i, 420, 30, BLUE_L if i < n else GREY, a, 0.1)
    pill('SAME ALARM', 1100, 280, t, ta - 0.1, 30, WHITE)

def s5(t):
    th = wt(5, 'highlights'); tr = wt(5, 'repeated')
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, tr - 0.1)
    with at(520, 250, 1.0): pill('SAME HABITS', 520, 250 + 120, t, tr - 0.1, 28, BLUE_L, glow=True)
    for i, x in enumerate((1000, 1250, 1500)):
        k, a = pop(t, th - 0.1 + 0.2 * i)
        with at(x, 400, k): card(x, 400, 170, 290, a); text('PARTY', x, 400, 28, GREY, a, 0.1)
    pill('HIGHLIGHTS', 1250, 580, t, th, 28, GREY)

def s6(t):
    tf = wt(6, 'fortieth'); tc = wt(6, 'claps')
    pawn(560, FLOOR, 320, 'you', 1)
    n = int(40 * eo(seg(t, S(6), tf + 0.6)))
    text(f'DAY {n}', 1250, 400, 100, WHITE, 1, 0.1, glow=n >= 40)
    for i, x in enumerate((1050, 1250, 1450)):
        k, a = pop(t, tc - 0.1)
        text('...', x, 520, 44, GREY, a, 0.1)
    pill('NO ONE CLAPS', 1250, 560, t, tc, 28, GREY)

def s7(t):
    tq = wt(7, 'quit'); tp = wt(7, 'pays')
    pawn(400, FLOOR, 300, 'you', 1)
    line([(700, FLOOR - 10), (1700, FLOOR - 10)], WHITE, 0.6, 4)
    for i, x in enumerate((850, 1050, 1250)):
        u = seg(t, tq + 0.3 * i, tq + 0.3 * i + 0.8)
        pawn(x + 120 * u, FLOOR + 140 * u * 0 - 0, 230, 'grey', 1 - u * 0.8, hdx=0)
    k, a = pop(t, tp - 0.3)
    with at(1620, 480, 1.3 * k): coin_stack(1620, 520, 4, a)

def s8(t):
    tp = wt(8, 'price')
    pawn(480, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(8))
    with at(1150, 470, 1.4 * k):
        line([(1070, 560), (1230, 560), (1210, 440), (1090, 440)], WHITE, a, 6, close=True)
        line([(1080, 440), (1140, 340), (1160, 340), (1220, 440)], WHITE, a, 6)
    stamp('BORING', 1500, 330, t, tp - 0.3, BLUE_L, 54)

def s9(t):
    tb = wt(9, 'buy')
    pawn(480, FLOOR, 300, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(9) + 0.25 * i)
        with at(800 + 90 * i, 400 + 20 * i, k): coin_stack(800 + 90 * i, 430 + 20 * i, 1, a)
    door2(1400, 'EXCITING LIFE', 1.0, lit=seg(t, tb, tb + 1.0))

def s10(t):
    tp = wt(10, 'daily')
    pawn(480, FLOOR, 300, 'you', 1)
    pill('ONE THING', 900, 300, t, S(10) + 0.1, 34, WHITE)
    for i in range(7):
        k, a = pop(t, tp + 0.15 * i)
        with at(880 + 105 * i, 460, k): card(880 + 105 * i, 460, 85, 85, a); tick(880 + 105 * i, 462, 22, a)

def s11(t):
    tf = wt(11, 'lucky'); ty = wt(11, 'friends')
    pawn(800, FLOOR - 160, 320, 'you', 1)
    line([(640, FLOOR), (960, FLOOR), (960, FLOOR - 160), (640, FLOOR - 160)], WHITE, 0.8, 5, close=True, fill=((0.08, 0.1, 0.14), 1.0))
    for i, x in enumerate((1300, 1500, 1700)):
        k, a = pop(t, ty - 0.1 + 0.15 * i)
        pawn(x, FLOOR, 230, 'grey', a * 0.9, hdx=-20)
        with at(x, 340, k): bubble(x - 20, 330, '?', a, k, grey=True)
    ring(800, FLOOR - 300, 200, t, tf)

def s12(t):
    tb = wt(12, 'boring')
    pawn(560, FLOOR - 120, 300, 'you', 1)
    desk(560)
    for i in range(5): tick(1000 + 130 * i, 400, 26, pop(t, S(12) + 0.15 * i)[1])
    cal(1000, 540, '5 YEARS', 1.0)
    ring(560, FLOOR - 280, 180, t, tb)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
register(SCENES)
