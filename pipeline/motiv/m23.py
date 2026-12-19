"""m23 "The friend who always says next time" (our script). YOU cyan; FRIEND grey."""
from mkit import *

FX = 1250

def friend(t, x=FX, h=300, a=1.0):
    pawn(x, FLOOR, h, 'grey', a, hdx=-10)

def nt_bubble(t, t0, x=FX, lab='NEXT TIME'):
    k, a = pop(t, t0)
    bubble(x - 20, FLOOR - 380, lab, a, k, grey=True)

def blocks(x, n, a=1.0, col=BLUE_L):
    for i in range(n):
        y = FLOOR - 30 - 62 * i
        line([(x - 60, y - 28), (x + 60, y - 28), (x + 60, y + 28), (x - 60, y + 28)], col, a, 4, close=True, fill=((0.06, 0.1, 0.16), 1.0))

def s0(t):
    pawn(560, FLOOR, 370, 'you', 1)
    friend(t, 1150, 320)
    nt_bubble(t, -0.3, 1150)
    k, a = pop(t, 0.4)
    with at(1550, 420, 1.3 * k): calendar(1550, 420, '???', a)
    ring(1150, FLOOR - 160, 190, t, 1.2)

def s1(t):
    tg = wt(1, 'gym'); ts = wt(1, 'save')
    friend(t, 600)
    nt_bubble(t, S(1), 600)
    door2(1000, 'GYM', 0.6)
    xmark(1000, FLOOR - 150, 50, 50, seg(t, tg, tg + 0.3))
    k, a = pop(t, ts - 0.2)
    with at(1400, 450, 1.3 * k): jar(1400, 450, 0.0, a * 0.7)
    xmark(1400, 450, 50, 50, seg(t, ts + 0.1, ts + 0.4))

def s2(t):
    tb = wt(2, 'business'); tk = wt(2, 'talking')
    friend(t, 600)
    nt_bubble(t, S(2), 600)
    P.c.set_dash([14, 10])
    line([(950, FLOOR), (950, FLOOR - 220), (1450, FLOOR - 220), (1450, FLOOR)], WHITE, 0.5 + 0.5 * seg(t, tb - 0.3, tb), 3)
    P.c.set_dash([])
    text('MY BUSINESS', 1200, FLOOR - 260, 32, GREY, 0.5 + 0.5 * seg(t, tb - 0.2, tb + 0.1), 0.1)
    for i in range(3):
        kk, aa = pop(t, tk - 0.2 + 0.15 * i)
        bubble(1000 + 200 * i, 330 - 30 * (i % 2), 'SOON', aa, kk, grey=True)

def s3(t):
    n = 1 + int(4 * seg(t, S(3), wt(3, 'go')))
    friend(t, 650)
    with at(1050, 380, 1.2): calendar(1050, 380, f'YEAR {n}', 1)
    for i, w in enumerate(('job', 'town', 'excuses')):
        pill(['SAME JOB', 'SAME TOWN', 'SAME EXCUSES'][i], 1450, 270 + 110 * i, t, wt(3, w) - 0.1, 30, WHITE if i < 2 else BLUE_L, glow=i == 2)

def s4(t):
    tp = wt(4, 'perfect')
    friend(t, 650)
    nt_bubble(t, S(4) - 0.1, 650, 'WAITING')
    sun(1250, FLOOR + 60 - 40 * (0.5 + 0.5 * math.sin(t * 1.2)), 110, 0.6, t)
    pill('PERFECT DAY', 1250, 330, t, tp - 0.1, 32, WHITE)
    k, a = pop(t, wt(4, 'lazy') - 0.1)
    if a > 0: pill('NOT LAZY', 920, 330, t, wt(4, 'lazy') - 0.1, 30, GREY)

def s5(t):
    tc = wt(5, 'come'); tn = wt(5, 'never')
    friend(t, 650)
    r = int((t - S(5)) * 6) if t > S(5) else 0
    with at(1150, 380, 1.3 + 0.03 * math.sin(t * 20)): calendar(1150, 380, ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'][r % 7], 1)
    xmark(1150, 380, 90, 90, seg(t, tn, tn + 0.4))
    pill('NOT TODAY', 650, 260, t, tc - 0.1, 30, GREY)

def s6(t):
    tt = wt(6, 'today'); tm = wt(6, 'meant')
    pawn(600, FLOOR, 370, 'you', 1)
    friend(t, 1350, 280, 0.7)
    stamp('TODAY', 950, 330, t, tt - 0.15, BLUE_L, 48)
    ring(600, FLOOR - 185, 210, t, tm)

def s7(t):
    pawn(460, FLOOR, 350, 'you', 1)
    items = [('workout', lambda x, y, a: dumbbell(x, y, 1.0, a)), ('page', lambda x, y, a: book(x, y, 0.9, a)), ('sale', lambda x, y, a: coin_stack(x, y + 70, 4, a))]
    for i, (w, fn) in enumerate(items):
        t0 = wt(7, w) - 0.2; x = 850 + 300 * i
        k, a = pop(t, t0)
        with at(x, 380, 1.4 * k): fn(x, 380, a)
        text('ONE', x, 500, 34, BLUE_L, a, 0.12)

def s8(t):
    tc = wt(8, 'clapped'); tn = wt(8, 'noticed')
    pawn(560, FLOOR, 340, 'you', 1)
    blocks(820, 1, 1)
    for i, x in enumerate((1150, 1350, 1550)):
        pawn(x, FLOOR, 230, 'grey', 0.9, hdx=14)
    for i, x in enumerate((1150, 1350, 1550)):
        k, a = pop(t, tc - 0.1 + 0.1 * i)
        if a > 0: text('...', x, 330, 50, GREY, a, 0.1)
    pill('NOBODY NOTICED', 1350, 250, t, tn - 0.1, 30, WHITE)

def s9(t):
    ts = wt(9, 'stacks'); tz = wt(9, 'zero')
    pawn(480, FLOOR, 340, 'you', 1)
    blocks(760, 1 + int(6 * eo(seg(t, S(9), ts + 0.6))))
    friend(t, 1250, 280)
    text('0', 1500, FLOOR - 60, 80, GREY, pop(t, tz - 0.2)[1], 0.1)
    nt_bubble(t, S(9), 1250)

def s10(t):
    tp = wt(10, 'politely'); tn = wt(10, 'never')
    friend(t, 650, 320)
    u = seg(t, tn - 0.1, tn + 0.3)
    k, a = pop(t, S(10) - 0.1)
    with at(1200, 380, 1.4 * k):
        card(1200, 380, 420, 160, a)
        text('NEXT TIME', 1200, 380, 54, WHITE, a * (1 - u), 0.12)
        text('NEVER', 1200, 380, 64, BLUE_L, a * u, 0.12, glow=True)
    ring(1200, 380, 160, t, tn + 0.2)

def s11(t):
    tt = wt(11, 'today')
    pawn(600, FLOOR, 380, 'you', 1)
    blocks(860, 7, 1)
    friend(t, 1350, 280, 0.6)
    stamp('TODAY', 1150, 300, t, tt - 0.2, BLUE_L, 44)
    ring(600, FLOOR - 190, 220, t, tt)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
