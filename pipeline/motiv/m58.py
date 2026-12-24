"""m58 "Save ten percent". YOU cyan. Illustrative: $300/mo at 7%."""
import math
from mkit import *
from m36 import tick
from m33 import jar2 as _jar2, bank, calc2
from m34 import cup, tag5
from m01 import coin_stack
from m42 import phonebig, laptopbig
from m49 import door
RED = (1.0, 0.36, 0.36)

def jar2(x, y, fill, a=1.0, s=1.0, col=BLUE_L, lab='$'):
    with at(x, y + 30, min(s, 1.4)):
        _jar2(x, y + 30, fill, a, 1.0, col, '')
        if lab: text(lab, x, y + 50, 40 if len(lab) <= 4 else 28, WHITE, a, 0.04)

def stack(x, n, a=1.0, k=1.0, lab=''):
    with at(x, FLOOR, 1.7 * min(k, 1.0)):
        coin_stack(x, FLOOR, n, a)
    if lab: text(lab, x, FLOOR + 110, 52, WHITE, a, 0.12, glow=True)

def arrow(x0, x1, y, a, col=BLUE_L):
    line([(x0, y), (x1, y)], col, a, 10); line([(x1 - 40, y - 40), (x1, y), (x1 - 40, y + 40)], col, a, 10)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    jar2(1250, 430, 0.5, a, 1.4 * k, BLUE_L, '10%')
    ring(1250, 440, 250, t, 0.8)
    pawn(1750, FLOOR, 220, 'grey', a * 0.9)

def s1(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    with at(800, 440, 1.3 * k): calendar(800, 440, 'EASY', a)
    xmark(800, 440, 150, 150, seg(t, wt(1, 'not'), wt(1, 'not') + 0.5))
    k2, a2 = pop(t, wt(1, 'earn') - 0.3)
    stack(1250, 7, a2 * 0.8, k2)
    xmark(1250, 450, 130, 160, seg(t, wt(1, 'earn'), wt(1, 'earn') + 0.5))
    k3, a3 = pop(t, wt(1, 'now') - 0.2)
    with at(1700, 440, 1.5 * k3): text('NOW', 1700, 440, 80, BLUE_L, a3, 0.12, glow=True)

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    jar2(850, 430, 0.5, a, 1.4 * k, BLUE_L, '10%')
    k2, a2 = pop(t, wt(2, 'why'))
    pawn(1450, FLOOR, 270, 'grey', a2)
    with at(1450, 300, 1.4 * k2): text('?', 1450, 300, 100, GREY, a2, 0.1, glow=True)

def s3(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    jar2(800, 430, 0.5, a, 1.3 * k, BLUE_L, '10%')
    k2, a2 = pop(t, wt(3, 'fun') - 0.3)
    arrow(1000, 1200, 440, a2, RED)
    cup(1550, 430, a2, 1.8 * k2)
    xmark(1550, 450, 150, 170, seg(t, wt(3, 'fun'), wt(3, 'fun') + 0.5))

def s4(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    with at(800, 440, 1.5 * k): calendar(800, 440, 'LATER', a)
    k2, a2 = pop(t, wt(4, 'spend') - 0.3)
    stack(1300, 8, a2, k2)
    xmark(1300, 440, 140, 180, seg(t, wt(4, 'spend') + 0.2, wt(4, 'spend') + 0.7))

def s5(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    cup(1000, 430, a, 1.8 * k)
    k2, a2 = pop(t, wt(5, 'living'))
    tick(1550, 430, 80 * k2, a2)
    pill('MONEY IS FOR LIVING', 1300, 700, t, wt(5, 'living'), 28, BLUE_L, glow=True)

def s6(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    with at(800, 440, 1.3 * k): calendar(800, 440, 'MONTH', a)
    k2, a2 = pop(t, wt(6, 'three') - 0.2)
    stack(1300, 12, a2 * 0.7, k2, '$3,000')
    k3, a3 = pop(t, wt(6, 'saves'))
    stack(1700, 5, a3, k3, '$300')

def s7(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    stack(800, 5, a, k, '$300')
    k2, a2 = pop(t, wt(7, 'ten') - 0.2)
    cup(1400, 430, a2, 1.8 * k2)
    pill('~$10 A DAY', 1400, 700, t, wt(7, 'ten'), 34, BLUE_L, glow=True)

def s8(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    stack(800, 5, a, k)
    k2, a2 = pop(t, wt(8, 'remember'))
    for i in range(3):
        with at(1250 + 190 * i, 440, 1.0): text('?', 1250 + 190 * i, 440, 120, GREY, a2 * (1 - 0.2 * i), 0.1, glow=True)
    pill('THINGS YOU CAN\'T REMEMBER', 1450, 700, t, wt(8, 'remember'), 28, GREY)

def s9(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    with at(800, 440, 1.5 * k): calendar(800, 440, '10 YRS', a)
    k2, a2 = pop(t, wt(9, 'fifty') - 0.3)
    jar2(1450, 430, 0.4, a2, 1.4 * k2, BLUE_L, '$51,925')

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    with at(800, 440, 1.6 * k): calendar(800, 440, '20 YRS', a)
    k2, a2 = pop(t, wt(10, 'hundred') - 0.3)
    jar2(1450, 430, 0.7, a2, 1.4 * k2, BLUE_L, '$156,278')

def s11(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    with at(800, 440, 1.7 * k): calendar(800, 440, '30 YRS', a)
    k2, a2 = pop(t, wt(11, 'three') - 0.3)
    jar2(1450, 430, 1.0, a2, 1.4 * k2, BLUE_L, '$365,991')

def s12(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    stack(800, 9, a, k, '$108,000')
    k2, a2 = pop(t, wt(12, 'only') - 0.2)
    pill('PAID IN', 800, 850, t, wt(12, 'paid'), 30, GREY)
    jar2(1450, 430, 1.0, a2 * 0.5, 1.4 * k2, GREY, '')

def s13(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(13) + 0.05)
    jar2(800, 430, 0.3, a, 1.3 * k, GREY, '$108,000')
    k2, a2 = pop(t, wt(13, 'other') - 0.2)
    jar2(1400, 430, 0.7, a2, 1.4 * k2, BLUE_L, '$257,991')
    pill('THE MONEY WORKING', 1400, 780, t, wt(13, 'working'), 28, BLUE_L, glow=True)

def s14(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    stack(1000, 12, a * 0.5, k)
    xmark(1000, 450, 150, 200, seg(t, wt(14, 'earning'), wt(14, 'earning') + 0.5))
    k2, a2 = pop(t, wt(14, 'keeping') - 0.2)
    jar2(1550, 430, 0.5, a2, 1.4 * k2, BLUE_L, '')

def s15(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    bank(800, a, 0.9 * k, '')
    k2, a2 = pop(t, wt(15, 'leave') - 0.2)
    arrow(1050, 1300, 440, a2)
    jar2(1600, 430, 0.5, a2, 1.4 * k2, BLUE_L, '')
    pill('PAYDAY', 800, 800, t, wt(15, 'paid'), 30, GREY)

def s16(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(16) + 0.05)
    jar2(1000, 430, 0.5, a, 1.4 * k, BLUE_L, '')
    k2, a2 = pop(t, wt(16, 'never') - 0.2)
    phonebig(1550, 440, a2 * 0.6, 1.3 * k2, 'SAVED')
    xmark(1550, 440, 110, 180, seg(t, wt(16, 'never'), wt(16, 'never') + 0.5))

def s17(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(17) + 0.05)
    phonebig(1000, 440, a, 1.4 * k, 'AUTO')
    k2, a2 = pop(t, wt(17, 'beats'))
    tick(1550, 430, 90 * k2, a2)
    pill('AUTOMATIC', 1550, 640, t, wt(17, 'automatic'), 34, BLUE_L, glow=True)

def s18(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    jar2(1250, 430, 0.6, a, 1.4 * k, BLUE_L, '10%')
    k2, a2 = pop(t, wt(18, 'always'))
    tick(1250, 760, 70 * k2, a2)
    ring(1250, 440, 250, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18]
register(SCENES)
