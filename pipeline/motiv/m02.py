"""m02 "Ignore anyone who judges you" (beats of @motivxmab's 482K video, our words, our own pictures).
Script: ../v2/m02/script.json. Every picture differs from his (no score cards, megaphone, brick wall, slope, deathbed)."""
import math
from engine import *
from m01 import qmark, card, paper, xmark

TAIL = 1.0
LOOP_AT = 0.5
T = {}

def init(cfg, words, timing):
    T['w'] = words; T['st'] = [x['start'] for x in timing]; T['end'] = timing[-1]['end']

def wt(li, w, n=0):
    k = 0
    for x in T['w'][li]:
        if x['w'].strip('.,?!:"').lower() == w:
            if k == n: return x['s']
            k += 1
    return T['st'][li]

def S(li): return T['st'][li]
def E(li): return T['st'][li + 1] if li + 1 < len(T['st']) else T['end'] + 1.0

# ---------- props ----------
def headphones(x, yf, h, u):
    """blue headphones over the pawn's head (u 0..1 drops them on)."""
    if u <= 0: return
    c = P.c; r = 0.19 * h; hy = yf - h + r - (1 - eo(u)) * 120; a = cl(u * 2)
    c.new_path(); c.arc(x, hy, r * 1.32, math.pi * 1.05, math.pi * 1.95)
    rgba(BLUE_L, a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for sx in (-1, 1):
        rrect(x + sx * r * 1.22 - 11, hy - 16, 22, 40, 8)
        if not P.glow: rgba(BLUE, a); c.fill_preserve()
        rgba(BLUE_L, a); c.set_line_width(2.5); c.stroke()

def spotlight(x, a=1.0):
    if P.glow or a <= 0: return
    c = P.c; g = cairo.LinearGradient(0, 150, 0, FLOOR)
    g.add_color_stop_rgba(0, *CYAN_E, 0.0); g.add_color_stop_rgba(1, *CYAN_E, 0.16 * a)
    c.move_to(x - 40, 150); c.line_to(x + 40, 150); c.line_to(x + 230, FLOOR); c.line_to(x - 230, FLOOR); c.close_path()
    c.set_source(g); c.fill()
    c.save(); c.translate(x, FLOOR); c.scale(1, 0.18); c.arc(0, 0, 230, 0, 2 * math.pi); c.restore()
    rgba(CYAN_E, 0.12 * a); c.fill()

def gauge(x, y, r, val, label, a=1.0):
    """half-circle meter, needle at val 0..1."""
    if a <= 0: return
    c = P.c; c.new_path(); c.arc(x, y, r, math.pi, 2 * math.pi); rgba(WHITE, a * 0.8); c.set_line_width(3); c.stroke()
    for i in range(11):
        ang = math.pi + i * math.pi / 10
        line([(x + math.cos(ang) * (r - 12), y + math.sin(ang) * (r - 12)), (x + math.cos(ang) * r, y + math.sin(ang) * r)], WHITE, a * 0.6, 2)
    ang = math.pi + val * math.pi
    line([(x, y), (x + math.cos(ang) * (r - 18), y + math.sin(ang) * (r - 18))], BLUE_L, a, 5, glow=True)
    text(label, x, y + 26, 20, WHITE, a, 0.12)
    text(f'{int(round(val * 100))}%', x, y - r * 0.42, 30, BLUE_L, a, 0.04, glow=True)

def chair(x, yf, s=1.0, a=1.0):
    pts = [(x - 40 * s, yf - 150 * s), (x - 40 * s, yf), ]
    line(pts, WHITE, a * 0.85, 3)
    line([(x - 40 * s, yf - 70 * s), (x + 45 * s, yf - 70 * s), (x + 45 * s, yf)], WHITE, a * 0.85, 3)

def clockface(x, y, r, ang, a=1.0):
    c = P.c; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); rgba(BLUE_L, a); c.set_line_width(4); c.stroke()
    for i in range(12):
        q = i * math.pi / 6
        line([(x + math.cos(q) * r * 0.84, y + math.sin(q) * r * 0.84), (x + math.cos(q) * r * 0.95, y + math.sin(q) * r * 0.95)], WHITE, a, 3)
    line([(x, y), (x + math.cos(ang) * r * 0.78, y + math.sin(ang) * r * 0.78)], BLUE_L, a, 5, glow=True)
    line([(x, y), (x + math.cos(ang / 12 - 1.2) * r * 0.5, y + math.sin(ang / 12 - 1.2) * r * 0.5)], WHITE, a, 6)

def dice(x, y, s, rot, a=1.0, glow=True):
    with at(x, y, 1.0, rot):
        rrect(x - s / 2, y - s / 2, s, s, s * 0.16)
        if not P.glow: rgba(BLUE, 0.85 * a); P.c.fill_preserve()
        rgba(BLUE_L, a); P.c.set_line_width(3); P.c.stroke()
        for dx, dy in ((-.25, -.25), (.25, .25), (0, 0), (.25, -.25), (-.25, .25)):
            if not P.glow:
                P.c.new_path(); P.c.arc(x + dx * s, y + dy * s, s * 0.07, 0, 2 * math.pi); rgba(WHITE, a); P.c.fill()

# ---------- scenes ----------
def s0(t):
    tj = wt(0, 'judges'); ti = wt(0, 'ignore')
    spotlight(960)
    k = 0.92 + 0.08 * eb(seg(t, 0.2, 0.45))
    with at(960, FLOOR, k): pawn(960, FLOOR, 330, 'you', 1)
    ring(960, FLOOR - 165, 190, t, 0.2)
    headphones(960, FLOOR, 330, seg(t, ti + 0.1, ti + 0.45))
    tags = ['CRINGE', 'WEIRD', 'NO WAY', 'LOL']
    for i, x in enumerate((340, 560, 1360, 1580)):
        pawn(x, FLOOR, 220, 'grey', 1)
        pill(tags[i], x, FLOOR - 262, t, tj + 0.05 + 0.07 * i, 22)

def s1(t):
    td = wt(1, 'doubts')
    spotlight(960, 0.6)
    pawn(960, FLOOR, 330, 'you', 1); headphones(960, FLOOR, 330, 1)
    for i, x in enumerate((300, 500, 1420, 1620)):
        pawn(x, FLOOR, 210, 'grey', 1)
        k, a = pop(t, td + 0.06 * i)
        with at(x, FLOOR - 270, k * (1 + 0.05 * math.sin(t * 5 + i))): qmark(x, FLOOR - 270, 46, a, WHITE)
    k, a = pop(t, S(1) + 0.05)
    with at(1190, 330, k): gauge(1190, 330, 90, 0.92 - 0.8 * eo(seg(t, td, td + 0.7)), 'THEIR ODDS ON YOU', a)

def s2(t):
    ts = wt(2, 'say'); tl = wt(2, 'life')
    cut = eo(seg(t, ts, ts + 0.35))
    # controller bar with strings (puppet)
    k, a = pop(t, S(2) + 0.05)
    yb = 230 - 10 * math.sin(t * 2.5)
    with at(960, yb, k):
        line([(800, yb), (1120, yb)], WHITE, a, 6); line([(960, yb - 40), (960, yb + 40)], WHITE, a, 6)
        for sx, ex, ey in ((810, 900, 470), (1110, 1020, 470), (960, 960, 330)):
            if cut < 1:
                fall = 160 * cut
                line([(sx, yb), (lerp(sx, ex, 0.5), lerp(yb, ey, 0.5) - 20 * cut)], (0.8, 0.8, 0.8), a * (1 - cut), 2)
                line([(lerp(sx, ex, 0.55), lerp(yb, ey, 0.55) + fall), (ex, ey + fall)], (0.8, 0.8, 0.8), a * (1 - cut), 2)
    pawn(960, FLOOR, 330, 'you', 1, arm=eb(seg(t, ts + 0.15, ts + 0.45)))
    ring(960, FLOOR - 165, 190, t, ts + 0.05)
    pill('YOUR LIFE', 960, 690, t, tl, 28, BLUE_L, glow=True)

def s3(t):
    tt = wt(3, 'truth'); tl = wt(3, 'loudest'); ts = wt(3, 'scared')
    # bleachers
    for r, (yf, h, n) in enumerate(((430, 120, 7), (535, 140, 6))):
        line([(560, yf), (1640, yf)], WHITE, 0.35, 2)
        for i in range(n):
            x = 620 + (1000 / (n - 1)) * i + (40 if r else 0)
            sh = 1 - 0.35 * eo(seg(t, ts, ts + 0.4))
            pawn(x, yf, h * sh, 'grey' if r else 'dim', 1)
            if tl <= t < ts and (i + r) % 2 == 0 and not P.glow:
                for j in range(2):
                    u = ((t - tl) * 2.2 + j / 2) % 1; c = P.c
                    rgba(WHITE, 0.7 * (1 - u)); c.set_line_width(2); c.new_path()
                    c.arc(x, yf - h * 0.85, 20 + 40 * u, math.pi * 1.2, math.pi * 1.8); c.stroke()
    # comfort zone circle closes over them at "scared"
    u = eo(seg(t, ts, ts + 0.45))
    if u > 0:
        c = P.c; c.set_dash([14, 10]); c.new_path(); c.save(); c.translate(1110, 500); c.scale(1, 0.42)
        c.arc(0, 0, 620 * (1.3 - 0.3 * u), 0, 2 * math.pi); c.restore(); rgba(WHITE, 0.8 * u); c.set_line_width(3); c.stroke(); c.set_dash([])
        text('COMFORT ZONE', 1110, 286, 24, WHITE, u, 0.15)
    pawn(330, FLOOR, 320, 'you', 1)
    pill('THE TRUTH', 330, 690, t, tt, 26, BLUE_L, glow=True)

def s4(t):
    t1 = wt(4, 'laugh'); t2 = wt(4, 'quiet'); t3 = wt(4, 'win')
    xs = (420, 960, 1500); ys = (FLOOR, FLOOR - 90, FLOOR - 180)
    line([(260, FLOOR), (690, FLOOR), (690, FLOOR - 90), (1230, FLOOR - 90), (1230, FLOOR - 180), (1700, FLOOR - 180)], WHITE, 0.9, 3)
    for i, lab in enumerate(('START', 'STRUGGLE', 'WIN')):
        text(lab, xs[i], ys[i] + 32, 22, WHITE, 0.8, 0.12)
    st = 0 if t < t2 else 1 if t < t3 else 2
    u = eio(seg(t, (t1, t2, t3)[st], (t1, t2, t3)[st] + 0.45))
    px = lerp(xs[max(0, st - 1)], xs[st], u) if st else xs[0]; py = lerp(ys[max(0, st - 1)], ys[st], u) if st else ys[0]
    pawn(px, py, 230, 'you', 1)
    for i, (lab, t0) in enumerate((('HAHA', t1), ('...', t2), ('HOW?!', t3))):
        x = 1720 - 0; y = 300 + 0
        k, a = pop(t, t0)
        if a > 0 and (i == st):
            pawn(1760, FLOOR, 200, 'grey', 1); pawn(1600, FLOOR, 180, 'grey', 1) if i < 2 else None
            pill(lab, 1690, FLOOR - 245, t, t0, 26)

def s5(t):
    tp = wt(5, 'permission'); s = S(5)
    pawn(620, FLOOR, 320, 'you', 1, hdx=6 * math.sin(t * 3))
    k, a = pop(t, s + 0.05)
    with at(1220, 400, k):
        paper(1220, 400, 300, 380, a, 0.04)
        text('PERMISSION', 1220, 260, 28, WHITE, a, 0.12)
        for i in range(3):
            c = P.c; c.rectangle(1110, 330 + i * 70, 28, 28); rgba(WHITE, a); c.set_line_width(2.5); c.stroke()
        text('SIGNED BY THEM', 1220, 545, 16, GREY, a, 0.12)
    # waiting: hourglass flipping next to YOU
    with at(840, 380, 1.0, math.pi * eio(((t - s) % 1.4) / 0.4) if (t - s) % 1.4 < 0.4 else 0):
        line([(810, 330), (870, 330), (842, 380), (870, 430), (810, 430), (838, 380)], BLUE_L, 1, 3, glow=True, close=True)
    pill('STILL WAITING', 620, 690, t, tp, 26, BLUE_L, glow=True)

def s6(t):
    tsh = wt(6, 'shrink'); tf = wt(6, 'future'); ty = wt(6, 'ten')
    sh = 1 - 0.45 * eo(seg(t, tsh, tsh + 0.4))
    for i, x in enumerate((560, 760, 1160, 1360)):
        pawn(x, FLOOR, 230, 'grey', 1 - 0.85 * eo(seg(t, ty, ty + 0.6)))
        if t > ty: pill('???', x, FLOOR - 270, t, ty + 0.1 + 0.05 * i, 20)
    pawn(960, FLOOR, 330 * sh, 'you', 1)
    # future bar: 10 glowing blocks, pieces fly to the crowd
    k, a = pop(t, tf - 0.25)
    if a > 0:
        text('YOUR FUTURE', 960, 248, 26, WHITE, a, 0.15)
        for i in range(10):
            x0 = 640 + i * 66; y0 = 285
            gone = seg(t, tf + 0.12 * i, tf + 0.12 * i + 0.45) if i >= 4 else 0
            tx = (560, 760, 1160, 1360)[i % 4]
            x = lerp(x0, tx, eio(gone)); y = lerp(y0, FLOOR - 240, eio(gone))
            c = P.c; c.rectangle(x, y, 56, 38)
            if not P.glow: rgba(BLUE, a * (1 - 0.6 * gone)); c.fill_preserve()
            rgba(BLUE_L, a * (1 - 0.7 * gone)); c.set_line_width(2); c.stroke()
    pill('+10 YEARS', 960, 690, t, ty, 28, BLUE_L, glow=True)

def s7(t):
    tc = wt(7, 'calls'); tr = wt(7, 'risks')
    pawn(700, FLOOR, 320, 'you', 1, arm=eb(seg(t, tc - 0.1, tc + 0.2)) * (1 - seg(t, tr, tr + 0.2)))
    # big button
    k, a = pop(t, S(7) + 0.05)
    press = 1 - 0.3 * math.exp(-max(0, t - tc) * 8) if t > tc else 1
    with at(930, 420, k):
        c = P.c; c.save(); c.translate(930, 420); c.scale(1, 0.38 * press + 0.1); c.new_path(); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore()
        if not P.glow: rgba(BLUE, a); c.fill_preserve()
        rgba(BLUE_L, a); c.set_line_width(3); c.stroke()
        text('DECIDE', 930, 385, 20, WHITE, a, 0.15)
    ring(930, 420, 90, t, tc + 0.05)
    # dice roll at risks
    if t > tr - 0.1:
        u = seg(t, tr - 0.1, tr + 0.7)
        x = lerp(1100, 1400, eo(u)); y = FLOOR - 70 - 160 * abs(math.sin(u * math.pi * 2.2)) * (1 - u)
        dice(x, y, 130, (1 - eo(u)) * 7)
    pill('YOUR CALL', 700, 690, t, tc, 26, BLUE_L, glow=True)

def s8(t):
    ts = wt(8, 'stupid'); tk = wt(8, 'keep')
    fall = eo(seg(t, ts, ts + 0.3)) * (1 - eio(seg(t, tk, tk + 0.4)))
    walk = seg(t, tk, E(8) + 0.2)
    x = lerp(700, 1150, walk) if t > tk else 700
    for i, gx in enumerate((300, 470, 1500, 1680)):
        pawn(gx, FLOOR, 220, 'grey', 1)
        pill('LOL' if i % 2 else 'HAHA', gx, FLOOR - 262, t, ts + 0.1 + 0.06 * i, 22)
    lift = 0.33 * 320 * math.sin(1.35 * fall)
    with at(x, FLOOR - lift, 1.0, -1.35 * fall):
        pawn(x, FLOOR - lift, 320, 'you', 1, hdy=-7 * abs(math.sin(t * 9)) * (t > tk))
    k, a = pop(t, tk + 0.1)
    if a > 0: text(f'STEP {int(1 + 9 * walk)}', x, FLOOR - 370, 26, BLUE_L, a, 0.12, glow=True)

def s9(t):
    to = wt(9, 'old'); tn = wt(9, 'never')
    # old YOU: dim cyan, bent, cane, rocking
    rock = 0.04 * math.sin(t * 2.2)
    with at(760, FLOOR, 1.0, rock):
        chair(820, FLOOR, 1.6, 0.6)
        pawn(760, FLOOR, 280, 'you', 0.55 + 0.45 * (1 - seg(t, to, to + 0.5)), hdx=18)
    line([(900, FLOOR - 170), (930, FLOOR)], WHITE, 0.8 * seg(t, to, to + 0.3), 5)
    k, a = pop(t, tn - 0.3)
    if a > 0:
        with at(1300, 380, k):
            card(1300, 380, 400, 300, a)
            text('NEVER TRIED', 1300, 265, 24, WHITE, a, 0.15)
            for i, item in enumerate(('THE BUSINESS', 'THE TRIP', 'THE IDEA')):
                yy = 330 + i * 60
                text(item, 1300, yy, 26, WHITE, a * (1 - 0.6 * seg(t, tn + 0.15 * i, tn + 0.15 * i + 0.4)), 0.08)
                xmark(1300, yy, 130, 8, seg(t, tn + 0.15 * i, tn + 0.15 * i + 0.4))
    pill('OLD', 760, 690, t, to, 26, BLUE_L, glow=True)

def s10(t):
    to = wt(10, 'one'); tt = wt(10, 'there')
    with at(560, FLOOR, 1.0, 0.04 * math.sin(t * 2.2)):
        chair(620, FLOOR, 1.6, 0.6); pawn(560, FLOOR, 280, 'you', 0.6, hdx=18)
    for i, x in enumerate((900, 1120, 1340, 1560)):
        chair(x, FLOOR, 1.4, 0.9)
        u = eo(seg(t, tt - 0.25 + 0.08 * i, tt + 0.1 + 0.08 * i))
        pawn(x - 5, FLOOR - 4, 220, 'grey', 0.8 * (1 - u), hdy=-60 * u)
    pill('0 OF THEM', 1230, 690, t, tt, 28, BLUE_L, glow=True)

def s11(t):
    tj = wt(11, 'judgement'); te = wt(11, 'excuses'); tl = wt(11, 'live'); tc = wt(11, 'clock')
    clockface(1340, 360, 170, -math.pi / 2 + (t - S(11)) * 2.4)
    run = seg(t, tl, E(11) + 0.3)
    x = lerp(560, 900, eo(run)) if t > tl else 560
    pawn(x, FLOOR, 330, 'you', 1, hdy=-8 * abs(math.sin(t * 10)) * (t > tl))
    for lab, t0, dx in (('JUDGEMENT', tj, -150), ('EXCUSES', te, 150)):
        k, a = pop(t, t0)
        u = eo(seg(t, t0 + 0.45, t0 + 0.9))
        if a > 0: pill(lab, x + dx, 300 + 260 * u, t, t0, 26, out=t0 + 0.7)
    ring(1340, 360, 190, t, tc)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
TR_A, TR_B = 0.22, 0.23

def _cam(i, t):
    if i == len(SCENES): return 1.0, (960, 470)
    s, e = S(i), E(i)
    u = seg(t, s - 0.25, e + 0.25); d = 1 if i % 2 else -1
    return 1.0 + 0.12 * u, (960 + d * 140 * (u - 0.5) - 22 * math.sin(t * 1.3 + i), 470 - 12 * math.sin(t * 0.9 + i))

def _draw(i, t, dx):
    c = P.c; z, (fx, fy) = _cam(i, t)
    c.save(); c.translate(dx, 0); c.translate(960, 470); c.scale(z, z); c.translate(-fx, -fy)
    floor()
    if i == len(SCENES): s0(0.5)
    else: SCENES[i](t)
    c.restore()

def _starts(): return [S(i) for i in range(len(SCENES))] + [T['end'] + LOOP_AT + TR_A]

def _k(t):
    k = 0
    for i, s in enumerate(_starts()):
        if t >= s - TR_A: k = i
    return k

def draw_scenes(t):
    st = _starts(); k = _k(t)
    if k > 0 and t < st[k] + TR_B:
        u = eio(seg(t, st[k] - TR_A, st[k] + TR_B)); _draw(k - 1, t, -W * u); _draw(k, t, W * (1 - u))
    else: _draw(k, t, 0)

def camera_x(t):
    st = _starts(); k = _k(t)
    u = eio(seg(t, st[k] - TR_A, st[k] + TR_B)) if k > 0 else 1
    return 400 * (k - 1 + u)
