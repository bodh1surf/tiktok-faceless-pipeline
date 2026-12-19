"""m28 "Your car loan costs you a second car" (money explainer). YOU cyan; the car white; ghost car = interest."""
from mkit import *
from m26 import coin
from m27 import card as bankcard

def auto(x, s=1.0, a=1.0, col=WHITE, ghost=False, fillu=0.0, dim=0.0):
    """side-view car standing on FLOOR."""
    if a <= 0.01: return
    with at(x, FLOOR, s):
        y = FLOOR - 50
        pts = [(x - 190, y + 20), (x - 190, y - 40), (x - 120, y - 45), (x - 70, y - 110), (x + 80, y - 110), (x + 130, y - 45), (x + 190, y - 35), (x + 190, y + 20)]
        if ghost: P.c.set_dash([14, 10])
        g = 0.07 + 0.25 * fillu
        line(pts, col, a * (1 - 0.6 * dim), 4, close=True, fill=((g + 0.25 * fillu, g * 0.5, g * 0.6) if ghost else (0.08 + 0.1 * (1 - dim), 0.09 + 0.1 * (1 - dim), 0.10 + 0.1 * (1 - dim)), 1.0))
        line([(x - 60, y - 100), (x + 70, y - 100), (x + 110, y - 45), (x - 100, y - 45)], col, a * 0.7 * (1 - 0.6 * dim), 2, close=True)
        line([(x + 5, y - 100), (x + 5, y - 45)], col, a * 0.7 * (1 - 0.6 * dim), 2)
        if ghost: P.c.set_dash([])
        for dx in (-110, 110):
            P.c.new_path(); P.c.arc(x + dx, y + 22, 32, 0, 2 * math.pi)
            if not P.glow: rgba((0.05, 0.05, 0.05), a); P.c.fill_preserve()
            rgba(col, a * (1 - 0.6 * dim)); P.c.set_line_width(4); P.c.stroke()

def loancard(x, y, a=1.0, hl=-1):
    line([(x - 200, y - 120), (x + 200, y - 120), (x + 200, y + 120), (x - 200, y + 120)], WHITE, a, 4, close=True, fill=((0.06, 0.07, 0.08), 1.0))
    text('CAR LOAN', x, y - 85, 24, GREY, a, 0.15)
    for i, (k, v) in enumerate((('PRICE', '$30,000'), ('TERM', '72 MONTHS'), ('RATE', '9%'))):
        yy = y - 35 + 45 * i
        text(k, x - 110, yy, 22, GREY, a, 0.1)
        text(v, x + 70, yy, 30, BLUE_L if hl == i else WHITE, a, 0.05, glow=hl == i)

def key(x, y, a=1.0):
    P.c.new_path(); P.c.arc(x - 25, y, 18, 0, 2 * math.pi); rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
    line([(x - 7, y), (x + 40, y), (x + 40, y + 14)], WHITE, a, 4); line([(x + 25, y), (x + 25, y + 10)], WHITE, a, 4)

def calc(x, y, a=1.0, t=0.0):
    line([(x - 90, y - 130), (x + 90, y - 130), (x + 90, y + 130), (x - 90, y + 130)], WHITE, a, 4, close=True, fill=((0.06, 0.07, 0.08), 1.0))
    line([(x - 70, y - 110), (x + 70, y - 110), (x + 70, y - 50), (x - 70, y - 50)], BLUE_L, a, 3, close=True)
    text('= ?' if int(t * 3) % 2 else '=', x + 30, y - 80, 30, BLUE_L, a, 0, glow=True)
    for r in range(3):
        for c in range(3):
            P.c.rectangle(x - 65 + 47 * c, y - 30 + 50 * r, 36, 36); rgba(GREY, a); P.c.set_line_width(2); P.c.stroke()

def opening(t, ghost_in=1.0, fillu=1.0):
    pawn(380, FLOOR, 320, 'you', 1)
    auto(1450, 1.0, ghost_in, (0.9, 0.35, 0.4), True, fillu)
    auto(780, 1.0, 1, WHITE)
    if ghost_in > 0: text('$', 1450, FLOOR - 105, 50, (0.9, 0.35, 0.4), ghost_in, 0)

def s0(t):
    u = eo(seg(t, 0.0, 0.4))
    pawn(380, FLOOR, 320, 'you', 1)
    gx = lerp(1700, 1380, u)
    auto(gx, 1.0, 0.5 + 0.5 * u, (0.9, 0.35, 0.4), True, 0.3)
    text('$', gx, FLOOR - 105, 50, (0.9, 0.35, 0.4), 0.5 + 0.5 * u, 0)
    auto(800, 1.1, 1, WHITE)
    xmark(1380, FLOOR - 90, 120, 70, seg(t, 0.5, 0.9))
    ring(1380, FLOOR - 90, 90, t, 1.2)

def s1(t):
    tt = wt(1, 'thirty'); ty = wt(1, 'years'); tn = wt(1, 'nine'); td = wt(1, 'dealer'); tf = wt(1, 'five')
    pawn(380, FLOOR, 320, 'you', 1)
    hl = 0 if t < ty - 0.3 else (1 if t < tn - 0.2 else 2)
    k, a = pop(t, tt - 0.3)
    with at(800, 400, 1.3 * k): loancard(800, 400, a, hl)
    pawn(1580, FLOOR, 300, 'grey', pop(t, td - 0.3)[1], hdx=-12, arm=0.8 * seg(t, tf - 0.3, tf), arm_side=-1)
    pill('DEALER', 1580, 290, t, td - 0.1, 26, GREY)
    k, a = pop(t, tf - 0.15)
    with at(1250, 330, k): counter(1250, 330, '$541', 'A MONTH', a)

def s2(t):
    tf = wt(2, 'fine'); tc = wt(2, 'car')
    pawn(380, FLOOR, 320, 'you', 1)
    for i, x in enumerate((760, 960, 1160, 1360, 1560)):
        a = pop(t, S(2) - 0.25 + 0.1 * i)[1]
        pawn(x, FLOOR, 230, 'grey', a, hdx=-8)
        key(x + 70, FLOOR - 160, a)
    pill('NORMAL', 1160, 260, t, wt(2, 'normal') - 0.2, 30, WHITE, out=tf - 0.4)
    pill("THAT'S FINE", 1160, 260, t, tf - 0.25, 30, BLUE_L, glow=True)
    k, a = pop(t, tc - 0.3)
    if a > 0: pill('YOU NEED A CAR', 560, 250, t, tc - 0.3, 26, WHITE)

def s3(t):
    ta = wt(3, 'adds'); tw = wt(3, 'whole')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(3) - 0.2)
    with at(880, 380, k): calc(880, 380, a, t)
    for i, x in enumerate((1250, 1420, 1590)):
        pawn(x, FLOOR, 220, 'grey', 0.8, hdx=-10, hdy=4 * math.sin(t * 2 + i))
    pill('TOTAL?', 1420, 300, t, tw - 0.2, 30, BLUE_L, glow=True)
    qmark(880, 190, 45, pop(t, ta)[1])

def s4(t):
    ts = wt(4, 'seventy'); tth = wt(4, 'thirty')
    pawn(340, FLOOR, 310, 'you', 1)
    n = int(72 * eo(seg(t, S(4) - 0.1, tth)))
    for i in range(n):
        c, r = i % 12, i // 12
        x = 620 + 40 * c; y = FLOOR - 20 - 26 * r
        P.c.save(); P.c.translate(x, y); P.c.scale(1, 0.35); P.c.new_path(); P.c.arc(0, 0, 17, 0, 2 * math.pi); P.c.restore()
        if not P.glow: rgba(BLUE, 0.95); P.c.fill_preserve()
        rgba(BLUE_L, 1); P.c.set_line_width(2); P.c.stroke()
    text(f'{n} PAYMENTS', 840, FLOOR - 200, 26, WHITE, pop(t, S(4) - 0.1)[1], 0.12)
    pill('$541 × 72', 840, 250, t, S(4) - 0.2, 30, WHITE)
    k, a = pop(t, tth - 0.2)
    with at(1450, 380, k): counter(1450, 380, '$38,935', 'TOTAL PAID', a)
    ring(1450, 380, 85, t, tth + 0.4)

def s5(t):
    ti = wt(5, 'interest'); tu = wt(5, 'used')
    pawn(380, FLOOR, 320, 'you', 1)
    auto(800, 1.0, 1, WHITE)
    text('$30,000', 800, FLOOR - 200, 30, WHITE, 1, 0.05)
    fu = seg(t, S(5), ti)
    auto(1380, 1.0, 1, (0.9, 0.35, 0.4), True, fu)
    k, a = pop(t, S(5) - 0.1)
    with at(1380, 250, k): counter(1380, 250, '$8,935', 'INTEREST', a)
    pill('A USED CAR', 1380, FLOOR - 200, t, tu - 0.3, 28, BLUE_L, glow=True)

def s6(t):
    tp = wt(6, 'pay'); tl = wt(6, 'losing')
    pawn(330, FLOOR, 310, 'you', 1)
    yrs = min(6, 1 + int(6 * seg(t, S(6) + 0.3, E(6) - 0.2)))
    val = [1.0, 0.8, 0.68, 0.58, 0.5, 0.43][yrs - 1]
    auto(760, 1.05, 1, WHITE, False, 0, dim=0.8 * (1 - val))
    # value bar
    bx = 1130
    P.c.rectangle(bx - 45, FLOOR - 300, 90, 300); rgba(GREY, 0.5); P.c.set_line_width(2); P.c.stroke()
    h = 300 * val
    P.c.rectangle(bx - 45, FLOOR - h, 90, h)
    if not P.glow: rgba(BLUE, 0.8); P.c.fill_preserve()
    rgba(BLUE_L, 1); P.c.set_line_width(3); P.c.stroke()
    text('CAR VALUE', bx, FLOOR - 330, 22, WHITE, 1, 0.12)
    k, a = pop(t, S(6) + 0.3 + (yrs - 1) * (E(6) - S(6) - 0.5) / 6)
    with at(760, 320, k): text(f'YEAR {yrs}', 760, 320, 44, BLUE_L, 1, 0.1, glow=True)
    # bank on the right, coins fly in every "month"
    gx = 1580
    line([(gx - 150, FLOOR), (gx - 150, FLOOR - 220), (gx + 150, FLOOR - 220), (gx + 150, FLOOR)], WHITE, 0.7, 3, fill=((0.05, 0.06, 0.07), 1.0))
    text('BANK', gx, FLOOR - 250, 26, GREY, 1, 0.12)
    for i in range(10):
        t0 = tp + 0.7 * i
        if t0 < t < t0 + 0.75 and t0 < E(6):
            u = eio(seg(t, t0, t0 + 0.7))
            coin(lerp(420, gx, u), lerp(FLOOR - 200, FLOOR - 140, u) - 90 * math.sin(math.pi * u), '$541', 1 - seg(t, t0 + 0.6, t0 + 0.75), 32)
    pill('LOSING VALUE', 760, 400, t, tl - 0.2, 26, BLUE_L, glow=True)

def s7(t):
    ty = wt(7, 'yours'); tf = wt(7, 'fraction')
    pawn(380, FLOOR, 320, 'you', 1)
    sh = seg(t, S(7), tf + 0.2)
    with at(900, FLOOR, 1.1 - 0.5 * sh): auto(900, 1, 1, WHITE, False, 0, dim=sh)
    k, a = pop(t, ty - 0.2)
    with at(1350, 400, 2.2 * k): tag_(1350, 400, a, 1 - 0.5 * sh)
    pill('PAID: $38,935', 1350, 260, t, tf - 0.2, 28, WHITE)

def tag_(x, y, a, s):
    with at(x, y, s):
        line([(x - 90, y - 50), (x + 60, y - 50), (x + 100, y), (x + 60, y + 50), (x - 90, y + 50)], WHITE, a, 4, close=True, fill=((0.06, 0.07, 0.08), 1.0))
        P.c.new_path(); P.c.arc(x + 55, y, 9, 0, 2 * math.pi); rgba(WHITE, a); P.c.stroke()
        text('WORTH', x - 20, y - 15, 20, GREY, a, 0.12); text('A FRACTION', x - 20, y + 15, 20, BLUE_L, a, 0.08)

def s8(t):
    to = wt(8, 'one'); ta = wt(8, 'another'); tn = wt(8, 'never')
    pawn(330, FLOOR, 310, 'you', 1)
    auto(740, 1.0, 1, WHITE)
    k, a = pop(t, ta - 0.3)
    with at(1380, FLOOR, k): auto(1380, 1.0, a, (0.9, 0.35, 0.4), True, 1)
    if a > 0:   # locked away: cage bars
        for i in range(7): line([(1180 + 66 * i, FLOOR), (1180 + 66 * i, FLOOR - 240)], WHITE, a * seg(t, tn - 0.2, tn + 0.3), 4)
        line([(1170, FLOOR - 240), (1590, FLOOR - 240)], WHITE, a * seg(t, tn - 0.2, tn + 0.3), 4)
    pill('ONE CAR', 740, FLOOR - 230, t, to - 0.1, 28, WHITE)
    stamp('NEVER DRIVEN', 1380, 260, t, tn - 0.05, BLUE_L, 36)

def s9(t):
    tm = wt(9, 'more'); tc = wt(9, 'cheaper'); ts = wt(9, 'shorter'); th = wt(9, 'helps')
    pawn(330, FLOOR, 310, 'you', 1)
    labs = ('BIGGER DEPOSIT', 'CHEAPER CAR', 'SHORTER LOAN')
    for i, t0 in enumerate((tm, tc, ts)):
        x = 760 + 400 * i
        a = pop(t, t0 - 0.3)[1]
        text(labs[i], x, 250, 28, BLUE_L, a, 0.08, glow=True)
        if i == 0:   # cash stack drops down onto the deal
            d = eo(seg(t, t0 - 0.2, t0 + 0.4))
            with at(x, FLOOR, 1.8): coin_stack(x, FLOOR - 200 * (1 - d), 7, a)
            text('DOWN', x, FLOOR - 300, 24, WHITE, a * d, 0.12)
        elif i == 1:   # a smaller car swaps in
            sw = seg(t, t0, t0 + 0.4)
            with at(x, FLOOR, 0.95): auto(x, 1, a * (1 - sw), WHITE)
            with at(x, FLOOR, 0.6 + 0.06 * eb(sw)): auto(x, 1, a * sw, CYAN_E)
        else:   # 72-month calendar shrinks to 48
            sh = eo(seg(t, t0, t0 + 0.6))
            with at(x, 440, 1.4 - 0.35 * sh): calendar(x, 420, '72 MO' if sh < 0.5 else '48 MO', a)
    pill('ANY ONE HELPS', 1160, 600 - 40, t, th - 0.3, 28, BLUE_L, glow=True)

def s10(t):
    td = wt(10, 'dollar'); ts = wt(10, 'stays'); tb = wt(10, 'bank')
    pawn(380, FLOOR, 320, 'you', 1)
    with at(700, FLOOR, 1.6): jar(700, FLOOR - 75, 0.1 + 0.8 * eo(seg(t, td, E(10))), pop(t, S(10) - 0.2)[1])
    text('YOURS', 700, FLOOR - 300, 28, BLUE_L, pop(t, ts - 0.2)[1], 0.12, glow=True)
    k, a = pop(t, S(10) - 0.1)
    gx = 1450
    line([(gx - 170, FLOOR), (gx - 170, FLOOR - 230), (gx + 170, FLOOR - 230), (gx + 170, FLOOR)], WHITE, a * 0.6, 3, fill=((0.05, 0.06, 0.07), 1.0))
    text('BANK', gx, FLOOR - 260, 28, GREY, a, 0.12)
    text('INTEREST', gx, FLOOR - 120, 30, GREY, a * (1 - seg(t, tb, tb + 0.4)), 0.12)
    for i in range(3): coin_stack(gx - 90 + 90 * i, FLOOR, int(4 * (1 - seg(t, td, tb))) + 1, a)
    for i in range(5):
        t0 = td + 0.6 * i
        if t0 < t < t0 + 0.8:
            u = eio(seg(t, t0, t0 + 0.7))
            coin(lerp(1300, 700, u), lerp(FLOOR - 150, FLOOR - 230, u) - 120 * math.sin(math.pi * u), '$', 1 - seg(t, t0 + 0.6, t0 + 0.8), 28)
    xmark(gx, FLOOR - 120, 90, 70, seg(t, tb - 0.1, tb + 0.3))

def s11(t):
    tsg = wt(11, 'sign'); tt = wt(11, 'total'); tm = wt(11, 'monthly')
    opening(t)
    k, a = pop(t, tsg - 0.3)
    with at(1100, 370, 1.3 * k):
        line([(980, 310), (1220, 310), (1220, 430), (980, 430)], WHITE, a, 3, close=True, fill=((0.06, 0.07, 0.08), 1.0))
        text('TOTAL: $38,935', 1100, 350, 22, BLUE_L, a, 0.05, glow=True)
        text('$541/MO', 1100, 395, 20, GREY, a, 0.08)
    ring(1100, 370, 70, t, tt)
    if t > tm: line([(1022, 402), (1178, 402)], BLUE_L, 1, 4)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
