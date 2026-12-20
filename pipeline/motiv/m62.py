"""m62 "Stop explaining your goals". YOU cyan."""
import math
from mkit import *
from m36 import tick, battery
from m60 import trophy
from m61 import page, mail
from m55 import gift
RED = (1.0, 0.36, 0.36)

def bub(x, y, a=1.0, s=1.0, col=WHITE, lab=''):
    with at(x, y, s):
        line([(x - 130, y - 80), (x + 130, y - 80), (x + 130, y + 60), (x + 30, y + 60), (x - 30, y + 120), (x - 40, y + 60), (x - 130, y + 60)], col, a, 8, close=True, fill=((0.08, 0.14, 0.22), 1.0), glow=True)
        if lab: text(lab, x, y - 10, 48, col, a, 0.12)

def lockc(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x - 60, y - 20), (x - 60, y - 90), (x - 30, y - 130), (x + 30, y - 130), (x + 60, y - 90), (x + 60, y - 20)], WHITE, a, 10)
        line([(x - 90, y - 20), (x + 90, y - 20), (x + 90, y + 100), (x - 90, y + 100)], col, a, 8, close=True, fill=(col, 0.4), glow=True)
        line([(x, y + 20), (x, y + 60)], WHITE, a, 10)

def mega(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 100, y - 30), (x + 20, y - 30), (x + 120, y - 90), (x + 120, y + 90), (x + 20, y + 30), (x - 100, y + 30)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.35), glow=True)
        line([(x - 60, y + 30), (x - 40, y + 100), (x, y + 100), (x - 10, y + 30)], WHITE, a, 6)

def s0(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, 0.2)
    bub(1250, 380, a, 1.7 * k, WHITE, 'GOALS')
    xmark(1250, 380, 200, 120, seg(t, 0.8, 1.3))

def s1(t):
    tp = wt(1, 'pride')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    bub(850, 400, a, 1.4 * k, WHITE, 'PLAN')
    k2, a2 = pop(t, tp)
    with at(1450, 420, 1.6 * k2): 
        line([(1450 + 80 * math.cos(i / 5 * 6.283 + 1.57) * (1 if i % 2 == 0 else 0.45), 420 + 80 * math.sin(i / 5 * 6.283 + 1.57) * (1 if i % 2 == 0 else 0.45)) for i in range(10)], BLUE_L, a2, 8, close=True, fill=(BLUE_L, 0.5), glow=True)
    pill('PRIDE', 1450, 640, t, tp, 34, BLUE_L, glow=True)

def s2(t):
    pawn(420, FLOOR, 300, 'you', 1)
    for i, x in enumerate((850, 1150, 1450)):
        k, a = pop(t, S(2) + 0.05 + 0.3 * i)
        pawn(x, FLOOR, 230, 'grey', a)
    k, a = pop(t, wt(2, 'amazing'))
    bub(1150, 290, a, 0.9 * k, BLUE_L, '!')
    k2, a2 = pop(t, wt(2, 'already'))
    trophy(420, 250, a2, 1.1 * k2)

def s3(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(3) + 0.05)
    gift(1000, 430, a, 1.8 * k)
    k2, a2 = pop(t, wt(3, 'support'))
    pill('SUPPORT', 1000, 700, t, wt(3, 'support'), 34, BLUE_L, glow=True)
    tick(1500, 430, 70 * k2, a2)

def s4(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    with at(1000, 420, 1.0 * k):
        for dx in (-45, 45):
            line([(1000 + dx + 70 * math.cos(i / 14 * 6.283), 420 + 55 * math.sin(i / 14 * 6.283)) for i in range(15)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.25), glow=True)
    k2, a2 = pop(t, wt(4, 'trick'))
    xmark(1000, 420, 190, 130, seg(t, wt(4, 'trick'), wt(4, 'trick') + 0.5))
    k3, a3 = pop(t, wt(4, 'progress'))
    battery(1550, 420, 0.6, a3)
    pill('FAKE PROGRESS', 1550, 600, t, wt(4, 'progress'), 30, RED)

def s5(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    page(1000, 420, a, 1.5 * k)
    k2, a2 = pop(t, wt(5, 'skip'))
    xmark(1000, 420, 150, 200, seg(t, wt(5, 'skip'), wt(5, 'skip') + 0.5))
    pill('EASIER TO SKIP', 1000, 700, t, wt(5, 'easier'), 30, GREY)

def s6(t):
    tq = wt(6, 'quiet')
    pawn(420, FLOOR, 300, 'you', 0.8)
    for i, x in enumerate((900, 1250, 1600)):
        k, a = pop(t, S(6) + 0.1 + 0.2 * i)
        pawn(x, FLOOR, 280, 'grey', a)
    k, a = pop(t, wt(6, 'months') - 0.2)
    with at(1250, 300, 1.2 * k): calendar(1250, 300, '3 MONTHS', a)

def s7(t):
    pawn(520, FLOOR, 320, 'grey', 1)
    k, a = pop(t, S(7) + 0.05)
    mega(1000, 420, a * 0.7, 1.6 * k)
    xmark(1000, 420, 190, 140, seg(t, wt(7, 'announce'), wt(7, 'announce') + 0.5))
    k2, a2 = pop(t, wt(7, 'show'))
    pill('JUST SHOW UP', 1550, 560, t, wt(7, 'show'), 34, BLUE_L, glow=True)
    pawn(1550, FLOOR, 300, 'you', a2)

def s8(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    lockc(1000, 420, a, 1.8 * k)
    k2, a2 = pop(t, wt(8, 'fragile'))
    pill('FRAGILE', 1000, 700, t, wt(8, 'fragile'), 34, RED)
    ring(1000, 420, 220, t, S(8) + 0.4)

def s9(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(9) + 0.05)
    lockc(900, 430, a * 0.6, 1.3 * k)
    k2, a2 = pop(t, wt(9, 'hear'))
    mega(1350, 430, a2, 1.5 * k2)
    k3, a3 = pop(t, wt(9, 'done'))
    trophy(1750, 420, a3, 1.3 * k3)

def s10(t):
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    trophy(1100, 420, a, 2.0 * k)
    k2, a2 = pop(t, wt(10, 'talking'))
    bub(1600, 360, a2, 1.2 * k2, BLUE_L, '')
    stamp('RESULTS', 1250, 760, t, wt(10, 'results'), BLUE_L, 60)

def s11(t):
    pawn(300, FLOOR, 270, 'you', 1)
    k, a = pop(t, S(11) + 0.05)
    pawn(900, FLOOR, 270, 'grey', a)
    k2, a2 = pop(t, wt(11, 'accountable'))
    clockface(900, 330, 90, 2.0, a2) if False else tick(900, 300, 60 * k2, a2)
    xmark(1500, 400, 90, 90, seg(t, wt(11, 'nobody'), wt(11, 'nobody') + 0.5))
    k3, a3 = pop(t, wt(11, 'nobody'))
    for x in (1350, 1550, 1750): pawn(x, FLOOR, 200, 'grey', a3 * 0.4)

def s12(t):
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(12) + 0.05)
    lockc(900, 430, a, 1.5 * k)
    k2, a2 = pop(t, wt(12, 'results'))
    mega(1450, 430, a2, 1.7 * k2)
    trophy(1750, 700, a2, 0.9)

def s13(t):
    pawn(520, FLOOR, 340, 'you', 1)
    k, a = pop(t, 0.2)
    trophy(1250, 420, a, 2.0 * k)
    k2, a2 = pop(t, wt(13, 'go'))
    tick(1250, 760, 70 * k2, a2)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
register(SCENES)
