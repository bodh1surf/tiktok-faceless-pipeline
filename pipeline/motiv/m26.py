"""m26 "The friend who never pays" (Scriptwriter script). YOU cyan; the friend grey; good friend white."""
from mkit import *

def ctable(x, a=1.0):
    """small cafe table, top at FLOOR-150."""
    line([(x - 150, FLOOR - 150), (x + 150, FLOOR - 150)], WHITE, a * 0.85, 5)
    line([(x, FLOOR - 150), (x, FLOOR)], WHITE, a * 0.6, 4)
    line([(x - 60, FLOOR), (x + 60, FLOOR)], WHITE, a * 0.6, 4)

def coin(x, y, label='$', a=1.0, r=34):
    if a <= 0.01: return
    c = P.c; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
    if not P.glow: rgba(BLUE, 0.9 * a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
    text(label, x, y, 0.75 * r if len(label) > 1 else r, WHITE, a, 0)

def car(x, y, a=1.0):
    line([(x - 120, y + 30), (x - 120, y - 10), (x - 70, y - 10), (x - 40, y - 55), (x + 50, y - 55), (x + 80, y - 10), (x + 120, y - 10), (x + 120, y + 30)],
         WHITE, a, 4, close=True, fill=((0.08, 0.09, 0.10), 1.0))
    for dx in (-65, 65):
        P.c.new_path(); P.c.arc(x + dx, y + 32, 22, 0, 2 * math.pi); rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
    text('TAXI', x, y + 8, 24, BLUE_L, a, 0.1)

def ticket(x, y, a=1.0):
    line([(x - 110, y - 55), (x + 110, y - 55), (x + 110, y + 55), (x - 110, y + 55)], WHITE, a, 4, close=True, fill=((0.08, 0.09, 0.10), 1.0))
    line([(x + 50, y - 55), (x + 50, y + 55)], GREY, a, 2)
    text('CONCERT', x - 28, y, 24, WHITE, a, 0.08)
    star(x + 80, y, 18, a)

def crossed_wallet(x, y, t, t0, s=0.9):
    k, a = pop(t, t0)
    if a <= 0: return
    with at(x, y, k): wallet(x, y, s, a)
    xmark(x, y, 60, 45, seg(t, t0 + 0.1, t0 + 0.5))

def fly(t, t0, x0, y0, x1, y1, d=0.6, label='$'):
    """coin flies x0,y0 -> x1,y1 on an arc and fades on arrival."""
    if t < t0 or t > t0 + d + 0.2: return
    u = eio(seg(t, t0, t0 + d))
    coin(lerp(x0, x1, u), lerp(y0, y1, u) - 140 * math.sin(math.pi * u), label, 1 - seg(t, t0 + d, t0 + d + 0.2))

def cafe(t, bill_u=1.0, a_f=1.0, fx=1140):
    pawn(560, FLOOR, 340, 'you', 1)
    ctable(850)
    pawn(fx, FLOOR, 320, 'grey', a_f, hdx=-10)
    bx = lerp(980, 740, eo(bill_u))
    with at(bx, FLOOR - 250, 0.75): bill(bx, FLOOR - 250, 1)

def s0(t):
    cafe(t, seg(t, 0.0, 0.4))
    crossed_wallet(1360, 330, t, -0.3)
    qmark(740, 300, 60, pop(t, 1.0)[1])
    ring(740, FLOOR - 250, 120, t, 1.2)

def s1(t):
    tw = wt(1, 'wallet'); te = wt(1, 'every', 1)
    pawn(420, FLOOR, 330, 'you', 1)
    ctable(660)
    pawn(900, FLOOR, 320, 'grey', 1, hdx=-8, arm=0.35 + 0.25 * math.sin(t * 10), arm_side=-1)
    crossed_wallet(1100, 330, t, tw - 0.25)
    for i, x in enumerate((1300, 1490, 1680)):
        t0 = S(1) + 0.1 + 0.45 * i if i < 2 else te - 0.2
        k, a = pop(t, t0)
        with at(x, 420, 0.75 * k): bill(x, 420, a)
        xmark(x, 420, 40, 40, seg(t, t0 + 0.2, t0 + 0.5))

def s2(t):
    tl = wt(2, 'laugh'); tt = wt(2, 'twenty'); tf = wt(2, 'friend')
    lau = seg(t, tl - 0.1, tl + 1.2) < 1 and t > tl - 0.1
    pawn(500, FLOOR - (10 * abs(math.sin(t * 14)) if lau else 0), 340, 'you', 1, hdy=-6 if lau else 0)
    k, a = pop(t, tl - 0.1); a *= 1 - seg(t, tt - 0.3, tt)
    pill('HA HA', 500, 230, t, tl - 0.1, 30, WHITE, out=tt - 0.3)
    pawn(1150, FLOOR, 320, 'grey', 1, hdx=-10)
    if t < tt - 0.1: coin(690, 380, '$20', pop(t, S(2))[1], 44)
    fly(t, tt - 0.1, 690, 380, 980, 430, 0.7, '$20')
    if t > tt + 0.6: coin(980, 430, '$20', 1, 44)
    pill('FRIEND', 1150, 250, t, tf - 0.1, 30, BLUE_L, glow=True)

def s3(t):
    tx = wt(3, 'taxi'); tc = wt(3, 'concert'); tr = wt(3, 'rent')
    pawn(380, FLOOR, 330, 'you', 1)
    k, a = pop(t, tx - 0.25)
    with at(780, FLOOR - 60, k): car(780, FLOOR - 60, a)
    k, a = pop(t, tc - 0.25)
    with at(1110, 360, k): ticket(1110, 360, a)
    k, a = pop(t, tr - 0.25)
    with at(1560, FLOOR, k): house(1560, a, 0.6)
    if a > 0: text('RENT', 1560, FLOOR - 40, 30, BLUE_L, a, 0.1)
    for t0, x1, y1 in ((tx, 780, FLOOR - 150), (tc, 1110, 280), (tr, 1560, FLOOR - 400)):
        fly(t, t0 - 0.1, 470, 330, x1, y1, 0.55)

def s4(t):
    tn = wt(4, 'next'); ta = wt(4, 'always')
    pawn(480, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(4) - 0.2)
    with at(720, 360, 0.7 * k): bill(720, 360, a)
    pawn(1100, FLOOR, 320, 'grey', 1, hdx=-10, arm=0.4, arm_side=-1)
    for i, (x, y, t0) in enumerate(((1100, 225, ta - 0.1), (1420, 330, tn - 0.2), (1560, 470, tn + 0.3))):
        kk, aa = pop(t, t0)
        bubble(x, y, 'NEXT TIME', aa * (1 - 0.4 * (i < 2) * seg(t, t0 + 0.6, t0 + 0.9)), kk, grey=i < 2)

def s5(t):
    tn = wt(5, 'never'); tf = wt(5, 'five'); to = wt(5, 'once')
    pawn(450, FLOOR, 330, 'you', 1)
    pawn(860, FLOOR, 320, 'grey', 1, hdx=-10)
    bubble(860, 250, 'NEXT TIME', 0.5, 1, grey=True)
    n = 1 + int(4 * seg(t, S(5) + 0.2, tf + 0.2))
    calendar(1350, 330, f'YEAR {n}', 1, 0.08 * math.sin(t * 12) * (t < tf + 0.2))
    pill('PAID BACK: $0', 1350, 520, t, to - 0.1, 30, BLUE_L, glow=True)
    xmark(860, 250, 120, 40, seg(t, tn, tn + 0.4))

def s6(t):
    th = wt(6, 'help'); ts = wt(6, 'suddenly'); tb = wt(6, 'busy')
    reach = eo(seg(t, th - 0.2, th + 0.3))
    pawn(620, FLOOR, 340, 'you', 1, arm=reach * 0.8, arm_side=1)
    pill('HELP?', 620, 230, t, th - 0.1, 30, WHITE)
    u = eio(seg(t, ts, ts + 0.8))
    fx = lerp(1000, 1250, u)
    pawn(fx, FLOOR - 6 * abs(math.sin(t * 7)) * (0 < u < 1), 320, 'grey', 1, hdx=-10 + 22 * seg(t, ts - 0.2, ts))
    k, a = pop(t, tb - 0.25)
    with at(1530, 360, k):
        phone(1530, 360, 130, 220, a); text('BUSY', 1530, 360, 32, BLUE_L, a, 0.1, glow=True)

def s7(t):
    tm = wt(7, 'money'); tn = wt(7, 'nothing')
    pawn(480, FLOOR, 330, 'you', 1)
    pawn(1440, FLOOR, 320, 'grey', 1, hdx=-10)
    fade = 1 - seg(t, tn, tn + 0.6)
    k, a = pop(t, S(7) - 0.2)
    with at(960, FLOOR, 1.5 * k * (0.6 + 0.4 * fade)): coin_stack(960, FLOOR, 6, a * fade)
    pill('$20', 960, 380, t, tm - 0.2, 34, BLUE_L, glow=True, out=tn + 0.4)
    stamp('NOTHING', 960, 260, t, tn - 0.05, WHITE, 36)

def s8(t):
    tw = wt(8, 'worth'); tt = wt(8, 'thinks')
    pawn(560, FLOOR, 340, 'you', 1)
    pawn(1350, FLOOR, 320, 'grey', 1, hdx=-12)
    snap = seg(t, tw + 0.1, tw + 0.6)
    k, a = pop(t, S(8) - 0.2)
    tx, ty = 800 + 40 * snap, 400 + 260 * snap ** 2
    if snap < 0.05: line([(620, 420), (tx - 50, ty - 30)], WHITE, a, 2)
    with at(tx, ty, 1, 1.4 * snap): tag(tx, ty, '$1', a * (1 - seg(snap, 0.8, 1)), k)
    qmark(1350, 250, 60, pop(t, tt - 0.1)[1])
    pill('YOUR WORTH', 1000, 250, t, tw, 34, BLUE_L, glow=True)

def moneybag(x, y, s=1.0, a=1.0):
    c = P.c; r = 70 * s
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
    if not P.glow: rgba((0.10, 0.12, 0.14), a); c.fill_preserve()
    rgba(WHITE, a); c.set_line_width(4); c.stroke()
    line([(x - 0.35 * r, y - 0.95 * r), (x - 0.5 * r, y - 1.45 * r), (x + 0.5 * r, y - 1.45 * r), (x + 0.35 * r, y - 0.95 * r)], WHITE, a, 4, close=True, fill=((0.10, 0.12, 0.14), 1.0))
    line([(x - 0.4 * r, y - 0.95 * r), (x + 0.4 * r, y - 0.95 * r)], BLUE_L, a, 4, glow=True)
    text('$', x, y + 4, 70 * s, BLUE_L, a, 0, glow=True)

def s9(t):
    tk = wt(9, 'take'); tk2 = wt(9, 'take', 1); tb = wt(9, 'big')
    pawn(380, FLOOR, 320, 'you', 1)
    ctable(820, 0.8)
    # small: a $20 note on the table; he grabs it on "take" and pockets it
    g = seg(t, tk - 0.1, tk + 0.35); gone = seg(t, tk + 0.5, tk + 0.8)
    a0 = pop(t, S(9) - 0.3)[1]
    cx, cy = lerp(820, 1020, eo(g)), lerp(FLOOR - 190, FLOOR - 130, eo(g))
    coin(cx, cy, '$20', a0 * (1 - gone), 40)
    text('SMALL', 820, FLOOR - 270, 30, WHITE, a0 * (1 - gone), 0.1)
    # big: a money bag lands on the right on the 2nd "take"; he grabs it on "big" and walks off with it
    k, a = pop(t, wt(9, 'things') - 0.05)
    u = eio(seg(t, tb + 0.3, tb + 1.4)); gx = lerp(1080, 1400, u)
    grab = seg(t, tb - 0.05, tb + 0.25)
    pawn(gx, FLOOR - 6 * abs(math.sin(t * 7)) * (0 < u < 1), 300, 'grey', 1, hdx=-12 + 24 * grab,
         arm=max(0.7 * g * (1 - gone), 0.8 * grab), arm_side=-1 if grab < 0.5 else 1)
    bx, by = lerp(1400, gx + 190, grab), lerp(FLOOR - 100, FLOOR - 150, grab)
    with at(bx, by, 1.3 * k): moneybag(bx, by, 1.0, a)
    text('BIG', bx, by - 190, 44, BLUE_L, a, 0.1, glow=True)

def s10(t):
    tr = wt(10, 'reach'); tf = wt(10, 'first')
    pawn(420, FLOOR, 330, 'you', 1)
    ctable(760)
    lit = seg(t, tr - 0.1, tr + 0.3)
    for x in (1050, 1490):
        pawn(x, FLOOR, 290, 'grey', 0.8, hdx=-8)
    pawn(1270, FLOOR, 310, 'white' if lit > 0.5 else 'grey', 1, hdx=-10, arm=lit * 0.9, arm_side=-1)
    bu = eio(seg(t, tr, tr + 0.6))
    bx, by = lerp(760, 1150, bu), lerp(FLOOR - 250, 240, bu)
    with at(bx, by, 0.6): bill(bx, by, 1)
    pill('FIRST', 1420, 250, t, tf - 0.1, 32, BLUE_L, glow=True)

def s11(t):
    tw = wt(11, 'watch'); ts = wt(11, 'showing')
    spotlight(1140, seg(t, tw - 0.2, tw + 0.4))
    cafe(t, 1.0)
    crossed_wallet(1360, 330, t, S(11) - 0.3)
    ring(1140, FLOOR - 170, 200, t, ts)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
