"""m45 "Your circle sets your ceiling". YOU cyan; circle = grey pawns."""
from mkit import *

def ceil(y, a=1.0, col=BLUE_L, hands=False):
    line([(300, y), (1750, y)], col, a, 8, glow=True)
    for x in range(340, 1750, 120): line([(x, y), (x + 30, y - 22)], col, a * 0.5, 4)

def ring_of(xs, h, t, a=1.0):
    for x in xs: pawn(x, FLOOR, h, 'grey', a * 0.95)

def sofa(x, a=1.0):
    line([(x - 130, FLOOR), (x - 130, FLOOR - 120), (x + 130, FLOOR - 120), (x + 130, FLOOR)], WHITE, a, 6, close=True, fill=((0.08, 0.12, 0.18), 1.0))
    line([(x - 150, FLOOR - 120), (x - 150, FLOOR - 190), (x - 100, FLOOR - 190), (x - 100, FLOOR - 120)], WHITE, a, 6)

def s0(t):
    u = 0.6 + 0.4 * seg(t, 0.4, 0.9)
    ceil(300 + 60 * u)
    ring_of((330, 560, 1340, 1570), 250, t)
    pawn(960, FLOOR, 250, 'you', 1)
    ring(960, FLOOR - 125, 200, t, 1.2)
    text('CEILING', 1700, 340, 28, BLUE_L, 1, 0.14)

def s1(t):
    ta = wt(1, 'average')
    ceil(270, 0.6)
    for i, (x, h) in enumerate(((420, 300), (680, 330), (940, 280), (1200, 310))):
        k, a = pop(t, S(1) + 0.15 * i)
        pawn(x, FLOOR, h * k, 'grey', 0.95)
    u = seg(t, ta - 0.2, ta + 0.8)
    pawn(1500, FLOOR, 300 - 60 * u, 'you', 1)
    line([(1650, FLOOR - 245 * (1 - 0.0)), (1750, FLOOR - 245)], WHITE, 0.0, 1)
    pill('AVERAGE', 1000, 700, t, ta - 0.1, 34, BLUE_L, glow=True)

def s2(t):
    tf = wt(2, 'fine')
    pawn(560, FLOOR, 300, 'you', 1)
    for x in (1000, 1250, 1500): pawn(x, FLOOR, 260, 'grey', 0.95)
    ring(1250, FLOOR - 130, 380, t, S(2) + 0.1)
    stamp("THAT'S FINE", 1250, 270, t, tf - 0.1, BLUE_L, 58)
    for x in (1000, 1250, 1500): text('♥', x, FLOOR - 300, 36, BLUE_L, 0.9, 0.05)

def s3(t):
    tc = wt(3, 'complaints'); tp = wt(3, 'plans'); te = wt(3, 'excuses')
    pawn(460, FLOOR, 300, 'you', 1)
    for i, (x, w, lab) in enumerate(((900, tc, 'SAME COMPLAINTS'), (1300, tp, 'SAME PLANS'), (1700, te, 'SAME EXCUSES'))):
        k, a = pop(t, w - 0.3)
        pawn(x, FLOOR, 240, 'grey', 0.95)
        with at(x, 360, k): bubble(x - 20, 360, lab.replace('SAME ', ''), a, k, grey=True)

def s4(t):
    tn = wt(4, 'nobody'); tb = wt(4, 'building')
    sofa(900); sofa(1400)
    pawn(900, FLOOR - 120, 200, 'grey', 0.95); pawn(1400, FLOOR - 120, 200, 'grey', 0.95)
    pawn(480, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    line([(1000, 330), (1300, 330), (1300, 360), (1000, 360)], WHITE, a, 6, close=True, fill=((0.08, 0.1, 0.14), 1.0))
    text('NO TOOLS', 1150, 280, 40, GREY, a, 0.14)
    xmark(1150, 330, 100, 40, seg(t, tb, tb + 0.4))

def s5(t):
    tm = wt(5, 'comfortable')
    from m42 import armchair as arm
    pawn(960, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    arm(480, a, 1.2 * k)
    k, a = pop(t, S(5) + 0.2)
    with at(1420, 480, 1.6 * k):
        line([(1350, 430), (1490, 430), (1475, 560), (1365, 560)], WHITE, a, 7, close=True, fill=((0.1, 0.12, 0.16), 1.0))
        P.c.new_path(); P.c.arc(1505, 485, 26, -1.4, 1.4); rgba(WHITE, a); P.c.set_line_width(7); P.c.stroke()
        for i in (-25, 0, 25): line([(1420 + i, 405), (1420 + i + 8, 375), (1420 + i, 345)], GREY, a * 0.7, 5)
    k, a = pop(t, S(5) + 0.35)
    for i, (x, y) in enumerate(((1680, FLOOR - 40), (1760, FLOOR - 40), (1720, FLOOR - 110))):
        with at(x, y, 1.0 * k): line([(x - 65, y - 40), (x + 65, y - 40), (x + 65, y + 40), (x - 65, y + 40)], BLUE_L, a, 5, close=True, fill=(BLUE_L, 0.25))
    stamp('COMFORTABLE', 1000, 700, t, tm - 0.2, BLUE_L, 46)

def s6(t):
    ts = wt(6, 'starting')
    pawn(560, FLOOR, 330, 'you', 1)
    k, a = pop(t, ts - 0.2)
    with at(1150, 400, 1.6 * k):
        card(1150, 400, 300, 160, a); text('START', 1150, 400, 64, WHITE, a, 0.12, glow=True)
    for x in (1500, 1700): pawn(x, FLOOR, 220, 'grey', 0.9)

def s7(t):
    tw = wt(7, 'bother'); tj = wt(7, 'work')
    pawn(380, FLOOR, 300, 'you', 1)
    for x in (1000, 1500): pawn(x, FLOOR, 240, 'grey', 0.95)
    k, a = pop(t, S(7) + 0.05)
    with at(1000, 340, 1.0 * k): bubble(980, 340, 'WHY BOTHER?', a, k, grey=True)
    k, a = pop(t, tj - 0.5)
    with at(1500, 340, 1.0 * k): bubble(1480, 340, 'TOO MUCH WORK', a, k, grey=True)

def s8(t):
    tf = wt(8, 'fear'); tm = wt(8, 'mask') if False else wt(8, 'friendly')
    pawn(480, FLOOR, 300, 'you', 1)
    pawn(1100 + 4 * math.sin(t * 40) * seg(t, tf, tf + 0.5), FLOOR, 300, 'grey', 1)
    u = seg(t, tf, tf + 0.8)
    with at(1100, FLOOR - 445 + 110 * u, 1.4):
        P.c.new_path(); P.c.arc(1100, FLOOR - 445 + 110 * u + 160, 70, 0, 2 * math.pi); rgba(BLUE_L, 1 - 0.3 * u); P.c.set_line_width(7); P.c.stroke()
        line([(1075, FLOOR - 445 + 110 * u + 145), (1075, FLOOR - 445 + 110 * u + 140)], BLUE_L, 1, 6); line([(1125, FLOOR - 445 + 110 * u + 145), (1125, FLOOR - 445 + 110 * u + 140)], BLUE_L, 1, 6)
        line([(1070, FLOOR - 445 + 110 * u + 185), (1100, FLOOR - 445 + 110 * u + 200), (1130, FLOOR - 445 + 110 * u + 185)], BLUE_L, 1, 6)
    pill('FEAR', 1500, 400, t, tf - 0.1, 40, GREY)

def s9(t):
    tg = wt(9, 'grow'); tp = wt(9, 'past')
    u = seg(t, tg - 0.2, tg + 0.8)
    ceil(330, 1.0)
    pawn(900, FLOOR, 250 + 80 * u, 'you', 1)
    for x in (420, 1380): pawn(x, FLOOR, 250, 'grey', 0.95)
    for x in (420, 1380):
        line([(x - 30, FLOOR - 270), (x - 30, 360)], WHITE, 0.7, 6); line([(x + 30, FLOOR - 270), (x + 30, 360)], WHITE, 0.7, 6)
    pill('HELD DOWN', 1380, 700, t, tp - 0.2, 30, GREY)

def s10(t):
    tk = wt(10, 'keep'); tr = wt(10, 'rooms')
    pawn(500, FLOOR, 300, 'you', 1)
    pawn(900, FLOOR, 250, 'grey', 0.9)
    text('♥', 900, FLOOR - 290, 40, BLUE_L, pop(t, tk)[1], 0.05)
    door2(1250, 'NEW ROOM', 1.0, lit=seg(t, tr - 0.2, tr + 0.8))
    for i, x in enumerate((1500, 1650)):
        k, a = pop(t, tr + 0.5 + 0.2 * i)
        pawn(x, FLOOR, 250, 'you', a * 0.9)

def s11(t):
    tr = wt(11, 'lifts')
    u = eo(seg(t, tr - 0.2, tr + 1.0))
    ceil(360 - 120 * u)
    pawn(960, FLOOR, 280, 'you', 1)
    for i, x in enumerate((420, 700, 1220, 1500)):
        k, a = pop(t, S(11) + 0.1 * i)
        pawn(x, FLOOR, 250 * k + 20 * u, 'grey' if i % 2 == 0 else 'you', a * 0.9)

def s12(t):
    tr = wt(12, 'ceiling')
    ceil(235, 1.0)
    pawn(960, FLOOR, 260, 'you', 1)
    ring_of((250, 480, 700, 1220, 1440, 1670), 250, t)
    ring(960, FLOOR - 130, 200, t, tr)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
register(SCENES)
