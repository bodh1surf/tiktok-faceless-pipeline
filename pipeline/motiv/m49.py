"""m49 "Your unused gym costs thousands". YOU cyan. Illustrative: $40/mo, 7%."""
import math
from mkit import *
from m36 import tick
from m33 import jar2 as _jar2
from m34 import tag5
from m01 import coin_stack
from m56 import loop, dumbbell
from m42 import phonebig
RED = (1.0, 0.36, 0.36)

def jar2(x, y, fill, a=1.0, s=1.0, col=BLUE_L, lab='$'):
    with at(x, y, s):
        _jar2(x, y, fill, a, 1.0, col, '')
        if lab: text(lab, x, y + 20, 40 if len(lab) <= 4 else 27, WHITE, a, 0.04)

def member(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        card(x, y, 300, 190, a)
        line([(x - 110, y - 50), (x - 20, y - 50)], col, a, 8); line([(x - 110, y), (x + 60, y)], GREY, a, 6); line([(x - 110, y + 40), (x + 20, y + 40)], GREY, a, 6)
        line([(x + 60 + 30 * math.cos(i / 48 * 6.283), y - 55 + 30 * math.sin(i / 48 * 6.283)) for i in range(49)], col, a, 6, close=True)

def door(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 90, y + 150), (x - 90, y - 150), (x + 90, y - 150), (x + 90, y + 150)], WHITE, a, 8, close=True, fill=((0.1, 0.14, 0.2), 1.0))
        line([(x + 50, y), (x + 50, y + 10)], BLUE_L, a, 14)

def stack(x, n, a=1.0, k=1.0, lab='', col=None):
    with at(x, FLOOR, 2.0 * k):
        coin_stack(x, FLOOR, n, a)
    if lab: text(lab, x, FLOOR + 110, 52, WHITE, a, 0.12, glow=True)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    dumbbell(1250, 440, a, 2.0 * k)
    k2, a2 = pop(t, 0.7)
    stack(1700, 6, a2, k2)
    ring(1250, 440, 260, t, 0.8)

def s1(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    dumbbell(780, 440, a, 1.5 * k)
    xmark(780, 440, 190, 130, seg(t, wt(1, 'not'), wt(1, 'not') + 0.5))
    k2, a2 = pop(t, wt(1, 'membership') - 0.1)
    member(1400, 440, a2, 1.4 * k2)

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    stack(750, 4, a, k, '$40')
    pill('PER MONTH', 750, 860, t, wt(2, 'month'), 30, GREY)
    k2, a2 = pop(t, wt(2, 'twice'))
    door(1400, 440, a2, 1.2 * k2)
    for i in range(2): tick(1650 + 90 * i, 400, 40 * k2, a2)

def s3(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    member(900, 440, a, 1.5 * k)
    k2, a2 = pop(t, wt(3, 'renews'))
    loop(1500, 440, 130 * k2, a2, t * 2.0)
    pill('AUTO-RENEWS', 1500, 700, t, wt(3, 'renews'), 30, BLUE_L, glow=True)

def s4(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    dumbbell(1000, 440, a * 0.9, 1.8 * k, GREY)
    k2, a2 = pop(t, S(4) + 0.15)
    clockface(1550, 420, 110 * k2, t * 0.4, a2)
    pill('MEANT TO', 1000, 700, t, wt(4, 'meant'), 32, GREY)

def s5(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    stack(700, 3, a, k, '$40')
    k1, a1 = pop(t, wt(5, 'four') - 0.1)
    line([(960, 430), (1160, 430)], BLUE_L, a1, 10); line([(1120, 390), (1170, 430), (1120, 470)], BLUE_L, a1, 10)
    stack(1500, 12, a1, k1, '$480')
    pill('PER YEAR', 1500, 800, t, wt(5, 'year'), 30, GREY)

def s6(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    with at(800, 430, 1.7 * k): calendar(800, 430, '10 YRS', a)
    k2, a2 = pop(t, wt(6, 'forty'))
    jar2(1400, 430, 0.5, a2, 1.6 * k2, RED, '$4,800')

def s7(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    door(1200, 440, a, 1.3 * k)
    pawn(800 + 300 * seg(t, S(7) + 0.2, S(7) + 2.0), FLOOR, 250, 'grey', a * 0.8)

def s8(t):
    pawn(420, FLOOR, 320, 'grey', 1)
    k, a = pop(t, S(8) + 0.05)
    member(1000, 440, a, 1.5 * k, RED)
    k2, a2 = pop(t, wt(8, 'counting'))
    loop(1550, 440, 120 * k2, a2, t * 2.0)
    pill("HOPING YOU DON'T CANCEL", 1300, 720, t, wt(8, 'cancel'), 28, RED)

def s9(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    member(700, 440, a, 1.2 * k)
    xmark(700, 440, 170, 110, seg(t, wt(9, 'cancels'), wt(9, 'cancels') + 0.5))
    k2, a2 = pop(t, wt(9, 'invests'))
    line([(950, 440), (1150, 440)], BLUE_L, a2, 10); line([(1110, 400), (1160, 440), (1110, 480)], BLUE_L, a2, 10)
    jar2(1500, 430, 0.3, a2, 1.5 * k2, BLUE_L, '$40')

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    with at(800, 430, 1.5 * k): calendar(800, 430, '10 YRS', a)
    k2, a2 = pop(t, wt(10, 'sixty') - 0.2)
    jar2(1400, 430, 0.6, a2, 1.7 * k2, BLUE_L, '$6,632')

def s11(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    with at(800, 430, 1.7 * k): calendar(800, 430, '20 YRS', a)
    k2, a2 = pop(t, wt(11, 'nineteen') - 0.2)
    jar2(1450, 430, 1.0, a2, 1.8 * k2, BLUE_L, '$19,678')

def s12(t):
    pawn(520, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    line([(850, FLOOR + 10), (1350, FLOOR + 10), (1400, FLOOR + 60), (800, FLOOR + 60)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.3))
    for dx in (-60, 60): line([(1050 + dx - 60, FLOOR - 10), (1050 + dx + 40, FLOOR - 10), (1050 + dx + 70, FLOOR - 50), (1050 + dx - 60, FLOOR - 50)], WHITE, a, 8, close=True, fill=((0.12, 0.18, 0.26), 1.0))
    k2, a2 = pop(t, wt(12, 'free'))
    pill('FREE', 1550, 430, t, wt(12, 'free'), 50, BLUE_L, glow=True)
    tick(1550, 560, 70 * k2, a2)

def s13(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, S(13) + 0.05)
    member(1100, 440, a * 0.6, 1.4 * k, GREY)
    xmark(1100, 440, 190, 130, seg(t, wt(13, 'need'), wt(13, 'need') + 0.5))
    k2, a2 = pop(t, wt(13, 'decision'))
    tick(1650, 440, 90 * k2, a2)

def s14(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    phonebig(1000, 440, a, 1.5 * k, 'BANK')
    k2, a2 = pop(t, wt(14, 'cancel'))
    xmark(1500, 440, 130, 130, seg(t, wt(14, 'cancel'), wt(14, 'cancel') + 0.5))
    member(1500, 440, a2 * 0.7, 1.0)

def s15(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    loop(750, 440, 130 * k, a, t * 2.0)
    for i in range(3):
        k2, a2 = pop(t, wt(15, 'repeats') + 0.25 * i)
        calendar(1150 + 220 * i, 440 - 20 * i, '$', a2)

def s16(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(16) + 0.05)
    dumbbell(1000, 440, a, 1.8 * k)
    k2, a2 = pop(t, wt(16, 'earn'))
    stack(1550, 4, a2, k2, '$40')
    tick(1800, 400, 60 * k2, a2)

def s17(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    jar2(1250, 430, 0.8, a, 1.7 * k, BLUE_L, '')
    k2, a2 = pop(t, wt(17, 'fix'))
    tick(1250, 760, 70 * k2, a2)
    ring(1250, 430, 260, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17]
register(SCENES)
