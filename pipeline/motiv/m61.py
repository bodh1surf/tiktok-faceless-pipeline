"""m61 "Protect your mornings". YOU cyan."""
import math
from mkit import *
from m36 import tick
from m47 import book
from m42 import phonebig, bedbig
RED = (1.0, 0.36, 0.36)

def glass(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 60, y - 90), (x + 60, y - 90), (x + 45, y + 90), (x - 45, y + 90)], WHITE, a, 8, close=True, fill=(BLUE_L, 0.35), glow=True)

def page(x, y, a=1.0, s=1.0, n=3):
    with at(x, y, s):
        line([(x - 90, y - 125), (x + 90, y - 125), (x + 90, y + 125), (x - 90, y + 125)], WHITE, a, 7, close=True, fill=((0.1, 0.14, 0.2), 1.0))
        for i in range(n): line([(x - 60, y - 80 + 40 * i), (x + 60 - 25 * (i % 2), y - 80 + 40 * i)], BLUE_L, a, 6)

def mail(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x - 100, y - 60), (x + 100, y - 60), (x + 100, y + 60), (x - 100, y + 60)], col, a, 8, close=True, fill=(col, 0.25))
        line([(x - 100, y - 60), (x, y + 10), (x + 100, y - 60)], col, a, 8)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    sun(1250, 400, 110 * k, a, t)
    ring(1250, 400, 260, t, 0.7)
    k2, a2 = pop(t, 0.5)
    line([(1000, 640), (1500, 640)], WHITE, a2, 8)

def s1(t):
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    clockface(900, 420, 130 * k, 1.0, a)
    k2, a2 = pop(t, wt(1, 'hour'))
    pill('FIRST HOUR', 900, 640, t, wt(1, 'hour'), 32, BLUE_L, glow=True)
    k3, a3 = pop(t, wt(1, 'tone'))
    for i in range(5): calendar(1150 + 110 * i, 480 - 10 * i, '', a3 * 0.8)

def s2(t):
    pawn(420, FLOOR, 320, 'grey', 1)
    k, a = pop(t, S(2) + 0.05)
    bedbig(1000, 520, a, 1.5 * k)
    k2, a2 = pop(t, wt(2, 'phone'))
    phonebig(1550, 440, a2, 1.4 * k2, '99+')

def s3(t):
    pawn(300, FLOOR, 270, 'grey', 1)
    for i, x in enumerate((620, 980, 1340)):
        k, a = pop(t, S(3) + 0.1 + 0.5 * i)
        if i == 0: mail(x, 440, a, 1.5 * k)
        elif i == 1:
            with at(x, 440, 1.3 * k):
                card(x, 440, 260, 240, a); text('NEWS', x, 360, 40, WHITE, a, 0.14)
                for q in range(3): line([(x - 90, 420 + 36 * q), (x + 90 - 30 * (q % 2), 420 + 36 * q)], GREY, a, 6)
        else:
            for dx in (-60, 60): pawn(x + dx, FLOOR, 150, 'grey', a)
            with at(x, 300, 1.5 * k): text('!', x, 300, 100, RED, a, 0.1, glow=True)
    k4, a4 = pop(t, wt(3, 'water'))
    glass(1700, 520, a4 * 0.5, 1.0)
    xmark(1700, 520, 70, 110, seg(t, wt(3, 'water'), wt(3, 'water') + 0.4))

def s4(t):
    pawn(420, FLOOR, 300, 'grey', 1)
    k, a = pop(t, S(4) + 0.05)
    mail(1000, 420, a, 1.6 * k)
    k2, a2 = pop(t, wt(4, 'informed'))
    pill('INFORMED', 1000, 700, t, wt(4, 'informed'), 34, GREY)
    ring(1000, 420, 220, t, wt(4, 'informed'))

def s5(t):
    pawn(420, FLOOR, 300, 'grey', 1)
    k, a = pop(t, S(5) + 0.05)
    clockface(1000, 420, 130 * k, 1.5, a)
    for i, x in enumerate((1400, 1550, 1700)):
        k2, a2 = pop(t, wt(5, 'belongs') + 0.15 * i)
        pawn(x, FLOOR, 220 + 20 * i, 'grey', a2 * 0.95)
    pill('NOT YOURS', 1000, 660, t, wt(5, 'belongs'), 34, RED)

def s6(t):
    pawn(420, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    sun(1100, 400, 100 * k, a, t)
    k2, a2 = pop(t, wt(6, 'first'))
    clockface(1550, 420, 110 * k2, 0.5, a2)

def s7(t):
    tw = wt(7, 'water'); tg = wt(7, 'goal')
    pawn(300, FLOOR, 280, 'you', 1)
    k, a = pop(t, S(7) + 0.05)
    phonebig(700, 440, a, 1.1 * k, '99+')
    xmark(700, 440, 120, 190, seg(t, S(7) + 0.4, S(7) + 0.9))
    k2, a2 = pop(t, tw)
    glass(1150, 460, a2, 1.8 * k2)
    k3, a3 = pop(t, tg)
    page(1650, 440, a3, 1.5 * k3)

def s8(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    page(1000, 420, a, 1.6 * k)
    k2, a2 = pop(t, wt(8, 'vote'))
    for i, x in enumerate((1450, 1600, 1750)):
        pawn(x, FLOOR, 220, 'grey', a2 * 0.5)
        xmark(x, 420, 40, 40, a2)

def s9(t):
    tn = wt(9, 'nine')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    clockface(950, 420, 130 * k, 4.5, a)
    k2, a2 = pop(t, wt(9, 'win'))
    tick(1450, 420, 80 * k2, a2)
    k3, a3 = pop(t, wt(9, 'feels'))
    sun(1700, 340, 80 * k3, a3, t)

def s10(t):
    pawn(300, FLOOR, 270, 'you', 1)
    for i in range(4):
        k, a = pop(t, S(10) + 0.1 + 0.25 * i)
        line([(650 + 200 * i, FLOOR - 60 * i), (850 + 200 * i, FLOOR - 60 * i), (850 + 200 * i, FLOOR - 60 * (i + 1)), (650 + 200 * i, FLOOR - 60 * (i + 1))], BLUE_L if i == 3 else WHITE, a, 6, close=True, fill=((0.08, 0.14, 0.22), 1.0))
    k2, a2 = pop(t, wt(10, 'momentum'))
    pill('MOMENTUM', 1100, 300, t, wt(10, 'momentum'), 34, BLUE_L, glow=True)

def s11(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    sun(1200, 400, 100 * k, a, t)
    k2, a2 = pop(t, wt(11, 'follow'))
    for i in range(3): calendar(1500 + 110 * i, 480 - 10 * i, '', a2 * 0.8)
    tick(1200, 650, 60 * k2, a2)

def s12(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    bedbig(950, 520, a, 1.5 * k)
    k2, a2 = pop(t, wt(12, 'phone'))
    phonebig(1650, 440, a2, 1.2 * k2, 'ALARM')
    line([(1250, 500), (1450, 500)], BLUE_L, a2, 10); line([(1410, 460), (1460, 500), (1410, 540)], BLUE_L, a2, 10)

def s13(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    sun(1250, 400, 120 * k, a, t)
    k2, a2 = pop(t, wt(13, 'nobody'))
    tick(1250, 700, 70 * k2, a2)
    ring(1250, 400, 250, t, 0.6)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
register(SCENES)
