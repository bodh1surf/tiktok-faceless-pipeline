"""m31 "You're paying for apps you forgot" (money explainer). YOU cyan; app tiles; coins drain."""
from mkit import *
from m26 import coin
from m27 import tv as tvset
from m30 import cup

def tile(x, y, kind, a=1.0, s=1.0, crossed=0.0, price=None, t=0.0):
    if a <= 0.01: return
    with at(x, y, s):
        line([(x - 60, y - 60), (x + 60, y - 60), (x + 60, y + 60), (x - 60, y + 60)], BLUE_L, a, 3, close=True, fill=((0.06, 0.09, 0.12), 1.0))
        if kind == 'tv':
            line([(x - 35, y - 25), (x + 35, y - 25), (x + 35, y + 20), (x - 35, y + 20)], WHITE, a, 3, close=True)
            line([(x - 10, y - 8), (x - 10, y + 6), (x + 8, y - 1)], BLUE_L, a, 3, close=True)
        elif kind == 'gym':
            line([(x - 30, y), (x + 30, y)], WHITE, a, 6)
            for sg in (-1, 1): line([(x + sg * 30, y - 18), (x + sg * 30, y + 18)], WHITE, a, 10)
        elif kind == 'gift':
            line([(x - 30, y - 10), (x + 30, y - 10), (x + 30, y + 30), (x - 30, y + 30)], WHITE, a, 3, close=True)
            line([(x, y - 10), (x, y + 30)], BLUE_L, a, 3); line([(x - 35, y - 22), (x + 35, y - 22)], WHITE, a, 3)
        elif kind == 'music':
            line([(x - 15, y + 20), (x - 15, y - 30), (x + 20, y - 38), (x + 20, y + 12)], WHITE, a, 4)
            for dx, dy in ((-22, 22), (13, 14)):
                P.c.new_path(); P.c.arc(x + dx, y + dy, 9, 0, 2 * math.pi); rgba(WHITE, a); P.c.fill()
        elif kind == 'cloud':
            for dx, r in ((-18, 16), (5, 22), (25, 14)):
                P.c.new_path(); P.c.arc(x + dx, y, r, math.pi, 2 * math.pi); rgba(WHITE, a); P.c.set_line_width(3); P.c.stroke()
            line([(x - 34, y), (x + 39, y)], WHITE, a, 3)
        elif kind == 'news':
            for i in range(4): line([(x - 30, y - 25 + 16 * i), (x + 30 - 20 * (i % 2), y - 25 + 16 * i)], WHITE, a, 3)
        if price: text(price, x, y + 85, 24, BLUE_L, a, 0.05, glow=True)
    if crossed > 0: xmark(x, y, 55 * s, 55 * s, crossed)

KINDS = ['tv', 'gym', 'gift', 'music', 'cloud', 'news']

def phone6(x, y, a=1.0, t=0.0, crossed=None, price=None, s=1.0):
    phone(x, y, 420 * s, 560 * s, a)
    for i, kd in enumerate(KINDS):
        cx = x + (-100 + 200 * (i % 2)) * s * 0.85; cy = y + (-160 + 160 * (i // 2)) * s * 0.85
        tile(cx, cy, kd, a, 0.85 * s, crossed[i] if crossed else 0, price, t)

def drain(t, x, y0, y1, n=4, a=1.0, sp=1.1, label='$15'):
    for i in range(n):
        u = ((t * sp) + i / n) % 1
        coin(x + 10 * math.sin(i * 2.1), lerp(y0, y1, u), label, a * (1 - u) * 0.9, 24)

def s0(t):
    pawn(420, FLOOR, 330, 'you', 1)
    phone6(900, 420, 1, t, s=0.62)
    drain(t, 900, 610, FLOOR + 10, 3, seg(t, 0.2, 0.4))
    k, a = pop(t, 1.0)
    with at(1450, 330, k): counter(1450, 330, f'${int(90 * seg(t, 1.0, 1.6))}', 'EVERY MONTH', a)

def s1(t):
    ts = wt(1, 'streaming'); tg = wt(1, 'gym'); tf = wt(1, 'free'); tth = wt(1, 'three')
    pawn(380, FLOOR, 320, 'you', 1)
    for i, (kd, t0, lab) in enumerate((('tv', ts, 'WATCHED ONCE'), ('gym', tg, 'NEVER GO'), ('gift', tf, 'FREE TRIAL'))):
        x = 780 + 360 * i
        k, a = pop(t, t0 - 0.3)
        with at(x, 380, 1.6 * k): tile(x, 380, kd, a)
        pill(lab, x, 220 + 30, t, t0, 24, GREY)
    k, a = pop(t, tth - 0.2)
    if a > 0:
        with at(1500, 520, 0.6): clockface(1500, 520, 70, t * 4, a)
        text('3 MONTHS AGO', 1500, 610, 22, BLUE_L, a, 0.1)

def s2(t):
    tf = wt(2, 'fifteen'); tn = wt(2, 'never', 0)
    pawn(380, FLOOR, 320, 'you', 1)
    for i, kd in enumerate(('tv', 'gym', 'gift')):
        x = 780 + 360 * i
        with at(x, 380, 1.6): tile(x, 380, kd, 1, 1, 0, '$15' if t > tf - 0.2 + 0.2 * i else None)
    pill("DOESN'T FEEL LIKE MUCH", 1140, 250, t, wt(2, 'feel') - 0.2, 26, GREY)
    if t > wt(2, 'check') - 0.2: qmark(380, 230, 40, 0.8)

def s3(t):
    ta = wt(3, 'add'); tn = wt(3, 'ninety'); tau = wt(3, 'autopay')
    pawn(360, FLOOR, 320, 'you', 1)
    for i, kd in enumerate(KINDS):
        t0 = S(3) - 0.2 + 0.12 * i
        k, a = pop(t, t0)
        x = 650 + 130 * i
        with at(x, 330, k): tile(x, 330, kd, a, 0.9, 0, '$15')
        f = seg(t, ta + 0.1 * i, ta + 0.1 * i + 0.6)
        if 0 < f < 1: coin(lerp(x, 1520, eio(f)), lerp(400, 480, f) - 80 * math.sin(math.pi * f), '$15', 1 - seg(f, 0.85, 1), 24)
    k, a = pop(t, ta + 0.4)
    n = int(90 * eo(seg(t, ta + 0.4, tn + 0.3)))
    with at(1520, 520, k): counter(1520, 520, f'${n}', 'EVERY MONTH', a)
    pill('AUTOPAY', 980, 500, t, tau - 0.2, 28, BLUE_L, glow=True)

def s4(t):
    tth = wt(4, 'thousand'); te = wt(4, 'eighty')
    pawn(400, FLOOR, 320, 'you', 1)
    calendar(820, 300, '12 MONTHS', pop(t, S(4) - 0.2)[1])
    for i in range(12):
        k, a = pop(t, S(4) + 0.08 * i)
        coin(650 + 62 * (i % 6), 470 + 60 * (i // 6), '$90', a, 26)
    n = int(1080 * eo(seg(t, S(4) + 0.2, te)))
    k, a = pop(t, S(4) + 0.1)
    with at(1450, 380, k): counter(1450, 380, f'${n:,}', 'A YEAR', a)
    ring(1450, 380, 80, t, te + 0.1)

def s5(t):
    tg = wt(5, 'gone'); to = wt(5, 'open'); ti = wt(5, 'invest')
    pawn(400, FLOOR, 320, 'you', 1)
    phone6(900, 420, 1, t, s=0.62)
    P.c.new_path(); P.c.arc(900, 600, 30, 0, 2 * math.pi); rgba((0, 0, 0), 1); P.c.fill()
    drain(t, 900, 600, FLOOR + 60, 5, 1, 1.3)
    pill('GONE', 1120, 300, t, tg - 0.1, 30, BLUE_L, glow=True)
    k, a = pop(t, ti - 0.3)
    with at(1450, FLOOR, 1.6 * k): jar(1450, FLOOR - 75, 0.0, a * 0.7)
    text('INVEST', 1450, FLOOR - 290, 28, GREY, a, 0.12)
    xmark(1450, FLOOR - 120, 90, 110, seg(t, ti + 0.1, ti + 0.5))
    pill("CAN'T AFFORD", 1450, 250, t, wt(5, 'afford') - 0.2, 24, GREY)

def s6(t):
    tc = wt(6, 'cancel'); ti = wt(6, 'invest'); tn = wt(6, 'ninety')
    pawn(380, FLOOR, 320, 'you', 1, arm=0.7 * seg(t, tc - 0.2, tc + 0.1) * (1 - seg(t, ti, ti + 0.3)), arm_side=1)
    cr = [seg(t, tc + 0.15 * i, tc + 0.15 * i + 0.3) for i in range(6)]
    phone6(820, 420, 1, t, cr, s=0.62)
    with at(1400, FLOOR, 1.6): jar(1400, FLOOR - 75, 0.05 + 0.3 * eo(seg(t, ti, E(6))), pop(t, ti - 0.3)[1])
    text('INVEST', 1400, FLOOR - 300, 28, BLUE_L, pop(t, ti - 0.3)[1], 0.12, glow=True)
    for i in range(4):
        t0 = ti + 0.4 * i
        if t0 < t < t0 + 0.7:
            u = eio(seg(t, t0, t0 + 0.6))
            coin(lerp(900, 1400, u), lerp(400, FLOOR - 200, u) - 100 * math.sin(math.pi * u), '$90', 1 - seg(t, t0 + 0.5, t0 + 0.7), 26)

def s7(t):
    ts = wt(7, 'seven'); tt = wt(7, 'ten'); tf = wt(7, 'fifteen'); tw = wt(7, 'twenty'); tfo = wt(7, 'forty')
    pawn(380, FLOOR, 320, 'you', 1)
    with at(820, FLOOR, 1.7): jar(820, FLOOR - 75, 0.35 + 0.6 * eo(seg(t, S(7), tfo + 0.5)), 1)
    pill('7% A YEAR (AVERAGE)', 820, 250, t, ts - 0.2, 26, WHITE)
    k, a = pop(t, tt - 0.2)
    with at(1350, 300, k): counter(1350, 300, '~$15,000', '10 YEARS', a)
    k, a = pop(t, tw - 0.2)
    with at(1350, 500, k): counter(1350, 500, '$44,000+', '20 YEARS', a)
    ring(1350, 500, 80, t, tfo + 0.2)

def s8(t):
    ta = wt(8, 'apps')
    pawn(380, FLOOR, 320, 'you', 1)
    for i, kd in enumerate(KINDS):
        x = 680 + 120 * (i % 3); y = 330 + 140 * (i // 3)
        tile(x, y, kd, 0.35, 0.85, 1)
    with at(1400, FLOOR, 1.8): jar(1400, FLOOR - 75, 0.95, 1)
    text('$44,000+', 1400, FLOOR - 330, 36, BLUE_L, 1, 0.05, glow=True)
    pill('FORGOTTEN', 800, 220 + 30, t, ta - 0.2, 26, GREY)

def s9(t):
    tm = wt(9, 'money'); tu = wt(9, 'use'); tf = wt(9, 'forget')
    pawn(330, FLOOR, 300, 'you', 1)
    gx = 1450
    line([(gx - 200, FLOOR), (gx - 200, FLOOR - 320), (gx + 200, FLOOR - 320), (gx + 200, FLOOR)], WHITE, 0.8, 3, fill=((0.05, 0.06, 0.07), 1.0))
    text('APP COMPANY', gx, FLOOR - 350, 28, WHITE, 1, 0.12)
    for i in range(3):
        for j in range(2):
            P.c.rectangle(gx - 150 + 110 * i, FLOOR - 270 + 110 * j, 70, 60); rgba(GREY, 0.7); P.c.set_line_width(2); P.c.stroke()
    sl = seg(t, tf - 0.3, tf + 0.2)
    for i, x in enumerate((640, 800, 960)):
        pawn(x, FLOOR, 230, 'grey', pop(t, S(9) - 0.2 + 0.1 * i)[1], hdx=8, hdy=30 * sl)
        if sl > 0.5: text('Z', x + 50, FLOOR - 260 - 10 * math.sin(t * 3 + i), 30, GREY, sl, 0)
    pill('USE IT', 800, 250, t, tu - 0.2, 28, GREY, out=tf - 0.3)
    stamp('FORGET IT', 800, 250, t, tf - 0.05, BLUE_L, 36)
    for i in range(4):
        u = ((t * 0.9) + i / 4) % 1
        if t > tf: coin(lerp(960, gx - 200, u), FLOOR - 180 - 60 * math.sin(math.pi * u), '$', (1 - u) * sl, 24)

def s10(t):
    tb = wt(10, 'bank'); ts = wt(10, 'scroll'); tch = wt(10, 'check'); tr = wt(10, 'repeats')
    pawn(380, FLOOR, 320, 'you', 1, arm=0.6, arm_side=1)
    k, a = pop(t, tb - 0.3)
    with at(900, 380, k):
        phone(900, 420, 330, 420, a)
        text('BANK APP', 900, 245, 22, GREY, a, 0.12)
        off = 40 * seg(t, ts, ts + 0.8)
        rows = ['GROCERIES', 'STREAMING $15', 'RENT', 'GYM $15', 'COFFEE', 'MUSIC $15', 'TRIAL $15']
        for i, r in enumerate(rows):
            y = 290 + 50 * i - off
            if 270 < y < 610:
                rep = '$15' in r
                hl = rep and t > tr - 0.2
                if hl:
                    P.c.rectangle(750, y - 20, 300, 40); rgba(CYAN_E, 0.25 * a); P.c.fill()
                text(r, 900, y, 22, BLUE_L if hl else WHITE, a, 0.06, glow=hl)
    pill('LAST 3 MONTHS', 1450, 300, t, wt(10, 'three') - 0.2, 28, WHITE)
    pill('REPEATS = CHECK', 1450, 420, t, tr - 0.2, 28, BLUE_L, glow=True)

def s11(t):
    tc = wt(11, 'cancel'); tf = wt(11, 'fifteen')
    pawn(420, FLOOR, 330, 'you', 1, arm=0.7 * seg(t, tc - 0.2, tc + 0.1), arm_side=1)
    cr = [seg(t, tc + 0.12 * i, tc + 0.12 * i + 0.3) for i in range(6)]
    phone6(900, 420, 1, t, cr, s=0.62)
    k, a = pop(t, wt(11, 'costs') - 0.2)
    with at(1450, 330, k): counter(1450, 330, '~$15,000', 'IN 10 YEARS', a)
    ring(1450, 330, 80, t, tf)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
