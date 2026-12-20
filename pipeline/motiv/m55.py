"""m55 "Say no more often". YOU cyan."""
import math
from mkit import *
from m36 import tick
from m34 import coin
from m42 import laptopbig, armchair
RED = (1.0, 0.36, 0.36)

def gift(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 90, y - 50), (x + 90, y - 50), (x + 90, y + 90), (x - 90, y + 90)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.3), glow=True)
        line([(x, y - 50), (x, y + 90)], WHITE, a, 8); line([(x - 100, y - 50), (x + 100, y - 50)], WHITE, a, 8)
        line([(x, y - 50), (x - 50, y - 100), (x - 10, y - 100)], WHITE, a, 6); line([(x, y - 50), (x + 50, y - 100), (x + 10, y - 100)], WHITE, a, 6)

def moon(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x + 70 * math.cos(i / 16 * 6.283), y + 70 * math.sin(i / 16 * 6.283)) for i in range(17)], WHITE, a, 8, close=True, fill=(WHITE, 0.25), glow=True)

def btn(x, y, lab, col, a=1.0, s=1.0, w=300, h=150):
    with at(x, y, s):
        r = 90
        line([(x + r * math.cos(i / 20 * 6.283), y - 20 + r * math.sin(i / 20 * 6.283)) for i in range(21)], col, a, 10, close=True, fill=(col, 0.2), glow=True)
        if lab.startswith('NO'): xmark(x, y - 20, 50, 50, a)
        else: tick(x, y - 20, 50, a, col)
        text(lab, x, y + 125, 40, col, a, 0.14)

def receipt(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        card(x, y, 260, 330, a); text('BILL', x, y - 110, 42, BLUE_L, a, 0.14, glow=True)
        for i in range(3): line([(x - 80, y - 40 + 45 * i), (x + 80 - 40 * (i % 2), y - 40 + 45 * i)], GREY, a, 6)
        text('?', x, y + 120, 70, RED, a, 0.1, glow=True)

def arrow(x0, x1, y, a, col=BLUE_L):
    line([(x0, y), (x1, y)], col, a, 10); line([(x1 - 40, y - 40), (x1, y), (x1 - 40, y + 40)], col, a, 10)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    btn(1250, 360, 'NO', RED, a, 1.5 * k, 320, 160)
    ring(1250, 360, 230, t, 0.7)
    k2, a2 = pop(t, 0.7)
    btn(1650, 420, 'YES', GREY, a2 * 0.6, 0.8 * k2, 240, 110)

def s1(t):
    ty = wt(1, 'yes'); tb = wt(1, 'bill')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(1) + 0.15)
    btn(1000, 420, 'YES', BLUE_L, a, 1.2 * k)
    k2, a2 = pop(t, tb - 0.1)
    receipt(1550, 440, a2, 1.2 * k2)

def s2(t):
    items = [(560, 'FAVOR', 'gift'), (1010, 'LATE', 'moon'), (1460, 'HATE', 'lap')]
    pawn(300, FLOOR, 270, 'you', 1)
    for i, (x, lab, kind) in enumerate(items):
        k, a = pop(t, S(2) + 0.6 * i + 0.1)
        if kind == 'gift': gift(x + 20, 440, a, 1.5 * k)
        elif kind == 'moon': moon(x + 20, 440, a, 2.0 * k)
        else: laptopbig(x + 20, 440, a, 1.3 * k)
        btn(x + 20, 720, 'YES', BLUE_L, a, 0.7 * k, 260, 120)

def s3(t):
    for i, x in enumerate((420, 860, 1300)):
        k, a = pop(t, S(3) + 0.15 * i)
        pawn(x, FLOOR, 280 + 10 * i, 'grey', a * 0.95)
        with at(x, 250, 1.3 * k): tick(x, 250, 40, a)
    pawn(1700, FLOOR, 300, 'you', 1)

def s4(t):
    tn = wt(4, 'no')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4) + 0.1)
    btn(900, 400, 'YES', BLUE_L, a, 1.1 * k, 260, 130)
    arrow(1050, 1250, 400, seg(t, S(4) + 0.5, S(4) + 1.0))
    k2, a2 = pop(t, tn)
    btn(1500, 400, 'NO', RED, a2, 1.3 * k2, 260, 130)
    pill('TO SOMETHING YOU WANTED', 1500, 620, t, tn + 0.4, 28, GREY)

def s5(t):
    tn = wt(5, 'sleep'); tp = wt(5, 'project')
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(5) + 0.1)
    with at(800, 380, 1.5 * k): moon(800, 380, a, 1.0)
    k2, a2 = pop(t, tp - 0.2)
    with at(1250, 400, 1.2 * k2): laptopbig(1250, 400, a2, 1.0)
    k3, a3 = pop(t, wt(5, 'you'))
    pawn(1700, FLOOR, 280, 'you', a3)
    for x in (800, 1250):
        xmark(x, 400, 130, 130, seg(t, S(5) + 0.9 if x < 900 else tp + 0.2, (S(5) + 1.4) if x < 900 else tp + 0.7))

def s6(t):
    tb = wt(6, 'borrow')
    pawn(420, FLOOR, 300, 'you', 1)
    pawn(1500, FLOOR, 300, 'grey', 1)
    for i in range(3):
        g = eio(seg(t, S(6) + 0.3 + 0.35 * i, S(6) + 0.9 + 0.35 * i))
        coin(420 + 1000 * g + 0 * i, 400 - 60 * math.sin(g * 3.14), 1 - g if False else (1.0 if 0 < g < 1 else 0), 1.2)
    pill('BORROWED FROM YOU', 960, 780, t, tb, 34, RED)

def s7(t):
    tb = wt(7, 'busy'); tw = wt(7, 'available')
    pawn(420, FLOOR, 320, 'grey', 1)
    k, a = pop(t, S(7) + 0.1)
    for i, (dx, dy) in enumerate(((-100, 330), (200, 470), (500, 330))):
        calendar(800 + dx, dy + 40, 'BUSY', a * 0.9)
    k2, a2 = pop(t, tw)
    with at(1500, 700, 1.0 * k2): text('AVAILABLE', 1500, 700, 60, BLUE_L, a2, 0.12, glow=True)
    ring(1500, 700, 220, t, tw)
    xmark(950, 470, 90, 90, seg(t, wt(7, 'winning'), wt(7, 'winning') + 0.5))

def s8(t):
    tg = wt(8, 'guard')
    pawn(420, FLOOR, 340, 'you', 1)
    k, a = pop(t, S(8) + 0.2)
    clockface(1100, 400, 130, t * 0.6, a)
    k2, a2 = pop(t, wt(8, 'money'))
    for i in range(3): coin(1500 + 130 * (i % 2), 540 - 90 * i, a2, 1.2 * k2)
    ring(1100, 400, 220, t, tg)

def s9(t):
    tc = wt(9, "can't")
    pawn(560, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(9) + 0.1)
    calendar(1100, 420, 'SAT', a)
    xmark(1100, 420, 120, 130, seg(t, S(9) + 0.4, S(9) + 0.9))
    k3, a3 = pop(t, S(9) + 0.3)
    phone(1500, 460, 200, 340, a3)
    pill('NO EXPLAINING', 1250, 700, t, wt(9, 'explain'), 32, GREY)

def s10(t):
    tf = wt(10, 'full')
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(10) + 0.1)
    btn(1250, 400, 'NO.', RED, a, 1.8 * k, 320, 160)
    tick(1250, 640, 60 * seg(t, tf, tf + 0.4), 1)
    stamp('FULL SENTENCE', 1250, 780, t, tf, BLUE_L, 56)

def s11(t):
    ts = wt(11, 'small'); to = wt(11, 'one')
    pawn(420, FLOOR, 320, 'you', 1)
    for i in range(4):
        k, a = pop(t, S(11) + 0.15 * i)
        gift(800 + 200 * i, 420 + 0 * i, a * (0.35 if i else 1.0), 0.9 * k)
    xmark(800, 420, 120, 120, seg(t, to, to + 0.5))
    k5, a5 = pop(t, S(11) + 0.3)
    clockface(1750, 500, 110, t * 0.8, a5)

def s12(t):
    ty = wt(12, 'yes')
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(12) + 0.02)
    laptopbig(1000, 440, a, 1.3 * k)
    k2, a2 = pop(t, S(12) + 0.1)
    btn(1550, 440, 'MY YES', BLUE_L, a2, 1.2 * k2, 360, 150)
    tick(1550, 650, 60 * seg(t, ty + 0.2, ty + 0.6), 1)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
register(SCENES)
