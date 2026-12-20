"""m34 "Your coffee costs a fortune" ($5/day -> $1,825/yr; 7%: 10y ~$25,215; 20y ~$74,800; 30y ~$172,391)."""
from mkit import *
from m33 import jar2, hg, chart
TAIL = 0.9

def cup(x, y, a=1.0, s=1.0, steam=True, heart=False, t=0.0):
    with at(x, y, s):
        line([(x - 70, y - 60), (x + 70, y - 60), (x + 55, y + 70), (x - 55, y + 70)], WHITE, a, 7, close=True, fill=((0.1, 0.12, 0.16), 1.0))
        P.c.new_path(); P.c.arc(x + 78, y - 5, 28, -1.4, 1.4); rgba(WHITE, a); P.c.set_line_width(7); P.c.stroke()
        line([(x - 80, y - 60), (x + 80, y - 60)], BLUE_L, a, 6)
        if steam:
            for i in (-30, 0, 30): line([(x + i, y - 85), (x + i + 10 * math.sin(t * 3 + i), y - 115), (x + i, y - 145)], GREY, a * 0.7, 5)
        if heart: text('♥', x, y + 5, 60, BLUE_L, a, 0.05, glow=True)

def tag5(x, y, lab='$5', a=1.0, s=1.0, col=(1.0, 0.36, 0.36)):
    with at(x, y, s):
        line([(x - 80, y - 36), (x + 40, y - 36), (x + 80, y), (x + 40, y + 36), (x - 80, y + 36)], col, a, 6, close=True, fill=(col, 0.3))
        text(lab, x - 8, y, 36, WHITE, a, 0.1)

def coin(x, y, a=1.0, s=1.0, lab='$'):
    with at(x, y, s):
        P.c.new_path(); P.c.arc(x, y, 34, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.set_line_width(6); P.c.stroke()
        text(lab, x, y, 34, WHITE, a, 0.05)

def car(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 130, y + 40), (x - 130, y - 10), (x - 80, y - 20), (x - 50, y - 70), (x + 60, y - 70), (x + 100, y - 20), (x + 130, y - 10), (x + 130, y + 40)], WHITE, a, 7, close=True, fill=((0.1, 0.14, 0.2), 1.0))
        for dx in (-80, 80):
            P.c.new_path(); P.c.arc(x + dx, y + 45, 28, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.set_line_width(7); P.c.stroke()

def s0(t):
    pawn(560, FLOOR, 340, 'you', 1)
    cup(930, 500, 1.0, 1.0, True, False, t)
    jar2(1350, 440, 0.15, 1.0, 1.0, lab='?')
    k, a = pop(t, 0.4)
    tag5(930, 250, '$5', 1.0, 0.9 + 0.2 * k)
    ring(1350, 440, 200, t, 1.2)

def s1(t):
    tn = wt(1, 'money'); tc = wt(1, 'could')
    pawn(380, FLOOR, 300, 'you', 1)
    cup(800, 500, 1.0 - 0.6 * seg(t, S(1) + 0.4, S(1) + 1.2), 1.0, False, False, t)
    jar2(1450, 460, 0.1 + 0.6 * seg(t, S(1) + 0.4, E(1) - 0.3), 1.0, 1.0)
    for i in range(5):
        u = seg(t, S(1) + 0.5 + 0.2 * i, S(1) + 1.3 + 0.2 * i)
        if 0 < u < 1: coin(800 + 650 * u, 380 - 160 * math.sin(math.pi * u), 1.0, 1.0)

def s2(t):
    tc = wt(2, 'count') if False else wt(2, 'counts') if False else wt(2, 'nobody')
    line([(560, FLOOR - 100), (1250, FLOOR - 100)], WHITE, 1, 8); line([(600, FLOOR - 100), (600, FLOOR)], WHITE, 1, 8); line([(1210, FLOOR - 100), (1210, FLOOR)], WHITE, 1, 8)
    k, a = pop(t, S(2) + 0.05)
    coin(900, FLOOR - 130, a, 0.8 * k, '$5')
    for i, x in enumerate((1450, 1650)):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=-14)
        text('?', x, FLOOR - 310, 50, GREY, pop(t, tc + 0.2 * i)[1], 0.1)
    pawn(380, FLOOR, 300, 'you', 1)
    pill('NOBODY COUNTS IT', 900, 250, t, tc - 0.2, 30, GREY)

def s3(t):
    tq = wt(3, 'quietly')
    line([(560, FLOOR - 100), (1050, FLOOR - 100)], WHITE, 1, 8); line([(600, FLOOR - 100), (600, FLOOR)], WHITE, 1, 8); line([(1010, FLOOR - 100), (1010, FLOOR)], WHITE, 1, 8)
    coin(800, FLOOR - 130, 1.0, 0.7, '$5')
    u = seg(t, S(3), E(3))
    pawn(1300 - 900 * u * 0 + 0, FLOOR, 240, 'grey', 1, hdx=-14)
    pawn(1550, FLOOR, 240, 'grey', 1, hdx=-14)
    k, a = pop(t, tq - 0.4)
    with at(300, 400, 1.0): text('$' + f'{int(100 + 900 * u):,}', 330, 380, 80, BLUE_L, 1, 0.05, glow=True)
    pill('SMALL ENOUGH TO IGNORE', 1100, 280, t, S(3) + 0.1, 30, GREY)

def s4(t):
    ty = wt(4, 'year'); tn = wt(4, 'eighteen')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    with at(900, 430, 1.4 * k): calendar(900, 430, 'YEAR', a)
    n = int(1825 * eo(seg(t, tn - 0.2, tn + 1.6)))
    text(f'${n:,}', 1450, 430, 120, WHITE, 1, 0.03, glow=n > 1800)
    text('A YEAR', 1450, 540, 38, BLUE_L, pop(t, tn)[1], 0.14)

def s5(t):
    tf = wt(5, 'fine')
    pawn(380, FLOOR, 300, 'you', 1)
    cup(980, 480, 1.0, 1.5, True, True, t)
    stamp("THAT'S FINE", 1500, 360, t, tf - 0.1, BLUE_L, 56)

def s6(t):
    ti = wt(6, 'invests') if False else wt(6, 'imagine')
    pawn(380, FLOOR, 300, 'you', 1)
    jar2(1100, 440, 0.2 + 0.5 * seg(t, S(6), E(6) - 0.2), 1.0, 1.2)
    for i in range(4):
        u = seg(t, S(6) + 0.6 * i, S(6) + 0.6 * i + 0.7)
        if 0 < u < 1: coin(700 + 400 * u, 250 + 150 * u, 1.0, 1.1, '$1,825')
    for i in range(4):
        k, a = pop(t, S(6) + 0.6 * i)
        text(f'Y{i + 1}', 1550, 260 + 80 * i, 36, BLUE_L, a, 0.1)

def jr(t, lab, val, w, final=1.0, big=1.0):
    pass

def s7(t):
    tt = wt(7, 'ten'); tf = wt(7, 'twenty')
    pawn(380, FLOOR, 300, 'you', 1)
    u = eo(seg(t, tt, tf + 0.8))
    jar2(800, 440, 0.3 + 0.3 * u, 1.0, 1.0)
    n = int(25215 * u)
    text(f'${n:,}', 1400, 400, 110, WHITE, 1, 0.03, glow=u > 0.95)
    text('10 YEARS', 1400, 520, 38, BLUE_L, 1, 0.14)
    stamp('7%', 1650, 250, t, S(7) + 0.1, BLUE_L, 50)
    ring(800, 440, 180, t, tf + 0.6)

def s8(t):
    tt = wt(8, 'twenty'); ts = wt(8, 'seventy')
    pawn(380, FLOOR, 300, 'you', 1)
    u = eo(seg(t, tt - 0.2, ts + 0.9))
    jar2(800, 440, 0.45 + 0.25 * u, 1.0, 1.15)
    n = 25215 + int(49585 * u)
    text(f'${n:,}', 1400, 400, 110, WHITE, 1, 0.03, glow=u > 0.95)
    text('20 YEARS', 1400, 520, 38, BLUE_L, 1, 0.14)

def s9(t):
    tt = wt(9, 'thirty'); ts = wt(9, 'seventy') if False else wt(9, 'hundred')
    pawn(380, FLOOR, 300, 'you', 1)
    u = eo(seg(t, tt - 0.2, E(9) - 0.5))
    jar2(800, 440, 0.7 + 0.28 * u, 1.0, 1.25)
    for i in range(6):
        k, a = pop(t, tt + 0.2 * i)
        text('$', 700 + 50 * i, 250 - 30 * k - 20 * (i % 2), 40, BLUE_L, a, 0.1)
    n = 74800 + int(97591 * u)
    text(f'${n:,}', 1400, 400, 110, WHITE, 1, 0.03, glow=u > 0.95)
    text('30 YEARS', 1400, 520, 38, BLUE_L, 1, 0.14)

def s10(t):
    tc = wt(10, 'cars')
    pawn(380, FLOOR, 300, 'you', 1)
    jar2(800, 440, 0.95, 1.0, 1.25)
    k, a = pop(t, tc - 0.2)
    car(1450, 540, a, 1.5 * k)
    pill('ONE HABIT', 1100, 250, t, wt(10, 'habit') - 0.1, 34, BLUE_L, glow=True)

def s11(t):
    tt = wt(11, 'thirty') if False else wt(11, 'time')
    pawn(380, FLOOR, 300, 'you', 1)
    u = seg(t, S(11), E(11) - 0.2)
    for i in range(6):
        x = 700 + 170 * i - 140 * u
        card(x, 340, 130, 150, 1.0); text(f'Y{i * 5 + 5}', x, 340, 36, BLUE_L, 1.0, 0.1)
    jar2(1200, 560, 0.7 + 0.25 * u, 1.0, 0.9)
    hg(1650, 520, 1.0, 0.9, t * 3)

def s12(t):
    tm = wt(12, 'biggest')
    pawn(380, FLOOR, 300, 'you', 1)
    n = int(30 * seg(t, S(12), E(12) - 0.4))
    for i in range(12):
        u = seg(t, S(12) + 0.2 * i, S(12) + 0.2 * i + 0.8)
        coin(700 + 70 * (i % 6) + 40 * u * 0, 600 - 300 * (u > 0) * (1 - u) - 80 * (i // 6), 1.0, 0.7)
    jar2(1450, 440, 0.15 + 0.8 * seg(t, S(12), E(12) - 0.3), 1.0, 1.1)
    pill('SMALL DAILY THINGS', 900, 250, t, S(12) + 0.1, 30, WHITE)

def s13(t):
    tp = wt(13, 'pick')
    pawn(380, FLOOR, 300, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(13) + 0.1 * i)
        coin(700 + 120 * i, 300, a, 1.0 * k, ['☕', '$', '$', '$', '$'][i] if False else '$')
    u = seg(t, tp, tp + 1.0)
    coin(700 + 240 + 360 * u, 300 + 200 * math.sin(u * 3.14 / 2) * 0.8 + 100 * u, 1.0, 1.3)
    jar2(1500, 480, 0.4 + 0.2 * u, 1.0, 1.0)
    cup(900, 560, 1.0, 0.8, False)

def s14(t):
    tm = wt(14, 'maths'); tf = wt(14, 'freedom')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    with at(950, 440, 1.3 * k): calendar(950, 440, 'A YEAR', a)
    door2(1450, 'FREEDOM', 1.0, lit=seg(t, tf - 0.2, tf + 0.6))
    cup(1100, 620, 0.9, 0.7, False)

def s15(t):
    tb = wt(15, 'invest')
    pawn(560, FLOOR, 340, 'you', 1)
    cup(930, 500, 1.0, 1.0, True, False, t)
    jar2(1350, 440, 0.7, 1.0, 1.0)
    u = seg(t, S(15) + 0.3, S(15) + 1.2)
    for i in range(4):
        v = seg(t, S(15) + 0.3 + 0.25 * i, S(15) + 1.1 + 0.25 * i)
        if 0 < v < 1: coin(930 + 420 * v, 330 - 120 * math.sin(math.pi * v), 1.0, 1.0)
    ring(1350, 440, 200, t, tb)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15]
register(SCENES)
