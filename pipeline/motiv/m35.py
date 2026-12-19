"""m35 "You're not lazy. You're scared." YOU cyan; shadow = fear."""
from mkit import *

def tick(x, y, s, a=1.0, col=BLUE_L):
    line([(x - s, y), (x - s * .3, y + s * .7), (x + s, y - s * .7)], col, a, 8)

def shadow(x, h, t, a=0.8, shake=1.0):
    pawn(x + 3 * shake * math.sin(t * 40), FLOOR, h, 'grey', a, hdx=-6)

def s0(t):
    tc = 0.4
    pawn(640, FLOOR, 370, 'you', 1)
    block = [(420, FLOOR - 60), (860, FLOOR - 60), (860, FLOOR), (420, FLOOR)]
    line(block + [block[0]], GREY, 0.7, 4, close=True, fill=((0.08, 0.1, 0.14), 1.0))
    shadow(1150, 330, t)
    k, a = pop(t, tc)
    with at(1150, 330, 1.2 * k): text('?', 1150, 330, 90, WHITE, a, 0.1)
    stamp('LAZY', 260, 420, t, 0.15, GREY, 48)
    xmark(260, 420, 130, 60, seg(t, tc, tc + 0.3))
    ring(1150, FLOOR - 170, 190, t, 1.2)

def s1(t):
    tl = wt(1, 'lie'); tt = wt(1, 'doing')
    pawn(520, FLOOR, 300, 'you', 1)
    for i in range(4):
        k, a = pop(t, tl + 0.2 * i)
        x = 950 + 220 * i; y = 330 + 40 * (i % 2)
        with at(x, y, k): card(x, y, 150, 150, a)
        line([(x - 40, y - 25), (x + 40, y - 25)], GREY, a, 5)
        line([(x - 40, y + 15), (x + 20, y + 15)], GREY, a, 5)
    pill('LIE AWAKE', 1000, 560, t, tl - 0.1, 30, WHITE)

def s2(t):
    tw = wt(2, 'work'); tr = wt(2, 'result')
    pawn(480, FLOOR, 300, 'you', 1)
    k, a = pop(t, tw - 0.2)
    with at(960, 400, 1.2 * k):
        card(960, 400, 300, 200, a); text('WORK', 960, 380, 44, WHITE, a, 0.1); tick(960, 440, 30, a)
    k, a = pop(t, tr - 0.2)
    with at(1400, 400, 1.2 * k):
        card(1400, 400, 300, 200, a); text('RESULT', 1400 + 3 * math.sin(t * 40), 380, 44, WHITE, a, 0.1); text('?', 1400, 450, 60, BLUE_L, a, 0.1)
    ring(1400, 400, 160, t, tr + 0.1)

def s3(t):
    ts = wt(3, 'fail'); tx = wt(3, 'excuse')
    pawn(480, FLOOR, 300, 'you', 1)
    cr = seg(t, tx, tx + 0.4)
    k, a = pop(t, S(3) - 0.1)
    with at(1050, 420, 1.4 * k):
        sh = [(1050, 300), (1150, 330), (1150, 430), (1050, 520), (950, 430), (950, 330)]
        line(sh, WHITE, a, 6, close=True, fill=((0.08, 0.1, 0.14), 1.0))
        text('EXCUSE', 1050, 410, 30, WHITE, a, 0.1)
        line([(1040, 300), (1070, 400), (1030, 450), (1055, 520)], BLUE_L, cr, 7)
    pill('START', 1500, 420, t, wt(3, 'start') - 0.1, 40, BLUE_L, glow=True)

def s4(t):
    pawn(960, FLOOR, 300, 'you', 1)
    w = wt(4, 'videos')
    for i, (x, y) in enumerate([(520, 330), (700, 460), (1250, 330), (1430, 460), (1590, 300)]):
        k, a = pop(t, S(4) + 0.25 * i + (0.3 if i > 1 else 0))
        with at(x, y, k):
            card(x, y, 190, 110, a)
            line([(x - 18, y - 28), (x + 28, y), (x - 18, y + 28)], BLUE_L if i == 4 else GREY, a, 5, close=True)
    pill('PLAN', 800, 300, t, wt(4, 'plan') - 0.1, 30, WHITE)

def s5(t):
    pawn(520, FLOOR, 300, 'you', 1)
    for i in range(4):
        y = 300 + 85 * i
        k, a = pop(t, S(5) + 0.15 * i)
        line([(900, y - 25), (980, y - 25), (980, y + 25), (900, y + 25)], WHITE, a, 4, close=True)
        text('TASK', 1100, y, 34, GREY, a, 0.1)
        tick(940, y, 22, a * seg(t, wt(5, 'progress') - 0.6 + 0.2 * i, wt(5, 'progress') - 0.4 + 0.2 * i))
    stamp("THAT'S FINE", 1500, 360, t, wt(5, 'fine') - 0.1, BLUE_L, 40)

def s6(t):
    td = wt(6, 'daydream'); tn = wt(6, 'nobody')
    pawn(480, FLOOR, 300, 'you', 1)
    u = seg(t, td - 0.2, td + 1.6)
    x = 1100 + 380 * u; y = 400 - 110 * u
    with at(x, y, 1.3):
        cl = [(x - 140, y + 40), (x - 140, y - 20), (x - 70, y - 70), (x + 40, y - 70), (x + 140, y - 20), (x + 140, y + 40)]
        line(cl, GREY, 1 - 0.5 * u, 5, close=True)
        text('HOUSE', x, y - 10, 36, WHITE, 1 - 0.5 * u, 0.1)
    pill('NOT STARTED', 1000, 560, t, tn - 0.2, 28, GREY)

def s7(t):
    tg = wt(7, 'doing')
    u = seg(t, tg - 0.8, tg + 1.0)
    pawn(520 + 700 * u, FLOOR, 330, 'you', 1)
    shadow(420, 330 * (1 - 0.65 * u), t, 0.8 * (1 - 0.5 * u), 1 - u)
    pill('FEAR', 420, 330, t, wt(7, 'doesn') - 0.1, 30, GREY)

def s8(t):
    tm = wt(8, 'minutes'); tz = wt(8, 'stops')
    u = seg(t, tm, tz)
    pawn(620, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(8))
    with at(1250, 380, 1.4 * k):
        text(f'{int(10 - 10 * u):02d}:00' if u < 1 else '00:00', 1250, 380, 100, WHITE, a, 0.1, glow=u > .9)
    shadow(1000, 330 * (1 - u), t, 0.8 * (1 - u), 1 - u)
    ring(1250, 380, 170, t, tz)

def s9(t):
    tf = wt(9, 'feel'); ta = wt(9, 'act')
    pawn(420, FLOOR, 300, 'you', 1)
    pill('FEEL BRAVE', 820, 330, t, tf - 0.1, 30, WHITE)
    pill('ACT', 1230, 330, t, tf + 0.3, 30, WHITE)
    line([(950, 330), (1110, 330)], GREY, pop(t, tf + 0.3)[1], 5)
    xmark(1030, 330, 40, 40, seg(t, tf + 0.5, tf + 0.8))
    pill('ACT', 820, 520, t, ta + 0.2, 30, WHITE, glow=True)
    pill('BRAVE', 1230, 520, t, ta + 0.5, 30, BLUE_L, glow=True)
    line([(930, 520), (1110, 520)], BLUE_L, pop(t, ta + 0.5)[1], 5)
    tick(1450, 520, 28, pop(t, ta + 0.8)[1])

def s10(t):
    tf = wt(10, 'five')
    pawn(500, FLOOR, 330, 'you', 1)
    door2(1250, 'TONIGHT', 1.0, lit=seg(t, tf, tf + 1.0))
    k, a = pop(t, tf - 0.1)
    with at(850, 330, 1.2 * k): text('5:00', 850, 330, 90, WHITE, a, 0.1)

def s11(t):
    tl = wt(11, 'start')
    u = seg(t, S(11), S(11) + 0.8)
    pawn(640, FLOOR - 40 * (1 - u), 370, 'you', 1)
    stamp('ONE START', 1150, 330, t, tl - 0.3, BLUE_L, 52)
    ring(640, FLOOR - 190, 220, t, tl)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
