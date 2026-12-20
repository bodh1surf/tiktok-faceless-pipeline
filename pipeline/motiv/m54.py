"""m54 "Lunch is stealing from you". YOU cyan. Illustrative: $15 vs $5 lunch, invested at 7%."""
import math
from mkit import *
from m36 import tick
from m33 import jar2 as _jar2, hg
from m34 import cup, tag5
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

def lunchbox(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x - 130, y - 50), (x + 130, y - 50), (x + 130, y + 80), (x - 130, y + 80)], col, a, 8, close=True, fill=(col, 0.3), glow=True)
        line([(x - 130, y), (x + 130, y)], WHITE, a, 6); line([(x - 40, y - 50), (x - 40, y - 85), (x + 40, y - 85), (x + 40, y - 50)], WHITE, a, 8)

def salad(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 120, y - 20), (x + 120, y - 20), (x + 80, y + 70), (x - 80, y + 70)], WHITE, a, 8, close=True, fill=((0.1, 0.2, 0.15), 1.0))
        for i, dx in enumerate((-60, 0, 60)):
            line([(x + dx - 30, y - 20), (x + dx, y - 70 - 12 * (i % 2)), (x + dx + 30, y - 20)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.4))

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    salad(1250, 440, a, 1.8 * k)
    tag5(1650, 330, '$15', a, 1.4 * k, RED)
    ring(1250, 440, 250, t, 0.8)

def s1(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    salad(800, 440, a, 1.5 * k)
    k2, a2 = pop(t, wt(1, 'fifteen') - 0.2)
    tag5(1300, 430, '$15', a2, 2.0 * k2, RED)
    k3, a3 = pop(t, wt(1, 'five'))
    with at(1700, 440, 1.2 * k3): calendar(1700, 440, 'MON-FRI', a3)

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    salad(800, 440, a, 1.5 * k)
    k2, a2 = pop(t, wt(2, 'drink') - 0.3)
    cup(1250, 430, a2, 1.8 * k2)
    k3, a3 = pop(t, wt(2, 'hurt'))
    pill("DOESN'T HURT", 1000, 760, t, wt(2, 'hurt'), 32, GREY)

def s3(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    stack(900, 5, a, k)
    for i in range(3):
        g = seg(t, S(3) + 0.5 + 0.4 * i, S(3) + 1.3 + 0.4 * i)
        coin_x = 1050 + 300 * g
        with at(coin_x, 480 - 60 * math.sin(g * 3.14), 1.0):
            P.c.new_path(); P.c.arc(coin_x, 480 - 60 * math.sin(g * 3.14), 28, 0, 6.283); rgba(BLUE_L, a * (1 - g * 0.8)); P.c.set_line_width(6); P.c.stroke()
    pill('SMALL PIECES', 1350, 760, t, wt(3, 'pieces'), 32, GREY)

def s4(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    cup(1000, 430, a, 1.8 * k)
    k2, a2 = pop(t, wt(4, 'deserve'))
    tick(1550, 430, 80 * k2, a2)
    pill('A BREAK', 1550, 640, t, wt(4, 'break'), 32, BLUE_L, glow=True)

def s5(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    tag5(750, 430, '$15', a, 1.8 * k, RED)
    k1, a1 = pop(t, wt(5, 'five') - 0.2)
    with at(1100, 440, 1.2 * k1): calendar(1100, 440, '5 DAYS', a1)
    k2, a2 = pop(t, wt(5, 'fifty') - 0.2)
    with at(1450, 440, 1.2 * k2): calendar(1450, 440, '50 WKS', a2)
    k3, a3 = pop(t, wt(5, 'three') - 0.2)
    stack(1750, 12, a3, k3, '$3,750')

def s6(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    lunchbox(800, 440, a, 1.5 * k)
    tag5(800, 700, '$5', a, 1.4 * k, BLUE_L)
    k2, a2 = pop(t, wt(6, 'invests') - 0.2)
    arrow(1050, 1250, 440, a2)
    jar2(1550, 430, 0.3, a2, 1.4 * k2, BLUE_L, '$10/DAY')

def s7(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    stack(900, 8, a, k, '$2,500 / YEAR')
    k2, a2 = pop(t, wt(7, 'year'))
    with at(1500, 440, 1.3 * k2): calendar(1500, 440, 'YEAR', a2)

def s8(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    stack(850, 8, a, k, 'EXTRA PAYCHECK')
    k3, a3 = pop(t, wt(8, 'sandwich'))
    lunchbox(1450, 440, a3, 1.5 * k3)

def s9(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    with at(800, 440, 1.5 * k): calendar(800, 440, '10 YRS', a)
    k2, a2 = pop(t, wt(9, 'thirty') - 0.3)
    jar2(1450, 430, 0.5, a2, 1.4 * k2, BLUE_L, '$34,541')

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    with at(800, 440, 1.7 * k): calendar(800, 440, '20 YRS', a)
    k2, a2 = pop(t, wt(10, 'hundred') - 0.3)
    jar2(1450, 430, 1.0, a2, 1.4 * k2, BLUE_L, '$102,489')

def s11(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    lunchbox(1100, 440, a, 1.8 * k)
    k2, a2 = pop(t, wt(11, 'sandwiches'))
    tick(1650, 440, 80 * k2, a2)

def s12(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    salad(800, 440, a * 0.8, 1.4 * k)
    k2, a2 = pop(t, wt(12, 'maths') - 0.3)
    calc_ = None
    with at(1350, 440, 1.4 * k2):
        line([(1240, 300), (1460, 300), (1460, 580), (1240, 580)], WHITE, a2, 6, close=True, fill=((0.06, 0.07, 0.08), 1.0))
        line([(1260, 320), (1440, 320), (1440, 400), (1260, 400)], BLUE_L, a2, 4, close=True)
        text('?', 1350, 360, 50, WHITE, a2, 0.05)
    xmark(1350, 440, 40, 40, 0)

def s13(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(13) + 0.05)
    stack(1000, 8, a, k, 'KNOW THE NUMBER')
    k2, a2 = pop(t, wt(13, 'easy'))
    tick(1600, 430, 90 * k2, a2)

def s14(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    jar2(800, 430, 0.8, a, 1.4 * k, BLUE_L, '')
    k2, a2 = pop(t, wt(14, 'leaks'))
    for i in range(3):
        g = seg(t, wt(14, 'leaks') + 0.3 * i, wt(14, 'leaks') + 0.3 * i + 1.0)
        line([(800 + 30 * (i - 1), 560 + 130 * g), (800 + 30 * (i - 1), 590 + 130 * g)], RED, a2 * (1 - g), 10)
    pill('SPENDING LEAKS', 1450, 440, t, wt(14, 'leaks'), 32, RED)

def s15(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(15) + 0.05)
    with at(800, 440, 1.4 * k): calendar(800, 440, 'WEEK', a)
    k2, a2 = pop(t, wt(15, 'two') - 0.2)
    lunchbox(1250, 440, a2, 1.1 * k2)
    lunchbox(1600, 440, a2, 1.1 * k2)

def s16(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(16) + 0.05)
    salad(800, 440, a, 1.5 * k)
    tick(1100, 430, 70 * k, a)
    k2, a2 = pop(t, wt(16, 'stop') - 0.2)
    pill('STOP THE DAILY HABIT', 1500, 440, t, wt(16, 'stop'), 32, BLUE_L, glow=True)

def s17(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    salad(1250, 440, a, 1.8 * k)
    k2, a2 = pop(t, wt(17, 'back'))
    tick(1250, 760, 70 * k2, a2)
    ring(1250, 440, 250, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17]
register(SCENES)
