"""m59 "Your hourly pay is fake". YOU cyan. Illustrative: $50,000 / 2,080 h = $24.04/h; 2,430 h = $20.58/h; after tax ~$16.46/h."""
import math
from mkit import *
from m36 import tick
from m33 import jar2 as _jar2, hg
from m01 import coin_stack
from m42 import laptopbig
from m54 import lunchbox, salad
RED = (1.0, 0.36, 0.36)

def jar2(x, y, fill, a=1.0, s=1.0, col=BLUE_L, lab='$'):
    with at(x, y + 30, min(s, 1.4)):
        _jar2(x, y + 30, fill, a, 1.0, col, '')
        if lab: text(lab, x, y + 50, 40 if len(lab) <= 4 else 27, WHITE, a, 0.04)

def stack(x, n, a=1.0, k=1.0, lab=''):
    with at(x, FLOOR, 1.7 * min(k, 1.0)):
        coin_stack(x, FLOOR, n, a)
    if lab: text(lab, x, FLOOR + 110, 52, WHITE, a, 0.12, glow=True)

def arrow(x0, x1, y, a, col=BLUE_L):
    line([(x0, y), (x1, y)], col, a, 10); line([(x1 - 40, y - 40), (x1, y), (x1 - 40, y + 40)], col, a, 10)

def car(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 140, y + 40), (x - 140, y - 10), (x - 80, y - 20), (x - 40, y - 70), (x + 70, y - 70), (x + 110, y - 20), (x + 140, y - 10), (x + 140, y + 40)], WHITE, a, 8, close=True, fill=((0.1, 0.14, 0.2), 1.0))
        for dx in (-80, 80):
            line([(dx + x + 28 * math.cos(i / 48 * 6.283), y + 45 + 28 * math.sin(i / 48 * 6.283)) for i in range(49)], BLUE_L, a, 8, close=True)

def tagp(x, y, a=1.0, s=1.0, lab='$160'):
    with at(x, y, s):
        line([(x - 110, y - 50), (x + 60, y - 50), (x + 110, y), (x + 60, y + 50), (x - 110, y + 50)], RED, a, 8, close=True, fill=(RED, 0.3))
        text(lab, x - 10, y, 44, WHITE, a, 0.1)

def shoe(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 120, y + 20), (x + 120, y + 20), (x + 100, y + 80), (x - 100, y + 80)], WHITE, a, 8, close=True, fill=((0.12, 0.18, 0.26), 1.0))
        line([(x - 100, y + 20), (x - 60, y - 50), (x + 60, y - 50), (x + 120, y + 20)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.3))

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    jar2(1250, 430, 0.5, a, 1.4 * k, BLUE_L, '$/HR')
    xmark(1250, 440, 150, 190, seg(t, 0.8, 1.3))
    ring(1250, 440, 250, t, 0.8)

def s1(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    with at(800, 440, 1.3 * k):
        line([(690, 340), (910, 340), (910, 540), (690, 540)], WHITE, a, 8, close=True, fill=((0.1, 0.14, 0.2), 1.0))
        for i in range(4): line([(730, 390 + 35 * i), (870 - 30 * (i % 2), 390 + 35 * i)], GREY, a, 6)
    k2, a2 = pop(t, wt(1, 'actually') - 0.2)
    jar2(1450, 430, 0.5, a2, 1.4 * k2, GREY, '?')
    arrow(1050, 1250, 440, a2)

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    stack(800, 12, a, k, '$50,000')
    k2, a2 = pop(t, wt(2, 'forty') - 0.2)
    with at(1450, 440, 1.3 * k2): calendar(1450, 440, '40 H/WK', a2)

def s3(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    with at(800, 440, 1.5 * k): calendar(800, 440, '52 WKS', a)
    k2, a2 = pop(t, wt(3, 'two') - 0.2)
    hg(1400, 430, a2, 1.6 * k2, t * 2)
    pill('2,080 HOURS', 1400, 760, t, wt(3, 'two'), 34, BLUE_L, glow=True)

def s4(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    stack(800, 12, a, k)
    k1, a1 = pop(t, S(4) + 0.2)
    hg(1150, 430, a1, 1.3 * k1, t * 2)
    k2, a2 = pop(t, wt(4, 'twenty') - 0.2)
    arrow(1300, 1450, 440, a2)
    tagp(1600, 430, a2, 1.2 * min(k2, 1.0), '$24/H')

def s5(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    tagp(800, 430, a, 1.6 * k, '$24/H')
    stack(1250, 8, a, k)
    k2, a2 = pop(t, wt(5, 'steady'))
    tick(1550, 430, 80 * k2, a2)
    pill('STEADY SALARY', 1550, 640, t, wt(5, 'steady'), 30, BLUE_L, glow=True)

def s6(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    clockface(1000, 430, 130 * k, t * 0.6, a)
    k2, a2 = pop(t, wt(6, 'just'))
    with at(1500, 440, 1.5 * k2): text('40 H?', 1500, 440, 90, GREY, a2, 0.1, glow=True)
    xmark(1500, 440, 160, 60, seg(t, wt(6, 'just') + 0.3, wt(6, 'just') + 0.8))

def s7(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    car(900, 520, a, 1.5 * k)
    k2, a2 = pop(t, wt(7, 'hour') - 0.2)
    clockface(1550, 430, 110 * k2, 1.5, a2)
    pill('1 HOUR A DAY', 1550, 640, t, wt(7, 'hour'), 30, GREY)

def s8(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    with at(800, 440, 1.5 * k): calendar(800, 440, '250 DAYS', a)
    k2, a2 = pop(t, wt(8, 'hundred') - 0.2)
    hg(1400, 430, a2, 1.6 * k2, t * 2)
    pill('+250 HOURS', 1400, 760, t, wt(8, 'hundred'), 34, RED)

def s9(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    laptopbig(800, 440, a, 1.6 * min(k, 1))
    k2, a2 = pop(t, wt(9, 'later') - 0.2)
    moon_x = 1350
    clockface(1350, 430, 110 * k2, 5.5, a2)
    pill('+100 HOURS', 1350, 640, t, wt(9, 'another'), 32, RED)

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(10))
    tagp(700, 430, a, 1.4 * k, '$24/H')
    hg(1100, 430, a, 1.2 * k, t * 2)
    k2, a2 = pop(t, wt(10, 'closer') - 0.2)
    arrow(950, 1100, 440, a2)
    tagp(1350, 430, a2, 1.6 * k2, '~$20/H')
    hg(1650, 430, a2, 1.3 * min(k2, 1.0), t * 2)

def s11(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    stack(850, 12, a, k)
    k2, a2 = pop(t, wt(11, 'tax') - 0.2)
    stack(850, 4, a2 * 0.0, k2)
    pill('TAX ~20%', 1450, 440, t, wt(11, 'tax'), 40, RED)
    xmark(900, 450, 120, 200, seg(t, wt(11, 'twenty'), wt(11, 'twenty') + 0.5))

def s12(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    tagp(900, 430, a, 1.8 * k, '~$16/H')
    ring(900, 430, 220, t, S(12) + 0.4)
    stack(1500, 5, a, k)
    hg(1650, 430, a, 1.3 * min(k, 1.0), t * 2)
    k2, a2 = pop(t, wt(12, 'real'))
    pill('REAL PAY', 900, 700, t, wt(12, 'real'), 36, BLUE_L, glow=True)

def s13(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(13) + 0.05)
    clockface(650, 430, 110 * k, t * 0.6, a)
    car(1000, 520, a, 1.0 * k)
    laptopbig(1400, 440, a, 1.2 * min(k, 1))
    pill('EVERYTHING IT TAKES', 1000, 760, t, wt(13, 'everything'), 32, BLUE_L, glow=True)

def s14(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    shoe(700, 420, a, 1.3 * k)
    tagp(700, 700, a, 1.2 * k, 'PRICE')
    k2, a2 = pop(t, wt(14, 'divide') - 0.2)
    arrow(1000, 1200, 440, a2)
    tagp(1550, 430, a2, 1.5 * k2, '~$16/H')

def s15(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    shoe(800, 420, a, 1.5 * k)
    tagp(800, 700, a, 1.2 * k, 'PRICE')
    k2, a2 = pop(t, wt(15, 'never'))
    hg(1450, 430, a2, 1.3 * min(k2, 1.0), t * 2)

def s16(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(16) + 0.05)
    with at(800, 440, 1.4 * k):
        line([(680, 460), (920, 460), (900, 520), (700, 520)], WHITE, a, 8, close=True, fill=((0.12, 0.18, 0.26), 1.0))
        line([(700, 460), (740, 390), (860, 390), (920, 460)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.3))
    tagp(800, 640, a, 1.0 * k, '$160')
    k2, a2 = pop(t, wt(16, 'ten') - 0.2)
    arrow(1050, 1250, 440, a2)
    hg(1500, 430, a2, 1.5 * k2, t * 2)
    pill('~10 HOURS', 1500, 700, t, wt(16, 'ten'), 34, RED)

def s17(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(17) + 0.05)
    shoe(800, 420, a, 1.5 * k)
    tagp(800, 700, a, 1.2 * k, 'PRICE')
    k2, a2 = pop(t, wt(17, 'choosing'))
    tick(1550, 430, 90 * k2, a2)
    pill('NOW YOU CHOOSE', 1550, 640, t, wt(17, 'choosing'), 30, BLUE_L, glow=True)

def s18(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    hg(1250, 430, a, 1.8 * k, t * 2)
    k2, a2 = pop(t, wt(18, 'real'))
    tick(1250, 760, 70 * k2, a2)
    ring(1250, 440, 250, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18]
register(SCENES)
