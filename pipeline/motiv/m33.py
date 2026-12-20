"""m33 "One number doubles your money" (rule of 72). YOU cyan."""
from mkit import *

def jar2(x, y, fill, a=1.0, s=1.0, col=BLUE_L, lab='$'):
    with at(x, y, s):
        line([(x - 90, y - 130), (x - 90, y + 130), (x + 90, y + 130), (x + 90, y - 130)], WHITE, a, 7)
        h = 250 * fill
        line([(x - 84, y + 126 - h), (x + 84, y + 126 - h), (x + 84, y + 126), (x - 84, y + 126)], col, a, 3, close=True, fill=(col, 0.55))
        text(lab, x, y + 20, 70, WHITE, a, 0.05)

def bank(x, a=1.0, s=1.0, lab='0.5%'):
    with at(x, FLOOR, s):
        line([(x - 180, FLOOR - 210), (x, FLOOR - 300), (x + 180, FLOOR - 210)], WHITE, a, 7, close=True)
        for i in range(4): line([(x - 135 + 90 * i, FLOOR - 190), (x - 135 + 90 * i, FLOOR - 40)], WHITE, a, 12)
        line([(x - 190, FLOOR - 25), (x + 190, FLOOR - 25)], WHITE, a, 8)
        text(lab, x, FLOOR - 235, 40, GREY, a, 0.1)

def calc2(x, y, txt, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 110, y - 160), (x + 110, y - 160), (x + 110, y + 160), (x - 110, y + 160)], WHITE, a, 6, close=True, fill=((0.06, 0.07, 0.08), 1.0))
        line([(x - 90, y - 140), (x + 90, y - 140), (x + 90, y - 60), (x - 90, y - 60)], BLUE_L, a, 4, close=True)
        text(txt, x, y - 100, 42, WHITE, a, 0.05, glow=True)
        for r in range(3):
            for c in range(3): line([(x - 80 + 58 * c, y - 30 + 55 * r), (x - 40 + 58 * c, y - 30 + 55 * r), (x - 40 + 58 * c, y + 5 + 55 * r), (x - 80 + 58 * c, y + 5 + 55 * r)], GREY, a, 3, close=True)

def chart(x, y, u, a=1.0, col=BLUE_L):
    line([(x - 220, y + 150), (x + 220, y + 150)], WHITE, a, 5); line([(x - 220, y + 150), (x - 220, y - 180)], WHITE, a, 5)
    pts = [(x - 220 + 440 * i / 20.0, y + 150 - 300 * ((1.07 ** (i * 1.5) - 1) / (1.07 ** 30 - 1)) * 1.0 - 8 * i * 0.2) for i in range(int(20 * u) + 1)]
    if len(pts) > 1: line(pts, col, a, 8, glow=True)

def hg(x, y, a=1.0, s=1.0, t=0.0):
    with at(x, y, s):
        line([(x - 70, y - 120), (x + 70, y - 120), (x, y), (x + 70, y + 120), (x - 70, y + 120), (x, y)], WHITE, a, 6, close=True)
        k = 0.5 + 0.5 * math.sin(t)
        line([(x - 40, y + 115), (x + 40, y + 115), (x, y + 115 - 60 * k)], BLUE_L, a, 4, close=True, fill=(BLUE_L, 0.5))

def s0(t):
    pawn(560, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.4)
    jar2(1000, 440, 0.7, 1.0, 1.0, lab='72')
    bank(1500, 0.7, 0.8)
    xmark(1500, 480, 60, 60, seg(t, 0.5, 0.8))
    ring(560, FLOOR - 170, 200, t, 1.2)

def s1(t):
    tr = wt(1, 'rate'); ty = wt(1, 'years')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    text('72', 800, 380, 150, WHITE, a, 0.05, glow=True)
    pill('÷ RATE', 1160, 380, t, tr - 0.2, 60, BLUE_L, glow=True)
    pill('= YEARS', 1560, 380, t, ty - 0.2, 60, WHITE)
    jar2(1160, 600, 0.5, 0.8, 0.5)

def s2(t):
    tp = wt(2, 'half')
    pawn(420, FLOOR, 300, 'you', 1)
    bank(1000, 1.0, 1.1, '0.5%')
    for i in range(3):
        k, a = pop(t, S(2) + 0.4 + 0.3 * i)
        pawn(1450 + 120 * i, FLOOR, 200, 'grey', a * 0.9)
        with at(1450 + 120 * i, 380 - 40 * (1 - k), 1.0): text('$', 1450 + 120 * i, 380 - 40 * (1 - k), 36, BLUE_L, a, 0.1)
    stamp('0.5%', 1300, 700, t, tp - 0.2, GREY, 52)

def s3(t):
    td = wt(3, 'divided'); th = wt(3, 'hundred')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    calc2(800, 400, '72 ÷ 0.5' if t < th else '144', a, 1.0 * k)
    n = int(144 * eo(seg(t, th - 0.3, th + 1.0)))
    k2, a2 = pop(t, th - 0.2)
    with at(1350, 420, 1.3 * k2): card(1350, 420, 280, 320, a2); text('YEARS', 1350, 300, 36, GREY, a2, 0.14); text(f'{n}', 1350, 430, 130, BLUE_L, a2, 0.05, glow=True)

def s4(t):
    tg = wt(4, 'gone') if False else wt(4, 'doubled')
    u = seg(t, S(4), E(4) - 0.3)
    pawn(480, FLOOR, 300, 'you', 1 - 0.7 * u)
    jar2(1100, 440, 0.2 + 0.05 * u, 1.0, 1.1)
    k, a = pop(t, S(4) + 0.05)
    with at(1100, FLOOR - 90, 1.0): text('...', 1100, 200 + 150 * 0, 50, GREY, 0, 0)
    pill('LONG GONE', 480, 250, t, wt(4, 'gone') - 0.1, 34, GREY)
    stamp('NEVER DOUBLES', 1100, 720, t, tg - 0.2, GREY, 40)

def s5(t):
    ts = wt(5, 'seven')
    pawn(380, FLOOR, 300, 'you', 1)
    u = seg(t, S(5), ts + 0.4)
    jar2(700 + 150 * u, 440, 0.5, 1.0, 1.0)
    k, a = pop(t, ts - 0.4)
    with at(1450, 420, 1.0): chart(1450, 420, u, a)
    stamp('7%', 1650, 280, t, ts - 0.1, BLUE_L, 60)

def s6(t):
    ts = wt(6, 'ten') if False else wt(6, 'decade') if False else wt(6, 'seven')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    calc2(800, 400, '72 ÷ 7', a, 1.0 * k)
    tt = wt(6, 'ten')
    with at(1350, 420, 1.5): clockface(1350, 420, 100, 12 * seg(t, tt - 0.3, tt + 1.5), a)
    stamp('~10 YEARS', 1350, 640, t, tt - 0.2, BLUE_L, 56)

def s7(t):
    tm = wt(7, 'memorize'); th = wt(7, 'head')
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    for i, (dx, dy, r) in enumerate(((60, -60, 14), (110, -120, 22), (170, -190, 32))):
        pop(t, S(7) + 0.1 * i)
        P.c.new_path(); P.c.arc(520 + dx + 40, FLOOR - 330 + dy + 40, r, 0, 2 * math.pi); rgba(WHITE, a); P.c.set_line_width(5); P.c.stroke()
    with at(1150, 400, 2.0 * k):
        cl = [(1000, 450), (960, 380), (1010, 310), (1090, 290), (1170, 270), (1260, 300), (1320, 360), (1300, 440), (1200, 470), (1100, 480)]
        line(cl, WHITE, a, 5, close=True, fill=((0.08, 0.1, 0.16), 1.0))
        text('72 ÷ 7', 1150, 340, 52, WHITE, a, 0.05)
        text('= 10', 1150, 420, 70, BLUE_L, a * seg(t, tm, tm + 0.4), 0.05, glow=True)
    pill('IN YOUR HEAD', 1150, 700, t, th - 0.2, 34, BLUE_L, glow=True)

def s8(t):
    tt = wt(8, 'thirty'); ts = wt(8, 'seventy')
    pawn(380, FLOOR, 300, 'you', 1)
    n = 10000 + int(66123 * eo(seg(t, tt, ts + 0.8)))
    jar2(800, 440, 0.25 + 0.7 * eo(seg(t, tt, ts + 0.8)), 1.0, 1.0)
    text(f'${n:,}', 1400, 400, 110, WHITE, 1, 0.03, glow=n > 70000)
    for i in range(3):
        k, a = pop(t, tt + 0.5 * i)
        with at(1100 + 150 * i, 600, k): clockface(1100 + 150 * i, 600, 40, 5, a)
    text('30 YEARS', 1400, 530, 36, BLUE_L, 1, 0.14)

def s9(t):
    tf = wt(9, 'forty'); th = wt(9, 'hundred')
    pawn(380, FLOOR, 300, 'you', 1)
    u = eo(seg(t, tf, th + 1.0))
    n = 76123 + int(73622 * u)
    jar2(800, 440, 0.95, 1.0, 1.0)
    for i in range(6):
        k, a = pop(t, tf + 0.15 * i)
        text('$', 700 + 60 * i, 290 - 40 * k, 40, BLUE_L, a * (1 - u * 0.0), 0.1)
    text(f'${n:,}', 1400, 400, 110, WHITE, 1, 0.03, glow=n > 140000)
    text('40 YEARS', 1400, 530, 36, BLUE_L, 1, 0.14)

def s10(t):
    tn = wt(10, 'nothing'); tt = wt(10, 'time')
    pawn(380, FLOOR, 300, 'you', 1)
    hg(1250, 420, 1.0, 1.3, t * 3)
    jar2(800, 440, 0.4 + 0.5 * seg(t, S(10), E(10) - 0.5), 1.0, 0.9)
    stamp('NOTHING ADDED', 1250, 700, t, tn - 0.1, GREY, 46)
    pill('TIME DOES THE WORK', 800, 260, t, tt - 0.2, 28, BLUE_L, glow=True)

def s11(t):
    tp = wt(11, 'power')
    pawn(300, FLOOR, 280, 'you', 1)
    vals = ['10', '20', '40', '80']
    for i in range(4):
        k, a = pop(t, S(11) + 0.4 * i)
        h = 60 + 70 * i * (1 + 0.45 * (i == 3))
        x = 700 + 280 * i
        line([(x - 80, FLOOR), (x - 80, FLOOR - h), (x + 80, FLOOR - h), (x + 80, FLOOR)], BLUE_L, a, 6, close=True, fill=(BLUE_L, 0.3))
        text(vals[i], x, FLOOR - h - 40, 44, WHITE, a, 0.05)

def s12(t):
    tw = wt(12, 'against')
    pawn(380, FLOOR, 300, 'you', 1)
    jar2(800, 440, 0.7, 1.0, 1.1, col=(1.0, 0.36, 0.36))
    k, a = pop(t, tw - 0.2)
    with at(1350, 420, 1.3 * k): card(1350, 420, 260, 200, a); text('24%', 1350, 400, 90, WHITE, a, 0.05); text('CREDIT CARD', 1350, 500, 28, GREY, a, 0.14)

def s13(t):
    tt = wt(13, 'three')
    pawn(380, FLOOR, 300, 'you', 1)
    u = seg(t, tt - 0.4, tt + 1.4)
    RED = (1.0, 0.36, 0.36)
    jar2(750, 440, 0.3 + 0.3 * min(u * 2, 1), 1.0, 0.8, col=RED, lab='DEBT')
    jar2(1100, 440, 0.6, 1.0, 0.8 + 0.4 * u, col=RED, lab='x2')
    k, a = pop(t, S(13) + 0.05)
    with at(1550, 420, 1.3 * k): calendar(1550, 420, '3 YEARS', a)

def s14(t):
    tb = wt(14, 'bury')
    pawn(380, FLOOR, 300, 'you', 1)
    u = seg(t, S(14) + 0.2, E(14) - 0.3)
    jar2(800, 440 - 120 * u, 0.5 + 0.4 * u, 1.0, 1.0)
    RED = (1.0, 0.36, 0.36)
    y = 440 + 150 * eo(seg(t, tb - 0.4, tb + 0.8))
    jar2(1300, y, 0.8, 1.0, 1.0, col=RED, lab='DEBT')
    line([(1000, FLOOR + 5), (1600, FLOOR + 5)], WHITE, 1, 6)

def s15(t):
    ts = wt(15, 'savings'); ti = wt(15, 'investments'); td = wt(15, 'debt')
    RED = (1.0, 0.36, 0.36)
    pawn(330, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    bank(800, a, 0.95 * k, '0.5%')
    stamp('0.5%', 800, 700, t, S(15) + 0.1, GREY, 44)
    k, a = pop(t, S(15) + 0.25)
    jar2(1230, 430, 0.8, a, 1.0 * k)
    line([(1160, 560), (1200, 520), (1240, 470), (1300, 380)], BLUE_L, a, 6, glow=True)
    stamp('7%', 1230, 700, t, S(15) + 0.3, BLUE_L, 52)
    k, a = pop(t, S(15) + 0.4)
    with at(1640, 430, 1.4 * k):
        line([(1540, 340), (1740, 340), (1740, 480), (1540, 480)], RED, a, 7, close=True, fill=(RED, 0.3))
        line([(1540, 375), (1740, 375)], RED, a, 12); text('24%', 1640, 440, 52, WHITE, a, 0.05)
    stamp('24%', 1640, 700, t, S(15) + 0.45, RED, 52)

def s16(t):
    tb = wt(16, 'seventy')
    pawn(560, FLOOR, 340, 'you', 1)
    jar2(1100, 440, 0.8, 1.0, 1.0, lab='72')
    stamp('72', 1500, 330, t, tb - 0.1, BLUE_L, 90)
    ring(560, FLOOR - 170, 200, t, tb)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16]
register(SCENES)
