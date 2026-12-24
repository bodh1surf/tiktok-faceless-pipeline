"""m01 "The kid who asked why" scenes (one picture per line). Script: ../v2/m01/script.json."""
import math
from engine import *

TAIL = 1.0          # seconds after the last word: hold, then slide back to the opening classroom (loop)
LOOP_AT = 0.5       # outro slide starts this long after the voice ends
T = {}

def init(cfg, words, timing):
    T['w'] = words; T['tm'] = timing
    T['st'] = [x['start'] for x in timing]
    T['end'] = timing[-1]['end']

def wt(li, w, n=0):
    """absolute start time of the nth spoken word == w in line li (falls back to line start)."""
    k = 0
    for x in T['w'][li]:
        if x['w'].strip('.,?!:"').lower() == w:
            if k == n: return x['s']   # words.json times are absolute
            k += 1
    return T['st'][li]

def S(li): return T['st'][li]
def E(li): return T['st'][li + 1] if li + 1 < len(T['st']) else T['end'] + 1.0

def desk(x, yf, h, a=1.0):
    line([(x - 0.42 * h, yf - 0.30 * h), (x + 0.42 * h, yf - 0.30 * h)], (0.55, 0.55, 0.55), a * 0.8, 3)
    line([(x - 0.36 * h, yf - 0.30 * h), (x - 0.36 * h, yf)], (0.55, 0.55, 0.55), a * 0.6, 2)
    line([(x + 0.36 * h, yf - 0.30 * h), (x + 0.36 * h, yf)], (0.55, 0.55, 0.55), a * 0.6, 2)

def qmark(x, y, size, a=1.0, col=BLUE_L):
    text('?', x, y, size, col, a, 0, glow=True)

def coin_stack(x, yb, n, a=1.0):
    c = P.c
    for i in range(n):
        y = yb - i * 16 - 14
        c.save(); c.translate(x, y); c.scale(1, 0.32); c.new_path(); c.arc(0, 0, 46, 0, 2 * math.pi); c.restore()
        if not P.glow: rgba(BLUE, 0.95 * a); c.fill_preserve()
        rgba(BLUE_L, a); c.set_line_width(2.5); c.stroke()

def star(x, y, r, a=1.0, k=1.0):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5; rr = r * k * (1 if i % 2 == 0 else 0.45)
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    line(pts, BLUE_L, a, 3, glow=True, close=True, fill=(BLUE, 1.0))

def card(x, y, w, h, a=1.0, fill=0.12):
    if a <= 0.01: return
    note_box(x, y, w, h); c = P.c; rrect(x - w / 2, y - h / 2, w, h, 16)
    if not P.glow: rgba(BLUE, fill * a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()

def door(x, w=130, h=260, a=1.0, openu=0.0):
    """blue door standing on the floor; openu 0..1 swings it open with light spilling out."""
    if a <= 0.01: return
    c = P.c; x0, y0 = x - w / 2, FLOOR - h
    if openu > 0:   # light inside the frame and on the floor
        g = openu
        c.rectangle(x0, y0, w, h); rgba(CYAN_E, (0.55 if not P.glow else 0.35) * g * a); c.fill()
        line([(x0, FLOOR), (x0 + w, FLOOR), (x0 + w + 160, FLOOR + 70), (x0 - 160, FLOOR + 70)], CYAN_E, 0.0, 1, close=True, fill=(CYAN_E, 0.35 * g))
    pw = w * (1 - 0.82 * eo(openu))
    c.rectangle(x0, y0, pw, h)
    if not P.glow: rgba(BLUE, 0.22 * a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
    c.rectangle(x0, y0, w, h); rgba(BLUE_L, a * 0.9); c.set_line_width(3); c.stroke()
    if openu < 0.5 and not P.glow:
        c.arc(x0 + pw - 18, y0 + h * 0.55, 5, 0, 2 * math.pi); rgba(BLUE_L, a); c.fill()

# ---------- scenes (absolute time t) ----------
def s0(t):
    a = 0.35 + 0.65 * eo(t / 0.4)
    tw = wt(0, 'why'); tr = wt(0, 'richest')
    dimb = 1 - 0.75 * eo(seg(t, tr - 0.1, tr + 0.2))
    # (back row dropped: at this zoom it ran into the caption)
    for i in range(6):
        x = 960 + 280 * (i - 2.5); pawn(x, 515, 116, 'grey', a * dimb); desk(x, 515, 116, a * 0.8 * dimb)
    for i in range(5):
        x = 960 + 280 * (i - 2)
        if i == 2:
            k = 0.92 + 0.08 * eb(seg(t, 0.2, 0.45))
            with at(x, FLOOR, k):
                pawn(x, FLOOR, 160, 'you', 1, arm=eb(seg(t, tw, tw + 0.28)))
            ring(x, FLOOR - 80, 115, t, 0.2); ring(x, FLOOR - 80, 115, t, tw + 0.05)
        else:
            pawn(x, FLOOR, 160, 'grey', a)
        desk(x, FLOOR, 160, a)
    pill('WHY?', 1075, 452, t, tw + 0.05, 22, glow=True, col=BLUE_L, out=tr - 0.15)
    k, al = pop(t, tr)
    if al > 0:
        with at(960, 432, k * 0.62):   # sits above YOU's head, opaque so no kid shows through
            rrect(810, 380, 300, 104, 16); rgba((0, 0, 0), al)
            if not P.glow: P.c.fill()
            card(960, 432, 300, 104, al, 0.3)
            text('NET WORTH', 960, 405, 15, WHITE, al * 0.8, 0.15)
            v = int(1_000_000 * eo(seg(t, tr + 0.05, tr + 1.1)))
            text(f'${v:,}', 960, 447, 36, BLUE_L, al, 0.04, glow=True)

def s0_cam(t):
    tr = wt(0, 'richest'); u = eio(seg(t, 0.0, tr + 0.5))
    return lerp(1.75, 1.92, u), (960 - 14 * math.sin(t * 1.1), lerp(548, 535, u) - 6 * math.sin(t * 0.8))

def s1(t):
    s = S(1); tb = wt(1, 'because')
    pawn(640, FLOOR, 300, 'you', 1, hdx=-8 * eo(seg(t, tb, tb + 0.2)))
    pill('WHY?', 640, 690, t, -9, glow=True, col=BLUE_L)
    k, a = pop(t, s + 0.05)
    with at(1320, FLOOR, k):
        pawn(1320, FLOOR, 380, 'white', a)
        line([(1250, 470), (1165, 402)], (0.9, 0.9, 0.88), a, 30)      # arm
        line([(1170, 388), (1170, 416), (1060, 446), (1060, 358)], WHITE, a, 3, close=True, fill=(WHITE, 1.0))  # megaphone
    pill('TEACHER', 1320, 690, t, s + 0.05)
    if t > tb:
        for j in range(3):
            u = ((t - tb) / 0.55 + j / 3) % 1
            r = 40 + 170 * u; c = P.c
            if not P.glow:
                rgba(WHITE, (1 - u) * 0.9); c.set_line_width(3); c.new_path(); c.arc(1060, 402, r, math.pi * 0.8, math.pi * 1.2); c.stroke()

def s2(t):
    s = S(2); tr = wt(2, 'rolled'); tags = ['UGH', 'AGAIN?', 'SIGH', 'STOP', 'NOT AGAIN', 'WHY?!']
    xs = [960 - 820, 960 - 560, 960 - 300, 960 + 300, 960 + 560, 960 + 820]
    for i, x in enumerate(xs):
        sgn = 1 if x < 960 else -1; u = eo(seg(t, tr + i * 0.04, tr + i * 0.04 + 0.25))
        pawn(x, FLOOR, 210, 'grey', 1, hdx=sgn * 14 * u)
        pill(tags[i], x, FLOOR - 255, t, tr + 0.05 + i * 0.06, 22)
    pawn(960, FLOOR, 300, 'you', 1)
    pill('ANNOYING', 960, 690, t, wt(2, 'eyes'), glow=True, col=BLUE_L)

def s3(t):
    ts = wt(3, 'stopped'); tl = wt(3, 'loud'); tn = wt(3, 'never')
    pawn(900, FLOOR, 330, 'you', 1)
    sh = 1 - eo(seg(t, ts, ts + 0.4))
    if sh > 0.01:
        with at(990, 360, sh):
            rrect(1000, 200, 170, 120, 26); rgba((0, 0, 0), 0.9 * sh)
            if not P.glow: P.c.fill_preserve()
            rgba(WHITE, sh); P.c.set_line_width(3); P.c.stroke()
            line([(1020, 318), (985, 362), (1050, 318)], WHITE, sh, 3)
            text('?', 1085, 260, 70, WHITE, sh, 0)
    pill('QUIET', 900, 690, t, tl)
    k, a = pop(t, tn, 0.3)
    if a > 0:
        c = P.c
        for (x, y, r) in ((990, 330, 9), (1025, 292, 14)):
            c.new_path(); c.arc(x, y, r * k, 0, 2 * math.pi); rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
        with at(1110, 215, k * (1 + 0.04 * math.sin((t - tn) * 6))):
            for (dx, dy, r) in ((-40, 10, 38), (0, -14, 46), (44, 6, 40), (0, 26, 40)):
                c.new_path(); c.arc(1110 + dx, 215 + dy, r, 0, 2 * math.pi)
                if not P.glow: rgba((0, 0, 0), a); c.fill_preserve()
                rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
            for (dx, dy, r) in ((-40, 10, 36.5), (0, -14, 44.5), (44, 6, 38.5), (0, 26, 38.5)):
                c.new_path(); c.arc(1110 + dx, 215 + dy, r, 0, 2 * math.pi); rgba((0, 0, 0), a if not P.glow else 0); c.fill()
            qmark(1112, 222, 66, a)
    ring(900, FLOOR - 165, 190, t, tn + 0.05)

def gate(x, label, t, t0):
    k, a = pop(t, t0)
    if a <= 0: return
    c = P.c; w, h = 200, 280; top = FLOOR - h
    with at(x, FLOOR, k):
        c.new_path(); c.move_to(x - w / 2, FLOOR); c.line_to(x - w / 2, top + w / 2)
        c.arc(x, top + w / 2, w / 2, math.pi, 2 * math.pi); c.line_to(x + w / 2, FLOOR)
        rgba(WHITE, a * 0.9); c.set_line_width(3); c.stroke()
        text(label, x, top - 32, 26, WHITE, a, 0.08)

def s4(t):
    s = S(4)
    pill('+10 YEARS', 960, 225, t, s + 0.03, 36, BLUE_L, glow=True)
    gate(560, 'JOB', t, wt(4, 'class')); gate(960, 'WAIT FOR A RAISE', t, wt(4, 'doing')); gate(1360, 'PAY FULL PRICE', t, wt(4, 'exactly'))
    for i in range(8):
        x = (150 * (t - s) + 270 * i) % 2160 - 120
        pawn(x, FLOOR, 180, 'grey', 1, hdy=-4 * abs(math.sin((t - s) * 5 + i)))
    if not P.glow:   # moving conveyor ticks
        for i in range(40):
            x = (150 * (t - s) + 48 * i) % 1920
            line([(x, FLOOR + 8), (x + 18, FLOOR + 8)], WHITE, 0.25 * min(1, x / 300, (1920 - x) / 300), 2)

def bar(x, h, a=1.0, w=90):
    if h < 1: return
    c = P.c; c.rectangle(x - w / 2, FLOOR - h, w, h)
    if not P.glow: rgba(BLUE, 0.85 * a); c.fill_preserve()
    rgba(BLUE_L, a); c.set_line_width(2.5); c.stroke()

def s5(t):
    s = S(5); tm = wt(5, 'more'); tt = wt(5, 'than'); tw = wt(5, 'why')
    k, a = pop(t, s + 0.05)
    with at(1150, FLOOR, k): pawn(1150, FLOOR, 400, 'white', a)
    pill('BOSS', 1150, 690, t, s + 0.05)
    pawn(600, FLOOR, 300, 'you', 1); pill('YOU', 600, 690, t, s + 0.05, glow=True, col=BLUE_L)
    bar(1400, 410 * eo(seg(t, tm, tm + 0.6)))
    bar(790, 70 * eo(seg(t, tt, tt + 0.4)))
    k, a = pop(t, tw)
    with at(600, 280, k * (1 + 0.05 * math.sin(t * 6))): qmark(600, 280, 72, a)
    ring(600, FLOOR - 150, 170, t, tw + 0.05)

def xmark(x, y, w, h, u):
    if u <= 0: return
    line([(x - w, y - h), (x - w + 2 * w * eo(seg(u, 0, 0.5)), y - h + 2 * h * eo(seg(u, 0, 0.5)))], BLUE_L, 1, 7, glow=True)
    if u > 0.5: line([(x + w, y - h), (x + w - 2 * w * eo(seg(u, 0.5, 1)), y - h + 2 * h * eo(seg(u, 0.5, 1)))], BLUE_L, 1, 7, glow=True)

def s6(t):
    tsm = wt(6, 'smarter'); tlu = wt(6, 'luckier'); tno = wt(6, 'no'); tcl = wt(6, 'close')
    pawn(960, FLOOR, 320, 'you', 1)
    pill('SMARTER', 540, 420, t, tsm, 34); pill('LUCKIER', 1380, 420, t, tlu, 34)
    xmark(540, 420, 150, 50, seg(t, tno, tno + 0.3)); xmark(1380, 420, 150, 50, seg(t, tcl - 0.15, tcl + 0.15))
    ring(960, FLOOR - 160, 180, t, tcl + 0.1)

def s7(t):
    s = S(7); ttr = wt(7, 'trains')
    k, a = pop(t, s + 0.05, 0.3)
    with at(1080, FLOOR, k):
        line([(760, FLOOR), (760, 400), (1400, 400), (1400, FLOOR)], WHITE, a, 3)
        line([(730, 400), (1080, 285), (1430, 400)], WHITE, a, 3, close=True)
        for x in (820, 900, 1260, 1340): line([(x, 420), (x, FLOOR)], WHITE, a * 0.7, 3)
        text('SCHOOL', 1080, 360, 26, WHITE, a, 0.2)
        u = eo(seg(t, ttr, ttr + 0.35)); c = P.c
        c.rectangle(1020, 500, 120, 140); rgba(WHITE, a); c.set_line_width(3); c.stroke()
        if u > 0:
            c.rectangle(1020, 500, 120 * u, 140)
            if not P.glow: rgba(BLUE, 0.9); c.fill_preserve()
            rgba(BLUE_L, 1); c.stroke()
    pawn(480, FLOOR, 290, 'you', 1)
    pill('SCHOOL', 1080, 690, t, ttr)

def paper(x, y, w, h, a=1.0, rot=0.0):
    with at(x, y, 1.0, rot):
        c = P.c; c.rectangle(x - w / 2, y - h / 2, w, h)
        if not P.glow: rgba((0.05, 0.05, 0.05), a); c.fill_preserve()
        rgba(WHITE, a); c.set_line_width(3 if w > 100 else 2); c.stroke()
        for i in range(5):
            yy = y - h / 2 + h * (0.22 + 0.14 * i); line([(x - w * 0.36, yy), (x + w * (0.36 if i % 2 else 0.2), yy)], GREY, a, 2)

def s8(t):
    s = S(8); tst = wt(8, 'star'); tsp = wt(8, 'stop'); tco = wt(8, 'copying')
    pawn(470, FLOOR, 300, 'you', 1, arm=1.0)
    paper(690, 360, 260, 330, 1, -0.06)
    k, a = pop(t, tst, 0.3)
    if a > 0: star(795, 225, 60, a, k)
    for i, x in enumerate((1120, 1310, 1500, 1690)):
        k, a = pop(t, tsp + 0.07 * i)
        with at(x, FLOOR, k): pawn(x, FLOOR, 200, 'grey', a)
        if t > tco + 0.08 * i:
            u = eo(seg(t, tco + 0.08 * i, tco + 0.08 * i + 0.3))
            x0, y0, x1, y1 = 820, 400, x + 40, FLOOR - 160
            line([(x0, y0), (lerp(x0, x1, u), lerp(y0, y1, u))], BLUE_L, 1, 3, glow=True)
            if u > 0.95: paper(x + 62, FLOOR - 120, 46, 60, 1, 0.12)
    pill('COPYING', 1400, 690, t, tco + 0.2)

def s9(t):
    tp = wt(9, 'pays'); tq = wt(9, 'questions'); tc = wt(9, 'copying')
    for x in (280, 460, 640, 820):
        pawn(x, FLOOR, 200, 'grey', 1); paper(x + 62, FLOOR - 120, 46, 60, 1, 0.12)
    pill('COPYING', 550, 690, t, tc)
    pawn(1450, FLOOR, 330, 'you', 1)
    if t > tp:
        u = eio(seg(t, tp, max(tq, tp + 0.6)))
        x = lerp(-120, 1650, u); y = lerp(300, FLOOR, u) - 260 * math.sin(math.pi * u) * 0.6
        coin_stack(x, y if u < 1 else FLOOR, 5)
    pill('QUESTIONS', 1450, 690, t, tq, glow=True, col=BLUE_L)
    ring(1450, FLOOR - 165, 190, t, tq + 0.1)

def hourglass(x, y, a):
    line([(x - 48, y - 70), (x + 48, y - 70)], WHITE, a, 4); line([(x - 48, y + 70), (x + 48, y + 70)], WHITE, a, 4)
    line([(x - 38, y - 64), (x + 38, y - 64), (x + 4, y), (x + 38, y + 64), (x - 38, y + 64), (x - 4, y)], BLUE_L, a, 3, glow=True, close=True)
    line([(x - 22, y + 60), (x + 22, y + 60), (x, y + 30)], BLUE_L, a, 2, close=True, fill=(BLUE, 1))

def tag(x, y, a):
    with at(x, y, 1.0, -0.6):
        line([(x - 70, y - 40), (x + 40, y - 40), (x + 80, y), (x + 40, y + 40), (x - 70, y + 40)], BLUE_L, a, 3, glow=True, close=True, fill=(BLUE, 0.5))
        c = P.c; c.new_path(); c.arc(x + 38, y, 10, 0, 2 * math.pi); rgba(WHITE, a); c.set_line_width(3); c.stroke()

def s10(t):
    ts = [wt(10, 'why', 0), wt(10, 'why', 1), wt(10, "who's")]
    labels = ['TIME', 'PRICE', "WHO'S PAID"]
    for i, x in enumerate((560, 960, 1360)):
        k, a = pop(t, ts[i])
        if a <= 0: continue
        latest = i == 2 or t < ts[i + 1]
        a *= 1.0 if latest else 0.5
        with at(x, 425, k * (1.04 if latest else 1.0), 0.05 * math.sin(t * 2.2 + i) if latest else 0):
            card(x, 425, 290, 340, a)
            if i == 0:
                with at(x, 395, 1.0, math.pi * eio(((t - ts[0]) % 1.6) / 0.5) if (t - ts[0]) % 1.6 < 0.5 else 0): hourglass(x, 395, a)
            elif i == 1: tag(x, 395, a)
            else: text('$', x, 395, 120, BLUE_L, a, 0, glow=True)
            text(labels[i], x, 545, 30, WHITE, a, 0.1)
            qmark(x + 115, 285, 30, a)

def s11(t):
    s = S(11); tm = wt(11, 'most'); tp = wt(11, 'past'); topn = wt(11, 'straight')
    xs = (380, 700, 1300, 1620)
    for i, x in enumerate(xs):
        k, a = pop(t, s + 0.03 + 0.08 * i)
        with at(x, FLOOR, k): door(x, a=a, openu=eo(seg(t, topn, topn + 0.35)) if i == 2 else 0)
    for j in range(4):   # the crowd walks straight past every door (behind YOU), same scale as YOU
        x = 250 + 700 * (t - tm) - 340 * j
        if t > tm - 0.5 and -200 < x < 2150: pawn(x, FLOOR, 290, 'grey', 1, hdy=-7 * abs(math.sin((t - tm) * 8 + j)))
    u = eo(seg(t, s, s + 0.9))
    yx = lerp(-150, 1110, u); bob = -6 * abs(math.sin(t * 9)) * (1 - seg(t, s + 0.75, s + 0.9))
    pawn(yx, FLOOR, 300, 'you', 1, hdy=bob)
    ring(1110, FLOOR - 150, 170, t, topn)

def s12(t):
    tw = wt(12, 'why'); td = wt(12, "don't"); tsp = wt(12, 'now')
    pawn(960, FLOOR, 460, 'you', 1, arm=eb(seg(t, tw, tw + 0.28)) * (1 - seg(t, td, td + 0.3)))
    ring(960, FLOOR - 230, 260, t, td, 0.8)
    pill('KEEP ASKING', 960, 690, t, tsp, 26, BLUE_L, glow=True)

def s13(t):
    tsc = wt(13, 'school'); tli = wt(13, 'life'); tq = wt(13, 'question')
    line([(960, 260), (960, FLOOR)], WHITE, 0.25, 2)
    k, a = pop(t, tsc)
    with at(560, FLOOR, k):
        pawn(560, FLOOR, 270, 'grey', a); star(560, 300, 40, a)
    pill('ANSWER', 560, 690, t, tsc)
    k, a = pop(t, tli)
    with at(1360, FLOOR, k):
        door(1480, a=a, openu=a); pawn(1330, FLOOR, 300, 'you', a)
    pill('QUESTION', 1360, 690, t, tli, glow=True, col=BLUE_L)
    ring(1330, FLOOR - 150, 170, t, tq)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
TR_A, TR_B = 0.22, 0.23     # slide: starts 0.22 s before the line, ends 0.23 s after

def _cam(i, t):
    if i == 0: return s0_cam(t)
    if i == len(SCENES):    # outro: opening classroom state
        return s0_cam(0.5)
    s, e = S(i), E(i)
    u = seg(t, s - 0.25, e + 0.25); d = 1 if i % 2 else -1
    z = 1.0 + (0.16 if i == 12 else 0.12) * u
    return z, (960 + d * 140 * (u - 0.5) - 22 * math.sin(t * 1.3 + i), 470 - 12 * math.sin(t * 0.9 + i))

def _draw(i, t, dx):
    c = P.c; z, (fx, fy) = _cam(i, t)
    c.save(); c.translate(dx, 0); c.translate(960, 470); c.scale(z, z); c.translate(-fx, -fy)
    floor()
    if i == len(SCENES): s0(0.5)
    else: SCENES[i](t)
    c.restore()

def _starts():
    return [S(i) for i in range(len(SCENES))] + [T['end'] + LOOP_AT + TR_A]

def draw_scenes(t):
    st = _starts(); k = 0
    for i, s in enumerate(st):
        if t >= s - TR_A: k = i
    if k > 0 and t < st[k] + TR_B:
        u = eio(seg(t, st[k] - TR_A, st[k] + TR_B))
        _draw(k - 1, t, -W * u); _draw(k, t, W * (1 - u))
    else:
        _draw(k, t, 0)

def camera_x(t):
    st = _starts(); k = 0
    for i, s in enumerate(st):
        if t >= s - TR_A: k = i
    u = eio(seg(t, st[k] - TR_A, st[k] + TR_B)) if k > 0 else 1
    return 400 * (k - 1 + u)
