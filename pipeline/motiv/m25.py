"""m25 "The kid who got told no fifty times" (our script). YOU cyan; others grey."""
from mkit import *

def nos(t, t0, t1, n_to):
    return int(n_to * eo(seg(t, t0, t1)))

def stair(x0, n, a=1.0, w=110, h=26):
    for i in range(n):
        x = x0 + w * i; y = FLOOR - h * (i + 1)
        line([(x, FLOOR), (x, y), (x + w, y), (x + w, FLOOR)], BLUE_L, a, 3, fill=((0.06, 0.1, 0.16), 1.0))
        text('NO', x + w / 2, y + 14, 16, GREY, a, 0.1)

def s0(t):
    tw = wt(0, 'win')
    pawn(560, FLOOR, 370, 'you', 1)
    n = 12 + int(38 * eo(seg(t, 0.0, tw)))
    counter(1150, 360, f'NO x{n}', 'REJECTIONS', 1)
    stamp('NO', 1500, 520, t, -0.2, WHITE, 40)
    stamp('NO', 850, 240 + 30, t, 0.4, WHITE, 36)
    ring(560, FLOOR - 185, 210, t, 1.2)

def s1(t):
    tt = wt(1, 'team'); tg = wt(1, 'girl'); tj = wt(1, 'job')
    pawn(420, FLOOR, 320, 'you', 1)
    for i, x in enumerate((780, 860, 940)): pawn(x, FLOOR, 200, 'grey', pop(t, tt - 0.3)[1])
    pawn(1200, FLOOR, 230, 'white', pop(t, tg - 0.3)[1], hdx=-10)
    k, a = pop(t, tj - 0.3)
    with at(1550, 470, k): briefcase(1550, 470, a)
    for t0, x in ((tt, 860), (tg, 1200), (tj, 1550)): stamp('NO', x, 300, t, t0 + 0.05, BLUE_L, 40)

def s2(t):
    tq = wt(2, 'quit'); th = wt(2, 'honestly')
    pawn(560, FLOOR, 340, 'you', 1 - 0.5 * seg(t, th, th + 0.5))
    for i, x in enumerate((1050, 1250, 1450)):
        pawn(x, FLOOR, 230, 'grey', 1, hdx=-12 if i else 12)
        k, a = pop(t, S(2) + 0.15 * i)
        bubble(x - 10, 330, 'QUIT', a, k, grey=True)
    pill('...', 560, 230, t, th, 34, GREY)

def s3(t):
    ts = wt(3, 'saw')
    spotlight(760, seg(t, S(3), ts))
    pawn(760, FLOOR, 360, 'you', 0.5 + 0.5 * seg(t, S(3), ts + 0.2))
    for i, x in enumerate((1250, 1450, 1650)): pawn(x, FLOOR, 220, 'grey', 0.6, hdx=12)

def s4(t):
    tl = wt(4, 'less')
    pawn(480, FLOOR, 340, 'you', 1)
    n = 1 + int(5 * seg(t, S(4), tl))
    for i in range(6):
        h = 300 - 45 * i
        a = 1.0 if i < n else 0.15
        line([(800 + 140 * i, FLOOR), (800 + 140 * i, FLOOR - h), (880 + 140 * i, FLOOR - h), (880 + 140 * i, FLOOR)], BLUE_L, a, 3, fill=((0.2, 0.05, 0.08), 1.0))
    text('PAIN', 1150, 280, 36, WHITE, 1, 0.15)

def s5(t):
    tf = wt(5, 'flinching'); tt = wt(5, 'twenty')
    pawn(760, FLOOR, 360, 'you', 1)
    counter(1450, 300, 'NO 20', '', pop(t, tt - 0.2)[1])
    for i in range(4):
        t0 = S(5) + 0.4 * i
        if t < t0: continue
        q = seg(t, t0, t0 + 0.7)
        x = lerp(1500, 1010, min(q * 2, 1)) - (q > 0.5) * 300 * (q - 0.5) * 2
        y = 420 - 60 * i % 120 - (q > 0.5) * 200 * (q - 0.5)
        if q < 1: stamp('NO', x, y, t, t0, WHITE, 30)
    pill('NOT FLINCHING', 1100, 560, t, tf - 0.1, 30, BLUE_L, glow=True)

def s6(t):
    tfb = wt(6, 'feedback'); tf = wt(6, 'forty')
    pawn(480, FLOOR, 340, 'you', 1, arm=0.5 + 0.3 * math.sin(t * 9) * (t > tfb), arm_side=1)
    k, a = pop(t, tfb - 0.3)
    with at(800, 380, 1.5 * k): paper(800, 380, 160, 200, a)
    counter(1300, 330, 'NO 40', '', pop(t, tf - 0.2)[1])
    pill('FEEDBACK', 1300, 480, t, tfb, 30, WHITE)

def s7(t):
    tg = wt(7, 'good'); tf = wt(7, 'fifty')
    pawn(480, FLOOR, 350, 'you', 1)
    counter(950, 300, 'NO 50', '', pop(t, tf - 0.2)[1])
    u = eo(seg(t, S(7), tg + 0.3))
    line([(800, 470), (1600, 470), (1600, 520), (800, 520)], WHITE, 1, 3, close=True)
    P.c.rectangle(803, 473, 794 * u, 44); rgba(CYAN_E, 0.8); P.c.fill()
    text('SKILL', 1200, 570, 32, WHITE, 1, 0.15)

def s8(t):
    ty = wt(8, 'yes'); ta = wt(8, 'another')
    pawn(500, FLOOR, 360, 'you', 1, arm=seg(t, ty, ty + 0.3), arm_side=1)
    k, a = pop(t, ty - 0.15)
    with at(950, 360, 1.3 * k): card(950, 360, 260, 140, a); text('YES', 950, 360, 70, BLUE_L, a, 0.1, glow=True)
    k2, a2 = pop(t, ta - 0.15)
    with at(1350, 380, k2): card(1350, 380, 220, 120, a2); text('YES', 1350, 380, 56, BLUE_L, a2, 0.1, glow=True)
    ring(950, 360, 160, t, ty)

def s9(t):
    ta = wt(9, 'asked')
    pawn(480, FLOOR, 340, 'you', 1)
    for i, x in enumerate((950, 1150, 1350, 1550)):
        pawn(x, FLOOR, 180, 'grey', 0.8)
        line([(x - 70, FLOOR - 70), (x + 70, FLOOR - 70)], GREY, 0.6, 4)
    text('0 NO  ·  0 YES', 1250, 320, 40, GREY, pop(t, ta - 0.2)[1], 0.1)

def s10(t):
    tt = wt(10, 'training')
    pawn(420, FLOOR, 330, 'you', 1)
    n = int(6 * eo(seg(t, tt - 0.5, tt + 0.3)))
    if n < 1:
        for i in range(6): stamp('NO', 800 + 140 * i, 360 + 40 * (i % 2), t, S(10) - 0.45 + 0.05 * i, WHITE, 30)
    counter(1150, 540, 'NO x50', 'REJECTIONS', pop(t, S(10) - 0.3)[1])
    stair(720, n, 1)

def s11(t):
    tc = wt(11, 'collect'); ty = wt(11, 'yes'); ts = wt(11, 'somewhere')
    stair(720, 6, 1)
    u = eio(seg(t, S(11), ts))
    i = u * 6; x = lerp(500, 720 + 110 * 5.5, u); y = FLOOR - 26 * min(6, max(0, i))
    pawn(x, y, 230, 'you', 1)
    k, a = pop(t, ty - 0.1)
    with at(1640, 350, k): card(1640, 350, 200, 100, a); text('YES', 1640, 350, 50, BLUE_L, a, 0.1, glow=True)
    ring(1640, 350, 115, t, ts)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
