"""m57 "Sleep is your edge". YOU cyan."""
import math
from mkit import *
from m36 import tick, battery
from m42 import bedbig, laptopbig, phonebig
RED = (1.0, 0.36, 0.36)

def moon(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x + 70 * math.cos(i / 48 * 6.283), y + 70 * math.sin(i / 48 * 6.283)) for i in range(49)], WHITE, a, 8, close=True, fill=(WHITE, 0.25), glow=True)

def brain(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        for dx in (-45, 45):
            line([(x + dx + 70 * math.cos(i / 48 * 6.283), y + 55 * math.sin(i / 48 * 6.283)) for i in range(49)], col, a, 8, close=True, fill=(col, 0.25), glow=True)
        line([(x, y - 55), (x, y + 55)], WHITE, a, 6)
        line([(x - 80, y - 10), (x - 30, y + 10)], WHITE, a, 5); line([(x + 30, y - 10), (x + 80, y + 15)], WHITE, a, 5)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    bedbig(1200, 500, a, 2.4 * k)
    moon(1700, 340, a, 1.3 * k)
    ring(1200, 400, 300, t, 0.8)

def s1(t):
    tf = wt(1, 'four'); tm = wt(1, 'mistakes')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(1) + 0.1)
    clockface(900, 420, 130 * k, t * 0.5, a)
    k1, a1 = pop(t, tf)
    with at(1300, 420, 1.5 * k1): text('4 H', 1300, 420, 90, WHITE, a1, 0.12, glow=True)
    k2, a2 = pop(t, tm)
    for i in range(3):
        with at(1650 + 0 * i, 300 + 130 * i, k2): text('✕', 1650, 300 + 130 * i, 80, RED, a2, 0.1, glow=True)

def s2(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(2) + 0.1)
    laptopbig(1050, 440, a, 1.5 * k)
    k2, a2 = pop(t, wt(2, 'late'))
    moon(1600, 360, a2, 1.4 * k2)
    k3, a3 = pop(t, wt(2, 'heroic'))
    stamp('HEROIC?', 1050, 760, t, wt(2, 'heroic'), GREY, 60)

def s3(t):
    pawn(420, FLOOR, 300, 'grey', 1)
    k, a = pop(t, S(3) + 0.1)
    brain(1000, 440, a, 1.8 * k, GREY)
    k2, a2 = pop(t, wt(3, 'slow'))
    battery(1000, 700, 0.15, a2, True)

def plate(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x + 100 * math.cos(i / 48 * 6.283), y + 40 * math.sin(i / 48 * 6.283)) for i in range(49)], WHITE, a, 8, close=True, fill=((0.12, 0.18, 0.26), 1.0))
        line([(x - 50, y - 10), (x - 20, y - 50), (x + 20, y - 40), (x + 50, y - 5)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.4))

def fork(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x, y + 90), (x, y)], WHITE, a, 10); line([(x, y), (x - 90, y - 80)], WHITE, a, 10); line([(x, y), (x + 90, y - 80)], WHITE, a, 10)
        line([(x - 60, y - 80), (x - 90, y - 80), (x - 90, y - 50)], BLUE_L, a, 8); line([(x + 60, y - 80), (x + 90, y - 80), (x + 90, y - 50)], BLUE_L, a, 8)

def s4(t):
    pawn(300, FLOOR, 280, 'grey', 1)
    for i, w in enumerate(('think', 'decide', 'eat')):
        k, a = pop(t, S(4) + 0.1 + 0.9 * i) if False else pop(t, wt(4, w) - 0.3)
        x = 700 + 380 * i
        if i == 0: brain(x, 440, a, 1.5 * k, GREY)
        elif i == 1: fork(x, 470, a, 1.6 * k)
        else: plate(x, 480, a, 1.4 * k)
        xmark(x, 440, 120, 120, seg(t, wt(4, w), wt(4, w) + 0.4))

def s5(t):
    pawn(420, FLOOR, 300, 'grey', 1)
    k, a = pop(t, S(5) + 0.1)
    battery(1000, 430, 0.1, a * k, True)
    xmark(1000, 430, 200, 110, seg(t, wt(5, 'blame'), wt(5, 'blame') + 0.5))
    k2, a2 = pop(t, wt(5, 'pillow'))
    line([(1450, 380), (1750, 380), (1750, 520), (1450, 520)], WHITE, a2, 8, close=True, fill=((0.12, 0.18, 0.26), 1.0))
    line([(1450, 450), (1750, 450)], BLUE_L, a2, 5)
    pill('PILLOW', 1600, 640, t, wt(5, 'pillow'), 34, BLUE_L, glow=True)

def s6(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(6) + 0.1)
    bedbig(900, 520, a, 1.6 * k)
    k2, a2 = pop(t, wt(6, 'sorts'))
    brain(1500, 400, a2, 1.8 * k2)
    ring(1500, 400, 200, t, wt(6, 'sorts'))

def s7(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(7) + 0.1)
    dumbbell_ = None
    bedbig(1000, 520, a, 1.6 * k)
    clockface(1450, 320, 90, 6.0, a)
    k2, a2 = pop(t, wt(7, 'training'))
    pill('TRAINING', 1600, 400, t, wt(7, 'training'), 40, BLUE_L, glow=True)
    tick(1600, 520, 60 * k2, a2)

def s8(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(8) + 0.1)
    clockface(700, 400, 110 * k, 3.5, a)
    k2, a2 = pop(t, wt(8, 'phone'))
    phonebig(1150, 460, a2, 1.0, 'OFF')
    xmark(1150, 460, 130, 190, seg(t, wt(8, 'away'), wt(8, 'away') + 0.4))
    k3, a3 = pop(t, wt(8, 'dark'))
    moon(1650, 360, a3, 1.5 * k3)

def s9(t):
    pawn(300, FLOOR, 280, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(9) + 0.25 * i + 0.1)
        calendar(650 + 220 * i, 460 - 15 * i, 'SAME', a)
    k2, a2 = pop(t, wt(9, 'trusts'))
    ring(1100, 460, 330, t, wt(9, 'trusts'))

def s10(t):
    tm = wt(10, 'month'); tf = wt(10, 'focus')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(10) + 0.1)
    calendar(900, 420, '30', a)
    k1, a1 = pop(t, tf)
    battery(1400, 400, 1.0, a1)
    k2, a2 = pop(t, wt(10, 'faster'))
    laptopbig(1650, 700, a2 * 0 + a2, 1.0) if False else tick(1650, 600, 60 * k2, a2)

def s11(t):
    tb = wt(11, 'better')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(11) + 0.1)
    clockface(950, 420, 120 * k, t * 0.5, a)
    xmark(950, 420, 140, 140, seg(t, wt(11, 'more') , wt(11, 'more') + 0.5))
    k2, a2 = pop(t, tb)
    battery(1500, 430, 1.0, a2)

def s12(t):
    tb = wt(12, 'bedtime')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(12) + 0.1)
    clockface(900, 400, 130 * k, 5.5, a)
    k2, a2 = pop(t, tb)
    bedbig(1500, 520, a2, 1.8 * k2)
    k3, a3 = pop(t, wt(12, 'defend'))
    ring(900, 400, 220, t, wt(12, 'defend'))

def s13(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    bedbig(1250, 500, a, 2.2 * k)
    k2, a2 = pop(t, wt(13, 'use'))
    tick(1250, 750, 60 * k2, a2)
    moon(1700, 330, a, 1.2 * k)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
register(SCENES)
