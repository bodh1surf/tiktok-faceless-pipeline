"""m16 "The guy who always texted first" (our script; hook beat from @motivxmab 32.2K "Stop begging to be loved").
YOU = the one who always reached out (glowing cyan); the others grey. Sent bubbles = a blue chain he keeps throwing."""
import math
from engine import *
from m01 import card, xmark, star
from m04 import bubble, phone
from m08 import dumbbell

TAIL = 1.0
LOOP_AT = 0.5
T = {}

def init(cfg, words, timing):
    T['w'] = words; T['st'] = [x['start'] for x in timing]; T['end'] = timing[-1]['end']

def wt(li, w, n=0):
    k = 0
    for x in T['w'][li]:
        if x['w'].strip('.,?!:"\'').lower() == w:
            if k == n: return x['s']
            k += 1
    return T['st'][li]

def S(li): return T['st'][li]
def E(li): return T['st'][li + 1] if li + 1 < len(T['st']) else T['end'] + 1.0

def sent(x, y, a=1.0, k=1.0, w=90):
    """a small blue 'sent message' bubble."""
    if a <= 0.01: return
    with at(x, y, k):
        rrect(x - w / 2, y - 24, w, 48, 16)
        if not P.glow: rgba(BLUE, 0.85 * a); P.c.fill_preserve()
        rgba(BLUE_L, a); P.c.set_line_width(2.5); P.c.stroke()
        for i in range(3):
            P.c.new_path(); P.c.arc(x - 20 + 20 * i, y, 5, 0, 2 * math.pi); rgba(WHITE, a); P.c.fill()

def stream(x0, x1, y, t, a=1.0, n=4, speed=0.6):
    """sent bubbles flying from YOU toward the others."""
    for i in range(n):
        u = (t * speed + i / n) % 1
        sent(lerp(x0, x1, u), y - 40 * math.sin(math.pi * u), a * min(1, 4 * (1 - u)) * min(1, 6 * u), 1.5)

def you_phone(x, h=330, t=0.0, a=1.0, up=1.0):
    pawn(x, FLOOR, h, 'you', a, arm=0.45 * up, arm_side=1)
    if up > 0.05: phone(x + 0.44 * h, FLOOR - 0.80 * h, 70, 120, a * up)

def turned(xs, t, a=1.0, away=1.0, h=240):
    for i, x in enumerate(xs):
        pawn(x, FLOOR, h, 'grey', a, hdx=14 * away + 2 * math.sin(t * 2 + i))

def calendar(x, y, label, a=1.0, s=1.0):
    if a <= 0.01: return
    with at(x, y, s):
        c = P.c; c.rectangle(x - 110, y - 80, 220, 160)
        if not P.glow: rgba((0.08, 0.08, 0.09), a); c.fill_preserve()
        rgba(WHITE, a); c.set_line_width(3); c.stroke()
        c.rectangle(x - 110, y - 80, 220, 40); rgba(BLUE, 0.8 * a); c.fill()
        for dx in (-60, 60): line([(x + dx, y - 95), (x + dx, y - 65)], WHITE, a, 5)
        text(label, x, y + 20, 36, WHITE, a, 0.08)

def cake(x, y, a=1.0):
    line([(x - 70, y + 50), (x - 70, y - 10), (x + 70, y - 10), (x + 70, y + 50)], WHITE, a, 3, close=True, fill=((0.12, 0.12, 0.14), 1.0))
    line([(x - 70, y + 15), (x + 70, y + 15)], BLUE_L, a, 3)
    for dx in (-35, 0, 35):
        line([(dx + x, y - 10), (dx + x, y - 45)], WHITE, a, 4)
        P.c.new_path(); P.c.arc(dx + x, y - 55, 7, 0, 2 * math.pi); rgba(CYAN_E, a); P.c.fill()

def glass(x, y, a=1.0):
    line([(x - 40, y - 60), (x + 40, y - 60), (x + 28, y + 50), (x - 28, y + 50)], WHITE, a, 3, close=True, fill=((0.10, 0.12, 0.14), 1.0))
    text('$', x, y + 5, 46, BLUE_L, a, 0, glow=True)

def laptop(x, y, a=1.0):
    line([(x - 70, y - 50), (x + 70, y - 50), (x + 70, y + 30), (x - 70, y + 30)], WHITE, a, 3, close=True, fill=((0.06, 0.08, 0.10), 1.0))
    line([(x - 95, y + 45), (x + 95, y + 45)], WHITE, a, 5)
    line([(x - 45, y), (x - 10, y - 25), (x + 15, y - 5), (x + 45, y - 35)], CYAN_E, a, 4, glow=True)

def target(x, y, a=1.0):
    for r in (55, 36, 16):
        P.c.new_path(); P.c.arc(x, y, r, 0, 2 * math.pi); rgba(BLUE_L if r != 36 else WHITE, a); P.c.set_line_width(4); P.c.stroke()
    line([(x + 70, y - 50), (x + 4, y - 4)], CYAN_E, a, 4, glow=True)

def bolt(x, y, s, a=1.0):
    pts = [(x + 10 * s, y - 60 * s), (x - 25 * s, y + 5 * s), (x, y + 5 * s), (x - 12 * s, y + 60 * s), (x + 28 * s, y - 10 * s), (x + 2 * s, y - 10 * s)]
    line(pts, CYAN_E, a, 4, glow=True, close=True, fill=(CYAN_E, 0.6))

def opening(t):
    you_phone(560, 340, t)
    turned((1300, 1500, 1700), t)
    stream(760, 1220, 400, t)

def s0(t):
    opening(t)
    ring(560, FLOOR - 170, 200, t, 0.05)
    k, a = pop(t, 0.4)
    with at(1000, 330, 1.5 * k): sent(1000, 330, a, 1, 120)
    k2, a2 = pop(t, 1.2)
    with at(1500, 300, 1.3 * k2): bubble(1500, 300, 'SEEN', a2, 1, grey=True)

def s1(t):
    tf = wt(1, 'first'); tb = wt(1, 'back')
    pawn(460, FLOOR, 320, 'you', 1)
    # big phone with only his own bubbles stacked
    c = P.c; x, y, w, h = 1050, 440, 280, 400
    rrect(x - w / 2, y - h / 2, w, h, 36)
    if not P.glow: rgba((0.03, 0.03, 0.04), 1); c.fill_preserve()
    rgba(WHITE, 1); c.set_line_width(4); c.stroke()
    n = int(seg(t, S(1), tb) * 6) + 1
    for i in range(min(n, 6)):
        k, a = pop(t, S(1) + i * (tb - S(1)) / 6)
        sent(x + 40, y + 150 - i * 56, a, k, 130)
    if t > tb - 0.1:
        text('NO REPLY', x, y - 150, 30, GREY, seg(t, tb - 0.1, tb + 0.2), 0.1)

def s2(t):
    th = wt(2, 'hangout'); tr = wt(2, 'round'); tb = wt(2, 'birthday')
    pawn(460, FLOOR, 320, 'you', 1)
    turned((1450, 1650), t, 0.8, 0.0, 220)
    for i, (tt, f) in enumerate(((th, lambda a: calendar(800, 420, 'SAT 8PM', a)), (tr, lambda a: glass(1050, 420, a)), (tb, lambda a: cake(1290, 440, a)))):
        k, a = pop(t, tt - 0.2)
        with at([800, 1050, 1270][i], 420, 1.3 * k): f(a)

def s3(t):
    ts = wt(3, 'reaching'); tsi = wt(3, 'silence')
    up = 1 - eo(seg(t, ts - 0.2, ts + 0.3))
    you_phone(560, 330, t, 1, up)
    if up < 0.95: phone(720, FLOOR - 12, 80, 20, 1 - up)   # phone face down on the floor
    turned((1300, 1500, 1700), t, 1.0, 1.0)
    if t < tsi: stream(760, 1220, 400, t, up)
    ring(1000, 380, 260, t, tsi)

def s4(t):
    tm = wt(4, 'message'); tw = wt(4, 'weeks')
    pawn(460, FLOOR, 320, 'you', 0.9)
    d = int(21 * eo(seg(t, S(4) + 0.2, tw + 0.2)))
    k, a = pop(t, S(4) + 0.05)
    with at(1000, 330, k): calendar(1000, 330, f'DAY {max(d, 1)}', a, 1.4)
    k2, a2 = pop(t, tm - 0.1)
    with at(1450, 330, k2):
        card(1450, 330, 240, 110, a2); text('INBOX 0', 1450, 330, 40, WHITE, a2, 0.08)

def s5(t):
    th = wt(5, 'hurt'); tr = wt(5, 'really')
    pawn(560, FLOOR, 330, 'you', 1, hdy=6 * seg(t, th, th + 0.3) * (1 - seg(t, tr - 0.4, tr)))
    for i, x in enumerate((1050, 1300, 1550)):
        if i == 0:
            pawn(x - 250 * eo(seg(t, tr - 0.2, tr + 0.4)), FLOOR, 250, 'white', 1)
        else:
            pawn(x, FLOOR, 240, 'grey', 1 - eo(seg(t, tr - 0.4 + 0.15 * i, tr + 0.15 * i)))

def s6(t):
    te = wt(6, 'energy')
    you_phone(560, 330, t, 1, 1 - seg(t, te + 0.2, te + 0.5))
    u = eio(seg(t, te - 0.1, te + 0.6))
    bx, by = lerp(720, 900, u), lerp(360, 380, u) - 60 * math.sin(math.pi * u) + 8 * math.sin(t * 4)
    k, a = pop(t, te - 0.2)
    with at(bx, by, 1.6 * k): bolt(bx, by, 1.3, a)
    for i in range(3):
        q = (t * 0.8 + i / 3) % 1
        P.c.new_path(); P.c.arc(bx, by, 60 + 90 * q, 0, 2 * math.pi); rgba(CYAN_E, (1 - q) * 0.6 * a); P.c.set_line_width(3); P.c.stroke()
    ring(560, FLOOR - 170, 200, t, te + 0.5)

def s7(t):
    tg = wt(7, 'gym'); tw = wt(7, 'work'); to = wt(7, 'goals')
    pawn(900, FLOOR, 340, 'you', 1)
    for i, (tt, f) in enumerate(((tg, lambda x, y, a: dumbbell(x, y, 1.2, a)), (tw, laptop), (to, target))):
        x, y = ((480, 400), (1320, 340), (1320, 540))[i]
        y += 12 * math.sin(t * 2 + i)
        k, a = pop(t, tt - 0.15)
        with at(x, y, 1.3 * k): f(x, y, a)

def s8(t):
    ts = wt(8, 'stronger'); tb = wt(8, 'buzzing')
    lift = 0.5 + 0.5 * math.sin(t * 5)
    arm = 0.55 + 0.35 * lift; h = 350
    pawn(560, FLOOR, h, 'you', 1, arm=arm, arm_side=1)
    dumbbell(560 + (0.20 + 0.16 * arm) * h, FLOOR - 0.46 * h - 0.52 * arm * h, 0.7, 1)
    k, a = pop(t, ts - 0.1)
    for i in range(5):
        hh = 40 + 30 * i
        P.c.rectangle(1000 + i * 70, FLOOR - hh * eo(seg(t, ts - 0.1 + 0.08 * i, ts + 0.4 + 0.08 * i)), 50, hh * eo(seg(t, ts - 0.1 + 0.08 * i, ts + 0.4 + 0.08 * i)))
        rgba(CYAN_E, 0.7 * a); P.c.fill()
    if t > tb - 0.3:
        sh = 6 * math.sin(t * 60)
        phone(1500 + sh, 420, 90, 150, 1)
        for i in range(3):
            k2, a2 = pop(t, tb - 0.3 + 0.12 * i)
            bx2, by2 = 1200, 300 + 80 * i
            with at(bx2, by2, 1.4 * k2): bubble(bx2, by2, '...', a2, 1, grey=True)

def s9(t):
    tp = wt(9, 'people'); tn = wt(9, 'noticed'); tc = wt(9, 'chasing')
    pawn(560, FLOOR, 340, 'you', 1)
    u = eio(seg(t, tp - 0.2, tn - 0.1)); v = eio(seg(t, tn - 0.1, tn + 0.3))
    for i, x in enumerate((1300, 1500, 1700)):
        with at(x - 260 * u - 35 * v, FLOOR, 1, -0.08 * v):
            pawn(x - 260 * u - 35 * v, FLOOR, 240, 'grey', 1, hdx=-14 * v)
    k, a = pop(t, tc - 0.15)
    with at(790, 430, k): text('BUSY.', 790, 430, 52, BLUE_L, a, 0.1, glow=True)

def s10(t):
    tb = wt(10, 'beg'); ty = wt(10, 'yours')
    you_phone(520, 330, t, 1, 1 - seg(t, ty, ty + 0.3))
    snap = seg(t, tb - 0.1, tb + 0.6)
    for i in range(6):
        x = 700 + i * 110; y = 330 - 30 * math.sin(i / 5 * math.pi)
        fall = snap * (0.6 + 0.4 * (i % 2))
        sent(x, y + 360 * fall ** 2, 1 - snap, 1, 90)
    turned((1450, 1650), t, 0.8, 1.0)
    ring(1000, 330, 220, t, tb + 0.1)

def s11(t):
    tf = wt(11, 'full'); tc = wt(11, 'chase')
    pawn(560, FLOOR, 340, 'you', 1)
    for i, f in enumerate((lambda x, y, a: dumbbell(x, y, 1.0, a), laptop, target)):
        x, y = ((250, 400), (880, 320), (880, 520))[i]
        y += 12 * math.sin(t * 2 + i)
        k, a = pop(t, S(11) + 0.15 + 0.3 * i)
        with at(x, y, 0.9 * k): f(x, y, a)
    turned((1300, 1500, 1700), t, 1.0, -1.0 * eo(seg(t, tc - 0.3, tc + 0.3)))
    ring(560, FLOOR - 170, 200, t, tc)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
TR_A, TR_B = 0.22, 0.23

def _cam(i, t):
    if i == len(SCENES): return 1.0, (960, 470)
    s, e = S(i), E(i)
    u = seg(t, s - 0.25, e + 0.25); d = 1 if i % 2 else -1
    return 1.0 + 0.12 * u, (960 + d * 140 * (u - 0.5) - 45 * math.sin(t * 1.6 + i), 470 - 22 * math.sin(t * 1.1 + i))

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
