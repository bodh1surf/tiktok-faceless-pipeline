"""m38 "Free money you're ignoring" (401k match; $60k, 6% -> $3,600; match $1,800; 30y@7%: $340,059 vs $510,088; gap ~$170,029)."""
from mkit import *
from m33 import jar2, bank, chart
from m34 import coin
from m42 import laptopbig, deskbig
RED = (1.0, 0.36, 0.36)

def office(x, a=1.0, s=1.0):
    with at(x, FLOOR, s):
        line([(x - 150, FLOOR), (x - 150, FLOOR - 330), (x + 150, FLOOR - 330), (x + 150, FLOOR)], WHITE, a, 7, close=True, fill=((0.08, 0.12, 0.18), 1.0))
        for r in range(4):
            for c in range(3): line([(x - 100 + 80 * c, FLOOR - 290 + 70 * r), (x - 60 + 80 * c, FLOOR - 290 + 70 * r)], BLUE_L, a, 22)
        line([(x - 30, FLOOR), (x - 30, FLOOR - 50), (x + 30, FLOOR - 50), (x + 30, FLOOR)], WHITE, a, 5)

def pile(x, y, a=1.0, s=1.0, glow=True):
    with at(x, y, s):
        for i in range(5):
            for j in range(5 - i):
                P.c.new_path(); P.c.arc(x - 90 + 36 * j + 18 * i, y + 90 - 34 * i, 24, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.set_line_width(5); P.c.stroke()
        text('MATCH', x, y - 110, 52, WHITE, a, 0.12, glow=glow)

def s0(t):
    u = seg(t, 0, 3)
    pawn(520, FLOOR, 340, 'you', 1)
    pile(1250, 430, 1.0, 1.4 + 0.1 * math.sin(t * 6))
    ring(1250, 430, 230, t, 1.2)
    xmark(520, 300, 60, 30, 1.0)

def s1(t):
    tc = wt(1, 'put')
    pawn(420, FLOOR, 300, 'you', 1)
    office(1550, 1.0, 0.8)
    jar2(1000, 440, 0.2 + 0.5 * seg(t, S(1), E(1) - 0.3), 1.0, 1.0)
    for i in range(3):
        u = seg(t, S(1) + 0.5 + 0.7 * i, S(1) + 1.2 + 0.7 * i)
        if 0 < u < 1: coin(600 + 400 * u, 420 - 100 * math.sin(math.pi * u), 1.0, 1.0)
        v = seg(t, S(1) + 0.7 + 0.7 * i, S(1) + 1.4 + 0.7 * i)
        if 0 < v < 1: coin(1450 - 450 * v, 300 + 100 * v, 1.0, 1.0)

def s2(t):
    tm = wt(2, 'match')
    stamp('MATCH', 960, 330, t, tm - 0.3, BLUE_L, 120)
    pawn(380, FLOOR, 300, 'you', 1)
    for i, x in enumerate((1250, 1550)):
        pawn(x, FLOOR, 240, 'grey', 0.95)
        k, a = pop(t, S(2) + 0.3 + 0.2 * i)
        with at(x - 150, 540, k): line([(x - 210, 510), (x - 90, 510), (x - 90, 590), (x - 210, 590)], WHITE, a, 5, close=True, fill=((0.1, 0.12, 0.16), 1.0)); line([(x - 210, 510), (x - 150, 555), (x - 90, 510)], WHITE, a, 4)

def s3(t):
    tf = wt(3, 'favor')
    pawn(380, FLOOR, 300, 'you', 1)
    office(1450, 1.0, 0.9)
    u = seg(t, S(3) + 0.3, S(3) + 1.3)
    if u > 0: coin(1200 - 500 * u, 420 + 60 * u, 1.0, 1.6)
    stamp('NOT A FAVOR', 960, 700, t, tf - 0.2, BLUE_L, 56)
    text(':)', 380, FLOOR - 320, 50, BLUE_L, pop(t, S(3) + 1.0)[1], 0.05)

def s4(t):
    ts = wt(4, 'sixty'); tp = wt(4, 'six'); th = wt(4, 'half')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    with at(1000, 430, 1.3 * k):
        card(1000, 430, 380, 420, a); text('PAYSLIP', 1000, 270, 34, GREY, a, 0.14); text('$60,000', 1000, 380, 70, WHITE, a, 0.05)
        line([(860, 460), (1140, 460)], BLUE_L, a * seg(t, tp - 0.2, tp + 0.2), 20)
    pill('6%', 1500, 400, t, tp - 0.1, 60, BLUE_L, glow=True)
    pill('50% MATCH', 1500, 560, t, th - 0.1, 40, WHITE)

def s5(t):
    tn = wt(5, 'thirty')
    pawn(380, FLOOR, 300, 'you', 1)
    jar2(1000, 440, 0.2 + 0.5 * seg(t, S(5), tn + 0.8), 1.0, 1.1)
    n = int(3600 * eo(seg(t, tn - 0.2, tn + 1.2)))
    text(f'${n:,}', 1500, 400, 100, WHITE, 1, 0.03, glow=n > 3500); text('FROM YOU', 1500, 510, 36, BLUE_L, 1, 0.14)

def s6(t):
    tn = wt(6, 'eighteen')
    pawn(380, FLOOR, 300, 'you', 1)
    jar2(800, 440, 0.7, 1.0, 1.0)
    office(1500, 1.0, 0.8)
    n = int(1800 * eo(seg(t, tn - 0.2, tn + 1.0)))
    for i in range(4):
        u = seg(t, S(6) + 0.3 * i, S(6) + 0.3 * i + 0.8)
        if 0 < u < 1: coin(1350 - 550 * u, 330 + 100 * math.sin(math.pi * u), 1.0, 1.0)
    text(f'+ ${n:,}', 1100, 640, 70, BLUE_L, 1, 0.05, glow=True)

def s7(t):
    tf = wt(7, 'fifty')
    pawn(380, FLOOR, 300, 'you', 1)
    jar2(1000, 440, 0.95, 1.0, 1.3)
    stamp('50% RETURN', 1500, 330, t, tf - 0.2, BLUE_L, 70)
    stamp('DAY ONE', 1500, 520, t, wt(7, 'day') - 0.1, WHITE, 50)
    ring(1000, 440, 230, t, tf)

def s8(t):
    tm = wt(8, 'market') if False else wt(8, 'stock')
    pawn(380, FLOOR, 300, 'you', 1)
    jar2(800, 440, 0.95, 1.0, 1.0)
    pts = [(1100 + 22 * i, 520 - 110 * math.sin(i * 0.5) - 6 * i) for i in range(int(25 * seg(t, S(8), E(8) - 0.3)) + 1)]
    if len(pts) > 1: line(pts, GREY, 1.0, 7)
    line([(1080, 600), (1680, 600)], WHITE, 1, 5)
    pill('NOT GUARANTEED', 1400, 250, t, tm - 0.1, 30, GREY)

def s9(t):
    ts = wt(9, 'skips')
    u = seg(t, ts - 0.3, ts + 1.0)
    pawn(380, FLOOR, 300, 'you', 1)
    jar2(800 + 120 * u, 440, 0.7, 1.0, 1.0)
    office(1500, 1.0, 0.8)
    for i in range(3): coin(1300 - 100 * i, 330 + 60 * i, 1.0 - u, 1.0)
    pill('TIGHT PAYCHECK', 800, 250, t, S(9) + 0.1, 30, GREY)

def s10(t):
    tt = wt(10, 'thirty'); tn = wt(10, 'three') if False else wt(10, 'forty')
    pawn(380, FLOOR, 300, 'you', 1)
    u = eo(seg(t, tt - 0.2, tn + 1.0))
    jar2(900, 440, 0.2 + 0.5 * u, 1.0, 1.1)
    n = int(340059 * u)
    text(f'${n:,}', 1450, 400, 100, WHITE, 1, 0.03, glow=u > 0.95); text('30 YEARS · 7% · NO MATCH', 1450, 510, 28, BLUE_L, 1, 0.14)
    k, a = pop(t, S(10) + 0.05)
    with at(1450, 620, 1.0): calendar(1450, 620, '30 Y', a) if False else None

def s11(t):
    tf = wt(11, 'five')
    pawn(380, FLOOR, 300, 'you', 1)
    u = eo(seg(t, tf - 0.2, tf + 1.2))
    jar2(750, 440, 0.55, 1.0, 0.9)
    jar2(1100, 440, 0.55 + 0.4 * u, 1.0, 1.0 + 0.2 * u)
    n = 340059 + int(170029 * u)
    text(f'${n:,}', 1600, 400, 90, WHITE, 1, 0.03, glow=u > 0.95); text('WITH MATCH', 1600, 500, 30, BLUE_L, 1, 0.14)

def s12(t):
    tg = wt(12, 'cost') if False else wt(12, 'skipping')
    pawn(380, FLOOR, 300, 'you', 1)
    jar2(750, 440, 0.55, 1.0, 0.9)
    jar2(1100, 440, 0.95, 1.0, 1.2)
    u = seg(t, tg, tg + 1.0)
    line([(900, 330), (900, 330 + 120 * u)], RED, 1.0, 14)
    text('$170,029', 1600, 400, 90, RED, pop(t, tg)[1], 0.03, glow=True); text('LOST', 1600, 500, 34, GREY, pop(t, tg)[1], 0.14)

def s13(t):
    te = wt(13, 'expensive')
    pawn(380, FLOOR, 300, 'you', 1)
    line([(700, FLOOR - 130), (1300, FLOOR - 130)], WHITE, 1, 10); line([(740, FLOOR - 130), (740, FLOOR)], WHITE, 1, 10)
    u = seg(t, S(13) + 0.4, E(13) - 0.2)
    pile(1000, FLOOR - 330 - 0 * u, 1.0 - 0.0, 0.9)
    for i in range(4):
        v = seg(t, S(13) + 0.6 + 0.3 * i, S(13) + 1.4 + 0.3 * i)
        if v > 0: coin(1250 + 150 * v, FLOOR - 140 + 300 * v * v, 1.0 - v * 0.7, 1.0)
    pill('MOST EXPENSIVE HABIT', 1500, 280, t, te - 0.2, 30, RED)

def s14(t):
    tc = wt(14, 'check') if False else wt(14, 'matches')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(14) + 0.05)
    laptopbig(1100, 440, a, 1.8 * k)
    stamp('MATCH ✓', 1500, 640, t, tc - 0.2, BLUE_L, 60)
    pill('TONIGHT', 1100, 250, t, S(14) + 0.1, 34, WHITE)

def s15(t):
    tg = wt(15, 'losing')
    u = seg(t, S(15) + 0.2, S(15) + 1.0)
    pawn(520 + 250 * u, FLOOR, 340, 'you', 1)
    pile(1250, 430, 1.0 - 0.6 * u, 1.3)
    ring(520 + 250 * u, FLOOR - 170, 200, t, tg)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15]
register(SCENES)
