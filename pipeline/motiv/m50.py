"""m50 "You're allowed to start over". YOU cyan."""
from mkit import *
from m47 import book
from m42 import laptopbig
RED = (1.0, 0.36, 0.36)

def page(x, y, a=1.0, s=1.0, crumpled=False, lines=0, col=WHITE):
    with at(x, y, s):
        if crumpled:
            line([(x - 90, y - 120), (x - 20, y - 140), (x + 60, y - 110), (x + 95, y - 30), (x + 70, y + 60), (x + 90, y + 125), (x, y + 105), (x - 70, y + 130), (x - 100, y + 30), (x - 75, y - 40)], GREY, a, 6, close=True, fill=((0.1, 0.1, 0.12), 1.0))
        else:
            line([(x - 90, y - 125), (x + 90, y - 125), (x + 90, y + 125), (x - 90, y + 125)], col, a, 7, close=True, fill=((0.1, 0.14, 0.2), 1.0))
            for i in range(lines): line([(x - 60, y - 80 + 40 * i), (x + 60 - 25 * (i % 2), y - 80 + 40 * i)], BLUE_L, a, 6)

def pawn_tag(x, lab, a=1.0, h=250, col='grey'):
    pawn(x, FLOOR, h, col, a)

def s0(t):
    pawn(560, FLOOR, 340, 'you', 1)
    page(1000, 450, 1.0, 1.2, False, 0)
    k, a = pop(t, 0.4)
    page(1500, 480, 1.0, 1.0, True)
    xmark(1500, 480, 80, 80, seg(t, 0.4, 0.8))
    ring(1000, 450, 200, t, 1.2)

def s1(t):
    tb = wt(1, 'behind')
    pawn(900, FLOOR, 300, 'you', 1)
    line([(300, FLOOR + 40), (1700, FLOOR + 40)], GREY, 1, 8)
    k, a = pop(t, tb - 0.1)
    with at(500, 400, 1.2 * k): card(500, 400, 300, 120, a); text('BEHIND', 500, 400, 54, GREY, a, 0.14)
    xmark(500, 400, 150, 60, seg(t, tb + 0.2, tb + 0.6))
    pill('WHERE YOU ARE', 900, 700, t, S(1) + 0.3, 30, BLUE_L, glow=True)

def s2(t):
    ty = wt(2, 'year'); tf = wt(2, 'five')
    pawn(420, FLOOR, 300, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(2) + 0.2 * i)
        g = seg(t, ty + 0.2 * i, ty + 0.8 + 0.2 * i)
        with at(800 + 210 * i, 400, 1.2 * k): card(800 + 210 * i, 400, 160, 190, a * (1 - 0.6 * g)); text(f'Y{i + 1}', 800 + 210 * i, 400, 44, GREY if g > 0.5 else WHITE, a, 0.1)

def s3(t):
    tq = wt(3, 'quit'); tl = wt(3, 'lost')
    pawn(420 + 450 * seg(t, S(3), E(3) - 0.3), FLOOR, 300, 'you', 1)
    line([(300, FLOOR + 30), (1000, FLOOR + 30), (1300, FLOOR - 120), (1700, FLOOR - 220)], WHITE, 1, 8); line([(1000, FLOOR + 30), (1300, FLOOR + 60), (1700, FLOOR + 60)], WHITE, 1, 8)
    k, a = pop(t, tl - 0.2)
    with at(1450, 420, 1.3 * k): page(1450, 420, a, 1.0, True); text('?', 1450, 420, 80, WHITE, a, 0.1)
    text('FORK', 1200, 640, 34, GREY, pop(t, tq)[1], 0.14)

def s4(t):
    tf = wt(4, 'fine'); te = wt(4, 'erase')
    pawn(420, FLOOR, 300, 'you', 1)
    page(1000, 420, 1.0, 1.2, False, 3)
    u = seg(t, te - 0.4, te + 0.8)
    line([(930, 350), (930 + 140 * u, 350)], (0.02, 0.02, 0.03), 1.0, 40)
    k, a = pop(t, S(4) + 0.1)
    with at(1450, 480 + 20 * math.sin(t * 6) * u, 1.0): line([(1390, 440), (1510, 440), (1510, 520), (1390, 520)], WHITE, a, 6, close=True, fill=((0.2, 0.2, 0.24), 1.0))
    stamp("THAT'S FINE", 1500, 300, t, tf - 0.1, BLUE_L, 52)

def s5(t):
    th = wt(5, 'haven') if False else wt(5, 'isn')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    with at(900, 480, 1.5 * k): line([(830, 420), (970, 420), (990, 560), (810, 560)], GREY, a, 7, close=True, fill=((0.1, 0.1, 0.12), 1.0)); text('SPENT', 900, 500, 30, GREY, a, 0.14)
    with at(1450, 480, 1.5 * k): line([(1380, 420), (1520, 420), (1540, 560), (1360, 560)], BLUE_L, a, 7, close=True, fill=(BLUE_L, 0.35)); text('LEFT', 1450, 500, 34, WHITE, a, 0.14)
    line([(1000, 340), (1380, 340)], BLUE_L, a, 6); stamp('NOT COMING BACK', 900, 700, t, S(5) + 0.4, GREY, 40)

def s6(t):
    tn = wt(6, 'nobody')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    line([(900, FLOOR), (900, FLOOR - 320)], WHITE, a, 12); line([(1100, FLOOR), (1100, FLOOR - 320)], WHITE, a, 12)
    line([(900, FLOOR - 300), (1100, FLOOR - 300)], BLUE_L, a, 8)
    stamp('START', 1000, 330, t, S(6) + 0.1, BLUE_L, 60)
    with at(1500, 450, 1.4 * k): text('AGE?', 1500, 380, 70, GREY, a, 0.1); line([(1400, 330), (1600, 470)], RED, a, 10)
    pill('NO ID CHECK', 1000, 700, t, tn - 0.1, 30, WHITE)

def s7(t):
    for i, (x, ag, w, lab) in enumerate(((620, 40, 'careers', 'JOB'), (1050, 50, 'cities', 'CITY'), (1480, 60, 'languages', 'HELLO'))):
        k, a = pop(t, S(7) + 0.4 * i)
        pawn(x, FLOOR, 250, 'grey', a * 0.95)
        with at(x, 250, 1.2 * k): card(x, 270, 190, 90, a); text(str(ag), x, 270, 54, BLUE_L, a, 0.1, glow=True)
        k2, a2 = pop(t, wt(7, w) - 0.2)
        with at(x, 760, 1.3 * k2): text(lab, x, 760, 46, WHITE, a2, 0.14)
    pawn(250, FLOOR, 280, 'you', 1)

def s8(t):
    tl = wt(8, 'lessons')
    pawn(960, FLOOR - 4 * 60, 280, 'you', 1) if False else None
    for i in range(4):
        k, a = pop(t, S(8) + 0.2 * i)
        line([(800, FLOOR - 70 * i), (1120, FLOOR - 70 * i), (1120, FLOOR - 70 * (i + 1)), (800, FLOOR - 70 * (i + 1))], BLUE_L if i == 3 else WHITE, a, 6, close=True, fill=((0.08, 0.14, 0.22), 1.0))
    pawn(960, FLOOR - 280, 220, 'you', 1)
    stamp('0', 400, 400, t, S(8) + 0.1, GREY, 100)
    stamp('LESSONS', 1500, 400, t, tl - 0.2, BLUE_L, 70)

def s9(t):
    tw = wt(9, 'wasted')
    pawn(400, FLOOR, 300, 'you', 1)
    for i, (x, y) in enumerate(((900, 520), (1100, 560), (1300, 520))): page(x, y, 1.0, 0.6, True)
    k, a = pop(t, tw - 0.3)
    with at(1100, 380, 1.4 * k): book(1100, 380, a, 1.0, openb=1.0)
    ring(1100, 380, 200, t, tw)

def s10(t):
    tf = wt(10, 'failed')
    pawn(400, FLOOR, 300, 'you', 1)
    for i in range(4):
        k, a = pop(t, S(10) + 0.25 * i)
        x = 760 + 220 * i
        line([(x - 100, FLOOR), (x + 100, FLOOR), (x + 100, FLOOR - 55 * (i + 1)), (x - 100, FLOOR - 55 * (i + 1))], BLUE_L, a, 6, close=True, fill=(BLUE_L, 0.25 + 0.1 * i))
        xmark(x, FLOOR - 55 * (i + 1) - 40, 30, 30, a)
    pill('FAILED TRY', 760, 700, t, tf - 0.1, 28, GREY)

def s11(t):
    tl = wt(11, 'late')
    u = seg(t, S(11), E(11) - 0.3)
    pawn(380 + 800 * u, FLOOR, 300, 'you', 1)
    line([(1250, FLOOR), (1250, FLOOR - 300)], BLUE_L, 1, 10)
    k, a = pop(t, S(11) + 0.2)
    with at(1550, 350, 1.0 * k): page(1550, 400, a, 0.9, False, 4); text('PERFECT PLAN', 1550, 640, 30, GREY, a, 0.14)

def s12(t):
    tn = wt(12, 'ten')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    with at(950, 420, 1.3 * k): calendar(950, 420, 'TOMORROW', a)
    k, a = pop(t, tn - 0.2)
    with at(1400, 420, 1.5 * k): card(1400, 420, 280, 160, a); text('10:00', 1400, 420, 80, WHITE, a, 0.05, glow=True)

def s13(t):
    tn = wt(13, 'now')
    pawn(560, FLOOR, 340, 'you', 1)
    page(1000, 450, 1.0, 1.2, False, 1)
    line([(940, 350), (940 + 100 * seg(t, S(13) + 0.3, S(13) + 1.0), 350)], BLUE_L, 1.0, 8)
    stamp('NOW', 1500, 400, t, tn - 0.2, BLUE_L, 90)
    ring(1000, 450, 200, t, tn)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
register(SCENES)
