"""m48 "Ask for the raise". YOU cyan. Illustrative: $3,000/yr raise invested at 7%."""
import math
from mkit import *
from m36 import tick
from m33 import jar2 as _jar2, bank, calc2, chart, hg
from m01 import coin_stack
from m42 import laptopbig, deskbig
from m61 import page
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
    stack(1250, 9, a, k, '+$3,000')
    ring(1250, 440, 260, t, 0.8)

def s1(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    laptopbig(800, 440, a, 1.8 * min(k, 1))
    k2, a2 = pop(t, wt(1, 'hope') - 0.3)
    pawn(1450, FLOOR, 270, 'grey', a2)
    with at(1450, 300, 1.4 * k2): text('?', 1450, 300, 100, GREY, a2, 0.1, glow=True)

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    with at(850, 440, 1.4 * k): 
        line([(750, 340), (950, 340), (950, 480), (880, 480), (850, 540), (840, 480), (750, 480)], GREY, a, 8, close=True, fill=((0.1, 0.12, 0.16), 1.0))
    pill('AWKWARD', 850, 720, t, wt(2, 'awkward'), 32, GREY)
    clockface(1150, 430, 100, t * 0.5, a)
    k2, a2 = pop(t, wt(2, 'greedy'))
    stack(1450, 5, a2 * 0.6, k2)
    xmark(1450, 450, 140, 160, seg(t, wt(2, 'greedy'), wt(2, 'greedy') + 0.5))

def s3(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    door(1000, 440, a, 1.3 * k)
    k2, a2 = pop(t, wt(3, 'worth'))
    stack(1550, 7, a2, k2)
    pill('ONE TALK', 1000, 760, t, wt(3, 'conversation'), 32, BLUE_L, glow=True)

def s4(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    page(800, 440, a, 1.5 * k, 3)
    k2, a2 = pop(t, wt(4, 'three'))
    stack(1350, 9, a2, k2, '+$3,000')
    pill('PER YEAR', 1350, 850, t, wt(4, 'year'), 30, GREY)

def tok(x, y, ok, a=1.0, s=1.0):
    col = BLUE_L if ok else RED
    with at(x, y, s):
        line([(x + 100 * math.cos(i / 48 * 6.283), y + 100 * math.sin(i / 48 * 6.283)) for i in range(49)], col, a, 10, close=True, fill=(col, 0.2), glow=True)
        if ok: tick(x, y, 55, a, col)
        else: xmark(x, y, 55, 55, a)

def s5(t):
    pawn(300, FLOOR, 270, 'you', 1)
    pawn(1650, FLOOR, 270, 'grey', 1)
    k, a = pop(t, S(5) + 0.05)
    tok(800, 440, False, a, 1.5 * k)
    k2, a2 = pop(t, wt(5, 'yes'))
    tok(1250, 440, True, a2, 1.5 * k2)
    k3, a3 = pop(t, wt(5, 'middle'))
    pill('MIDDLE', 1025, 700, t, wt(5, 'middle'), 32, GREY)

def s6(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    stack(850, 9, a, k, '$3,000 / YR')
    k2, a2 = pop(t, wt(6, 'fifty') - 0.3)
    arrow(1100, 1300, 430, a2)
    with at(1550, 440, 1.2 * k2): calendar(1550, 440, 'MONTH', a2)
    text('$250', 1550, 660, 60, WHITE, a2, 0.1, glow=True)

def s7(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    stack(800, 9, a, k)
    arrow(1000, 1200, 430, a)
    jar2(1500, 430, 0.4, a, 1.5 * k, BLUE_L, '')
    k2, a2 = pop(t, wt(7, 'invests'))
    with at(1500, 700, 1.2 * k2): text('7%', 1500, 740, 70, BLUE_L, a2, 0.1, glow=True)

def s8(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    with at(800, 420, 1.5 * k): calendar(800, 420, '10 YRS', a)
    k2, a2 = pop(t, wt(8, 'forty') - 0.3)
    jar2(1450, 430, 0.6, a2, 1.7 * k2, BLUE_L, '$41,449')

def s9(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    door(1000, 440, a, 1.3 * k)
    xmark(1000, 440, 100, 100, 0)
    k2, a2 = pop(t, wt(9, 'conversation'))
    pill('ONE CONVERSATION', 1000, 760, t, wt(9, 'conversation'), 32, BLUE_L, glow=True)
    tick(1550, 440, 80 * k2, a2)

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    with at(800, 420, 1.7 * k): calendar(800, 420, '35 YRS', a)
    k2, a2 = pop(t, wt(10, 'four') - 0.3)
    jar2(1450, 430, 1.0, a2, 1.8 * k2, BLUE_L, '$414,711')

def s11(t):
    pawn(520, FLOOR, 330, 'grey', 1)
    k, a = pop(t, S(11) + 0.05)
    jar2(1100, 430, 1.0, a * 0.6, 1.5 * k, GREY, '$414,711')
    k2, a2 = pop(t, wt(11, 'table'))
    line([(850, FLOOR - 10), (1450, FLOOR - 10)], WHITE, a2, 10)
    xmark(1100, 430, 200, 200, seg(t, wt(11, 'table'), wt(11, 'table') + 0.5))

def s12(t):
    pawn(300, FLOOR, 270, 'you', 1)
    for i in range(3):
        k, a = pop(t, S(12) + 0.1 + 0.4 * i)
        line([(700 + 250 * i, FLOOR - 70 * i), (900 + 250 * i, FLOOR - 70 * i), (900 + 250 * i, FLOOR - 70 * (i + 1)), (700 + 250 * i, FLOOR - 70 * (i + 1))], BLUE_L if i == 2 else WHITE, a, 6, close=True, fill=((0.08, 0.14, 0.22), 1.0))
    k2, a2 = pop(t, wt(12, 'stack'))
    pill('RAISES STACK', 1250, 330, t, wt(12, 'stack'), 32, BLUE_L, glow=True)

def s13(t):
    pawn(420, FLOOR, 320, 'you', 1)
    pawn(1400, FLOOR, 320, 'grey', 1)
    k, a = pop(t, S(13) + 0.05)
    with at(900, 440, 1.5 * k): page(900, 440, a, 1.0, 3)
    xmark(900, 440, 150, 190, seg(t, wt(13, "won't"), wt(13, "won't") + 0.5))
    k2, a2 = pop(t, wt(13, 'asked'))
    pill('NOT ASKED', 900, 760, t, wt(13, 'asked'), 32, GREY)

def s14(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    page(700, 440, a, 1.4 * k, 4); pill('WINS', 700, 720, t, S(14) + 0.2, 30, BLUE_L)
    k2, a2 = pop(t, wt(14, 'number') - 0.2)
    stack(1150, 9, a2, k2, '$ NUMBER')
    k3, a3 = pop(t, wt(14, 'meeting'))
    calendar(1650, 440, 'THIS WEEK', a3)

def s15(t):
    pawn(420, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    with at(1100, 400, 1.4 * k):
        line([(950, 320), (1250, 320), (1250, 480), (1160, 480), (1120, 540), (1110, 480), (950, 480)], BLUE_L, a, 8, close=True, fill=((0.08, 0.14, 0.22), 1.0), glow=True)
        text('$3,000', 1100, 400, 60, WHITE, a, 0.1)
    k2, a2 = pop(t, wt(15, 'shake'))
    pill('NO SHAKE', 1550, 520, t, wt(15, 'shake'), 32, GREY)

def s16(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(16) + 0.05)
    clockface(750, 440, 120 * k, t * 0.5, a)
    pill('10 MIN', 750, 680, t, wt(16, 'ten'), 30, GREY)
    k2, a2 = pop(t, wt(16, 'richer'))
    with at(1250, 440, 1.2 * k2): calendar(1250, 440, '35 YRS', a2)
    jar2(1620, 430, 1.0, a2, 1.2 * k2, BLUE_L, '')

def s17(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    stack(1250, 9, a, k, '+$3,000')
    k2, a2 = pop(t, wt(17, 'ask'))
    tick(1700, 440, 80 * k2, a2)
    ring(1250, 440, 260, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17]
register(SCENES)
