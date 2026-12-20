"""m60 "Stop comparing your beginning". YOU cyan."""
import math
from mkit import *
from m36 import tick
from m47 import book
from m42 import phonebig, laptopbig
RED = (1.0, 0.36, 0.36)

def screen(x, y, a=1.0, s=1.0, col=BLUE_L, lab=''):
    with at(x, y, s):
        line([(x - 150, y - 90), (x + 150, y - 90), (x + 150, y + 90), (x - 150, y + 90)], WHITE, a, 8, close=True, fill=((0.08, 0.14, 0.22), 1.0))
        line([(x - 40, y - 40), (x + 50, y), (x - 40, y + 40)], col, a, 8, close=True, fill=(col, 0.5), glow=True)
        line([(x - 60, y + 130), (x + 60, y + 130)], WHITE, a, 8); line([(x, y + 90), (x, y + 130)], WHITE, a, 8)
        if lab: text(lab, x, y - 130, 34, col, a, 0.12)

def camera(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 110, y - 60), (x + 70, y - 60), (x + 70, y + 60), (x - 110, y + 60)], WHITE, a, 8, close=True, fill=((0.1, 0.14, 0.2), 1.0))
        line([(x + 70, y - 20), (x + 130, y - 50), (x + 130, y + 50), (x + 70, y + 20)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.4))
        line([(x - 70 + 40 * math.cos(i / 12 * 6.283), y + 40 * math.sin(i / 12 * 6.283)) for i in range(13)], BLUE_L, a, 7, close=True)

def trophy(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 70, y - 90), (x + 70, y - 90), (x + 50, y + 10), (x - 50, y + 10)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.4), glow=True)
        line([(x, y + 10), (x, y + 70)], WHITE, a, 10); line([(x - 50, y + 70), (x + 50, y + 70)], WHITE, a, 10)

def scales(x, y, a=1.0, s=1.0, tilt=0.0):
    with at(x, y, s):
        line([(x, y + 120), (x, y - 100)], WHITE, a, 10); line([(x - 70, y + 120), (x + 70, y + 120)], WHITE, a, 10)
        lx, ly = x - 150, y - 100 - 40 * tilt; rx, ry = x + 150, y - 100 + 40 * tilt
        line([(lx, ly), (rx, ry)], BLUE_L, a, 10, glow=True)
        for px, py in ((lx, ly), (rx, ry)):
            line([(px, py), (px - 60, py + 90), (px + 60, py + 90)], WHITE, a, 6)
            line([(px - 70, py + 90), (px + 70, py + 90)], WHITE, a, 10)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    book(1150, 460, a, 1.8 * k)
    ring(1150, 440, 260, t, 0.8)
    stamp('1', 1150, 460, t, 0.6, BLUE_L, 90)

def s1(t):
    tt = wt(1, 'twenty')
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    book(700, 480, a, 1.2 * k)
    stamp('1', 700, 480, t, S(1) + 0.3, BLUE_L, 70)
    k2, a2 = pop(t, tt - 0.2)
    for i in range(4): book(1300 + 90 * i, 420 - 5 * i, a2 * (0.4 if i < 3 else 1.0), 1.4 * k2)
    stamp('20', 1700, 440, t, tt, WHITE, 70)

def s2(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    trophy(900, 420, a, 2.0 * k)
    k2, a2 = pop(t, wt(2, 'years'))
    for i in range(5): calendar(1300 + 130 * i, 520 - 12 * i, '', a2 * 0.7)
    ring(900, 420, 220, t, S(2) + 0.3)
    xmark(1500, 480, 40, 40, 0)

def s3(t):
    pawn(420, FLOOR, 300, 'you', 1)
    pawn(1500, FLOOR, 300, 'grey', 1)
    k, a = pop(t, S(3) + 0.02)
    scales(960, 440, a, 1.8 * k, math.sin(t * 2.0) * 0.6)

def s4(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    screen(850, 420, a, 1.5 * k, BLUE_L, 'THEIRS')
    k2, a2 = pop(t, wt(4, 'behind') - 0.2)
    camera(1450, 420, a2, 1.5 * k2)
    pill('YOUR BEHIND THE SCENES', 1450, 700, t, wt(4, 'behind'), 30, GREY)
    ring(850, 420, 230, t, wt(4, 'highlights'))

def s5(t):
    pawn(300, FLOOR, 270, 'grey', 1)
    k, a = pop(t, S(5) + 0.05)
    screen(800, 420, a, 1.5 * k, GREY, 'FIRST VIDEO')
    k2, a2 = pop(t, wt(5, 'views'))
    with at(1350, 420, 1.4 * k2): text('3 VIEWS', 1350, 420, 70, RED, a2, 0.12, glow=True)
    k3, a3 = pop(t, wt(5, 'mess'))
    pill('A MESS', 1350, 640, t, wt(5, 'mess'), 34, GREY)

def s6(t):
    pawn(1500, FLOOR, 330, 'grey', 1)
    k, a = pop(t, S(6) + 0.05)
    trophy(1000, 430, a, 1.8 * k)
    k2, a2 = pop(t, wt(6, 'beginner'))
    pawn(500, FLOOR, 240, 'you', a2)
    pill('BEGINNER', 500, 760, t, wt(6, 'beginner'), 32, BLUE_L, glow=True)
    pill('EXPERT', 1500, 760, t, wt(6, 'expert'), 32, GREY)

def s7(t):
    pawn(520, FLOOR, 300, 'you', 1)
    pawn(1300, FLOOR, 300, 'grey', 1)
    k, a = pop(t, S(7) + 0.2)
    line([(780, 430), (1040, 430)], BLUE_L, a, 26, glow=True); line([(780, 520), (1040, 520)], BLUE_L, a, 26, glow=True)
    k2, a2 = pop(t, wt(7, 'ugly'))
    pill('UGLY', 910, 700, t, wt(7, 'ugly'), 34, GREY)

def s8(t):
    pawn(300, FLOOR, 270, 'grey', 1)
    ds = ['DRAFT', 'DOUBTS', 'SILENCE']
    for i, lab in enumerate(ds):
        k, a = pop(t, S(8) + 0.3 + 0.9 * i)
        x = 750 + 380 * i
        if i == 0: book(x, 450, a, 1.5 * k)
        elif i == 1: 
            with at(x, 450, 1.5 * k): text('?', x, 450, 140, GREY, a, 0.1, glow=True)
        else: calendar(x, 450, '', a)
        pill(lab, x, 700, t, S(8) + 0.3 + 0.9 * i, 30, GREY)
    xmark(1100, 450, 60, 60, 0)

def s9(t):
    tm = wt(9, 'month')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(9) + 0.1)
    with at(900, 420, 1.6): calendar(900, 420, 'LAST MONTH', a * 0.8)
    k2, a2 = pop(t, S(9) + 0.3)
    pawn(1500, FLOOR, 300, 'you', a2)
    line([(1050, 500), (1350, 500)], BLUE_L, a2, 10); line([(1310, 460), (1360, 500), (1310, 540)], BLUE_L, a2, 10)

def s10(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(10) + 0.1)
    with at(900, 420, 1.6): calendar(900, 420, 'YESTERDAY', a)
    k2, a2 = pop(t, S(10) + 0.3)
    screen(1500, 420, a2 * 0.6, 1.3 * k2, GREY, '')
    xmark(1500, 420, 190, 130, seg(t, wt(10, 'highlight') + 0.2, wt(10, 'highlight') + 0.7))

def s11(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    with at(900, 420, 1.6): calendar(900, 420, 'LAST MONTH', a * 0.8)
    for i in range(3):
        k1, a1 = pop(t, wt(11, 'better') + 0.1 * i)
        line([(1200 + 120 * i, FLOOR - 60 * i), (1320 + 120 * i, FLOOR - 60 * i), (1320 + 120 * i, FLOOR - 60 * (i + 1)), (1200 + 120 * i, FLOOR - 60 * (i + 1))], BLUE_L if i == 2 else WHITE, a1, 6, close=True, fill=((0.08, 0.14, 0.22), 1.0))
    k2, a2 = pop(t, wt(11, 'winning'))
    trophy(1720, 360, a2, 1.4 * k2)

def s12(t):
    pawn(560, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    book(1250, 460, a, 1.8 * k)
    stamp('1', 1250, 460, t, 0.4, BLUE_L, 90)
    k2, a2 = pop(t, wt(12, 'going'))
    tick(1250, 700, 70 * k2, a2)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
register(SCENES)
