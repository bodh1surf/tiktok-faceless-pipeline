"""m27 "Your tax refund isn't a bonus" (money explainer, Scriptwriter script). YOU cyan; others grey."""
from mkit import *
from m26 import coin, moneybag
from m29 import building
from m30 import heart

def cheque(x, y, a=1.0, bow=1.0, label='$3,000'):
    if a <= 0.01: return
    line([(x - 170, y - 80), (x + 170, y - 80), (x + 170, y + 80), (x - 170, y + 80)], WHITE, a, 4, close=True, fill=((0.07, 0.08, 0.09), 1.0))
    text('TAX REFUND', x - 60, y - 48, 20, GREY, a, 0.15)
    text(label, x, y + 5, 56, BLUE_L, a, 0.04, glow=True)
    line([(x - 140, y + 55), (x + 40, y + 55)], GREY, a, 2)
    if bow > 0:   # gift bow on the corner
        bx, by = x + 130, y - 80
        for sg in (-1, 1):
            line([(bx, by), (bx + sg * 45, by - 30), (bx + sg * 45, by + 25)], WHITE, a * bow, 4, close=True, fill=((0.15, 0.2, 0.25), 1.0))
        P.c.new_path(); P.c.arc(bx, by, 10, 0, 2 * math.pi); rgba(BLUE_L, a * bow); P.c.fill()

def confetti(x, y, t, t0, a=1.0, n=14):
    if t < t0: return
    u = t - t0
    for i in range(n):
        ang = i * 2.4; sp = 160 + 30 * (i % 4)
        px = x + math.cos(ang) * sp * min(u, 1.2); py = y + math.sin(ang) * sp * min(u, 1.2) * 0.6 + 120 * u * u
        P.c.save(); P.c.translate(px, py); P.c.rotate(u * 6 + i); P.c.rectangle(-7, -4, 14, 8); P.c.restore()
        rgba(BLUE_L if i % 2 else WHITE, a * (1 - seg(u, 1.0, 1.6))); P.c.fill()

def plane(x, y, a=1.0):
    line([(x - 90, y), (x + 90, y - 10), (x + 110, y), (x + 90, y + 10), (x - 90, y + 6)], WHITE, a, 4, close=True, fill=((0.08, 0.09, 0.10), 1.0))
    line([(x + 10, y), (x - 30, y - 70), (x - 5, y - 70), (x + 40, y)], WHITE, a, 3, close=True)
    line([(x + 10, y + 5), (x - 30, y + 60), (x - 5, y + 60), (x + 40, y + 5)], WHITE, a, 3, close=True)

def tv(x, y, a=1.0):
    line([(x - 110, y - 70), (x + 110, y - 70), (x + 110, y + 70), (x - 110, y + 70)], WHITE, a, 4, close=True, fill=((0.06, 0.09, 0.12), 1.0))
    line([(x - 40, y + 110), (x, y + 70), (x + 40, y + 110)], WHITE, a, 3)
    text('NEW', x, y, 34, BLUE_L, a, 0.1)

def payslip(x, y, label, a=1.0, cut=0.0):
    line([(x - 80, y - 100), (x + 80, y - 100), (x + 80, y + 100), (x - 80, y + 100)], WHITE, a, 3, close=True, fill=((0.06, 0.07, 0.08), 1.0))
    text(label, x, y - 75, 20, GREY, a, 0.15)
    for i in range(3): line([(x - 60, y - 40 + 22 * i), (x + 60, y - 40 + 22 * i)], GREY, a, 2)
    if cut < 1:
        line([(x - 70, y + 40), (x + 70, y + 40), (x + 70, y + 85), (x - 70, y + 85)], BLUE_L, a * (1 - cut), 3, close=True)
        text('-$250', x, y + 62, 26, BLUE_L, a * (1 - cut), 0.05, glow=True)

def card(x, y, a=1.0):
    line([(x - 110, y - 70), (x + 110, y - 70), (x + 110, y + 70), (x - 110, y + 70)], WHITE, a, 4, close=True, fill=((0.08, 0.09, 0.10), 1.0))
    P.c.rectangle(x - 110, y - 40, 220, 26); rgba(GREY, a); P.c.fill()
    P.c.rectangle(x - 85, y + 5, 50, 36); rgba(BLUE_L, a); P.c.set_line_width(3); P.c.stroke()

def cart(x, a=1.0):
    y = FLOOR - 40
    line([(x - 130, y - 150), (x - 100, y - 150), (x - 70, y - 30), (x + 110, y - 30), (x + 130, y - 120), (x - 85, y - 120)], WHITE, a, 4)
    for dx in (-50, 80):
        P.c.new_path(); P.c.arc(x + dx, y + 5, 18, 0, 2 * math.pi); rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
    for i, dx in enumerate((-40, 10, 60)):
        line([(x + dx - 20, y - 120), (x + dx - 20, y - 170 - 20 * (i % 2)), (x + dx + 20, y - 170 - 20 * (i % 2)), (x + dx + 20, y - 120)], GREY, a, 3)

def w4(x, y, a=1.0, sl=0.0):
    line([(x - 140, y - 170), (x + 140, y - 170), (x + 140, y + 170), (x - 140, y + 170)], WHITE, a, 4, close=True, fill=((0.06, 0.07, 0.08), 1.0))
    text('W-4', x - 80, y - 135, 34, WHITE, a, 0.05)
    text('WITHHOLDING', x + 45, y - 135, 18, GREY, a, 0.1)
    for i in range(3): line([(x - 110, y - 80 + 30 * i), (x + 110, y - 80 + 30 * i)], GREY, a, 2)
    line([(x - 110, y + 80), (x + 110, y + 80)], WHITE, a, 4)
    text('TOO MUCH', x + 70, y + 125, 16, GREY, a, 0.1); text('TOO LITTLE', x - 70, y + 125, 16, GREY, a, 0.1)
    kx = lerp(x + 100, x, eio(sl))
    P.c.new_path(); P.c.arc(kx, y + 80, 18, 0, 2 * math.pi)
    if not P.glow: rgba(BLUE, a); P.c.fill_preserve()
    rgba(CYAN_E, a); P.c.set_line_width(3); P.c.stroke()

def opening(t, xa=1.0):
    pawn(480, FLOOR, 340, 'you', 1, arm=0.5, arm_side=1)
    with at(930, 380, 1.3): cheque(930, 380, 1, 1)

def s0(t):
    opening(t)
    stamp('LOAN', 1420, 420, t, 0.3, BLUE_L, 44)
    xmark(1100, 276, 70, 55, seg(t, 0.1, 0.4))
    qmark(1420, 290, 60, pop(t, 1.0)[1])
    ring(930, 400, 80, t, 1.2)

def s1(t):
    tc = wt(1, 'celebrate'); tw = wt(1, 'won')
    pawn(380, FLOOR, 320, 'you', 0.9)
    k, a = pop(t, S(1) - 0.2)
    with at(1050, 300, 0.8 * k): cheque(1050, 300, a, 1)
    for i, x in enumerate((850, 1050, 1250, 1450)):
        jump = 20 * abs(math.sin(t * 9 + i)) * (t > tc)
        pawn(x, FLOOR - jump, 230, 'grey', 1, hdx=6 * (-1) ** i, arm=0.8 * (t > tc), arm_side=(-1) ** i)
    confetti(1050, 300, t, tc)
    pill('WINNER!', 1500, 260, t, tw - 0.2, 30, WHITE)

def s2(t):
    tt = wt(2, 'trip'); ttv = wt(2, 'tv'); tb = wt(2, 'breathing')
    pawn(400, FLOOR, 320, 'you', 1)
    k, a = pop(t, tt - 0.25)
    with at(820, 330, 1.2 * k): plane(820, 330, a)
    k, a = pop(t, ttv - 0.25)
    with at(1180, 390, k): tv(1180, 390, a)
    k, a = pop(t, tb - 0.3)
    pawn(1550, FLOOR, 260, 'grey', a, hdy=10 * math.sin(t * 2))
    pill('AHH', 1550, 300, t, tb - 0.1, 28, GREY)

def s3(t):
    te = wt(3, 'extra'); ty = wt(3, 'yours')
    pawn(420, FLOOR, 330, 'you', 1)
    u = seg(t, te + 0.2, ty)
    if u < 1:
        with at(1000, 360, 1 - 0.3 * u): cheque(1000, 360, 1 - u, 0)
    pill('EXTRA?', 1000, 230, t, te - 0.3, 30, GREY, out=te + 0.6)
    if t < te + 0.6: xmark(1000, 230, 90, 35, seg(t, te, te + 0.3))
    m = 'JFMAMJJASOND'
    for i in range(12):
        t0 = te + 0.4 + 0.07 * i
        k, a = pop(t, t0)
        cx = 760 + 90 * (i % 6); cy = 340 + 110 * (i // 6)
        coin(lerp(1000, cx, eo(seg(t, t0, t0 + 0.4))), lerp(360, cy, eo(seg(t, t0, t0 + 0.4))), m[i], a, 34)
    pill('YOURS', 980, 560, t, ty - 0.1, 32, BLUE_L, glow=True)

def govt(x, a=1.0, s=1.0):
    """columned government building."""
    with at(x, FLOOR, s):
        line([(x - 200, FLOOR - 250), (x, FLOOR - 340), (x + 200, FLOOR - 250)], WHITE, a, 4, close=True, fill=((0.06, 0.08, 0.10), 1.0))
        line([(x - 210, FLOOR - 250), (x + 210, FLOOR - 250)], WHITE, a, 5)
        for k in range(5):
            cx = x - 160 + 80 * k
            line([(cx - 14, FLOOR - 240), (cx - 14, FLOOR - 20), (cx + 14, FLOOR - 20), (cx + 14, FLOOR - 240)], WHITE, a * 0.85, 3, close=True, fill=((0.08, 0.1, 0.12), 1.0))
        line([(x - 220, FLOOR - 10), (x + 220, FLOOR - 10)], WHITE, a, 5)
        text('GOVERNMENT', x, FLOOR - 285, 22, BLUE_L, a, 0.12)

def s4(t):
    t3 = S(4); tt = wt(4, 'two'); tk = wt(4, 'taken')
    pawn(330, FLOOR, 320, 'you', 1)
    govt(1560, pop(t, t3 - 0.2)[1], 0.9)
    sp = eo(seg(t, t3 + 0.1, t3 + 0.7))
    if sp < 0.05:
        with at(870, 370, 1.0): cheque(870, 370, 1, 0)
    m = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']
    for i in range(12):
        hx, hy = 620 + 100 * (i % 6), 330 + 72 * (i // 6)
        x, y = lerp(870, hx, sp), lerp(370, hy, sp)
        f = seg(t, tk + 0.18 * i, tk + 0.18 * i + 0.6)
        x = lerp(x, 1560, eio(f)); y = lerp(y, FLOOR - 160, eio(f)) - 120 * math.sin(math.pi * f)
        a = (sp > 0.05) * (1 - seg(f, 0.85, 1))
        if a > 0:
            line([(x - 44, y - 28), (x + 44, y - 28), (x + 44, y + 28), (x - 44, y + 28)], BLUE_L, a, 3, close=True, fill=((0.06, 0.09, 0.12), 1.0))
            text(m[i], x, y, 22, WHITE, a, 0.08)
    k, a = pop(t, tt - 0.2)
    with at(870, 540, 1.1 * k): counter(870, 540, '$250', 'EVERY MONTH', a)

def s5(t):
    tl = wt(5, 'lent'); tz = wt(5, 'zero')
    pawn(420, FLOOR, 320, 'you', 1, arm=0.6 * seg(t, tl - 0.2, tl + 0.2), arm_side=1)
    building(1100, 380, 300, 'GOVERNMENT', 1, 0.4)
    with at(1100, FLOOR - 190, 1.0): moneybag(1100, FLOOR - 190, 0.8, 1)
    pill('LOAN: 12 MONTHS', 720, 260, t, tl - 0.1, 28, WHITE)
    k, a = pop(t, tz - 0.25)
    with at(1550, 380, k): counter(1550, 380, '0%', 'INTEREST', a)
    ring(1550, 380, 80, t, tz + 0.1)

def s6(t):
    tm = wt(6, 'month'); tg = wt(6, 'groceries'); tc = wt(6, 'card'); tw = wt(6, 'twenty')
    pawn(420, FLOOR, 320, 'you', 1)
    calendar(760, 280, 'SAME MONTH', pop(t, tm - 0.6)[1])
    k, a = pop(t, S(6) + 0.2)
    with at(780, FLOOR, k): cart(780, a)
    k, a = pop(t, tm - 0.2)
    sw = seg(t, tc, tc + 0.5)
    with at(1180 + 40 * math.sin(math.pi * sw), 380, k): card(1180 + 40 * math.sin(math.pi * sw), 380, a)
    k, a = pop(t, tw - 0.2)
    with at(1560, 360, k): counter(1560, 360, '24%', 'CARD INTEREST', a)
    ring(1560, 370, 80, t, tw + 0.2)

def s7(t):
    ts = wt(7, 'short'); tst = wt(7, 'stressed'); tb = wt(7, 'bill'); tsat = wt(7, 'sat'); tn = wt(7, 'nothing')
    pawn(420, FLOOR - 4 * math.sin(t * 20) * (tst < t < tb + 0.5), 320, 'you', 1, hdy=8 * seg(t, tst, tst + 0.3))
    for sg in (-1, 1):   # turned-out pockets
        k, a = pop(t, ts - 0.1)
        line([(420 + sg * 60, FLOOR - 120), (420 + sg * 85, FLOOR - 75), (420 + sg * 55, FLOOR - 80)], WHITE, a, 3, close=True, fill=((0.9, 0.95, 0.97), 0.5))
    for i in range(4):
        k, a = pop(t, ts - 0.1 + 0.35 * i)
        with at(680 + 70 * i, 380 + 25 * (i % 2), 0.6 * k): paper(680 + 70 * i, 380 + 25 * (i % 2), 160, 200, a, 0.12 * (i - 1.5))
    pill('BILLS', 780, 250, t, ts + 0.3, 26, GREY)
    if t > tst: text('!', 420, FLOOR - 380, 50, BLUE_L, pop(t, tst)[1], 0, glow=True)
    # behind glass, someone else's account
    k, a = pop(t, wt(7, 'year') - 0.2)
    gx = 1380
    if a > 0:
        line([(gx - 200, FLOOR), (gx - 200, FLOOR - 300), (gx + 200, FLOOR - 300), (gx + 200, FLOOR)], CYAN_E, a * 0.8, 3, fill=((0.35, 0.8, 0.9), 0.08))
        for i in range(5): coin_stack(gx - 140 + 70 * i, FLOOR, 3 + i % 3, a)
        text("SOMEONE ELSE'S ACCOUNT", gx, FLOOR - 330, 24, WHITE, a, 0.1)
    pill('DOING NOTHING', gx, 220, t, tn - 0.2, 28, BLUE_L, glow=True)

def s8(t):
    tc = wt(8, 'check'); tw = wt(8, 'withholding'); tcl = wt(8, 'close')
    pawn(460, FLOOR, 330, 'you', 1, arm=0.6 * seg(t, tc - 0.2, tc + 0.2), arm_side=1)
    k, a = pop(t, tw - 0.4)
    with at(1000, 400, 1.1 * k): w4(1000, 400, a, seg(t, tcl - 0.3, tcl + 0.6))
    pill('AT WORK', 1450, 260, t, wt(8, 'work') - 0.2, 28, WHITE)
    pill('WHAT YOU OWE', 1450, 400, t, wt(8, 'owe') - 0.2, 30, BLUE_L, glow=True)

def s9(t):
    tw = wt(9, 'win'); tm = wt(9, 'means'); tl = wt(9, 'late')
    pawn(330, FLOOR, 320, 'you', 1)
    flip = seg(t, tm - 0.2, tm + 0.2)
    k, a = pop(t, S(9) - 0.25)
    tro = 1 - 0.6 * flip
    with at(880, 420, 1.9 * k):
        line([(820, 340), (940, 340), (920, 440), (840, 440)], WHITE, a * tro, 4, close=True, fill=((0.1, 0.12, 0.14), 1.0))
        for sg in (-1, 1):
            P.c.new_path(); P.c.arc(880 + sg * 68, 370, 22, 0, 2 * math.pi); rgba(WHITE, a * tro); P.c.set_line_width(4); P.c.stroke()
        line([(880, 440), (880, 470)], WHITE, a * tro, 4); line([(840, 475), (920, 475)], WHITE, a * tro, 5)
        text('WIN', 880, 385, 26, BLUE_L, a * tro, 0.1)
    for i, x in enumerate((1180, 1320, 1460, 1600)):
        jump = 18 * abs(math.sin(t * 9 + i)) * (1 - flip)
        pawn(x, FLOOR - jump, 220, 'grey', pop(t, S(9) - 0.2 + 0.08 * i)[1] * (1 - 0.4 * flip), hdx=-8, arm=0.8 * (1 - flip), arm_side=(-1) ** i)
    confetti(880, 330, t, S(9) - 0.1, 1 - flip)
    xmark(880, 380, 120, 120, seg(t, tm, tm + 0.35))
    stamp('PAID LATE', 1390, 300, t, tl - 0.1, BLUE_L, 40)

def s10(t):
    tf = wt(10, 'fifty'); td = wt(10, 'debt'); te = wt(10, 'emergency'); tn = wt(10, 'now')
    pawn(380, FLOOR, 320, 'you', 1)
    pill('+$250 / MONTH', 720, 250, t, tf - 0.2, 32, BLUE_L, glow=True)
    k, a = pop(t, S(10) + 0.2)
    debt = 1 - 0.85 * eo(seg(t, td, td + 1.2))
    with at(950, FLOOR, k):
        P.c.rectangle(870, FLOOR - 240 * debt, 160, 240 * debt)
        if not P.glow: rgba((0.2, 0.05, 0.08), a); P.c.fill_preserve()
        rgba(WHITE, a); P.c.set_line_width(3); P.c.stroke()
    text('DEBT', 950, FLOOR - 300, 26, GREY, a, 0.12)
    k, a = pop(t, te - 0.3)
    with at(1400, FLOOR, 1.7 * k): jar(1400, FLOOR - 75, 0.1 + 0.8 * eo(seg(t, te, E(10))), a)
    text('SAFETY', 1400, FLOOR - 300, 30, BLUE_L, a, 0.12, glow=True)
    for i in range(4):
        t0 = tf + 0.6 * i
        if t0 < t < t0 + 0.7:
            u = eio(seg(t, t0, t0 + 0.6)); x1 = 950 if i < 2 else 1400
            coin(lerp(500, x1, u), lerp(350, FLOOR - 220, u) - 120 * math.sin(math.pi * u), '$', 1 - seg(t, t0 + 0.5, t0 + 0.7), 28)

def s11(t):
    tc = wt(11, 'celebrate'); ta = wt(11, 'ask'); tw = wt(11, 'why')
    opening(t)
    xmark(1100, 276, 70, 55, seg(t, tc, tc + 0.4))
    for i, x in enumerate((1330, 1460, 1590)):
        pawn(x, FLOOR, 210, 'grey', pop(t, S(11) + 0.15 * i)[1] * (1 - 0.5 * seg(t, tc, tc + 0.5)), arm=0.8 * (t < tc), arm_side=(-1) ** i)
    qmark(1460, 280, 60, pop(t, ta)[1])
    stamp('WHY?', 1460, 200 + 0, t, tw - 0.1, BLUE_L, 40) if False else None
    ring(930, 400, 80, t, wt(11, 'place'))

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
