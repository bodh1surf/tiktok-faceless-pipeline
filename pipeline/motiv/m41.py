"""m41 "Your loan term costs thousands". YOU cyan. Illustrative: $30,000 at 6%."""
import math
from mkit import *
from m36 import tick
from m33 import jar2 as _jar2, bank, calc2, hg
from m34 import tag5
from m42 import laptopbig
from m61 import page
RED = (1.0, 0.36, 0.36)

def jar2(x, y, fill, a=1.0, s=1.0, col=BLUE_L, lab='$'):
    with at(x, y, s):
        _jar2(x, y, fill, a, 1.0, col, '')
        if lab: text(lab, x, y + 20, 46, WHITE, a, 0.05)

def stack(x, n, a=1.0, k=1.0, lab=''):
    with at(x, FLOOR, 2.2 * k):
        coin_stack(x, FLOOR, n, a)
    if lab: pill(lab, x, FLOOR + 110, 99, 0, 36, BLUE_L, glow=True) if False else text(lab, x, FLOOR + 110, 52, WHITE, a, 0.12, glow=True)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    jar2(1250, 420, 0.7, a, 1.4 * k, BLUE_L, '$30K')
    k2, a2 = pop(t, 0.5)
    page(1700, 420, a2, 1.0 * k2, 4)
    ring(1250, 420, 280, t, 0.8)

def s1(t):
    pawn(300, FLOOR, 270, 'you', 1)
    labs = (('$30K', BLUE_L, 700), ('6%', BLUE_L, 1100), ('YEARS', RED, 1500))
    for i, (lab, col, x) in enumerate(labs):
        k, a = pop(t, S(1) + 0.1 + 0.35 * i)
        tag5(x, 430, lab, a, 1.8 * k, col)
    k, a = pop(t, wt(1, 'apart'))
    xmark(1500, 430, 170, 90, seg(t, wt(1, 'apart'), wt(1, 'apart') + 0.5))

def s2(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    bank(1000, a, 1.1 * k, '')
    k2, a2 = pop(t, wt(2, 'monthly'))
    with at(1600, 420, 1.2 * k2): calendar(1600, 420, 'MONTH', a2)
    line([(1250, 520), (1450, 520)], BLUE_L, a2, 10); line([(1410, 480), (1460, 520), (1410, 560)], BLUE_L, a2, 10)

def s3(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    jar2(1000, 430, 0.8, a, 1.5 * k, BLUE_L, '$30K')
    k2, a2 = pop(t, wt(3, 'six'))
    tag5(1550, 430, '6%', a2, 1.8 * k2, BLUE_L)

def s4(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    laptopbig(700, 440, a, 1.2 * k)
    bank(1150, a, 0.8 * k, '')
    k2, a2 = pop(t, wt(4, 'years'))
    with at(1650, 420, 1.4 * k2): calendar(1650, 420, 'YEARS', a2)
    ring(1650, 420, 230, t, wt(4, 'years'))

def s5(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    with at(800, 420, 1.6 * k): calendar(800, 420, '10 YRS', a)
    k2, a2 = pop(t, wt(5, 'three'))
    stack(1400, 11, a2, k2, '$333')
    pill('PER MONTH', 1400, 800, t, wt(5, 'month'), 32, GREY)

def s6(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    jar2(800, 430, 0.75, a, 1.5 * k, BLUE_L, '$40K')
    k2, a2 = pop(t, wt(6, 'interest') - 0.2)
    jar2(1350, 430, 0.25, a2, 1.5 * k2, RED, '$10K')
    pill('INTEREST', 1350, 760, t, wt(6, 'interest'), 32, RED)
    pill('TOTAL', 800, 760, t, wt(6, 'total'), 32, BLUE_L)

def s7(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    with at(900, 420, 1.7 * k): calendar(900, 420, '20 YRS', a)
    k2, a2 = pop(t, wt(7, 'stretch'))
    hg(1500, 430, a2, 1.4 * k2, t * 2)

def s8(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    stack(800, 11, a * 0.35, k, '$333')
    k0, a0 = pop(t, S(8) + 0.6)
    stack(1300, 7, a0, k0, '$215')
    k2, a2 = pop(t, wt(8, 'easier'))
    tick(1700, 430, 80 * k2, a2)

def s9(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    jar2(800, 430, 0.75, a * 0.5, 1.4 * k, GREY, '$40K')
    k2, a2 = pop(t, wt(9, 'climbs') - 0.2)
    jar2(1350, 430, 1.0, a2, 1.6 * k2, BLUE_L, '$52K')
    line([(980, 430), (1150, 430)], BLUE_L, a2, 10); line([(1110, 390), (1160, 430), (1110, 470)], BLUE_L, a2, 10)

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    jar2(800, 430, 0.5, a, 1.5 * k, RED, '$21K')
    k2, a2 = pop(t, wt(10, 'eleven'))
    tag5(1400, 430, '+$11K', a2, 2.0 * k2, RED)
    pill('SAME LOAN', 1400, 650, t, wt(10, 'same'), 32, GREY)

def s11(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    stack(900, 7, a, k, '$215')
    xmark(900, 430, 220, 160, seg(t, wt(11, 'cheaper'), wt(11, 'cheaper') + 0.5))
    k2, a2 = pop(t, wt(11, 'slower'))
    hg(1500, 430, a2, 1.5 * k2, t * 2)

def s12(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    stack(800, 5, a, k, '$118')
    k2, a2 = pop(t, wt(12, 'rented') - 0.4)
    bank(1450, a2, 0.9 * k2, '')
    line([(1000, 520), (1200, 520)], BLUE_L, a2, 10); line([(1160, 480), (1210, 520), (1160, 560)], BLUE_L, a2, 10)
    pill('RENTED', 1450, 760, t, wt(12, 'rented'), 34, RED)

def s13(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(13) + 0.05)
    stack(900, 4, a, k, '+$50')
    k2, a2 = pop(t, wt(13, 'shortens') - 0.3)
    stack(1400, 9, a2 * 0.6, k2)
    jar2(1700, 430, 0.5, a2, 1.2 * k2, BLUE_L, '')
    ring(1400, 430, 200, t, wt(13, 'shortens'))

def s14(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    calc2(1000, 440, 'TOTAL', a, 1.4 * k)
    k2, a2 = pop(t, wt(14, 'before'))
    tick(1550, 430, 80 * k2, a2)

def s15(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    page(800, 440, a, 1.5 * k, 3); pill('10 YRS', 800, 740, t, S(15) + 0.2, 30, BLUE_L)
    k2, a2 = pop(t, wt(15, 'both'))
    page(1300, 440, a2, 1.5 * k2, 3); pill('20 YRS', 1300, 740, t, wt(15, 'both'), 30, GREY)

def s16(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    jar2(1250, 430, 0.6, a, 1.6 * k, BLUE_L, '')
    k2, a2 = pop(t, wt(16, 'choose'))
    tick(1250, 760, 70 * k2, a2)
    ring(1250, 430, 250, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16]
register(SCENES)
