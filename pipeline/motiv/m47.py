"""m47 "Open a book tonight". YOU cyan."""
from mkit import *
from m42 import lamp, armchair, deskbig, laptopbig

def book(x, y, a=1.0, s=1.0, openb=0.0, col=BLUE_L):
    with at(x, y, s):
        if openb < 0.5:
            line([(x - 90, y - 120), (x + 90, y - 120), (x + 90, y + 120), (x - 90, y + 120)], col, a, 8, close=True, fill=(col, 0.3))
            line([(x - 60, y - 70), (x + 60, y - 70)], WHITE, a, 6); line([(x - 60, y - 30), (x + 30, y - 30)], WHITE, a, 5)
        else:
            line([(x - 180, y - 100), (x, y - 120), (x + 180, y - 100), (x + 180, y + 120), (x, y + 140), (x - 180, y + 120)], col, a, 8, close=True, fill=(col, 0.2))
            line([(x, y - 120), (x, y + 140)], WHITE, a, 6)
            for i in range(4): line([(x - 140, y - 50 + 35 * i), (x - 30, y - 50 + 35 * i)], GREY, a, 4); line([(x + 30, y - 50 + 35 * i), (x + 140, y - 50 + 35 * i)], GREY, a, 4)

def shelf(x, y, n, a=1.0, w=560, glow=False):
    line([(x - w / 2, y), (x + w / 2, y)], WHITE, a, 8)
    for i in range(n):
        bx = x - w / 2 + 25 + 38 * i
        if bx > x + w / 2 - 30: break
        h = 90 + 25 * ((i * 7) % 4)
        line([(bx, y), (bx, y - h), (bx + 30, y - h), (bx + 30, y)], BLUE_L if glow else WHITE, a, 4, close=True, fill=((0.1, 0.16, 0.24), 1.0))

def s0(t):
    pawn(560, FLOOR, 340, 'you', 1)
    u = seg(t, 0.4, 0.9)
    book(1000, 430, 1.0, 1.0, openb=u)
    shelf(1500, 560, 6, 0.6)
    k, a = pop(t, 0.4)
    pill('10 PAGES', 1000, 650, t, 0.2, 40, BLUE_L, glow=True)
    ring(560, FLOOR - 170, 200, t, 1.2)

def s1(t):
    tn = wt(1, 'ten')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    book(1000, 420, a, 1.2 * k, openb=1.0)
    for i in range(10):
        kk, aa = pop(t, tn + 0.08 * i)
        line([(1300 + 38 * i, 480), (1300 + 38 * i, 380 + 6 * (i % 3))], BLUE_L, aa, 18)
    stamp('10 PAGES', 1450, 640, t, tn - 0.1, BLUE_L, 50)

def s2(t):
    tn = wt(2, 'three')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    with at(900, 430, 1.2 * k): calendar(900, 430, 'YEAR', a)
    n = int(3650 * eo(seg(t, tn - 0.3, tn + 1.8)))
    text(f'{n:,}', 1450, 420, 120, WHITE, 1, 0.03, glow=n > 3600); text('PAGES A YEAR', 1450, 540, 36, BLUE_L, pop(t, tn)[1], 0.14)

def s3(t):
    tt = wt(3, 'twelve')
    pawn(380, FLOOR, 300, 'you', 1)
    n = int(12 * seg(t, tt - 0.3, tt + 1.8))
    for i in range(12):
        r, c = divmod(i, 6)
        x = 740 + 150 * c; y = FLOOR - 40 - 110 * r
        if i < n:
            line([(x - 55, y + 45), (x - 55, y - 45), (x + 55, y - 45), (x + 55, y + 45)], BLUE_L, 1, 6, close=True, fill=((0.1, 0.16, 0.24), 1.0))
    text(f'{n} BOOKS', 1300, 250, 60, BLUE_L, 1, 0.1, glow=n >= 12)
    pill('300 PAGES EACH', 1300, 340, t, S(3) + 0.3, 30, WHITE)

def s4(t):
    tf = wt(4, 'fine'); tz = wt(4, 'zero')
    pawn(420, FLOOR, 300, 'you', 1)
    shelf(1100, 520, 0, 1.0, 700)
    k, a = pop(t, S(4) + 0.05)
    with at(1100, 400, 1.6 * k): text('0', 1100, 400, 140, GREY, a, 0.05)
    stamp("THAT'S FINE", 1550, 300, t, tf - 0.1, BLUE_L, 52)
    pill('EVERYBODY STARTS AT ZERO', 1100, 650, t, tz - 0.2, 28, WHITE)

def s5(t):
    ty = wt(5, 'five')
    pawn(380, FLOOR, 300, 'you', 1)
    n = 1 + int(4 * seg(t, ty, E(5) - 0.3))
    for i in range(5):
        k, a = pop(t, S(5) + 0.15 * i)
        x = 760 + 200 * i
        with at(x, 420, k): calendar(x, 420, f'Y{i + 1}', a * (1 if i < n else 0.5))
    stamp('5 YEARS', 1250, 650, t, ty - 0.1, BLUE_L, 52)

def s6(t):
    ts = wt(6, 'sixty')
    pawn(380, FLOOR, 300, 'you', 1)
    n = int(60 * seg(t, S(6), ts + 0.8))
    shelf(1150, 560, n, 1.0, 1400, glow=True)
    shelf(1150, 400, max(0, n - 36), 1.0, 1400, glow=True)
    text(f'{n}', 1000, 220, 40, BLUE_L, 1, 0.1) if False else None
    for i, (lab, w) in enumerate((('MONEY', 'money'), ('PEOPLE', 'people'), ('HEALTH', 'health'))):
        pill(lab, 800 + 350 * i, 700, t, wt(6, w) - 0.1, 30, WHITE)

def s7(t):
    tc = wt(7, 'never') if False else wt(7, 'finish')
    pawn(380, FLOOR, 300, 'you', 1)
    for i, x in enumerate((900, 1200, 1500)):
        k, a = pop(t, S(7) + 0.15 * i)
        pawn(x, FLOOR, 240, 'grey', a)
        d = seg(t, tc - 0.2 + 0.1 * i, tc + 0.8 + 0.1 * i)
        line([(x - 40, FLOOR - 270 - 80 * d), (x + 40, FLOOR - 270 - 80 * d)], WHITE, a * (1 - d), 8)
    book(1200, 360, 1.0, 0.7)
    pill('NEVER FINISH ANOTHER', 1200, 700, t, tc - 0.1, 28, GREY)

def s8(t):
    tu = wt(8, 'unfair')
    pawn(480, FLOOR, 330, 'you', 1)
    n = int(7 * seg(t, S(8), S(8) + 1.2))
    for i in range(7):
        if i < n: line([(660, FLOOR - 40 - 48 * i), (800, FLOOR - 40 - 48 * i), (800, FLOOR - 8 - 48 * i), (660, FLOOR - 8 - 48 * i)], BLUE_L, 1, 5, close=True, fill=(BLUE_L, 0.4))
    for x in (1200, 1500): pawn(x, FLOOR, 250, 'grey', 0.95)
    stamp('UNFAIR ADVANTAGE', 1350, 330, t, tu - 0.2, BLUE_L, 50)

def s9(t):
    tg = wt(9, 'big') if False else wt(9, 'change')
    pawn(380, FLOOR, 300, 'you', 1)
    u = eo(seg(t, S(9), tg + 0.4))
    with at(1000, 480, 0.4 + 0.9 * u): line([(900, 320), (1100, 320), (1100, 480), (900, 480)], WHITE, 1, 6, close=True, fill=((0.1, 0.16, 0.24), 1.0)); line([(930, 350), (1070, 350)], GREY, 1, 4)
    door2(1550, 'NEW LIFE', 1.0, lit=u)
    pill('10 PAGES', 1000, 700, t, S(9) + 0.1, 34, WHITE)

def s10(t):
    tn = wt(10, 'no') if False else wt(10, 'lamp')
    pawn(560, FLOOR - 70, 280, 'you', 1) if False else None
    armchair(560); pawn(560, FLOOR - 70, 280, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    book(900, 500, a, 0.6 * k, openb=1.0)
    lamp(1350, 450, 1.0, 1.6)
    ring(1350, 400, 240, t, tn - 0.2)
    pill('NO APP. NO PLAN.', 1350, 700, t, S(10) + 0.1, 32, GREY)

def s11(t):
    tp = wt(11, 'pages')
    pawn(560, FLOOR, 340, 'you', 1)
    u = seg(t, S(11) + 0.2, S(11) + 0.8)
    book(1000, 430, 1.0, 1.0, openb=u)
    shelf(1500, 560, 12, 1.0, 560, glow=True)
    ring(560, FLOOR - 170, 200, t, tp)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
