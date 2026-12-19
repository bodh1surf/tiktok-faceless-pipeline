"""m29 "The janitor who died with eight million" (Ronald Read; Scriptwriter script). YOU cyan = Read; others grey."""
from mkit import *
from m26 import coin, moneybag

def mop(x, a=1.0, sw=0.0):
    """mop leaning at x; sw = sweep angle offset."""
    with at(x, FLOOR, 1, 0.25 + sw):
        line([(x, FLOOR - 320), (x, FLOOR - 20)], WHITE, a, 6)
        line([(x - 50, FLOOR - 20), (x + 50, FLOOR - 20)], WHITE, a, 8)
        for i in range(6): line([(x - 45 + 18 * i, FLOOR - 20), (x - 50 + 18 * i, FLOOR)], GREY, a, 3)

def bucket(x, a=1.0):
    line([(x - 50, FLOOR - 90), (x + 50, FLOOR - 90), (x + 40, FLOOR), (x - 40, FLOOR)], WHITE, a, 4, close=True, fill=((0.08, 0.09, 0.10), 1.0))
    P.c.new_path(); P.c.arc(x, FLOOR - 90, 50, math.pi, 2 * math.pi); rgba(GREY, a); P.c.set_line_width(3); P.c.stroke()

def pump(x, a=1.0):
    line([(x - 60, FLOOR), (x - 60, FLOOR - 260), (x + 60, FLOOR - 260), (x + 60, FLOOR)], WHITE, a, 4, fill=((0.08, 0.09, 0.10), 1.0))
    P.c.rectangle(x - 40, FLOOR - 235, 80, 60); rgba(BLUE_L, a); P.c.set_line_width(3); P.c.stroke()
    text('GAS', x, FLOOR - 205, 26, BLUE_L, a, 0.1)
    line([(x + 60, FLOOR - 160), (x + 100, FLOOR - 160), (x + 100, FLOOR - 60)], WHITE, a, 5)

def oldcar(x, a=1.0, t=0.0):
    y = FLOOR - 45
    line([(x - 150, y + 15), (x - 150, y - 30), (x - 90, y - 30), (x - 55, y - 85), (x + 60, y - 85), (x + 95, y - 30), (x + 150, y - 30), (x + 150, y + 15)],
         WHITE, a, 4, close=True, fill=((0.08, 0.09, 0.10), 1.0))
    for dx in (-85, 85):
        P.c.new_path(); P.c.arc(x + dx, y + 20, 26, 0, 2 * math.pi); rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
    line([(x + 20, y - 80), (x + 45, y - 35)], GREY, a, 2)   # crack in the window
    for i in range(3):   # puffs of old exhaust
        u = (t * 0.8 + i / 3) % 1
        P.c.new_path(); P.c.arc(x - 170 - 60 * u, y + 5 - 20 * u, 10 + 14 * u, 0, 2 * math.pi); rgba(GREY, a * (1 - u) * 0.7); P.c.set_line_width(2); P.c.stroke()

def safetypin(x, y, a=1.0, s=1.0):
    with at(x, y, s, -0.5):
        line([(x - 70, y + 10), (x + 60, y + 10)], WHITE, a, 4)
        line([(x - 70, y - 10), (x + 50, y - 10)], WHITE, a, 4)
        P.c.new_path(); P.c.arc(x - 70, y, 10, math.pi / 2, 3 * math.pi / 2); rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
        line([(x + 45, y - 22), (x + 75, y - 22), (x + 75, y + 18), (x + 45, y + 18)], BLUE_L, a, 4, close=True)

def cert(x, y, a=1.0, rot=0.0, label='SHARE'):
    with at(x, y, 1, rot):
        line([(x - 80, y - 50), (x + 80, y - 50), (x + 80, y + 50), (x - 80, y + 50)], WHITE, a, 3, close=True, fill=((0.06, 0.07, 0.08), 1.0))
        line([(x - 70, y - 40), (x + 70, y - 40), (x + 70, y + 40), (x - 70, y + 40)], BLUE_L, a * 0.6, 2, close=True)
        text(label, x, y - 8, 22, WHITE, a, 0.12)
        P.c.new_path(); P.c.arc(x + 45, y + 22, 10, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.fill()

def folder(x, y, n, a=1.0):
    for i in range(min(n, 8)): cert(x + 4 * i, y - 14 * i, a, 0)
    line([(x - 100, y + 60), (x + 130, y + 60)], WHITE, a, 4)

def building(x, w, h, label, a=1.0, lit=0.0, icon=None):
    line([(x - w / 2, FLOOR), (x - w / 2, FLOOR - h), (x + w / 2, FLOOR - h), (x + w / 2, FLOOR)], WHITE, a * 0.8, 3,
         fill=((0.05 + 0.15 * lit, 0.07 + 0.25 * lit, 0.09 + 0.3 * lit), 1.0))
    for i in range(3):
        P.c.rectangle(x - w / 2 + 25 + i * (w - 50) / 3, FLOOR - h + 100, (w - 50) / 3 - 20, 50)
        rgba(CYAN_E if lit > 0.5 else GREY, a * (0.4 + 0.5 * lit)); P.c.set_line_width(2); P.c.stroke()
    text(label, x, FLOOR - 50, 26, BLUE_L if lit > 0.5 else WHITE, a, 0.1)
    if icon == 'cross':
        line([(x - 30, FLOOR - h - 50), (x + 30, FLOOR - h - 50)], CYAN_E, a, 14, glow=lit > 0.5)
        line([(x, FLOOR - h - 80), (x, FLOOR - h - 20)], CYAN_E, a, 14, glow=lit > 0.5)
    elif icon == 'book':
        from m18 import openbook
        openbook(x, FLOOR - h - 25, a)

def gradcap(x, y, a=1.0):
    line([(x - 110, y), (x, y - 45), (x + 110, y), (x, y + 45)], WHITE, a, 4, close=True, fill=((0.08, 0.09, 0.10), 1.0))
    line([(x - 60, y + 25), (x - 60, y + 80), (x + 60, y + 80), (x + 60, y + 25)], WHITE, a, 4)
    line([(x + 80, y + 8), (x + 80, y + 70)], BLUE_L, a, 3); P.c.new_path(); P.c.arc(x + 80, y + 75, 8, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.fill()

def opening(t):
    pawn(560, FLOOR, 340, 'you', 1, hdy=4)
    mop(770, 1, 0.08 * math.sin(t * 3))
    bucket(890)

def s0(t):
    opening(t)
    k, a = pop(t, -0.15)
    with at(1280, 330, k * (1 + 0.15 * (1 - seg(t, 0.3, 0.6)) * (t > 0.3))): counter(1280, 330, '$8 MILLION', 'LEFT BEHIND', a)
    qmark(1280, 160 + 50, 50, pop(t, 1.0)[1])
    ring(1280, 330, 190, t, 1.2)

def s1(t):
    tn = wt(1, 'name'); tg = wt(1, 'gas'); tf = wt(1, 'floors')
    u = eio(seg(t, tg + 0.3, tf - 0.1))
    x = lerp(620, 1150, u)
    pawn(x, FLOOR - 6 * abs(math.sin(t * 7)) * (0 < u < 1), 330, 'you', 1)
    pill('RONALD READ', 620, 255, t, tn - 0.1, 32, BLUE_L, glow=True, out=tg + 0.2)
    sa = pop(t, S(1) - 0.2)[1] * (1 - seg(t, tg + 0.1, tg + 0.4))
    if sa > 0:
        line([(1080, FLOOR), (1080, FLOOR - 250)], WHITE, sa, 5)
        line([(890, FLOOR - 330), (1270, FLOOR - 330), (1270, FLOOR - 250), (890, FLOOR - 250)], WHITE, sa, 4, close=True, fill=((0.06, 0.08, 0.10), 1.0))
        text('BRATTLEBORO, VT', 1080, FLOOR - 290, 26, BLUE_L, sa, 0.1)
        text('SMALL TOWN', 1080, FLOOR - 375, 24, GREY, sa, 0.15)
    if t < tg + 0.3:
        with at(760, FLOOR, 0.9): mop(760, 1 - seg(t, tg, tg + 0.3), 0.08 * math.sin(t * 3))
    k, a = pop(t, tg - 0.3)
    with at(380, FLOOR, k): pump(380, a)
    k, a = pop(t, tf - 0.3)
    with at(1330, FLOOR, k): mop(1330, a, 0.12 * math.sin(t * 6) * (t > tf))
    with at(1450, FLOOR, k): bucket(1450, a)

def s2(t):
    tc = wt(2, 'car'); tcl = wt(2, 'clothes')
    pawn(450, FLOOR, 330, 'you', 1)
    k, a = pop(t, tc - 0.4)
    with at(900, FLOOR, 1.5 * k): oldcar(900, a, t)
    k, a = pop(t, tcl - 0.3)
    with at(1420, 330, 1.4 * k): safetypin(1420, 330, a)
    pill('OLD', 900, FLOOR - 260, t, tc - 0.2, 28, WHITE)

def s3(t):
    tn = wt(3, 'nobody')
    pawn(560, FLOOR, 330, 'you', 1)
    mop(720, 1, 0.08 * math.sin(t * 3))
    for i in range(4):
        x = 1750 - ((t - S(3)) * 240 + 200 * i) % 1000
        pawn(x, FLOOR - 5 * abs(math.sin(t * 7 + i)), 230, 'grey', 0.85, hdx=-14)
    pill('JUST THE JANITOR', 1250, 300, t, tn - 0.1, 30, GREY)

def s4(t):
    tb = wt(4, 'bought'); tbo = wt(4, 'boring'); tn = wt(4, 'never')
    pawn(420, FLOOR, 330, 'you', 1, arm=0.6 * seg(t, tb - 0.2, tb + 0.2) * (1 - seg(t, tn - 0.4, tn)), arm_side=1)
    n = int(1 + 6 * seg(t, tb - 0.2, tn - 0.3))
    with at(900, 440, 1.6): folder(900, 440, n, 1)
    pill('BIG, BORING COMPANIES', 1100, 230, t, tbo - 0.3, 28, WHITE)
    stamp('NEVER SOLD', 1450, 420, t, tn + 0.1, BLUE_L, 36)

def s5(t):
    td = wt(5, 'dividends'); tm = wt(5, 'more')
    pawn(420, FLOOR, 330, 'you', 1)
    n = 7 + int(seg(t, tm - 0.2, tm + 0.4) * 1)
    with at(900, 440, 1.6): folder(900, 440, n, 1)
    pill('DIVIDENDS', 1350, 230, t, td - 0.2, 30, BLUE_L, glow=True)
    for i in range(3):
        t0 = td + 0.25 * i
        if t0 < t < t0 + 0.8:
            u = eio(seg(t, t0, t0 + 0.7))
            coin(lerp(960, 520, u), lerp(360, 380, u) - 110 * math.sin(math.pi * u), '$', 1 - seg(t, t0 + 0.6, t0 + 0.8), 30)
    k, a = pop(t, tm - 0.2)
    with at(1300, 440, k): cert(1300, 440, a, 0.1, 'MORE')

def s6(t):
    td = wt(6, 'decades'); te = wt(6, 'eight')
    pawn(420, FLOOR, 320, 'you', 1, hdy=6 * seg(t, S(6), te))
    calendar(760, 300, 'DECADES', 1, 0.06 * math.sin(t * 14) * (t < te - 0.2))
    g = eo(seg(t, S(6) - 0.2, te))
    for i, x in enumerate((1050, 1200, 1350, 1500)):
        n = int(1 + 9 * g * (0.4 + 0.2 * i))
        coin_stack(x, FLOOR, n, 1)
    k, a = pop(t, te - 0.15)
    with at(1280, 260, k): counter(1280, 260, '$8 MILLION', 'WORTH', a)
    ring(1280, 260, 190, t, te + 0.1)

def s7(t):
    th = wt(7, 'hospital'); tl = wt(7, 'library')
    pawn(380, FLOOR, 320, 'you', 1)
    building(900, 380, 260, 'HOSPITAL', 1, seg(t, th - 0.2, th + 0.3), 'cross')
    building(1450, 380, 220, 'LIBRARY', 1, seg(t, tl - 0.2, tl + 0.3), 'book')
    for t0, x1 in ((th, 900), (tl, 1450)):
        if t0 - 0.3 < t < t0 + 0.5:
            u = eio(seg(t, t0 - 0.3, t0 + 0.3))
            coin(lerp(480, x1, u), lerp(330, 300, u) - 120 * math.sin(math.pi * u), '$', 1 - seg(t, t0 + 0.3, t0 + 0.5), 32)

def s8(t):
    tg = wt(8, 'genius'); tp = wt(8, 'patient')
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, S(8) - 0.2)
    with at(1000, 300, 1.3 * k): gradcap(1000, 300, a)
    pill('GENIUS', 1000, 420, t, tg - 0.2, 30, GREY)
    xmark(1000, 340, 120, 100, seg(t, tg, tg + 0.35))
    k, a = pop(t, tp - 0.3)
    with at(1400, 400, 1.8 * k): hourglass(1400, 400, a)
    stamp('PATIENT', 1000, 470, t, tp, BLUE_L, 40)

def s9(t):
    te = wt(9, 'earn'); tk = wt(9, 'kept'); tg = wt(9, 'grow')
    pawn(400, FLOOR, 320, 'you', 1)
    pawn(1500, FLOOR, 300, 'grey', 0.9, hdx=-10)
    with at(700, FLOOR, 1.7): jar(700, FLOOR - 75, 0.2 + 0.75 * eo(seg(t, tk - 0.2, tg + 0.4)), 1)
    with at(1250, FLOOR, 1.7): jar(1250, FLOOR - 75, 0.8 * (1 - eo(seg(t, te, tk))), 0.8)
    pill('EARNS MORE', 1250, 330, t, te - 0.2, 28, GREY)
    pill('KEEPS MORE', 700, 330, t, tk - 0.1, 28, BLUE_L, glow=True)

def s10(t):
    ts = wt(10, 'salary'); tt = wt(10, 'time')
    pawn(440, FLOOR, 330, 'you', 1)
    pill('BIG SALARY', 1000, 300, t, S(10) - 0.25, 32, GREY)
    xmark(1000, 300, 130, 40, seg(t, ts + 0.3, ts + 0.7))
    tw = wt(10, 'wealth')
    k, a = pop(t, S(10) + 0.1)
    with at(1450, 380, k): clockface(1450, 380, 130, t * (2 + 6 * seg(t, tt - 0.2, tt + 0.3)), a)
    with at(720, FLOOR, 1.4): jar(720, FLOOR - 75, 0.1 + 0.85 * eo(seg(t, tw - 0.3, E(10))), pop(t, S(10) - 0.25)[1])
    ring(1450, 380, 160, t, tt)

def s11(t):
    tj = wt(11, 'janitor')
    opening(t)
    counter(1280, 330, '$8 MILLION', 'LEFT BEHIND', 1)
    for i, x in enumerate((1550, 1700)):
        pawn(x, FLOOR, 220, 'grey', pop(t, S(11) + 0.2 * i)[1], hdx=-14)
    ring(560, FLOOR - 170, 210, t, tj)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
