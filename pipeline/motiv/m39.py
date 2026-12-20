"""m39 "Discipline beats talent. Always." YOU cyan; genius grey with bulb."""
from mkit import *

def bulb(x, y, a=1.0, lit=1.0, s=1.0):
    r = 36 * s
    line([(x - r, y), (x - r * .6, y - r * 1.2), (x + r * .6, y - r * 1.2), (x + r, y)], YELLOW if False else WHITE, a, 5, close=True, fill=(BLUE_L, 0.35 * lit))
    line([(x - r * .5, y + r * .5), (x + r * .5, y + r * .5)], WHITE, a, 5)

def genius(x, y=None, h=300, a=1.0):
    y = FLOOR if y is None else y
    pawn(x, y, h, 'grey', a)
    bulb(x, y - h - 50, a)

def podium(x, h, a=1.0, w=240, glow=False):
    line([(x - w / 2, FLOOR), (x - w / 2, FLOOR - h), (x + w / 2, FLOOR - h), (x + w / 2, FLOOR)], BLUE_L if glow else WHITE, a, 6, close=True, fill=((0.08, 0.12, 0.18), 1.0))
    line([(x - w / 2 - 120, FLOOR), (x - w / 2 - 120, FLOOR - h * 0.6), (x - w / 2, FLOOR - h * 0.6)], WHITE, a, 5)
    line([(x + w / 2 + 120, FLOOR), (x + w / 2 + 120, FLOOR - h * 0.4), (x + w / 2, FLOOR - h * 0.4)], WHITE, a, 5)
    text('1', x, FLOOR - h / 2, 80, BLUE_L if glow else WHITE, a, 0.1, glow=glow)

def dumbbell2(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 90, y), (x + 90, y)], WHITE, a, 10)
        for dx in (-90, 90):
            line([(x + dx - 25, y - 55), (x + dx + 25, y - 55), (x + dx + 25, y + 55), (x + dx - 25, y + 55)], BLUE_L, a, 5, close=True, fill=(BLUE_L, 0.5))

def s0(t):
    pawn(560, FLOOR, 340, 'you', 1)
    dumbbell2(560, FLOOR - 40, 1.0)
    genius(1250, h=330)
    k, a = pop(t, 0.4)
    stamp('VS', 900, 400, t, 0.3, WHITE, 70)
    ring(560, FLOOR - 170, 200, t, 1.2)

def s1(t):
    tt = wt(1, 'talented'); ts = wt(1, 'successful')
    genius(520, h=300)
    podium(1250, 200)
    k, a = pop(t, S(1))
    pill('SUCCESS', 1550, 330, t, ts - 0.1, 36, BLUE_L, glow=True)
    pawn(1250, FLOOR - 200, 200, 'grey', 0.8)
    xmark(520, 260, 70, 70, seg(t, ts + 0.3, ts + 0.6)) if False else None
    pill('TALENT', 520, 560, t, tt - 0.1, 30, WHITE)

def s2(t):
    tsm = wt(2, 'feels'); ta = wt(2, 'anyway')
    pawn(420, FLOOR, 300, 'you', 1)
    with at(1000, FLOOR, 1.0):
        door2(1000, 'TALENT', 0.7, lit=0.5 + 0.5 * math.sin(t * 5) * seg(t, S(2), ta))
    with at(1500, FLOOR, 1.0):
        door2(1500, 'DISCIPLINE', 1.0, lit=seg(t, ta - 0.2, ta + 0.5))
    stamp('SOMETIMES', 1000, 720, t, S(2) + 0.1, GREY, 46)
    stamp('ALWAYS', 1500, 720, t, ta - 0.1, BLUE_L, 52)

def s3(t):
    tf = wt(3, 'fine'); th = wt(3, 'head')
    line([(500, FLOOR + 5), (1750, FLOOR + 5)], GREY, 0.7, 5)
    pawn(640, FLOOR, 280, 'grey', 1)
    kk, aa = pop(t, S(3) + 0.05)
    x0 = 1100 + 100 * seg(t, th, th + 1.0)
    pawn(x0, FLOOR, 320, 'you', 1)
    line([(500, FLOOR), (500, FLOOR - 200)], WHITE, aa, 8)
    text('START', 500, FLOOR - 230, 34, WHITE, aa, 0.12)
    line([(700, 480), (x0 - 120, 480)], BLUE_L, aa, 8); line([(x0 - 150, 450), (x0 - 120, 480), (x0 - 150, 510)], BLUE_L, aa, 8)
    pill('HEAD START', 800, 330, t, S(3) + 0.1, 40, BLUE_L, glow=True)
    stamp("THAT'S FINE", 1500, 300, t, tf - 0.1, BLUE_L, 46)

def s4(t):
    ts = wt(4, 'keep'); tr = wt(4, 'running')
    u = seg(t, S(4), E(4) - 0.3)
    pawn(560 + 120 * min(u * 2, 1), FLOOR, 300, 'grey', 1)
    pawn(900 + 500 * u, FLOOR, 300, 'you', 1)
    pill('STOPS', 560 + 120 * min(u * 2, 1), 190, t, ts - 0.1, 28, GREY) if False else pill('STOPPED', 680, 230, t, wt(4, 'only') - 0.1, 28, GREY)
    pill('KEEPS WALKING', 1200, 230, t, tr - 0.2, 28, BLUE_L)

def s5(t):
    tb = wt(5, 'brilliant'); tw = wt(5, 'week')
    genius(700, h=300)
    k, a = pop(t, tb)
    text('Zzz', 780, FLOOR - 380, 44, GREY, seg(t, tw - 0.3, tw), 0.1)
    n = int(7 * seg(t, tb, tw + 0.5))
    for i in range(7):
        with at(1150 + 85 * i, 400, 1.0): card(1150 + 85 * i, 400, 70, 80, pop(t, tb + 0.1 * i)[1]); 
    for i in range(n): line([(1130 + 85 * i, 400), (1170 + 85 * i, 400)], GREY, 1, 6)
    pill('1 WEEK', 1400, 530, t, tw - 0.1, 30, WHITE)

def s6(t):
    ty = wt(6, 'years'); td = wt(6, 'day') if False else wt(6, 'same')
    pawn(480, FLOOR, 330, 'you', 1)
    n = 1 + int(5 * seg(t, S(6), E(6) - 0.4))
    for i in range(5):
        k, a = pop(t, S(6) + 0.1 + 0.45 * i)
        with at(900 + 160 * i, FLOOR - 70 * i - 80, k):
            card(900 + 160 * i, FLOOR - 70 * i - 80, 140, 130, a); text(f'Y{i + 1}', 900 + 160 * i, FLOOR - 70 * i - 80, 40, BLUE_L if i < n else GREY, a, 0.1)
    k0, a0 = pop(t, S(6) + 0.05)
    with at(700, 330, 1.2 * k0): card(700, 330, 300, 120, a0); text('SAME TASK', 700, 330, 40, WHITE, a0, 0.12)

def s7(t):
    tu = wt(7, 'unstoppable')
    podium(1250, 200)
    pawn(1250, FLOOR - 200, 200, 'grey', 1)
    bulb(1480, FLOOR - 330, 1.0, 1.0, 1.3)
    pawn(520, FLOOR, 250, 'you', 0.8)
    pill('DAY 1', 520, 720, t, S(7) - 0.1, 34, WHITE)
    ring(1250, FLOOR - 300, 150, t, tu)

def s8(t):
    ty = wt(8, 'year'); tl = wt(8, 'league')
    podium(1100, 220, 1.0, 320, True)
    pawn(1100, FLOOR - 220, 210, 'you', 1)
    genius(520, h=130)
    pill('YEAR 5', 1450, 330, t, ty - 0.1, 36, BLUE_L, glow=True)
    pill('ANOTHER LEAGUE', 1500, 480, t, tl - 0.1, 28, WHITE)

def s9(t):
    tf = wt(9, 'finishes')
    u = seg(t, S(9), tf + 0.4)
    pawn(480 + 650 * u, FLOOR, 330, 'you', 1)
    for x in (1350, 1700):
        line([(x, FLOOR), (x, FLOOR - 380)], WHITE, 1, 12)
    line([(1350, FLOOR - 380), (1700, FLOOR - 380), (1700, FLOOR - 300), (1350, FLOOR - 300)], BLUE_L, 1, 6, close=True, fill=(BLUE_L, 0.3))
    text('FINISH', 1525, FLOOR - 340, 56, WHITE, 1, 0.14, glow=True)
    t0 = 1 - seg(t, tf, tf + 0.4)
    line([(1350, FLOOR - 120), (1350 + 350 * t0, FLOOR - 120)], BLUE_L, 1, 12)
    k, a = pop(t, S(9) + 0.05)
    with at(480, 740, 1.2 * k): card(480, 740, 300, 100, a); text('TALENT STARTS', 480, 740, 34, GREY, a, 0.12)
    stamp('DISCIPLINE FINISHES', 1000, 740, t, tf - 0.2, BLUE_L, 44)

def s10(t):
    tg = wt(10, 'gifted'); ts = wt(10, 'showing')
    pawn(420, FLOOR, 300, 'you', 1)
    for i, (x, lab, col) in enumerate(((880, 'GIFT', GREY), (1380, 'SHOW UP', BLUE_L))):
        k, a = pop(t, S(10) + 0.05 if i == 0 else ts - 0.3)
        with at(x, 420, k):
            ring(x, 420, 120, t, 0) if False else line([(x - 100, 420), (x - 70, 340), (x + 70, 340), (x + 100, 420), (x + 70, 500), (x - 70, 500)], col, a, 7, close=True)
            text(lab, x, 560, 36, col, a, 0.12)
            ang = (0.2 if i == 0 else 6 * seg(t, ts, E(10)))
            line([(x, 420), (x + 80 * math.cos(ang), 420 + 80 * math.sin(ang))], col, a, 8)
    text('LOCKED', 880, 330, 30, GREY, pop(t, tg)[1], 0.1)

def s11(t):
    tm = wt(11, 'tomorrow')
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(11) + 0.1)
    with at(1250, 420, 1.4 * k):
        card(1250, 420, 300, 300, a); text('TOMORROW', 1250, 400, 44, BLUE_L, a, 0.1, glow=True)
    u = seg(t, tm, E(11) - 0.2)
    pawn(520 + 560 * u * 0.9, FLOOR, 330, 'you', 1) if False else ring(1250, 420, 200, t, tm + 0.3)

def s12(t):
    tb = wt(12, 'always')
    pawn(560, FLOOR, 340, 'you', 1)
    dumbbell2(560, 330 - 60 * seg(t, S(12), S(12) + 0.6), 1.0, 1.3)
    genius(1250, h=300, a=0.5)
    ring(560, FLOOR - 170, 200, t, tb)
    stamp('ALWAYS', 900, 480, t, tb - 0.1, BLUE_L, 70)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
register(SCENES)
