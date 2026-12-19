"""m32 "The kid who saved his first paycheck" (money explainer). YOU cyan kid; friends grey."""
from mkit import *
TAIL = 0.9
from m26 import coin
from m28 import calc

def paycheck(x, y, a=1.0, glow=0.0):
    if a <= 0.01: return
    line([(x - 140, y - 65), (x + 140, y - 65), (x + 140, y + 65), (x - 140, y + 65)], CYAN_E if glow > 0.5 else WHITE, a, 4 + 2 * glow, close=True,
         fill=((0.05, 0.07, 0.09), 1.0))
    text('PAYCHECK', x - 50, y - 38, 18, GREY, a, 0.15)
    text('$500', x, y + 8, 50, BLUE_L, a, 0.04, glow=True)
    line([(x - 110, y + 45), (x + 30, y + 45)], GREY, a, 2)

def bigshoe(x, y, a=1.0, worn=0.0, s=1.6):
    with at(x, y, s): shoe(x, y, a * (1 - 0.6 * worn))
    if worn > 0:
        for i in range(3): line([(x - 40 + 30 * i, y - 10), (x - 30 + 30 * i, y + 15)], GREY, a * worn, 3)

def pricetag(x, y, label, a=1.0, crossed=0.0):
    line([(x - 70, y - 35), (x + 45, y - 35), (x + 75, y), (x + 45, y + 35), (x - 70, y + 35)], WHITE, a, 3, close=True, fill=((0.06, 0.07, 0.08), 1.0))
    text(label, x - 10, y, 24, WHITE, a, 0.05)
    xmark(x, y, 60, 30, crossed)

def controller(x, y, a=1.0):
    line([(x - 70, y - 30), (x + 70, y - 30), (x + 90, y + 30), (x + 50, y + 40), (x + 25, y + 15), (x - 25, y + 15), (x - 50, y + 40), (x - 90, y + 30)], WHITE, a, 4, close=True, fill=((0.08, 0.09, 0.10), 1.0))
    line([(x - 50, y), (x - 30, y)], WHITE, a, 4); line([(x - 40, y - 10), (x - 40, y + 10)], WHITE, a, 4)
    for dx in (30, 50):
        P.c.new_path(); P.c.arc(x + dx, y - 2, 6, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.fill()

def burger(x, y, a=1.0):
    P.c.new_path(); P.c.arc(x, y - 5, 50, math.pi, 2 * math.pi); P.c.close_path(); rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
    line([(x - 55, y + 8), (x + 55, y + 8)], BLUE_L, a, 6)
    line([(x - 50, y + 22), (x + 50, y + 22), (x + 45, y + 40), (x - 45, y + 40)], WHITE, a, 4, close=True)

def chart(x0, y0, w, h, u, a=1.0, wobble=True, cut=1.0):
    """value of $500 at 7% for 50 years; u = how far along the line is drawn (0..1)."""
    line([(x0, y0), (x0 + w, y0)], GREY, a, 2); line([(x0, y0), (x0, y0 - h)], GREY, a, 2)
    pts = []
    n = int(100 * u * cut)
    for i in range(n + 1):
        f = i / 100; v = 1.07 ** (50 * f) / 1.07 ** 50
        wob = 0.015 * math.sin(i * 1.3) * wobble
        pts.append((x0 + w * f, y0 - h * max(0, v + wob)))
    if len(pts) > 1: line(pts, CYAN_E, a, 5, glow=True)

def opening(t):
    pawn(520, FLOOR, 330, 'you', 1, arm=0.5, arm_side=1)
    paycheck(860, 330, 1, seg(t, 0.2, 0.4))
    pawn(1300, FLOOR, 300, 'grey', 1, hdx=-8)
    bigshoe(1500, 470, 1)
    pricetag(1530, 330, 'NEW', 1, 0)

def s0(t):
    opening(t)
    ring(860, 330, 90, t, 1.2)

def s1(t):
    ts = wt(1, 'sixteen'); tj = wt(1, 'job'); tst = wt(1, 'stacking'); tp = wt(1, 'paycheck'); tf = wt(1, 'five')
    pawn(460, FLOOR, 300, 'you', 1, arm=0.6 * (tst < t < tp) * (0.5 + 0.5 * math.sin(t * 6)), arm_side=1)
    pill('AGE 16', 460, 270, t, ts - 0.2, 30, BLUE_L, glow=True)
    pill('FIRST JOB', 1300, 240, t, S(1) + 0.4, 26, WHITE, out=tst - 0.2)
    k, a = pop(t, S(1) + 0.2)   # shelves
    if a > 0:
        for r in range(3):
            line([(700, FLOOR - 100 - 100 * r), (1000, FLOOR - 100 - 100 * r)], WHITE, a, 4)
            for c in range(4):
                on = c + 4 * r < int(12 * seg(t, tst, tp))
                P.c.rectangle(720 + 70 * c, FLOOR - 160 - 100 * r, 50, 58); rgba(BLUE_L if on else GREY, a); P.c.set_line_width(2); P.c.stroke()
        line([(700, FLOOR), (700, FLOOR - 320)], WHITE, a, 4); line([(1000, FLOOR), (1000, FLOOR - 320)], WHITE, a, 4)
    pill('AFTER SCHOOL', 1300, 240, t, wt(1, 'school') - 0.2, 26, WHITE)
    k, a = pop(t, tp - 0.2)
    with at(1400, 380, 1.1 * k): paycheck(1400, 380, a, seg(t, tf, tf + 0.3))

def s2(t):
    tsh = wt(2, 'shoes'); tg = wt(2, 'game'); tf = wt(2, 'food')
    pawn(380, FLOOR, 300, 'you', 1)
    with at(380, 220, 0.6): paycheck(380, 200 + 20, 1, 0.3)
    for i, (x, t0, fn) in enumerate(((800, tsh, lambda x, y, a: bigshoe(x, y, a, 0, 1.2)), (1150, tg, controller), (1500, tf, burger))):
        pawn(x, FLOOR, 240, 'grey', pop(t, S(2) - 0.25 + 0.1 * i)[1], hdx=-8, arm=0.5 * (t > t0), arm_side=1)
        k, a = pop(t, t0 - 0.25)
        with at(x + 20, 300, k): fn(x + 20, 300, a)


def s3(t):
    tf = wt(3, 'fine'); te = wt(3, 'earned')
    pawn(380, FLOOR, 300, 'you', 1)
    for i, x in enumerate((900, 1150, 1400)):
        pawn(x, FLOOR - 10 * abs(math.sin(t * 6 + i)), 250, 'grey', 1, hdx=-8)
    pill("THAT'S FINE", 1150, 250, t, tf - 0.25, 30, BLUE_L, glow=True)
    pill('THEY EARNED IT', 1150, 340, t, te - 0.2, 26, WHITE)

def s4(t):
    tp = wt(4, 'put'); ti = wt(4, 'index'); tn = wt(4, 'never'); tfo = wt(4, 'forgot')
    walk = eio(seg(t, tfo - 0.2, tfo + 0.8))
    px = lerp(480, 300, walk)
    pawn(px, FLOOR - 6 * abs(math.sin(t * 7)) * (0 < walk < 1), 300, 'you', 1, arm=0.6 * seg(t, tp - 0.2, tp + 0.2) * (1 - seg(t, ti, ti + 0.3)), arm_side=1, hdx=-10 * walk)
    d = eio(seg(t, tp, ti))
    with at(lerp(680, 1000, d), lerp(320, 420, d), 0.7 * (1 - 0.4 * d)):
        paycheck(lerp(680, 1000, d), lerp(320, 420, d), 1 - seg(t, ti - 0.1, ti + 0.1), 0.6)
    with at(1000, FLOOR, 1.8): jar(1000, FLOOR - 75, 0.25 * seg(t, ti - 0.2, ti + 0.3), 1)
    text('INDEX FUND', 1000, FLOOR - 310, 28, BLUE_L, pop(t, ti - 0.2)[1], 0.12, glow=True)
    pill('+$0 MORE', 1450, 330, t, tn - 0.1, 28, GREY)
    if t > tfo: text('Z', 1150 + 10 * math.sin(t * 2), FLOOR - 320, 34, GREY, seg(t, tfo, tfo + 0.4), 0)

def s5(t):
    ts = wt(5, 'seven'); tu = wt(5, 'up'); td = wt(5, 'down')
    pawn(330, FLOOR, 290, 'you', 1)
    with at(560, FLOOR, 1.2): jar(560, FLOOR - 75, 0.3, 1)
    u = seg(t, S(5), E(5))
    chart(780, FLOOR - 40, 860, 380, 0.25 + 0.15 * u, 1)
    pill('~7% A YEAR (AVERAGE)', 1210, 230, t, ts - 0.2, 26, WHITE)
    pill('UP', 1100, 380, t, tu - 0.15, 26, BLUE_L, glow=True, out=td - 0.1)
    pill('DOWN', 1100, 450, t, td - 0.15, 26, GREY)

def s6(t):
    tth = wt(6, 'thirty'); td = wt(6, 'double'); ti = wt(6, 'impressed')
    pawn(330, FLOOR, 300, 'you', 1)
    with at(600, FLOOR, 1.6): jar(600, FLOOR - 75, 0.35, 1)
    calendar(600, 230 + 20, 'AGE 30', pop(t, tth - 0.2)[1])
    k, a = pop(t, wt(6, 'thirteen') - 0.2)
    with at(1000, 380, k): counter(1000, 380, '~$1,300', 'AT 30', a)
    for i, x in enumerate((1350, 1500, 1650)):
        pawn(x, FLOOR, 230, 'grey', 1, hdx=-10, arm=0.4 * seg(t, ti - 0.3, ti), arm_side=(-1) ** i)
    pill('MEH', 1500, 330, t, ti - 0.2, 28, GREY)

def s7(t):
    tst = wt(7, 'straight'); tl = wt(7, 'line'); ts = wt(7, 'snowballs'); t46 = wt(7, 'forty'); t56 = wt(7, 'fifty')
    pawn(260, FLOOR, 270, 'you', 1)
    x0, y0, w, h = 460, FLOOR - 30, 1150, 230
    line([(x0, y0), (x0 + w, y0)], GREY, 1, 2)
    # straight-line idea, struck
    tm = wt(7, 'money'); sa = pop(t, tm - 0.1)[1] * (1 - seg(t, ts + 0.3, ts + 0.8))
    if sa > 0:
        P.c.set_dash([22, 14]); line([(x0, y0), (x0 + w * eo(seg(t, tm - 0.1, tl)), y0 - h * 0.5 * eo(seg(t, tm - 0.1, tl)))], WHITE, sa, 5); P.c.set_dash([])
        xmark(x0 + w * 0.5, y0 - h * 0.25, 90, 70, seg(t, tl + 0.1, tl + 0.45))
    # thick snowball curve
    u = eio(seg(t, ts - 0.1, E(7) - 0.3))
    pts = []
    for k in range(int(120 * max(u, 0.02)) + 1):
        f = k / 120; v = (1.07 ** (50 * f) - 1) / (1.07 ** 50 - 1)
        pts.append((x0 + w * f, y0 - h * v))
    if t > ts - 0.1 and len(pts) > 1: line(pts, CYAN_E, 1, 6, glow=True)
    if t > ts - 0.1:
        bx, by = pts[-1]; r = 30 + 60 * u
        by -= r * 0.9
        P.c.new_path(); P.c.arc(bx, by, r, 0, 2 * math.pi)
        if not P.glow: rgba(BLUE, 0.85); P.c.fill_preserve()
        rgba(CYAN_E, 1); P.c.set_line_width(4); P.c.stroke()
        with at(bx, by, 1, t * 3): text('$', bx, by, r * 1.1, WHITE, 1, 0, glow=True)
    pill('SNOWBALL', 640, 360, t, ts - 0.1, 30, BLUE_L, glow=True)
    k, a = pop(t, t46 - 0.2)
    with at(1000, 330, 0.8 * k): counter(1000, 330, '~$3,800', 'AT 46', a)
    k, a = pop(t, t56 - 0.2)
    with at(1280, 260 + 20, 0.8 * k): counter(1280, 280, '~$7,500', 'AT 56', a)

def s8(t):
    t66 = wt(8, 'sixty'); tf = wt(8, 'fifteen')
    pawn(330, FLOOR, 290, 'you', 1)
    chart(560, FLOOR - 40, 900, 380, 1.0, 1)
    k, a = pop(t, t66 - 0.2)
    with at(1150, 300, k): counter(1150, 300, '~$15,000', 'AT 66', a)
    ring(1150, 300, 80, t, tf + 0.3)
    text('FROM ONE $500 PAYCHECK', 1150, 410, 24, BLUE_L, pop(t, wt(8, 'paycheck') - 0.2)[1], 0.1)

def s9(t):
    tw = wt(9, 'wore'); tp = wt(9, 'paycheck'); tsw = wt(9, 'working')
    pawn(330, FLOOR, 290, 'you', 1)
    pawn(780, FLOOR, 250, 'grey', 0.8, hdx=8)
    bigshoe(1000, FLOOR - 50, 1, seg(t, tw - 0.1, tw + 0.5), 1.4)
    k, a = pop(t, tp - 0.3)
    with at(1450, FLOOR, 1.8 * k): jar(1450, FLOOR - 75, 0.95, a)
    text('STILL WORKING', 1450, FLOOR - 310, 28, BLUE_L, pop(t, tsw - 0.3)[1], 0.12, glow=True)
    stamp('WORN OUT', 1000, 330, t, tw + 0.05, GREY, 34)

def s10(t):
    tf = wt(10, 'first'); tp = wt(10, 'powerful'); tt = wt(10, 'time')
    pawn(380, FLOOR, 300, 'you', 1, arm=0.6, arm_side=1)
    gl = 1 + 0.08 * math.sin(t * 5)
    k, a = pop(t, S(10) - 0.2)
    with at(800, 330, 2.6 * k * gl): coin(800, 330, '$1', a, 40)
    ring(800, 330, 110, t, tp)
    text('FIRST MONEY', 800, 500, 28, WHITE, pop(t, tf)[1], 0.12)
    k2, a2 = pop(t, S(10) + 1.0)
    with at(1350, 380, k2): clockface(1350, 380, 130, t * 3, a2)
    pill('MOST TIME', 1350, 560, t, tt - 0.2, 30, BLUE_L, glow=True)

def s11(t):
    ts = wt(11, 'save'); tst = wt(11, 'start'); tw = wt(11, 'win')
    opening(t)
    pricetag(1530, 330, 'NEW', 1, seg(t, ts, ts + 0.4))
    pill('START WITH THIS ONE', 860, 210 + 20, t, tst - 0.2, 26, BLUE_L, glow=True)
    ring(860, 330, 90, t, tw)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
