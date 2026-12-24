"""m43 "Your bank pays you nothing". YOU cyan. Illustrative: $10,000, 0.5% vs 4%."""
import math
from mkit import *
from m36 import tick
from m33 import jar2 as _jar2, bank, calc2
from m01 import coin_stack
from m42 import phonebig, laptopbig
RED = (1.0, 0.36, 0.36)

def jar2(x, y, fill, a=1.0, s=1.0, col=BLUE_L, lab='$'):
    with at(x, y, s):
        _jar2(x, y, fill, a, 1.0, col, '')
        if lab: text(lab, x, y + 20, 40 if len(lab) <= 4 else 30, WHITE, a, 0.04)

def stack(x, n, a=1.0, k=1.0, lab=''):
    with at(x, FLOOR, 1.7 * min(k, 1.0)):
        coin_stack(x, FLOOR, n, a)
    if lab: text(lab, x, FLOOR + 110, 52, WHITE, a, 0.12, glow=True)

def arrow(x0, x1, y, a, col=BLUE_L):
    line([(x0, y), (x1, y)], col, a, 10); line([(x1 - 40, y - 40), (x1, y), (x1 - 40, y + 40)], col, a, 10)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    bank(1250, a, 1.2 * k, '0.5%')
    ring(1250, 400, 280, t, 0.8)

def s1(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    phonebig(1000, 440, a, 1.5 * k, '0.5%')
    k2, a2 = pop(t, wt(1, 'rate'))
    with at(1550, 440, 1.5 * k2): text('RATE?', 1550, 440, 80, BLUE_L, a2, 0.12, glow=True)
    ring(1550, 440, 220, t, wt(1, 'rate'))

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    bank(850, a, 1.0 * k, '')
    k2, a2 = pop(t, wt(2, 'half'))
    with at(1300, 440, 1.8 * k2): text('0.5%', 1300, 440, 100, RED, a2, 0.1, glow=True)
    calendar(1700, 440, 'YEAR', a2)

def s3(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    jar2(800, 430, 1.0, a, 1.5 * k, BLUE_L, '$10,000')
    k2, a2 = pop(t, wt(3, 'fifty') - 0.2)
    arrow(1000, 1200, 430, a2)
    stack(1500, 2, a2, k2, '$50 / YEAR')

def s4(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    jar2(1000, 430, 1.0, a, 1.5 * k, BLUE_L, '')
    k2, a2 = pop(t, wt(4, 'year') - 0.5)
    for i in range(4): calendar(1350 + 120 * i, 460 - 12 * i, '', a2 * 0.8)
    pill('LEFT THERE', 1000, 760, t, wt(4, 'leave'), 32, GREY)

def s5(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    with at(1000, 440, 1.5 * k):
        line([(900, 360), (1100, 360), (1100, 500), (900, 500)], WHITE, a, 8, close=True, fill=((0.1, 0.14, 0.2), 1.0))
        line([(970, 430), (1000, 465), (1050, 395)], BLUE_L, a, 10)
    pill('SAFE AND EASY', 1000, 720, t, wt(5, 'safe'), 32, BLUE_L, glow=True)

def s6(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    laptopbig(750, 440, a, 2.0 * min(k, 1.0))
    jar2(1290, 430, 1.0, a, 1.1 * k, BLUE_L, '$10,000')
    k2, a2 = pop(t, wt(6, 'four'))
    with at(1610, 440, 1.3 * k2): text('4%', 1610, 440, 130, BLUE_L, a2, 0.1, glow=True)
    pill('ONLINE SAVINGS', 1600, 640, t, wt(6, 'online'), 30, BLUE_L, glow=True)

def s7(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    with at(700, 420, 1.3): calendar(700, 420, '10 YRS', a)
    stack(1050, 8, a, k, '$10,511')
    k2, a2 = pop(t, wt(7, 'fourteen') - 0.4)
    stack(1600, 12, a2, k2, '$14,802')

def s8(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    stack(850, 8, a * 0.6, k, '')
    k1, a1 = pop(t, S(8) + 0.2)
    stack(1400, 12, a1, k1, '')
    k2, a2 = pop(t, wt(8, 'four'))
    text('+$4,291', 1125, 780, 90, BLUE_L, a2, 0.1, glow=True)

def s9(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    jar2(800, 430, 1.0, a, 1.4 * k, BLUE_L, '$10,000')
    k2, a2 = pop(t, wt(9, 'one'))
    with at(1400, 430, 1.7 * k2): text('1 RATE', 1400, 430, 100, BLUE_L, a2, 0.1, glow=True)
    xmark(1400, 600, 60, 30, 0)

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    with at(900, 420, 1.9 * k): calendar(900, 420, '20 YRS', a)
    k2, a2 = pop(t, wt(10, 'bigger'))
    arrow(1250, 1550, 430, a2)

def s11(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    stack(850, 9, a, k, '$11,049')
    k2, a2 = pop(t, wt(11, 'twenty') - 0.3)
    stack(1450, 14, a2, k2, '$21,911')

def s12(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    jar2(850, 430, 0.5, a, 1.4 * k, GREY, '')
    k2, a2 = pop(t, wt(12, 'double'))
    jar2(1450, 430, 1.0, a2, 1.6 * k2, BLUE_L, '')
    with at(1150, 430, 1.6 * k2): text('x2', 1150, 430, 120, BLUE_L, a2, 0.1, glow=True)

def s13(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(13) + 0.05)
    bank(1000, a, 1.1 * k, '')
    k2, a2 = pop(t, wt(13, 'donation'))
    with at(1550, 440, 1.2 * k2):
        line([(1450, 400), (1650, 400), (1650, 520), (1450, 520)], BLUE_L, a2, 8, close=True, fill=(BLUE_L, 0.3), glow=True)
        line([(1550, 400), (1550, 520)], WHITE, a2, 8); line([(1450, 460), (1650, 460)], WHITE, a2, 8)
    pill('DONATION', 1550, 680, t, wt(13, 'donation'), 32, RED)

def s14(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    phonebig(900, 440, a, 1.4 * k, 'RATES')
    k2, a2 = pop(t, wt(14, 'compare'))
    laptopbig(1450, 440, a2, 1.4 * k2)
    pill('COMPARE', 1180, 720, t, wt(14, 'compare'), 32, BLUE_L, glow=True)

def s15(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    clockface(900, 420, 130 * k, 5.5, a)
    moon_x = 1350
    k2, a2 = pop(t, wt(15, 'evening'))
    arrow(1050, 1250, 420, a2)
    jar2(1550, 430, 1.0, a2, 1.4 * k2, BLUE_L, '')

def s16(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    bank(1250, a, 1.2 * k, '4%')
    k2, a2 = pop(t, wt(16, 'more'))
    tick(1250, 760, 70 * k2, a2)
    ring(1250, 400, 280, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16]
register(SCENES)
