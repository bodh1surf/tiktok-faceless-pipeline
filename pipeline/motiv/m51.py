"""m51 "Fail faster". YOU cyan."""
from mkit import *
from m36 import tick
from m34 import coin
RED = (1.0, 0.36, 0.36)

def button(x, y, lab, a=1.0, s=1.0, col=BLUE_L, w=320, h=130):
    with at(x, y, s):
        card(x, y, w, h, a); text(lab, x, y, 52, col, a, 0.14, glow=True)

def bulb(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x - 60, y - 40), (x - 30, y - 100), (x + 30, y - 100), (x + 60, y - 40), (x + 30, y + 20), (x - 30, y + 20)], col, a, 8, close=True, fill=(col, 0.3), glow=True)
        line([(x - 30, y + 40), (x + 30, y + 40)], WHITE, a, 8); line([(x - 22, y + 62), (x + 22, y + 62)], WHITE, a, 8)

def bug(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 40, y), (x - 20, y - 36), (x + 20, y - 36), (x + 40, y), (x + 20, y + 36), (x - 20, y + 36)], RED, a, 8, close=True, fill=(RED, 0.4))
        for d in (-1, 1):
            for j in (-20, 0, 20): line([(x + d * 40, y + j), (x + d * 75, y + j + 14)], RED, a, 5)

def flag(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x, y + 130), (x, y - 130)], WHITE, a, 8)
        line([(x, y - 130), (x + 150, y - 95), (x, y - 60)], col, a, 8, close=True, fill=(col, 0.5), glow=True)

def s0(t):
    pawn(520, FLOOR, 340, 'you', 1)
    button(1250, 420, 'START', 1, 1.5, BLUE_L, 320, 130)
    stamp('FAIL', 1250, 640, t, 0.3, RED, 90)
    k, a = pop(t, 0.3); ring(1250, 420, 230, t, 0.9)

def s1(t):
    ta = wt(1, 'afraid'); tf = wt(1, 'forever')
    for i, x in enumerate((420, 860, 1300)):
        k, a = pop(t, ta + 0.25 * i)
        pawn(x, FLOOR, 280, 'grey', a * 0.95)
        with at(x, 260, 1.3 * k): text('?', x, 260, 90, RED, a, 0.1, glow=True)
    pawn(1700, FLOOR, 300, 'you', 1)
    k, a = pop(t, tf)
    with at(1700, 240, k): clockface(1700, 240, 100, t * 2.0, a)

def s2(t):
    tp = wt(2, 'polish')
    pawn(700, FLOOR, 320, 'you', 1)
    k, a = pop(t, tp - 0.1)
    with at(1250, 450, 1.4 * k): button(1250, 450, 'LAUNCH', a, 1.0, GREY, 340, 140)
    for i in range(3):
        g = seg(t, tp + 0.3 * i, tp + 0.3 * i + 0.4)
        ring(1250 + 120 * (i - 1), 330 - 40 * g, 40 + 20 * g, t, tp + 0.3 * i)
    xmark(1250, 450, 160, 80, seg(t, wt(2, 'nothing'), wt(2, 'nothing') + 0.5))

def s3(t):
    tf = wt(3, 'failing')
    pawn(560, FLOOR, 340, 'you', 1)
    k, a = pop(t, S(3) + 0.1)
    with at(1200, 440, 1.4 * k): button(1200, 440, 'FAIL', a, 1.0, RED, 360, 150)
    xmark(1200, 440, 110, 110, seg(t, tf, tf + 0.5))
    pill('IT HURTS', 1200, 700, t, tf + 0.2, 34, RED)

def s4(t):
    ts = wt(4, 'slow')
    pawn(300, FLOOR, 260, 'you', 1)
    g = eio(seg(t, ts, ts + 3.0))
    sx = 520 + 900 * g
    with at(sx, FLOOR - 40, 1.0): 
        line([(sx - 80, FLOOR - 10), (sx - 50, FLOOR - 70), (sx + 30, FLOOR - 70), (sx + 70, FLOOR - 30), (sx + 80, FLOOR - 10)], BLUE_L, 1, 8, close=True, fill=(BLUE_L, 0.3))
        line([(sx + 30, FLOOR - 70), (sx + 50, FLOOR - 130)], BLUE_L, 1, 6)
    k, a = pop(t, S(4) + 0.2)
    with at(1650, 430, 1.4 * k): button(1650, 430, 'FAIL', a, 1.0, RED, 300, 130)
    pill('YEARS', 900, 800, t, wt(4, 'years'), 36, GREY)

def s5(t):
    tp = wt(5, 'two')
    pawn(560, FLOOR, 330, 'you', 1)
    pawn(1360, FLOOR, 330, 'grey', 1)
    for x in (560, 1360):
        k, a = pop(t, S(5) + 0.4 + (0.3 if x > 900 else 0))
        with at(x, 220, 1.2 * k): bulb(x, 220, a, 1.0, BLUE_L if x < 900 else GREY)
    ring(960, 430, 140, t, S(5) + 0.9)

def s6(t):
    tw = wt(6, 'year')
    pawn(520, FLOOR, 300, 'grey', 1)
    for i in range(6):
        k, a = pop(t, S(6) + 0.3 + 0.15 * i)
        calendar(900 + 150 * i - 150 if False else 760 + 170 * (i % 3), 330 + 190 * (i // 3), str(i + 1), a)
    k, a = pop(t, wt(6, 'perfect'))
    with at(1700, 500, 1.3 * k): button(1700, 500, 'PERFECT', a, 1.0, GREY, 340, 130)

def s7(t):
    tl = wt(7, 'launches')
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, tl)
    with at(1150, 380, 1.3 * k): button(1150, 380, 'LAUNCH', a, 1.0, BLUE_L, 360, 140)
    k2, a2 = pop(t, wt(7, 'badly'))
    bug(1500, 560, a2, 1.8 * k2)
    k3, a3 = pop(t, wt(7, 'learns'))
    with at(1150, 640, 1.3 * k3): bulb(1150, 640, a3, 1.0)

def s8(t):
    tw = wt(8, 'five')
    pawn(460, FLOOR, 300, 'grey', 0.9)
    pawn(1500, FLOOR, 300, 'you', 1)
    for i in range(5):
        k, a = pop(t, tw + 0.3 * i)
        with at(850 + 140 * i, 300, 1.2 * k): text('✕', 850 + 140 * i, 300, 110, RED, a, 0.1, glow=True)
    stamp('READY', 460, 250, t, S(8) + 0.2, GREY, 70)

def s9(t):
    tf = wt(9, 'fixed')
    pawn(520, FLOOR, 330, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(9) + 0.25 * i)
        x = 900 + 160 * i
        with at(x, 380, 1.3 * k): 
            text('✕', x, 380, 100, RED, a * (1 - seg(t, tf + 0.25 * i, tf + 0.25 * i + 0.3)), 0.1)
            tick(x, 380, 46, a * seg(t, tf + 0.25 * i, tf + 0.25 * i + 0.3))
    ring(1300, 380, 330, t, tf)

def s10(t):
    tt = wt(10, 'tuition')
    pawn(420, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(10) + 0.2)
    with at(1250, 470, 1.5 * k):
        card(1250, 470, 300, 360, a)
        text('TUITION', 1250, 350, 44, BLUE_L, a, 0.14, glow=True)
        for i in range(3): line([(1130, 420 + 45 * i), (1370 - 40 * (i % 2), 420 + 45 * i)], GREY, a, 6)
        text('$$$', 1250, 590, 60, WHITE, a, 0.12)
    stamp('PAID', 1250, 780, t, tt + 0.2, RED, 80)

def s11(t):
    te = wt(11, 'early'); tc = wt(11, 'cheap')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(11) + 0.2)
    with at(1000, 380, 1.5 * k): coin(1000, 380, a)
    k2, a2 = pop(t, S(11) + 0.6)
    with at(1560, 380, 1.1 * k2):
        card(1560, 380, 340, 160, a2); text('CHEAP', 1560, 380, 60, BLUE_L, a2, 0.14, glow=True)
    pill('EARLY', 1000, 600, t, te + 0.2, 34, BLUE_L, glow=True)

def s12(t):
    tl = wt(12, 'learn')
    for i in range(4):
        k, a = pop(t, S(12) + 0.2 * i)
        line([(500 + 150 * i, FLOOR - 70 * i), (650 + 150 * i, FLOOR - 70 * i), (650 + 150 * i, FLOOR - 70 * (i + 1)), (500 + 150 * i, FLOOR - 70 * (i + 1))], BLUE_L if i == 3 else WHITE, a, 6, close=True, fill=((0.08, 0.14, 0.22), 1.0))
    g = seg(t, tl - 0.2, tl + 1.6)
    pawn(260 + 200 * g, FLOOR - 70 * min(3, int(g * 4)) if False else FLOOR - 70 * 4 * g, 280, 'you', 1)
    pawn(1500, FLOOR, 280, 'grey', 0.9)
    pill('LEARN FASTER', 1500, 300, t, tl, 32, BLUE_L, glow=True)

def s13(t):
    tr = wt(13, 'rough'); tw = wt(13, 'world')
    pawn(420, FLOOR, 330, 'you', 1)
    k, a = pop(t, tr)
    with at(1000, 560, 1.4 * k):
        card(1000, 560, 300, 220, a); text('V1', 1000, 560, 80, BLUE_L, a, 0.12, glow=True)
    flag(1000, 330, a, 1.0)
    k2, a2 = pop(t, tw)
    for i, x in enumerate((1450, 1650, 1850)):
        pawn(x, FLOOR, 220 + 20 * i, 'grey', a2 * 0.9)
    bug(1550, 330, a2, 1.2)

def s14(t):
    pawn(560, FLOOR, 360, 'you', 1)
    k, a = pop(t, 0.2)
    with at(1250, 420, 1.5 * k): button(1250, 420, 'FAIL', a, 1.0, RED, 340, 140)
    tk = seg(t, 0.7, 1.2)
    tick(1250, 640, 80 * tk, a, BLUE_L)
    stamp('FASTER', 1250, 780, t, 0.9, BLUE_L, 80)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
register(SCENES)
