"""m44 "Your money is shrinking". YOU cyan. Illustrative: 3%/yr inflation, 20 years."""
import math
from mkit import *
from m36 import tick
from m33 import jar2 as _jar2, bank, hg
from m34 import cup, tag5
from m01 import coin_stack
from m61 import page
RED = (1.0, 0.36, 0.36)

def jar2(x, y, fill, a=1.0, s=1.0, col=BLUE_L, lab='$'):
    with at(x, y, s):
        _jar2(x, y, fill, a, 1.0, col, '')
        if lab: text(lab, x, y + 20, 40 if len(lab) <= 4 else 28, WHITE, a, 0.04)

def stack(x, n, a=1.0, k=1.0, lab=''):
    with at(x, FLOOR, 1.7 * min(k, 1.0)):
        coin_stack(x, FLOOR, n, a)
    if lab: text(lab, x, FLOOR + 110, 52, WHITE, a, 0.12, glow=True)

def arrow(x0, x1, y, a, col=BLUE_L):
    line([(x0, y), (x1, y)], col, a, 10); line([(x1 - 40, y - 40), (x1, y), (x1 - 40, y + 40)], col, a, 10)

def drawer(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 130, y - 60), (x + 130, y - 60), (x + 130, y + 90), (x - 130, y + 90)], WHITE, a, 8, close=True, fill=((0.1, 0.14, 0.2), 1.0))
        line([(x - 130, y + 15), (x + 130, y + 15)], WHITE, a, 6); line([(x - 30, y + 50), (x + 30, y + 50)], BLUE_L, a, 10)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    jar2(1250, 430, 1.0, a, 1.5 * k, BLUE_L, '$50,000')
    xk = 1 - 0.5 * seg(t, 1.0, 2.5)
    ring(1250, 430, 250, t, 0.8)

def s1(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    jar2(800, 430, 1.0, a, 1.3 * k, BLUE_L, '')
    pill('SAME NUMBER', 800, 760, t, wt(1, 'same'), 30, BLUE_L)
    k2, a2 = pop(t, wt(1, 'buys'))
    jar2(1450, 430, 0.5, a2, 1.3 * k2, GREY, '')
    pill('BUYS LESS', 1450, 760, t, wt(1, 'buys'), 30, RED)

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    with at(800, 440, 1.2 * k): calendar(800, 440, 'YEAR', a)
    k2, a2 = pop(t, wt(2, 'rise') - 0.2)
    arrow(1050, 1300, 440, a2, RED)
    tag5(1650, 440, 'PRICE', a2, 1.8 * k2, RED)

def s3(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    with at(700, 440, 1.8 * k): text('3%', 700, 440, 130, RED, a, 0.1, glow=True)
    k1, a1 = pop(t, S(3) + 0.3)
    tag5(1300, 330, 'PRICES', a1, 1.6 * k1, RED)
    arrow(1700, 1700, 330, 0) if False else line([(1700, 420), (1700, 250)], RED, a1, 12); line([(1660, 290), (1700, 240), (1740, 290)], RED, a1, 12)
    k2, a2 = pop(t, wt(3, 'tiny'))
    pill('PER YEAR', 700, 640, t, wt(3, 'year'), 32, GREY)
    pill('SOUNDS TINY', 1300, 520, t, wt(3, 'tiny'), 36, GREY)

def s4(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    cup(800, 430, a, 2.0 * k)
    tag5(800, 700, '$4', a, 1.6 * k, BLUE_L)
    k2, a2 = pop(t, wt(4, 'seven') - 0.3)
    arrow(1050, 1300, 430, a2)
    cup(1600, 430, a2, 2.0 * k2)
    tag5(1600, 700, '$7', a2, 1.6 * k2, RED)

def s5(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    cup(1000, 430, a, 2.0 * k)
    k2, a2 = pop(t, wt(5, 'barely'))
    tick(1550, 430, 80 * k2, a2)
    pill('BARELY A WEEK', 1550, 640, t, wt(5, 'barely'), 30, GREY)

def s6(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    drawer(1000, 440, a, 1.8 * k)
    k2, a2 = pop(t, wt(6, 'fifty'))
    stack(1550, 10, a2, k2, '$50,000')

def s7(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    with at(800, 440, 1.7 * k): calendar(800, 440, '20 YRS', a)
    k2, a2 = pop(t, wt(7, 'still'))
    stack(1450, 10, a2, k2, '$50,000')

def s8(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    page(800, 440, a, 1.5 * k, 3)
    with at(800, 440, 1.5 * k): text('$50,000', 800, 440, 34, WHITE, a, 0.08)
    k2, a2 = pop(t, wt(8, 'safe'))
    tick(1350, 430, 90 * k2, a2)
    pill('FEELS SAFE', 1350, 640, t, wt(8, 'safe'), 32, BLUE_L, glow=True)

def s9(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    cup(800, 430, a * 0.6, 1.6 * k); tag5(800, 700, '$4', a * 0.6, 1.4 * k, GREY)
    k2, a2 = pop(t, wt(9, 'double') - 0.3)
    cup(1450, 430, a2, 2.2 * k2); tag5(1450, 720, '~$7', a2, 1.6 * k2, RED)
    with at(1125, 430, 1.5): text('x2', 1125, 430, 110, RED, a2, 0.1, glow=True)

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    stack(800, 10, a, k, '$50,000')
    k2, a2 = pop(t, wt(10, 'twenty') - 0.3)
    arrow(1050, 1250, 430, a2)
    stack(1550, 5, a2, k2, '~$28,000')

def s11(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    stack(1000, 5, a, k, '~-44%') if False else jar2(1000, 430, 0.5, a, 1.5 * k, RED, '~-44%')
    k2, a2 = pop(t, wt(11, 'half'))
    pill('NEARLY HALF', 1550, 450, t, wt(11, 'half'), 36, RED)
    xmark(1550, 560, 40, 40, 0)

def s12(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    hg(850, 430, a, 1.7 * k, t * 2)
    k2, a2 = pop(t, wt(12, 'losing'))
    stack(1500, 6, a2, k2)
    pill('SLOWLY', 1500, 850, t, wt(12, 'slowly'), 30, RED)

def s13(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(13) + 0.05)
    jar2(800, 430, 0.5, a, 1.4 * k, BLUE_L, 'SAVINGS')
    k2, a2 = pop(t, wt(13, 'faster'))
    arrow(1050, 1300, 430, a2)
    tag5(1650, 430, 'PRICES', a2, 1.8 * k2, RED)
    pill('GROW FASTER', 1350, 700, t, wt(13, 'faster'), 32, BLUE_L, glow=True)

def s14(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    bank(850, a, 0.9 * k, '')
    pill('EMERGENCIES', 850, 760, t, wt(14, 'emergencies'), 30, BLUE_L)
    k2, a2 = pop(t, wt(14, 'terrible'))
    hg(1500, 430, a2, 1.6 * k2, t * 2)
    pill('LONG RUN', 1500, 760, t, wt(14, 'long'), 30, GREY)

def s15(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    stack(800, 3, a, k)
    arrow(1000, 1200, 430, a)
    k2, a2 = pop(t, wt(15, 'invest') - 0.2)
    jar2(1500, 430, 0.6, a2, 1.5 * k2, BLUE_L, 'INDEX')

def s16(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(16) + 0.05)
    page(1000, 440, a, 1.6 * k, 4)
    pill('EXPERT', 1000, 760, t, wt(16, 'expert'), 30, GREY)
    xmark(1000, 440, 150, 200, seg(t, wt(16, 'expert'), wt(16, 'expert') + 0.5))
    k2, a2 = pop(t, wt(16, 'stand'))
    pawn(1600, FLOOR, 300, 'you', a2)
    arrow(1250, 1450, 500, a2)

def s17(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    jar2(1250, 430, 0.5, a, 1.6 * k, BLUE_L, '')
    k2, a2 = pop(t, wt(17, 'grow'))
    arrow(1250, 1250, 430, a2) if False else tick(1250, 760, 70 * k2, a2)
    ring(1250, 430, 250, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17]
register(SCENES)
