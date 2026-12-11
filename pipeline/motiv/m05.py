"""m05 "The student who fails the most" (beats of @motivxmab's 325K video, our words, our own pictures).
Script: ../v2/m05/script.json. YOU = glowing cyan, everyone else grey/white."""
import math
from engine import *
from m01 import qmark, coin_stack, star, xmark, card, desk, paper, door
from m03 import bulb, building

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
def test(x, y, grade, a=1.0, rot=0.0, k=1.0, s=1.0):
    """test paper with a big glowing grade letter."""
    if a <= 0.01: return
    with at(x, y, k, rot):
        paper(x, y, 150 * s, 190 * s, a)
        text(grade, x + 30 * s, y - 40 * s, 70 * s, BLUE_L, a, 0, glow=True)

def warn(x, y, r, a=1.0):
    pts = [(x, y - r), (x + r * 0.95, y + r * 0.7), (x - r * 0.95, y + r * 0.7)]
    line(pts, BLUE_L, a, 6, glow=True, close=True, fill=(BLUE, 0.35))
    text('!', x, y + r * 0.15, r * 0.95, WHITE, a, 0)

def cycle(x, y, r, t, labels, lit, a=1.0):
    """three nodes on a ring with a dot running round; lit = how many labels are on."""
    c = P.c; c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); rgba(WHITE, 0.5 * a); c.set_line_width(3); c.stroke()
    for i, lb in enumerate(labels):
        q = -math.pi / 2 + i * 2 * math.pi / 3; px, py = x + math.cos(q) * r, y + math.sin(q) * r
        on = lit > i
        pill(lb, px, py, 9, -9, 30, BLUE_L if on else GREY, glow=on)
    q = -math.pi / 2 + t * 2.6
    if lit > 0:
        c.new_path(); c.arc(x + math.cos(q) * r, y + math.sin(q) * r, 10, 0, 2 * math.pi); rgba(CYAN_E, a); c.fill()

def cliff(x0, x1, a=1.0):
    """floor with a gap between x0 and x1."""
    line([(200, FLOOR), (x0, FLOOR), (x0, FLOOR + 140)], WHITE, a * 0.9, 3)
    line([(x1, FLOOR + 140), (x1, FLOOR), (1720, FLOOR)], WHITE, a * 0.9, 3)

# ---------- scenes ----------
def s0(t):
    tf = wt(0, 'fails'); tr = wt(0, 'richest')
    for i, x in enumerate((470, 1450)):
        desk(x, FLOOR, 300); pawn(x, FLOOR, 240, 'grey', 1)
        star(x, FLOOR - 290, 26, 0.9)
    desk(900, FLOOR, 360)
    pawn(900, FLOOR, 350, 'you', 1)
    ring(900, FLOOR - 175, 200, t, 0.15)
    k, a = pop(t, tf - 0.1)
    test(1110, 330, 'F', a, 0.12, k)
    n = int(1 + 9 * eo(seg(t, tr - 0.1, tr + 0.6)))
    if t > tr - 0.1:
        coin_stack(1170, FLOOR, n, seg(t, tr - 0.1, tr + 0.1))

def s1(t):
    tf = wt(1, 'failure'); s = S(1)
    k, a = pop(t, s + 0.05, 0.3)
    with at(1120, FLOOR, k):
        line([(820, FLOOR), (820, 410), (1420, 410), (1420, FLOOR)], WHITE, a, 3)
        line([(790, 410), (1120, 290), (1450, 410)], WHITE, a, 3, close=True)
        for x in (880, 960, 1280, 1360): line([(x, 430), (x, FLOOR)], WHITE, a * 0.7, 3)
        text('SCHOOL', 1120, 370, 30, WHITE, a, 0.2)
        door(1120, 110, 170, a)
    pawn(560, FLOOR, 320, 'you', 1)
    pill('FAILURE = BAD', 1120, 690, t, tf, 34, BLUE_L, glow=True)

def s2(t):
    tr = wt(2, 'red'); td = wt(2, 'dangerous'); s = S(2)
    k, a = pop(t, s + 0.05)
    with at(1150, 380, k):
        paper(1150, 380, 300, 380, a)
        for i in range(3):
            xmark(1260, 270 + i * 90, 26, 26, seg(t, tr + 0.15 * i, tr + 0.15 * i + 0.25))
    shrink = eo(seg(t, td, td + 0.4))
    pawn(620, FLOOR, 330 - 60 * shrink, 'you', 1, hdx=-10 * shrink)
    k2, a2 = pop(t, td - 0.05)
    with at(620, 240 + 50 * shrink, k2): warn(620, 210 + 60 * shrink, 60, a2)

def s3(t):
    te = wt(3, 'enough'); ts = wt(3, 'strange'); s = S(3)
    n = int(1 + 11 * eo(seg(t, s, ts)))
    for i in range(n):
        test(1150 + 10 * math.sin(i * 2.3), FLOOR - 70 - i * 22, 'F' if i == n - 1 else '', 1, 0.08 * math.sin(i * 1.7), 1, 0.7)
    text(f'x{n}', 1350, 250, 44, BLUE_L, seg(t, te, te + 0.2), 0.04, glow=True)
    pawn(640, FLOOR, 330, 'you', 1)
    k, a = pop(t, ts)
    with at(860, 330, k): qmark(860, 330, 120, a)
    ring(640, FLOOR - 165, 190, t, ts)

def s4(t):
    te = wt(4, 'end'); s = S(4)
    k, a = pop(t, s + 0.05)
    brk = eo(seg(t, te + 0.05, te + 0.4))
    for j, dx in enumerate((-1, 1)):
        with at(1180, 380, k, 0.25 * dx * brk):
            c = P.c; x0 = 1180 + dx * (60 * brk) - (180 if dx < 0 else 0)
            c.rectangle(x0, 260, 180, 260)
            if not P.glow: rgba((0.06, 0.06, 0.06), a * (1 - 0.6 * brk)); c.fill_preserve()
            rgba(WHITE, a * (1 - 0.6 * brk)); c.set_line_width(3); c.stroke()
            text('THE' if dx < 0 else 'END', x0 + 90, 390, 60, WHITE, a * (1 - 0.6 * brk), 0.08)
    wx = lerp(620, 1180, eio(seg(t, te - 0.1, E(4))))
    pawn(wx, FLOOR, 330, 'you', 1, hdy=-6 * abs(math.sin(t * 9)) * (0.02 < seg(t, te - 0.1, E(4)) < 0.98))

def s5(t):
    tw = wt(5, 'wrong'); tl = wt(5, 'learn'); ta = wt(5, 'again')
    lit = (t > tw - 0.05) + (t > tl - 0.05) + (t > ta - 0.05)
    cycle(1180, 430, 160, t, ('WRONG', 'LEARN', 'AGAIN'), lit)
    pawn(560, FLOOR, 330, 'you', 1)
    ring(1180, 430, 200, t, ta)

def s6(t):
    tr = wt(6, 'risks'); ts = wt(6, 'scared'); s = S(6)
    cliff(980, 1220)
    for i, x in enumerate((640, 780, 900)):
        pawn(x, FLOOR, 240, 'grey', 1, hdx=5 * math.sin(t * 30) * (t > ts))
    j = seg(t, tr - 0.1, tr + 0.6)
    jx = lerp(820, 1420, eio(j)); jy = FLOOR - 220 * math.sin(math.pi * j)
    pawn(jx, jy, 300, 'you', 1)
    pill('RISK', 1100, 300, t, tr, 34, BLUE_L, glow=True)

def s7(t):
    tm = wt(7, 'marks'); s = S(7)
    k, a = pop(t, s + 0.05)
    test(1150, 360, 'C', a, -0.06, k, 1.5)
    pill('-10 MARKS', 1150, 560, t, tm, 34)
    desk(620, FLOOR, 330); pawn(620, FLOOR, 330, 'you', 1, hdx=-8 * eo(seg(t, tm, tm + 0.3)))

def s8(t):
    tb = wt(8, 'business'); tm = wt(8, 'money'); s = S(8)
    path = [(560, FLOOR - 10), (760, FLOOR - 130), (980, FLOOR - 40), (1180, FLOOR - 170), (1420, FLOOR - 60)]
    u = seg(t, s + 0.1, tm + 0.1)
    n = 1 + u * 4; kk = int(n); fr = n - kk
    pts = path[:kk + 1]
    if kk < 4: pts = pts + [(lerp(path[kk][0], path[kk + 1][0], fr), lerp(path[kk][1], path[kk + 1][1], fr))]
    for i in range(len(pts) - 1):
        line([pts[i], pts[i + 1]], BLUE_L, 0.9, 4, glow=True)
    for i, p in enumerate(path[1:4]):
        if u * 4 > i + 1: xmark(p[0], p[1] - 40, 22, 22, seg(t, s + 0.1 + (tm - s) * (i + 1) / 4, s + 0.3 + (tm - s) * (i + 1) / 4))
    k, a = pop(t, tm)
    if a > 0: coin_stack(1480, FLOOR, int(1 + 8 * eo(seg(t, tm, tm + 0.5))), a)
    pawn(480, FLOOR, 300, 'you', 1)
    ring(1480, FLOOR - 120, 170, t, tm + 0.1)
    pill('BUSINESS', 960, 260, t, tb, 34)

def s9(t):
    tf = wt(9, 'failed'); tw = wt(9, 'work'); s = S(9)
    k, a = pop(t, s + 0.05)
    flick = 1.0 if t < tf + 0.1 else (0.5 + 0.5 * math.sin(t * 40)) * (1 - seg(t, tf + 0.1, tf + 0.6))
    with at(1150, 380, k * 1.6): bulb(1150, 360, 54, a, flick, t)
    xmark(1150, 390, 110, 110, seg(t, tw - 0.15, tw + 0.2))
    pawn(620, FLOOR, 330, 'you', 1)

def s10(t):
    td = wt(10, 'decision'); tc = wt(10, 'change'); s = S(10)
    fx, fy = 900, FLOOR
    line([(380, fy), (fx, fy)], WHITE, 0.8, 4)
    line([(fx, fy), (1500, fy - 230)], GREY if t > tc else WHITE, 0.8, 4)
    line([(fx, fy), (1500, fy + 0)], BLUE_L if t > tc else GREY, 0.9, 5, glow=t > tc)
    xmark(1300, fy - 230, 30, 30, seg(t, td, td + 0.3))
    u = seg(t, s, td); v = seg(t, tc, E(10) + 0.2)
    if t < tc:
        px = lerp(560, 1100, eio(u)); py = fy - (230 * (px - fx) / 600 if px > fx else 0)
        px = lerp(px, 780, eio(seg(t, td + 0.2, tc)))
        py = fy - (230 * (px - fx) / 600 if px > fx else 0)
    else:
        px = lerp(780, 1300, eio(v)); py = fy
    pawn(px, py, 280, 'you', 1)
    ring(1500, fy - 120, 160, t, tc)

def s11(t):
    th = wt(11, 'hundred'); ts = wt(11, 'scare'); s = S(11)
    n = int(100 * eo(seg(t, s, th + 0.4)))
    k, a = pop(t, s + 0.05)
    with at(1220, 300, k):
        text(f'{n}', 1220, 290, 120, BLUE_L, a, 0.02, glow=True); text('FAILS', 1220, 390, 34, WHITE, a, 0.2)
    calm = eo(seg(t, ts, ts + 0.4))
    pawn(640, FLOOR, 330 + 30 * calm, 'you', 1)
    ring(640, FLOOR - 180, 210, t, ts)

def s12(t):
    tf = wt(12, 'fail'); tt = wt(12, 'try'); s = S(12)
    line([(1080, FLOOR - 220), (1080, FLOOR)], WHITE, 0.6, 3)
    text('START', 1080, FLOOR - 245, 28, WHITE, 0.8, 0.15)
    for i, x in enumerate((640, 800, 960)):
        pawn(x, FLOOR, 250, 'grey', 1, hdx=4 * math.sin(t * 35 + i) * (t > tt))
        star(x, FLOOR - 290, 24, seg(t, s + 0.1 * i, s + 0.2 + 0.1 * i))
    wx = lerp(1180, 1560, eo(seg(t, tf, E(12))))
    pawn(wx, FLOOR, 300, 'you', 1, hdy=-6 * abs(math.sin(t * 9)))
    pill('TOO SCARED', 800, 260, t, tt - 0.1, 30)

def s13(t):
    ta = wt(13, 'answers'); tat = wt(13, 'attempts'); s = S(13)
    k, a = pop(t, s + 0.05)
    with at(600, 330, k): test(600, 330, 'A+', a, -0.05, 1, 1.0)
    pawn(600, FLOOR, 200, 'grey', a * 0.8)
    pill('ANSWERS', 600, 690, t, ta - 0.1, 30)
    # right: stairs of failed tests up to coins
    for i in range(4):
        sx = 1100 + i * 110; sy = FLOOR - i * 60
        line([(sx, sy), (sx, sy - 60), (sx + 110, sy - 60)], WHITE, seg(t, ta + 0.1 * i, ta + 0.1 * i + 0.2), 3)
    up = eio(seg(t, tat - 0.2, tat + 0.6))
    i = up * 3.5
    pawn(1150 + i * 110, FLOOR - 60 * int(i + 0.5) , 230, 'you', 1)
    coin_stack(1600, FLOOR - 240, int(1 + 5 * eo(seg(t, tat, tat + 0.5))), seg(t, tat - 0.2, tat))
    pill('ATTEMPTS', 1350, 690, t, tat - 0.05, 30, BLUE_L, glow=True)
    ring(1350, FLOOR - 200, 140, t, tat)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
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
