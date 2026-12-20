"""m53 "Start now, not later". YOU cyan. Illustrative: $200/mo at 7%, age 25 vs 35."""
import math
from mkit import *
from m36 import tick
from m33 import jar2 as _jar2, hg
from m01 import coin_stack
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

def flag(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x, y + 130), (x, y - 130)], WHITE, a, 8)
        line([(x, y - 130), (x + 150, y - 95), (x, y - 60)], col, a, 8, close=True, fill=(col, 0.5), glow=True)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    with at(1250, 440, 1.5 * k): calendar(1250, 440, 'NOW', a)
    ring(1250, 440, 250, t, 0.8)
    xmark(1700, 440, 80, 80, 0)

def s1(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    with at(800, 440, 1.5 * k): calendar(800, 440, '10 YRS', a)
    k2, a2 = pop(t, wt(1, 'harmless'))
    tick(1400, 430, 80 * k2, a2)
    pill('SOUNDS HARMLESS', 1400, 640, t, wt(1, 'harmless'), 30, GREY)

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    hg(800, 430, a, 1.7 * k, t * 2)
    k2, a2 = pop(t, wt(2, 'busy'))
    for i in range(3): calendar(1250 + 170 * i, 440 - 10 * i, '', a2 * 0.8)
    pill('BUSY', 1400, 720, t, wt(2, 'busy'), 30, GREY)

def s3(t):
    pawn(300, FLOOR, 270, 'you', 1)
    labs = (('MORE $', 'earn'), ('MORE TIME', 'time'), ('NEXT YEAR', 'next'))
    for i, (lab, w) in enumerate(labs):
        k, a = pop(t, wt(3, w) - 0.2)
        x = 750 + 400 * i
        if i == 0: stack(x, 6, a, k)
        elif i == 1: hg(x, 430, a, 1.5 * k, t)
        else: calendar(x, 430, 'NEXT', a)
        pill(lab, x, 850 if i == 0 else 700, t, wt(3, w), 28, GREY)

def s4(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    stack(1000, 4, a, k)
    pill('LIFE IS EXPENSIVE', 1000, 800, t, wt(4, 'expensive'), 30, GREY)
    k2, a2 = pop(t, wt(4, 'fine'))
    tick(1500, 430, 80 * k2, a2)

def s5(t):
    pawn(520, FLOOR, 300, 'you', 1)
    pawn(1500, FLOOR, 300, 'grey', 1)
    k, a = pop(t, S(5) + 0.05)
    stack(1000, 5, a, k, '$200 / MO')
    arrow(1150, 1250, 430, a)

def s6(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    with at(800, 440, 1.4 * k): calendar(800, 440, 'AGE 25', a)
    k2, a2 = pop(t, wt(6, 'stops') - 0.3)
    arrow(1050, 1250, 440, a2)
    with at(1550, 440, 1.4 * k2): calendar(1550, 440, 'AGE 65', a2)

def s7(t):
    pawn(1700, FLOOR, 270, 'grey', 1)
    k, a = pop(t, S(7) + 0.05)
    with at(500, 440, 1.4 * k): calendar(500, 440, 'AGE 35', a)
    k2, a2 = pop(t, wt(7, 'same') - 0.2)
    stack(1000, 5, a2, k2, '$200 / MO')
    k3, a3 = pop(t, wt(7, 'thirty'))
    with at(1350, 440, 1.2 * k3): calendar(1350, 440, '30 YRS', a3)

def s8(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    with at(800, 440, 1.3 * k): calendar(800, 440, '40 YRS', a)
    k2, a2 = pop(t, wt(8, 'five') - 0.3)
    jar2(1450, 430, 1.0, a2, 1.4 * k2, BLUE_L, '$524,963')

def s9(t):
    pawn(1700, FLOOR, 270, 'grey', 1)
    k, a = pop(t, S(9) + 0.05)
    with at(500, 440, 1.3 * k): calendar(500, 440, '30 YRS', a)
    k2, a2 = pop(t, wt(9, 'two') - 0.3)
    jar2(1150, 430, 0.45, a2, 1.4 * k2, GREY, '$243,994')

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    jar2(800, 430, 1.0, a, 1.2 * k, BLUE_L, '')
    k1, a1 = pop(t, S(10) + 0.2)
    jar2(1350, 430, 0.45, a1, 1.2 * k1, GREY, '')
    k2, a2 = pop(t, wt(10, 'eighty') - 0.3)
    text('-$280,968', 1075, 780, 80, RED, a2, 0.1, glow=True)

def s11(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    stack(800, 10, a, k, '$96,000')
    k2, a2 = pop(t, wt(11, 'only') - 0.2)
    stack(1400, 8, a2, k2, '$72,000')
    text('+$24,000', 1100, 330, 70, BLUE_L, a2, 0.1, glow=True)

def s12(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    hg(800, 430, a, 1.7 * k, t * 2)
    k2, a2 = pop(t, wt(12, 'worth'))
    arrow(1000, 1200, 430, a2)
    jar2(1500, 430, 1.0, a2, 1.4 * k2, BLUE_L, '')

def s13(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(13) + 0.05)
    with at(800, 440, 1.2 * k): calendar(800, 440, 'YEAR', a)
    k2, a2 = pop(t, wt(13, 'finish') - 0.3)
    flag(1000 + 600 * seg(t, wt(13, 'finish'), wt(13, 'finish') + 2), 440, a2, 1.2 * k2)

def s14(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    hg(1000, 430, a, 1.8 * k, t * 2)
    k2, a2 = pop(t, wt(14, 'buy'))
    xmark(1550, 430, 110, 110, seg(t, wt(14, 'buy'), wt(14, 'buy') + 0.5))
    stack(1550, 5, a2 * 0.6, k2)

def s15(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    stack(800, 7, a, k, '$50 / MO')
    k2, a2 = pop(t, wt(15, 'start') - 0.3)
    arrow(1050, 1250, 440, a2)
    jar2(1550, 430, 0.3, a2, 1.4 * k2, BLUE_L, '')

def s16(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(16) + 0.05)
    stack(900, 7, a, k, '$50 / MO')
    jar2(1400, 430, 0.3, a, 1.3 * k, BLUE_L, '')
    k2, a2 = pop(t, wt(16, 'starts') - 0.3)
    tick(1750, 430, 90 * k2, a2)
    pill('IT STARTS', 1400, 780, t, wt(16, 'starts'), 34, BLUE_L, glow=True)

def s17(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    with at(1250, 440, 1.5 * k): calendar(1250, 440, 'NOW', a)
    k2, a2 = pop(t, wt(17, 'now'))
    tick(1250, 760, 70 * k2, a2)
    ring(1250, 440, 250, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17]
register(SCENES)
