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


def bedbig(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 130, y + 50), (x + 130, y + 50)], WHITE, a, 7)
        line([(x - 130, y + 50), (x - 130, y - 70)], WHITE, a, 7)
        line([(x + 130, y + 50), (x + 130, y + 20)], WHITE, a, 7)
        line([(x - 120, y - 10), (x + 130, y - 10), (x + 130, y + 50), (x - 120, y + 50)], BLUE_L, a, 4, close=True, fill=((0.1, 0.16, 0.24), 1.0))
        line([(x - 115, y - 40), (x - 40, y - 40), (x - 40, y - 10), (x - 115, y - 10)], WHITE, a, 4, close=True, fill=((0.15, 0.2, 0.28), 1.0))
        text('Z z', x + 40, y - 60, 34, GREY, a, 0.1)

def laptopbig(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 110, y - 90), (x + 110, y - 90), (x + 110, y + 20), (x - 110, y + 20)], WHITE, a, 5, close=True, fill=((0.06, 0.08, 0.10), 1.0))
        line([(x - 140, y + 40), (x + 140, y + 40)], WHITE, a, 7)
        line([(x - 70, y - 20), (x - 20, y - 55), (x + 20, y - 25), (x + 75, y - 65)], BLUE_L, a, 5, glow=True)

def deskbig(x, a=1.0, s=1.0):
    with at(x, FLOOR, s):
        line([(x - 170, FLOOR - 120), (x + 170, FLOOR - 120), (x + 170, FLOOR - 100), (x - 170, FLOOR - 100)], WHITE, a, 6, close=True, fill=((0.08, 0.1, 0.14), 1.0))
        line([(x - 140, FLOOR - 100), (x - 140, FLOOR)], WHITE, a, 6); line([(x + 140, FLOOR - 100), (x + 140, FLOOR)], WHITE, a, 6)
    laptopbig(x, FLOOR - 220, a, s * 0.9)

def lamp(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 60, y - 60), (x + 60, y - 60), (x + 35, y - 130), (x - 35, y - 130)], BLUE_L, a, 6, close=True, fill=(BLUE_L, 0.4))
        line([(x, y - 60), (x, y + 80)], WHITE, a, 6); line([(x - 40, y + 80), (x + 40, y + 80)], WHITE, a, 8)

def phonebig(x, y, a=1.0, s=1.0, lab='CALL'):
    """lab = what the line is about; never leave CALL on a phone that isn't calling."""
    with at(x, y, s):
        phone(x, y, 150, 280, a); text(lab, x, y, fit(lab, 124, 34, 0.1), BLUE_L, a, 0.1)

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
    items = [wt(2, 'bed'), wt(2, 'routine'), wt(2, 'job')]
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, items[0] - 0.1)
    bedbig(820, FLOOR - 120, a, 1.3 * k)
    k, a = pop(t, items[1] - 0.1)
    with at(1230, 430, 1.4 * k): clockface(1230, 430, 100, t * 2, a)
    k, a = pop(t, items[2] - 0.1)
    deskbig(1620, a, 0.85 * k)

def s3(t):
    tf = wt(3, 'fine'); tp = wt(3, 'peace')
    armchair(560); pawn(560, FLOOR - 70, 300, 'you', 1)
    ring(560, FLOOR - 200, 260, t, S(3) + 0.1)
    k, a = pop(t, S(3) + 0.05)
    lamp(1000, 420, a, 1.5 * k)
    okay(1350, 380, t, S(3) + 0.1)
    bedbig(1400, FLOOR - 120, pop(t, tp - 0.2)[1], 1.0)

def s4(t):
    tp = wt(4, 'peace'); tc = wt(4, 'comfort')
    u = seg(t, tc, tc + 1.0)
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4))
    with at(900 - 80 * u, 430, 1.5 * k):
        sun(900 - 80 * u, 420, 90, a, t)
        line([(760 - 80 * u, 520), (1040 - 80 * u, 520)], BLUE_L, a, 6); line([(790 - 80 * u, 550), (1010 - 80 * u, 550)], BLUE_L, a * 0.6, 5)
    text('PEACE', 900 - 80 * u, 640, 44, BLUE_L, a, 0.14, glow=True)
    kk, aa = pop(t, tc - 0.2)
    armchair(1500 + 100 * u, aa, 1.2 * kk)
    text('COMFORT', 1500 + 100 * u, 700, 44, GREY, aa, 0.14)

def s5(t):
    tf = wt(5, 'safe'); tr = wt(5, 'road') if False else wt(5, 'did')
    armchair(500, 1.0, 0.85); pawn(500, FLOOR - 70, 280, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(5) + 0.1 * i)
        line([(300 + 120 * i, FLOOR - 30), (300 + 120 * i, FLOOR - 330)], WHITE, a, 6)
    pill('STAY SAFE', 500, 720, t, tf - 0.1, 30, GREY)
    u = seg(t, tr - 0.2, tr + 0.8)
    line([(1000, FLOOR), (1700, FLOOR - 120 * u)], BLUE_L, u, 8)
    pill('PEACE', 1500, 250, t, tr - 0.1, 34, BLUE_L, glow=True)
    pawn(1100 + 400 * u, FLOOR - 30 * u, 280, 'you', u)

def s6(t):
    tn = wt(6, 'nothing')
    pawn(380, FLOOR, 300, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(6) + 0.3 * i)
        with at(700 + 215 * i, 400, 1.5 * k): cal(700 + 215 * i, 400, 'YEAR', a, 150, 170)
    sh = pop(t, tn - 0.2)[1]
    line([(680, 590), (1780, 590)], WHITE, sh, 6); line([(680, 590), (680, 640)], WHITE, sh, 6); line([(1780, 590), (1780, 640)], WHITE, sh, 6)
    text('EMPTY SHELF', 1230, 680, 32, GREY, sh, 0.14)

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
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, tc - 0.1)
    phonebig(800, 420, a, 1.3 * k)
    k, a = pop(t, ta - 0.1)
    with at(1180, 420, 1.5 * k): clockface(1180, 420, 100, 1.5 + 0 * t, a)
    text('5:30', 1180, 580, 40, BLUE_L, a, 0.12)
    k, a = pop(t, tn - 0.1)
    with at(1550, 440, 1.3 * k):
        door2(1550, 'EASY YES', a, lit=0.3)
    xmark(1550, 440, 80, 140, seg(t, tn, tn + 0.3)) if False else stamp('NO', 1550, 720, t, tn - 0.1, BLUE_L, 70)

def s9(t):
    th = wt(9, 'now'); tr = wt(9, 'regretful')
    pawn(380, FLOOR, 300, 'you', 1)
    with at(1000, FLOOR, 1.15): door2(1000, 'HARD NOW', 1.0, lit=seg(t, th, th + 0.6))
    with at(1480, FLOOR, 1.15): door2(1480, 'REGRET LATER', 0.8, lit=0.0)
    stamp('HARD NOW', 1000, 720, t, S(9) + 0.1, BLUE_L, 44)
    stamp('REGRET', 1480, 720, t, tr - 0.2, GREY, 44)

def s10(t):
    tt = wt(10, 'today')
    u = seg(t, S(10), E(10) - 0.2)
    pawn(480 + 300 * u, FLOOR, 300, 'you', 1)
    line([(400, FLOOR + 10), (1700, FLOOR + 10)], GREY, 0.8, 6)
    for i in range(5):
        k, a = pop(t, S(10) + 0.1 + 0.15 * i)
        x = 900 + 160 * i
        line([(x - 60, FLOOR + 10), (x + 60, FLOOR + 10), (x + 60, FLOOR - 40 - 55 * i), (x - 60, FLOOR - 40 - 55 * i)], BLUE_L if i == 4 else WHITE, a, 6, close=True, fill=((0.08, 0.12, 0.18), 1.0))
    stamp('ONE HARD STEP', 1250, 330, t, tt - 0.3, BLUE_L, 52)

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
