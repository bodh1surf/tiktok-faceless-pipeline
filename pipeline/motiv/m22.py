"""m22 "Stop caring what they think" (our script; motivxmab opinions beat). YOU cyan; others grey."""
from mkit import *

def thought(x, y, a, k=1.0, label=''):
    if a <= 0.01: return
    with at(x, y, k):
        rrect(x - 90, y - 45, 180, 90, 40); rgba((0, 0, 0), 0.85 * a)
        if not P.glow: P.c.fill_preserve()
        rgba(GREY, a); P.c.set_line_width(3); P.c.stroke()
        for i, r in enumerate((10, 6)):
            P.c.new_path(); P.c.arc(x - 40 - 15 * i, y + 60 + 22 * i, r, 0, 2 * math.pi); rgba(GREY, a); P.c.stroke()
        text(label, x, y, 28, WHITE, a, 0.1)

def mirror(x, a=1.0):
    line([(x - 50, FLOOR - 40), (x - 50, FLOOR - 260), (x + 50, FLOOR - 260), (x + 50, FLOOR - 40)], BLUE_L, a, 4, close=True, fill=((0.06, 0.1, 0.14), 1.0))
    line([(x - 25, FLOOR - 200), (x + 5, FLOOR - 230)], WHITE, a * 0.6, 3)

def s0(t):
    tt = wt(0, 'thinking')
    pawn(520, FLOOR, 370, 'you', 1)
    labs = ['ME', 'ME', 'ME']
    for i, x in enumerate((1050, 1280, 1510)):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=-10 + 20 * seg(t, tt, tt + 0.3))
        k, a = pop(t, -0.2 + 0.3 * i)
        thought(x + 20, 300, a, k, labs[i])
    pill('THEY JUDGE?', 520, 210, t, -0.3, 30, WHITE)
    ring(520, FLOOR - 185, 210, t, 1.2)

def s1(t):
    labs = ['BILLS', 'PHONE', 'PROBLEMS']
    for i, (x, w) in enumerate(((800, 'themselves'), (1100, 'bills'), (1400, 'problems'))):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=8)
        k, a = pop(t, wt(1, w) - 0.15)
        thought(x + 20, 300, a, k, labs[i])
    pawn(420, FLOOR, 330, 'you', 0.9)

def s2(t):
    ts = wt(2, 'stare'); tg = wt(2, 'gym')
    pawn(520, FLOOR, 350, 'you', 1, hdx=-8 * seg(t, ts - 0.2, ts + 0.2))
    door2(900, 'GYM', seg(t, tg - 0.3, tg))
    with at(900, FLOOR - 190, 1.2): dumbbell(900, FLOOR - 190, 1.0, 1)
    k, a = pop(t, ts - 0.2)
    with at(1300, 330, k):
        for dx in (-45, 45):
            P.c.new_path(); P.c.save(); P.c.translate(1300 + dx, 330); P.c.scale(1, 0.55); P.c.arc(0, 0, 38, 0, 2 * math.pi); P.c.restore()
            rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
            P.c.new_path(); P.c.arc(1300 + dx, 330, 10, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.fill()
    xmark(900, FLOOR - 150, 60, 60, seg(t, ts + 0.2, ts + 0.6))

def s3(t):
    tm = wt(3, 'mirror')
    for i, x in enumerate((850, 1150, 1450)):
        mirror(x + 110, pop(t, tm - 0.3 + 0.12 * i)[1])
        pawn(x, FLOOR, 240, 'grey', 1, hdx=12)
    pawn(450, FLOOR, 330, 'you', 1)
    pill('NOBODY STARED', 450, 230, t, S(3) + 0.1, 30, WHITE)

def s4(t):
    tl = wt(4, 'laugh')
    pawn(480, FLOOR, 340, 'you', 1)
    k, a = pop(t, S(4))
    with at(950, 400, 1.3 * k):
        phone(950, 400, 200, 330, a)
        rrect(890, 500, 120, 44, 22); rgba(GREY, a); P.c.set_line_width(3); P.c.stroke(); text('POST', 950, 522, 24, GREY, a, 0.1)
    xmark(950, 520, 40, 30, seg(t, tl - 0.1, tl + 0.3))
    for i, x in enumerate((1350, 1520)):
        kk, aa = pop(t, tl - 0.2 + 0.15 * i)
        bubble(x, 330 + 70 * i, 'HA?', aa, kk, grey=True)

def s5(t):
    ts = wt(5, 'second')
    pawn(440, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(5) - 0.1)
    with at(900, 400, 1.3 * k): phone(900, 400, 200, 330, a)
    off = (t * 900) % 120
    for i in range(4):
        y = 300 + i * 70 - off
        if 260 < y < 540: line([(830, y), (970, y)], GREY, a, 6)
    k2, a2 = pop(t, ts - 0.3)
    with at(1350, 380, 1.3 * k2): clockface(1350, 380, 80, t * 8, a2)
    text('0.5 SEC', 1350, 510, 40, BLUE_L, a2, 0.1, glow=True)

def s6(t):
    ty = wt(6, 'years')
    pawn(480, FLOOR, 340, 'you', 1)
    for i in range(6):
        t0 = ty - 0.2 + 0.18 * i
        if t < t0: continue
        q = seg(t, t0, t0 + 0.9)
        calendar(lerp(700, 1600, q), 430 - 110 * math.sin(math.pi * q) + 30 * (i % 2), '', 1 - 0.5 * q)
    for i, x in enumerate((1350, 1550)):
        pawn(x, FLOOR, 220, 'grey', 0.8)

def s7(t):
    tf = wt(7, 'five')
    for i, x in enumerate((1250, 1450)):
        pawn(x, FLOOR, 230, 'grey', 1)
    pawn(480, FLOOR, 320, 'you', 0.9)
    k, a = pop(t, tf - 0.25)
    with at(860, 380, 1.3 * k): clockface(860, 380, 80, -t * 4, a)
    text('5 SEC', 860, 510, 44, BLUE_L, a, 0.1, glow=True)

def s8(t):
    tt = wt(8, 'trade')
    tilt = 0.28 * eo(seg(t, tt - 0.2, tt + 0.4))
    cx, cy = 960, 330
    line([(cx, FLOOR), (cx, cy)], WHITE, 1, 5)
    dx, dy = 330 * math.cos(tilt), 330 * math.sin(tilt)
    line([(cx - dx, cy + dy), (cx + dx, cy - dy)], WHITE, 1, 5)
    for sg, lab, col in ((-1, 'YEARS', BLUE_L), (1, '5 SEC', GREY)):
        x, y = cx + sg * dx, cy - sg * dy + 90
        line([(x - 90, y - 50), (x + 90, y - 50), (x + 70, y + 20), (x - 70, y + 20)], col, 1, 4, close=True)
        text(lab, x, y - 15, 34, col, 1, 0.1, glow=sg < 0)
    pawn(380, FLOOR, 300, 'you', 1)
    xmark(960, 250, 40, 40, seg(t, tt + 0.3, tt + 0.6))

def note(x, y, a):
    P.c.new_path(); P.c.arc(x, y, 14, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.fill()
    line([(x + 13, y), (x + 13, y - 60), (x + 40, y - 45)], BLUE_L, a, 4)

def cap(x, y, a):
    line([(x - 70, y), (x + 40, y), (x + 40, y - 45), (x - 40, y - 55), (x - 70, y - 30)], CYAN_E, a, 4, close=True, fill=((0.05, 0.25, 0.35), 1.0), glow=True)
    line([(x + 40, y), (x + 110, y + 8)], CYAN_E, a, 5, glow=True)

def s9(t):
    tw = wt(9, 'weird'); tr = wt(9, 'wear'); ts = wt(9, 'start')
    h = 350; x = 560
    dance = seg(t, tw - 0.1, tr - 0.2)
    pawn(x, FLOOR - 10 * abs(math.sin(t * 8)) * (dance > 0), h, 'you', 1, arm=dance * (0.6 + 0.4 * math.sin(t * 8)), arm_side=1, hdx=12 * math.sin(t * 8) * (dance > 0) * (t < tr))
    for i in range(2):
        k, a = pop(t, tw + 0.15 * i)
        note(780 + 70 * i, 300 + 40 * i - 20 * math.sin(t * 4 + i), a * (1 - seg(t, ts, ts + 0.3)))
    k, a = pop(t, tr - 0.1)
    yh = FLOOR - h * 1.0 + 8 - 120 * (1 - eo(seg(t, tr - 0.1, tr + 0.25)))
    if a > 0: cap(x, yh, a)
    k2, a2 = pop(t, ts - 0.2)
    pr = seg(t, ts, ts + 0.15) * (1 - seg(t, ts + 0.3, ts + 0.5))
    with at(1250, 420, 1.3 * k2):
        rrect(1110, 380 + 8 * pr, 280, 90, 45); rgba((0.05, 0.25 + 0.4 * pr, 0.35 + 0.4 * pr), a2)
        if not P.glow: P.c.fill_preserve()
        rgba(CYAN_E, a2); P.c.set_line_width(4); P.c.stroke()
        text('START', 1250, 425 + 8 * pr, 44, WHITE, a2, 0.12, glow=True)
    for i, w in enumerate(('weird', 'wear', 'start')):
        pill(['DO IT', 'WEAR IT', 'START IT'][i], 950 + 330 * i, 300, t, wt(9, w) - 0.15, 28, BLUE_L if i == 2 else WHITE, glow=i == 2)

def s10(t):
    tw = wt(10, 'watching')
    pawn(760, FLOOR, 360, 'you', 1)
    spotlight(760, 1 - 0.8 * seg(t, tw, tw + 0.6))
    for i, x in enumerate((1200, 1380, 1560)):
        pawn(x, FLOOR, 230, 'grey', 1, hdx=14 * seg(t, tw - 0.2 + 0.1 * i, tw + 0.2 + 0.1 * i))

def seat(x, y, a=1.0):
    line([(x - 40, y), (x + 40, y)], GREY, a, 6)
    line([(x - 40, y), (x - 40, y - 60), (x + 40, y - 60), (x + 40, y)], GREY, a, 4)
    line([(x - 30, y), (x - 30, y + 30)], GREY, a, 4); line([(x + 30, y), (x + 30, y + 30)], GREY, a, 4)

def s11(t):
    th = wt(11, 'home')
    line([(300, FLOOR - 60), (820, FLOOR - 60), (820, FLOOR), (300, FLOOR)], WHITE, 0.9, 4, close=True, fill=((0.08, 0.09, 0.1), 1.0))
    off = seg(t, th, th + 0.08)
    spotlight(560, 1 - off)
    pawn(560, FLOOR - 60, 340, 'you', 1, arm=0.6 * (1 - off), arm_side=1)
    for r in range(2):
        for c in range(4):
            seat(1050 + 160 * c + 50 * r, FLOOR - 40 - 120 * r * 0.6 - 30 * r, 0.8)
    k, a = pop(t, th)
    with at(1500, 260, k):
        line([(1420, 230), (1580, 230), (1580, 290), (1420, 290)], (0.2, 0.9, 0.5), a, 4, close=True, glow=True)
        text('EXIT', 1500, 260, 36, (0.2, 0.9, 0.5), a, 0.15, glow=True)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
