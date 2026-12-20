"""m42 "Comfort is expensive". YOU cyan."""
from mkit import *

def armchair(x, a=1.0, s=1.0):
    with at(x, FLOOR, s):
        line([(x - 130, FLOOR), (x - 130, FLOOR - 150), (x - 90, FLOOR - 210), (x + 90, FLOOR - 210), (x + 130, FLOOR - 150), (x + 130, FLOOR)], WHITE, a, 6, close=True, fill=((0.08, 0.12, 0.18), 1.0))
        line([(x - 130, FLOOR - 80), (x + 130, FLOOR - 80)], WHITE, a, 6)

def tag(x, y, lab, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x - 110, y - 40), (x + 60, y - 40), (x + 110, y), (x + 60, y + 40), (x - 110, y + 40)], col, a, 6, close=True, fill=(col, 0.2))
        text(lab, x - 10, y, 36, WHITE, a, 0.1)

def cal(x, y, lab, a=1.0, w=150, h=170):
    card(x, y, w, h, a); text(lab, x, y + 6, 36, WHITE, a, 0.1)

def s0(t):
    armchair(560); pawn(560, FLOOR - 70, 300, 'you', 1)
    k, a = pop(t, 0.4)
    n = 100 + int(20 * seg(t, 0.4, 1.4))
    tag(1250, 380, f'${n}', 1, 1.0 + 0.6 * k)
    ring(1250, 380, 200, t, 1.2)

def s1(t):
    tb = wt(1, 'bill'); ty = wt(1, 'years')
    armchair(520, 1.0, 0.85); pawn(520, FLOOR - 70, 280, 'you', 1)
    for i in range(6):
        u = seg(t, S(1) + 0.4 + 0.5 * i, S(1) + 0.9 + 0.5 * i)
        cal(900 + 150 * i, 400 + 140 * u, str(i + 1), (1 - u) if i < 5 else 1.0)
    pill('NO BILL', 1100, 640, t, tb - 0.1, 30, GREY)

def s2(t):
    items = [('bed', wt(2, 'bed')), ('clock', wt(2, 'routine')), ('desk', wt(2, 'job'))]
    pawn(420, FLOOR, 300, 'you', 1)
    for i, (lab, w) in enumerate(items):
        x = 850 + 330 * i
        k, a = pop(t, w - 0.1)
        with at(x, 440, 1.3 * k):
            card(x, 440, 220, 220, a); text(lab.upper(), x, 440, 50, BLUE_L, a, 0.12)

def s3(t):
    tf = wt(3, 'fine'); tp = wt(3, 'peace')
    armchair(560); pawn(560, FLOOR - 70, 300, 'you', 1)
    ring(560, FLOOR - 200, 260, t, S(3) + 0.1)
    stamp("THAT'S FINE", 1300, 360, t, S(3) + 0.1, BLUE_L, 56)
    pill('COMFORT = PEACE', 1300, 520, t, tp - 0.2, 32, WHITE)

def s4(t):
    tp = wt(4, 'peace'); tc = wt(4, 'comfort')
    u = seg(t, tc, tc + 1.0)
    pawn(500, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4))
    with at(950 - 120 * u, 420, 1.2 * k): card(950 - 120 * u, 420, 300, 140, a); text('PEACE', 950 - 120 * u, 420, 56, BLUE_L, a, 0.12, glow=True)
    with at(1350 + 150 * u, 420, 1.2 * k): card(1350 + 150 * u, 420, 330, 140, a); text('COMFORT', 1350 + 150 * u, 420, 52, GREY, a, 0.12)

def s5(t):
    tf = wt(5, 'safe'); tr = wt(5, 'road') if False else wt(5, 'did')
    armchair(500, 1.0, 0.85); pawn(500, FLOOR - 70, 280, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(5) + 0.1 * i)
        line([(300 + 120 * i, FLOOR - 30), (300 + 120 * i, FLOOR - 330)], WHITE, a, 6)
    pill('STAY SAFE', 500, 720, t, tf - 0.1, 30, GREY)
    u = seg(t, tr - 0.2, tr + 0.8)
    line([(1000, FLOOR), (1700, FLOOR - 120 * u)], BLUE_L, u, 8)
    pill('PEACE', 1400, 330, t, tr - 0.1, 34, BLUE_L, glow=True)
    pawn(1100 + 400 * u, FLOOR - 30 * u, 280, 'you', u)

def s6(t):
    tn = wt(6, 'nothing')
    pawn(420, FLOOR, 300, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(6) + 0.3 * i)
        with at(780 + 170 * i, 380, k): cal(780 + 170 * i, 380, 'YEAR', a, 140, 160)
    line([(780, 560), (1560, 560), (1560, 600), (780, 600)], WHITE, pop(t, tn - 0.2)[1], 5, close=True)
    text('EMPTY SHELF', 1170, 580, 28, GREY, pop(t, tn - 0.2)[1], 0.12)

def s7(t):
    tu = wt(7, 'uncomfortable')
    pawn(1300 - 500 * seg(t, S(7), E(7)) * 0 , FLOOR, 1, 'grey', 0)
    u = seg(t, S(7), E(7) - 0.3)
    for i in range(6):
        line([(500 + 150 * i, FLOOR - 40 * i), (650 + 150 * i, FLOOR - 40 * i), (650 + 150 * i, FLOOR - 40 * (i + 1)), (500 + 150 * (i + 1), FLOOR - 40 * (i + 1))], WHITE, 0.8, 5)
    pawn(540 + 750 * u, FLOOR - 40 * (6 * u) - 10, 220, 'you', 1)
    pill('UNCOMFORTABLE', 1500, 330, t, tu - 0.1, 30, BLUE_L, glow=True)

def s8(t):
    tc = wt(8, 'calls'); ta = wt(8, 'alarms'); tn = wt(8, 'no')
    pawn(420, FLOOR, 300, 'you', 1)
    for x, w, lab in ((820, tc, 'CALL'), (1150, ta, '5:30'), (1480, tn, 'NO')):
        k, a = pop(t, w - 0.1)
        with at(x, 420, 1.3 * k): card(x, 420, 220, 260, a); text(lab, x, 420, 56, BLUE_L if lab == 'NO' else WHITE, a, 0.12)
    stamp('EASY YES', 1480, 640, t, tn, GREY, 34)

def s9(t):
    th = wt(9, 'now'); tr = wt(9, 'regretful')
    pawn(420, FLOOR, 300, 'you', 1)
    door2(1000, 'HARD NOW', 1.0, lit=seg(t, th, th + 0.6))
    door2(1450, 'REGRET LATER', 0.8, lit=0.0)

def s10(t):
    tt = wt(10, 'today')
    u = seg(t, S(10), E(10) - 0.2)
    pawn(500 + 300 * u, FLOOR, 300, 'you', 1)
    line([(400, FLOOR + 10), (1700, FLOOR + 10)], GREY, 0.8, 6)
    k, a = pop(t, S(10) + 0.1)
    with at(1300, 420, 1.4 * k):
        card(1300, 420, 300, 260, a); text('ONE', 1300, 380, 60, WHITE, a, 0.12); text('HARD STEP', 1300, 450, 44, BLUE_L, a, 0.12, glow=True)

def s11(t):
    tb = wt(11, 'bill')
    u = seg(t, S(11), S(11) + 0.8)
    armchair(400, 0.6 * (1 - u) + 0.3)
    pawn(700 + 100 * u, FLOOR - 70 * (1 - u), 300, 'you', 1)
    k, a = pop(t, tb - 0.2)
    tag(1250, 400, '$$$$', 1, 1.8 * k)
    ring(800, FLOOR - 190, 220, t, tb)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
