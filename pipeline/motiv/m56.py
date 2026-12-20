"""m56 "You are what you repeat". YOU cyan."""
import math
from mkit import *
from m36 import tick
from m47 import book
from m42 import bedbig
RED = (1.0, 0.36, 0.36)

def loop(x, y, r, a, ang):
    pts = [(x + r * math.cos(ang + i / 20 * 5.0), y + r * math.sin(ang + i / 20 * 5.0)) for i in range(21)]
    line(pts, BLUE_L, a, 12, glow=True)
    ex, ey = pts[-1]
    line([(ex - 36, ey - 30), (ex, ey), (ex + 20, ey - 40)], BLUE_L, a, 12)

def dumbbell(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x - 110, y), (x + 110, y)], WHITE, a, 12)
        for d in (-1, 1):
            line([(x + d * 110 - 25, y - 70), (x + d * 110 + 25, y - 70), (x + d * 110 + 25, y + 70), (x + d * 110 - 25, y + 70)], col, a, 8, close=True, fill=(col, 0.4))

def bowl(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 120, y - 20), (x + 120, y - 20), (x + 80, y + 70), (x - 80, y + 70)], WHITE, a, 8, close=True, fill=((0.1, 0.2, 0.15), 1.0))
        for i, dx in enumerate((-60, 0, 60)):
            line([(x + dx - 30, y - 20), (x + dx, y - 70 - 12 * (i % 2)), (x + dx + 30, y - 20)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.4))

def ballot(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 130, y - 30), (x + 130, y - 30), (x + 130, y + 120), (x - 130, y + 120)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.25), glow=True)
        line([(x - 60, y - 30), (x + 60, y - 30)], WHITE, a, 12)
        line([(x - 40, y - 140), (x + 40, y - 140), (x + 40, y - 40), (x - 40, y - 40)], WHITE, a, 6, close=True, fill=((0.12, 0.2, 0.3), 1.0))

def glass(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 60, y - 90), (x + 60, y - 90), (x + 45, y + 90), (x - 45, y + 90)], WHITE, a, 8, close=True, fill=(BLUE_L, 0.35), glow=True)

def s0(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    loop(1250, 400, 190 * k, a, t * 2.0)
    ring(1250, 400, 280, t, 0.7)

def s1(t):
    td = wt(1, 'do')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(1) + 0.1)
    with at(900, 400, 1.5 * k):
        line([(780, 320), (1020, 320), (1020, 460), (940, 460), (900, 520), (900, 460), (780, 460)], GREY, a, 8, close=True, fill=((0.1, 0.12, 0.16), 1.0))
        for q in range(2): line([(820, 370 + 40 * q), (980 - 40 * q, 370 + 40 * q)], GREY, a, 6)
    xmark(900, 410, 170, 120, seg(t, S(1) + 0.6, S(1) + 1.0))
    k2, a2 = pop(t, S(1) + 1.3)
    with at(1300, 420, 1.5 * k2):
        line([(1200, 300), (1400, 300), (1400, 540), (1200, 540)], GREY, a2, 8, close=True, fill=((0.1, 0.12, 0.16), 1.0))
        for q in range(4): line([(1235, 350 + 45 * q), (1365 - 30 * (q % 2), 350 + 45 * q)], GREY, a2, 6)
    xmark(1300, 420, 150, 170, seg(t, S(1) + 1.9, S(1) + 2.3))
    k3, a3 = pop(t, td - 0.1)
    loop(1700, 460, 120 * k3, a3, t * 2.5)

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.1)
    dumbbell(780, 420, a, 1.6 * k)
    xmark(780, 420, 220, 130, seg(t, wt(2, 'fit') - 0.2, wt(2, 'fit') + 0.3))
    k2, a2 = pop(t, wt(2, 'salad') - 0.2)
    bowl(1400, 440, a2, 1.8 * k2)
    xmark(1400, 440, 200, 130, seg(t, wt(2, 'healthy') - 0.2, wt(2, 'healthy') + 0.3))

def s3(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(3) + 0.02)
    calendar(1000, 420, 'BAD', a)
    xmark(1000, 420, 120, 120, seg(t, wt(3, 'ruin') - 0.1, wt(3, 'ruin') + 0.4))
    k2, a2 = pop(t, S(3) + 0.6)
    for i in range(4):
        calendar(1230 + 110 * i, 560 - 15 * i, '', a2 * 0.8)
    tick(1400, 280, 60 * k2, a2)

def s4(t):
    tp = wt(4, 'pile')
    pawn(300, FLOOR, 280, 'you', 1)
    for i in range(6):
        k, a = pop(t, S(4) + 0.02 + 0.18 * i)
        calendar(650 + 170 * (i % 3), 500 - 200 * (i // 3) + 0 * i, str(i + 1), a)
    ring(960, 380, 360, t, tp)

def s5(t):
    pawn(420, FLOOR, 300, 'grey', 1)
    k, a = pop(t, S(5) + 0.1)
    phone(1050, 440, 220, 380, a)
    loop(1050, 440, 80 * k, a, t * 3.0)
    k2, a2 = pop(t, wt(5, 'scrolls'))
    pill('SOMEONE WHO SCROLLS', 1500, 700, t, wt(5, 'scrolls'), 30, RED)

def s6(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(6) + 0.1)
    bedbig(1000, 500, a, 1.8 * k)
    k2, a2 = pop(t, wt(6, 'book'))
    book(1000, 300, a2, 1.2 * k2, 1.0)
    pill('A READER', 1600, 560, t, wt(6, 'reader'), 34, BLUE_L, glow=True)

def s7(t):
    tr = wt(7, 'repeat')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(7) + 0.1)
    pawn(1000, FLOOR, 300, 'grey', a * 0.9)
    with at(1000, 280, 1.4 * k): text('?', 1000, 280, 110, GREY, a, 0.1, glow=True)
    ring(1000, 420, 230, t, S(7) + 0.3)
    pill('WHO DECIDES', 1000, 760, t, wt(7, 'decides'), 30, GREY)
    xmark(1000, 470, 110, 130, seg(t, wt(7, 'decides'), wt(7, 'decides') + 0.5))
    k2, a2 = pop(t, tr - 0.1)
    loop(1550, 440, 130 * k2, a2, t * 2.0)
    stamp('TRUE', 1550, 700, t, wt(7, 'true'), BLUE_L, 70)

def s8(t):
    tt = wt(8, 'tuesday')
    pawn(300, FLOOR, 280, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(8) + 0.25 * i + 0.1)
        calendar(620 + 220 * i, 460 - 18 * i, 'TUE', a)
    pill('FOR YEARS', 1100, 760, t, wt(8, 'years'), 36, BLUE_L, glow=True)

def s9(t):
    tc = wt(9, 'change')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(9) + 0.02)
    loop(1000, 420, 150 * k, a, t * 2.0)
    calendar(1000, 420, 'HABIT', a)
    k4, a4 = pop(t, S(9) + 0.2)
    phone(1350, 500, 190, 320, a4)
    xmark(1350, 500, 110, 170, seg(t, S(9) + 0.7, S(9) + 1.1))
    k2, a2 = pop(t, tc)
    with at(1600, 420, 1.3 * k2): text('CHANGE IT', 1600, 420, 56, BLUE_L, a2, 0.12, glow=True)
    ring(1600, 420, 230, t, tc)

def s10(t):
    tv = wt(10, 'vote')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(10) + 0.1)
    ballot(1000, 480, a, 1.7 * k)
    k2, a2 = pop(t, tv)
    pawn(1600, FLOOR, 340, 'you', a2 * 0.9)
    pill('WHO YOU BECOME', 1600, 780, t, tv + 0.3, 30, BLUE_L, glow=True)

def s11(t):
    pawn(300, FLOOR, 260, 'you', 1)
    k, a = pop(t, S(11) + 0.1)
    ballot(700, 500, a, 1.2 * k)
    k1, a1 = pop(t, wt(11, 'walk'))
    with at(1050, 520, 1.4 * k1): text('WALK', 1050, 520, 56, WHITE, a1, 0.14, glow=True)
    k2, a2 = pop(t, wt(11, 'page'))
    book(1400, 480, a2, 1.2 * k2)
    k3, a3 = pop(t, wt(11, 'glass'))
    glass(1750, 500, a3, 1.5 * k3)

def s12(t):
    pawn(560, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    loop(1250, 400, 190 * k, a, t * 2.0)
    k2, a2 = pop(t, wt(12, 'worth'))
    tick(1250, 700, 70 * k2, a2)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
register(SCENES)
