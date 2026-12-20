"""m41 "Your loan term costs thousands" (money explainer). $30k at 6%: 10y ~$333/mo total ~$39,967; 20y ~$215/mo total ~$51,583."""
from mkit import *
RED = (1.0, 0.36, 0.36)

def contract(x, y, lab, a=1.0, s=1.0, col=WHITE):
    with at(x, y, s):
        line([(x - 110, y - 150), (x + 110, y - 150), (x + 110, y + 150), (x - 110, y + 150)], col, a, 6, close=True, fill=((0.08, 0.1, 0.14), 1.0))
        for i in range(4): line([(x - 70, y - 90 + 35 * i), (x + 70 - 20 * (i % 2) * 2, y - 90 + 35 * i)], GREY, a, 5)
        text(lab, x, y + 90, 26 if len(lab) > 8 else 34, BLUE_L, a, 0.1, glow=True)

def bar(x, y, w, h, col=BLUE_L, a=1.0, fill=0.45):
    line([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, a, 5, close=True, fill=(col, fill))

def money(x, y, lab, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        w = max(110, len(lab) * 14 + 30)
        line([(x - w, y - 50), (x + w, y - 50), (x + w, y + 50), (x - w, y + 50)], col, a, 6, close=True, fill=(col, 0.2))
        text(lab, x, y, 40, WHITE, a, 0.1)

def tagr(x, y, lab, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 100, y - 36), (x + 55, y - 36), (x + 100, y), (x + 55, y + 36), (x - 100, y + 36)], RED, a, 6, close=True, fill=(RED, 0.3))
        text(lab, x - 8, y, 34, WHITE, a, 0.1)

def snail(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 70, y + 30), (x + 70, y + 30), (x + 110, y), (x + 90, y - 40)], WHITE, a, 7)
        P.c.new_path(); P.c.arc(x, y - 10, 45, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.set_line_width(7); P.c.stroke()
        line([(x + 90, y - 40), (x + 105, y - 70)], WHITE, a, 5)

def s0(t):
    pawn(960, FLOOR, 340, 'you', 1)
    contract(520, 400, '10 YEARS', 1, 1.0)
    contract(1400, 400, '20 YEARS', 1, 1.0)
    k, a = pop(t, 0.4)
    tagr(960, 245, '$$$', 1, 0.9 + 0.2 * k)
    ring(960, FLOOR - 170, 200, t, 1.2)

def s1(t):
    td = wt(1, 'different'); tt = wt(1, 'thousands')
    contract(560, 400, '30,000 · 6%', 1, 1.0); contract(960, 400, '30,000 · 6%', 1, 1.0)
    k, a = pop(t, S(1) + 0.1)
    bar(1250, 300, 200, 50, BLUE_L, a); text('10 YEARS', 1350, 325, 30, WHITE, a, 0.1)
    u = seg(t, td - 0.2, td + 0.5)
    bar(1250, 400, 200 + 300 * u, 50, BLUE_L, a); text('20 YEARS', 1250 + 100 + 150 * u, 425, 30, WHITE, a, 0.1)
    tagr(1400, 540, '$ GAP', pop(t, tt - 0.2)[1], 1.0)

def s2(t):
    tb = wt(2, 'bank'); tm = wt(2, 'monthly')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    with at(1000, 400, 1.4 * k): phone(1000, 400, 190, 330, a)
    n = 3000 - 333 * int(4 * seg(t, tm, E(2) - 0.4))
    text(f'${n}', 1000, 400, 44, WHITE, a, 0.1)
    text('BANK', 1000, 270, 28, GREY, a, 0.14)
    for i in range(3):
        k2, a2 = pop(t, tm + 0.5 * i)
        money(1400, 330 + 110 * i, '- PAYMENT', a2, 0.9, RED)

def s3(t):
    tt = wt(3, 'thirty'); ts = wt(3, 'six')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    contract(1000, 400, '', a, 1.4 * k)
    text('$30,000', 1000, 330, 56, WHITE, a, 0.1, glow=True)
    pill('6%', 1500, 380, t, ts - 0.1, 50, BLUE_L, glow=True)

def s4(t):
    tm = wt(4, 'three')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    bar(700, 300, 500, 60, BLUE_L, a); text('10 YEARS', 950, 330, 34, WHITE, a, 0.12)
    k2, a2 = pop(t, tm - 0.2)
    money(1450, 330, '$333 / MONTH', a2, 1.1 * k2)

def s5(t):
    tt = wt(5, 'forty'); ti = wt(5, 'interest')
    pawn(420, FLOOR, 300, 'you', 1)
    bar(700, 300, 400, 90, WHITE, 1.0, 0.25); text('$30,000', 900, 345, 40, WHITE, 1, 0.1)
    k, a = pop(t, ti - 0.2)
    bar(1100, 300, 130 * a, 90, RED, 1.0, 0.45)
    if a > 0.5: text('~$10,000', 1165, 345, 30, WHITE, a, 0.1)
    text('TOTAL ~$40,000', 1000, 480, 50, BLUE_L, pop(t, tt - 0.2)[1], 0.1, glow=True)
    pill('INTEREST', 1165, 250, t, ti - 0.1, 28, RED)

def s6(t):
    tw = wt(6, 'twenty')
    u = seg(t, tw - 0.2, tw + 0.8)
    pawn(420, FLOOR, 300, 'you', 1)
    bar(700, 300, 500 + 500 * u, 60, BLUE_L, 1.0)
    text('10 YEARS' if u < 0.5 else '20 YEARS', 950 + 250 * u, 330, 34, WHITE, 1, 0.12)
    k, a = pop(t, S(6) + 0.05)
    with at(1000, 500, 1.4 * k): calendar(1000, 500, '20', a)

def s7(t):
    tp = wt(7, 'two'); te = wt(7, 'easier')
    pawn(420, FLOOR, 300, 'you', 1)
    u = seg(t, tp - 0.2, tp + 0.6)
    money(1000, 380, '$333' if u < 0.5 else '$215', 1, 1.5 - 0.3 * u)
    stamp('SO EASY', 1500, 330, t, te - 0.2, BLUE_L, 52)
    pill('RELIEF', 1000, 560, t, te - 0.1, 28, WHITE)

def s8(t):
    tc = wt(8, 'climbs'); tf = wt(8, 'fifty')
    pawn(420, FLOOR, 300, 'you', 1)
    bar(700, 300, 600, 90, WHITE, 1.0, 0.25); text('$30,000', 1000, 345, 40, WHITE, 1, 0.1)
    u = seg(t, tc, tf + 0.6)
    bar(1300, 300, 400 * u, 90, RED, 1.0, 0.45)
    n = 40000 + int(11583 * eo(u))
    text(f'${n:,}', 1100, 480, 70, BLUE_L, 1, 0.1, glow=True)
    pill('TOTAL', 1100, 580, t, S(8) + 0.1, 28, WHITE)

def s9(t):
    tm = wt(9, 'eleven')
    pawn(420, FLOOR, 300, 'you', 1)
    bar(700, 280, 600, 70, WHITE, 1.0, 0.25)
    bar(1300, 280, 400, 70, RED, 1.0, 0.45); text('INTEREST $21,583', 1500, 315, 28, WHITE, 1, 0.1)
    bar(700, 400, 600, 70, WHITE, 1.0, 0.25); bar(1300, 400, 130, 70, RED, 1.0, 0.45)
    text('10 YEARS', 1000, 435, 28, WHITE, 1, 0.1)
    stamp('+ $11,616', 1300, 580, t, tm - 0.4, BLUE_L, 70)

def s10(t):
    tl = wt(10, 'slower')
    pawn(420, FLOOR, 300, 'you', 1)
    bar(700, 420, 1000, 60, BLUE_L, 1.0, 0.25)
    u = seg(t, S(10), E(10) - 0.3)
    snail(780 + 800 * u, 380, 1.0, 1.3)
    pill('LOWER PAYMENT', 900, 280, t, S(10) + 0.1, 30, WHITE)
    pill('SLOWER', 1500, 280, t, tl - 0.2, 30, RED)

def s11(t):
    tr = wt(11, 'rented'); tp = wt(11, 'price')
    pawn(420, FLOOR, 300, 'you', 1)
    money(1000, 380, '$118 / MO', 1, 1.3)
    tagr(1450, 380, 'PRICE', pop(t, tr - 0.2)[1], 1.4)
    stamp('RENTED', 1000, 560, t, tr - 0.1, BLUE_L, 52)

def s12(t):
    tf = wt(12, 'fifty'); ts = wt(12, 'shortens')
    pawn(420, FLOOR, 300, 'you', 1)
    u = seg(t, ts - 0.3, ts + 0.6)
    bar(700, 360, 1000 - 220 * u, 70, BLUE_L, 1.0, 0.3)
    k, a = pop(t, tf - 0.2)
    d = seg(t, tf - 0.1, tf + 0.5)
    money(1100, 200 + 150 * d, '+ $50', 1, 1.2)
    text('EXTRA', 1100, 520, 36, BLUE_L, a, 0.14)

def s13(t):
    tt = wt(13, 'total'); tm = wt(13, 'monthly')
    pawn(380, FLOOR, 300, 'you', 1)
    contract(1000, 400, '', 1, 1.5)
    text('TOTAL COST', 1000, 330, 50, BLUE_L, 1, 0.1, glow=True)
    text('MONTHLY', 1000, 470, 40, GREY, 1, 0.1)
    ring(1000, 330, 130, t, tt)
    xmark(1000, 470, 130, 30, seg(t, tm, tm + 0.3))

def s14(t):
    tc = wt(14, 'choose')
    pawn(960, FLOOR, 340, 'you', 1)
    contract(520, 400, '10 YEARS', 1, 1.0, BLUE_L)
    contract(1400, 400, '20 YEARS', 0.5, 1.0)
    ring(960, FLOOR - 170, 200, t, tc)
    stamp('CHOSEN', 520, 650, t, tc, BLUE_L, 44)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
register(SCENES)
