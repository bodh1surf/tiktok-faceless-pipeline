"""m21 "Find yourself before you find your soulmate" (our script). YOU cyan; others grey."""
from mkit import *

def heart(x, y, s, a=1.0, dashed=False, fill=False):
    c = P.c; c.new_path()
    c.move_to(x, y + 40 * s)
    c.curve_to(x - 90 * s, y - 10 * s, x - 50 * s, y - 70 * s, x, y - 35 * s)
    c.curve_to(x + 50 * s, y - 70 * s, x + 90 * s, y - 10 * s, x, y + 40 * s)
    if fill and not P.glow: rgba(BLUE, 0.5 * a); c.fill_preserve()
    if dashed: c.set_dash([12, 9])
    rgba(BLUE_L, a); c.set_line_width(4); c.stroke(); c.set_dash([])

def half_you(x, h, a, gap):
    pawn(x, FLOOR, h, 'you', a)
    c = P.c; c.rectangle(x, FLOOR - h - 10, h, h + 10)
    rgba((0, 0, 0), gap); c.fill()

def s0(t):
    pawn(600, FLOOR, 380, 'you', 1)
    heart(1200, 400, 2.8, 1 - 0.6 * seg(t, 0.4, 0.8), dashed=True)
    ring(600, FLOOR - 190, 220, t, 1.2)

def s1(t):
    tc = wt(1, 'complete')
    x = 620
    pawn(x, FLOOR, 360, 'you', 1)
    future(1250, 360, 1, t)
    u = seg(t, tc - 0.2, tc + 0.2)
    P.c.rectangle(x, FLOOR - 380, 200, 380); rgba((0, 0, 0), 0.9 * u); P.c.fill()
    if u > 0: line([(x, FLOOR), (x, FLOOR - 370)], BLUE_L, u, 4)
    pill('MISSING PIECE', 950, 300, t, tc - 0.1, 30, WHITE)
    qmark(950, 420, 60, pop(t, tc)[1])

def s2(t):
    te = wt(2, 'empty')
    pawn(560, FLOOR, 360, 'you', 1)
    x = lerp(1500, 860, eo(seg(t, S(2), te + 0.3)))
    pawn(x, FLOOR, 250, 'grey', 1, hdx=-10)
    pill('FILL ME', 560, 230, t, te - 0.1, 30, WHITE)

def s3(t):
    tf = wt(3, 'fit')
    pawn(560, FLOOR, 360, 'you', 1)
    b = seg(t, tf - 0.1, tf + 0.5)
    x = lerp(800, 1200, eo(b)) if t > tf - 0.1 else 800
    pawn(x, FLOOR - 40 * math.sin(math.pi * b), 250, 'grey', 1)
    xmark(850, 300, 50, 50, seg(t, tf, tf + 0.3))
    for i in range(3):
        k, a = pop(t, wt(3, 'again') + 0.2 * i)
        with at(1450 + 0, 280 + 90 * i, k): text('AGAIN', 1450, 280 + 90 * i, 46, WHITE, a, 0.12)

def s4(t):
    tb = wt(4, 'built')
    pawn(480, FLOOR, 330, 'you', 1)
    u = seg(t, S(4), tb)
    for x0, x1 in ((800, 800), (1400, 1400)):
        line([(x0, FLOOR), (x0, FLOOR - 260 * u)], WHITE, 1, 4, glow=False)
    line([(760, FLOOR - 260), (1100, FLOOR - 380), (1440, FLOOR - 260)], WHITE, seg(t, tb - 0.2, tb + 0.2), 4)
    pill('NOTHING INSIDE', 1100, FLOOR - 120, t, tb, 30, GREY)

def s5(t):
    tb = wt(5, 'body')
    h = 330 + 50 * eo(seg(t, tb, tb + 0.6))
    pawn(560, FLOOR, h, 'you', 1)
    k, a = pop(t, tb - 0.2)
    with at(1050, 380, 1.4 * k): dumbbell(1050, 380, 1.0, a)
    pill('BUILD', 820, 300, t, S(5) + 0.1, 32, BLUE_L, glow=True)

def s6(t):
    tb = wt(6, 'books'); td = wt(6, 'drama')
    pawn(480, FLOOR, 340, 'you', 1)
    for i in range(4):
        k, a = pop(t, tb - 0.2 + 0.15 * i)
        with at(860, FLOOR - 40 - 60 * i, k): book(860, FLOOR - 40 - 60 * i, 0.8, a)
    for i, x in enumerate((1250, 1450)):
        k, a = pop(t, S(6) + 0.2 + 0.2 * i)
        bubble(x, 330 + 60 * i, 'DRAMA', a * (1 - 0.8 * seg(t, td, td + 0.4)), k, grey=True)
    xmark(1350, 360, 120, 70, seg(t, td, td + 0.3))

def s7(t):
    tm = wt(7, 'money'); tg = wt(7, 'goals')
    pawn(480, FLOOR, 340, 'you', 1)
    coin_stack(900, FLOOR, int(8 * seg(t, tm - 0.3, tm + 0.6)), 1)
    k, a = pop(t, tg - 0.2)
    with at(1300, 380, 1.4 * k): target(1300, 380, a)

def s8(t):
    tp = wt(8, 'proud')
    a = 0.6 + 0.4 * seg(t, S(8), tp)
    pawn(560, FLOOR, 360, 'you', a)
    n = int(365 * eo(seg(t, S(8), tp)))
    counter(1150, 360, f'{n}', 'DAYS', 1)
    ring(560, FLOOR - 180, 210, t, tp)

def s9(t):
    tc = wt(9, 'chasing')
    pawn(560, FLOOR, 370, 'you', 1)
    for i, x in enumerate((1050, 1250, 1450)):
        run = 1 - seg(t, tc, tc + 0.4)
        pawn(x + 40 * math.sin(t * 6 + i) * run, FLOOR - 8 * abs(math.sin(t * 9 + i)) * run, 230, 'grey', 0.8)
    pill('STILL', 560, 210, t, tc, 32, BLUE_L, glow=True)

def s10(t):
    tt = wt(10, 'toward')
    pawn(560, FLOOR, 370, 'you', 1)
    x = lerp(1600, 1000, eo(seg(t, S(10), tt + 0.6)))
    pawn(x, FLOOR - 6 * abs(math.sin(t * 7)), 330, 'white', 1, hdx=-8)
    heart(800, 300, 0.9, seg(t, tt, tt + 0.4), fill=True)

def s11(t):
    tf = wt(11, 'find')
    pawn(700, FLOOR, 400, 'you', 1)
    pawn(1100, FLOOR, 360, 'white', 1, hdx=-8)
    heart(900, 280, 1.2, seg(t, S(11), S(11) + 0.4), fill=True)
    ring(700, FLOOR - 200, 230, t, tf)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
