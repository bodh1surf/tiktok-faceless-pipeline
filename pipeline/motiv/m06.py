"""m06 "Your best friend is your edge" (beats of @motivxmab's 146K video, our words, our own pictures).
YOU = glowing cyan, FRIEND = warm white pawn, others grey."""
import math
from engine import *
from m01 import qmark, coin_stack, star, xmark, card, paper, door
from m02 import gauge, clockface
from m03 import bulb, gear, building, checkbox, bars_up
from m04 import bubble, padlock, sparkle, moon, phone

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

def duo(xy, xf, h, t, ay=1.0, af=1.0, bounce=0.0, **kw):
    pawn(xf, FLOOR, h * 0.94, 'white', af, hdy=-bounce * abs(math.sin(t * 9 + 1)))
    pawn(xy, FLOOR, h, 'you', ay, hdy=-bounce * abs(math.sin(t * 9)), **kw)

def link(x0, x1, y, t, a=1.0):
    line([(x0, y), (x1, y)], CYAN_E, a * (0.45 + 0.3 * math.sin(t * 6)), 5, glow=True)

def piece(x, y, s, side, a=1.0, glow=False):
    """half of a two-piece puzzle block; side -1 = left (tab sticks out right), 1 = right (slot)."""
    c = P.c; w = s; h = s
    x0 = x - w if side < 0 else x
    c.new_path(); c.move_to(x0, y - h / 2); c.line_to(x0 + w, y - h / 2)
    if side < 0:
        c.line_to(x0 + w, y - 18); c.arc(x0 + w, y, 18, -math.pi / 2, math.pi / 2)
    else:
        c.line_to(x0, y - h / 2); c.move_to(x0 + w, y - h / 2)
    c.line_to(x0 + w, y + h / 2); c.line_to(x0, y + h / 2)
    if side > 0: c.line_to(x0, y + 18); c.arc_negative(x0, y, 18, math.pi / 2, -math.pi / 2)
    c.close_path()
    if not P.glow: rgba(BLUE if side < 0 else (0.85, 0.85, 0.82), 0.9 * a); c.fill_preserve()
    elif not glow: c.new_path(); return
    rgba(BLUE_L if side < 0 else WHITE, a); c.set_line_width(3); c.stroke()

def box(x, y, s, a=1.0):
    c = P.c; c.rectangle(x - s / 2, y - s / 2, s, s)
    if not P.glow: rgba((0.2, 0.2, 0.2), a); c.fill_preserve()
    rgba(WHITE, a); c.set_line_width(2.5); c.stroke()
    line([(x - s / 2, y - s * 0.1), (x + s / 2, y - s * 0.1)], WHITE, a * 0.6, 2)

# ---------- scenes ----------
def s0(t):
    te = wt(0, 'edge'); tf = wt(0, 'friend')
    duo(760, 1060, 350, t)
    ring(760, FLOOR - 175, 210, t, 0.15)
    if t > tf - 0.1: link(800, 1020, FLOOR - 200, t, seg(t, tf - 0.1, tf + 0.2))
    k, a = pop(t, te - 0.2)
    with at(1400, 380, k): bars_up(1400, 380, 340, 220, seg(t, te - 0.1, te + 0.8), a)
    pill('EDGE', 1400, 690, t, te, 34, BLUE_L, glow=True)

def s1(t):
    ti = wt(1, 'idea'); tm = wt(1, 'money'); s = S(1)
    duo(620, 1300, 320, t)
    k, a = pop(t, S(1) + 0.1)
    with at(960, 340, k * (1 + 0.04 * math.sin(t * 7))): bulb(960, 330, 64, a, seg(t, ti, ti + 0.2), t)
    if t > tm - 0.1:
        coin_stack(960, FLOOR, int(1 + 7 * eo(seg(t, tm - 0.1, tm + 0.5))), seg(t, tm - 0.1, tm + 0.1))
    ring(960, 340, 120, t, tm)

def s2(t):
    ts = wt(2, 'sell'); s = S(2)
    pawn(620, FLOOR, 330, 'white', 1, arm=eo(seg(t, ts - 0.1, ts + 0.2)) * 0.8, arm_side=1)
    pawn(380, FLOOR, 250, 'you', 0.55)
    for i, x in enumerate((1120, 1310, 1500)):
        turn = eo(seg(t, ts + 0.1 * i, ts + 0.3 + 0.1 * i))
        pawn(x, FLOOR, 250, 'grey', 1, hdx=-12 * turn)
        u = eio(seg(t, ts + 0.3 + 0.12 * i, ts + 0.9 + 0.12 * i))
        if 0 < u < 1: text('$', lerp(x, 640, u), FLOOR - 320 - 80 * math.sin(math.pi * u), 50, BLUE_L, 1, 0, glow=True)
    coin_stack(800, FLOOR, int(1 + 5 * eo(seg(t, ts + 0.5, E(2)))), seg(t, ts + 0.4, ts + 0.6))
    pill('SALES', 620, 690, t, ts, 32)

def s3(t):
    td = wt(3, 'dollar'); tdn = wt(3, 'done'); s = S(3)
    pawn(620, FLOOR, 330, 'you', 1, arm=0.5 + 0.3 * math.sin(t * 9), arm_side=1)
    pawn(380, FLOOR, 250, 'white', 0.55)
    k, a = pop(t, s + 0.05)
    with at(1180, 380, k):
        card(1180, 380, 460, 330, a)
        v = int(48250 * eo(seg(t, td - 0.2, td + 0.6)))
        text(f'${v:,}', 1180, 270, 48, BLUE_L, a, 0.03, glow=True)
        for i in range(3):
            t0 = lerp(td + 0.1, tdn, i / 2)
            checkbox(1020, 350 + i * 62, 40, seg(t, t0, t0 + 0.25), a)
            line([(1060, 350 + i * 62), (1060 + 240 - 40 * i, 350 + i * 62)], WHITE, a * 0.5, 6)
    pill('OPERATIONS', 620, 690, t, tdn, 32)

def s4(t):
    ta = wt(4, 'alone'); tst = wt(4, 'stuck'); s = S(4)
    sp = eo(seg(t, ta - 0.1, ta + 0.4))
    xy, xf = lerp(800, 500, sp), lerp(1100, 1420, sp)
    jam = t > tst
    for x, kind in ((xy, 'you'), (xf, 'white')):
        pawn(x, FLOOR, 300, kind, 0.85, hdx=4 * math.sin(t * 30) * jam)
        rot = (t - s) * 2 if not jam else (tst - s) * 2 + 0.05 * math.sin(t * 35)
        gear(x + 150, 330, 54, rot, seg(t, s + 0.1, s + 0.3))
    if jam:
        xmark(xy + 150, 330, 30, 30, seg(t, tst, tst + 0.3)); xmark(xf + 150, 330, 30, 30, seg(t, tst + 0.1, tst + 0.4))

def s5(t):
    tt = wt(5, 'together'); tg = wt(5, 'gaps'); s = S(5)
    j = eio(seg(t, tt - 0.1, tt + 0.5))
    duo(lerp(420, 640, j), lerp(1500, 1280, j), 270, t)
    snap = eio(seg(t, tg - 0.3, tg + 0.1))
    piece(lerp(800, 960, snap), 290, 120, -1, 1, glow=True)
    piece(lerp(1120, 960, snap), 290, 120, 1, 1)
    ring(960, 290, 150, t, tg + 0.1)

def s6(t):
    ts = wt(6, 'sale'); tb = wt(6, 'back'); s = S(6)
    duo(520, 720, 290, t, bounce=7 * (ts < t < tb))
    k, a = pop(t, ts - 0.1)
    u = eio(seg(t, tb - 0.1, tb + 0.4))
    if u < 1:
        with at(960, 300, k): text('$', lerp(960, 1330, u), lerp(300, 520, u), 80, BLUE_L, a * (1 - seg(u, 0.85, 1)), 0, glow=True)
    gro = eo(seg(t, tb + 0.2, E(6)))
    building(1330, FLOOR, 200, lerp(160, 360, gro), 1, gro)
    pill('FIRST SALE', 960, 690, t, ts, 32)

def s7(t):
    tsk = wt(7, 'skill'); ttr = wt(7, 'trust')
    pill('SKILL', 640, 300, t, S(7) + 0.1, 40)
    xmark(640, 300, 120, 44, seg(t, ttr - 0.2, ttr + 0.1))
    pill('TRUST', 1280, 300, t, ttr, 48, BLUE_L, glow=True)
    duo(1180, 1400, 280, t)
    if t > ttr: link(1220, 1360, FLOOR - 160, t, seg(t, ttr, ttr + 0.2))
    ring(1280, 300, 150, t, ttr + 0.1)

def s8(t):
    tsl = wt(8, 'slacking'); s = S(8)
    for i, (x, kind) in enumerate(((700, 'you'), (1200, 'white'))):
        pawn(x, FLOOR, 300, kind, 1, arm=0.4 + 0.3 * math.sin(t * 10 + i), arm_side=1 if i == 0 else -1)
        for j in range(3):
            box(x + (90 if i == 0 else -90), FLOOR - 30 - 62 * j, 56, seg(t, s + 0.15 * j + 0.1 * i, s + 0.15 * j + 0.3 + 0.1 * i))
    k, a = pop(t, tsl - 0.25)
    with at(950, 330, k): qmark(950, 330, 110, a)
    xmark(950, 330, 60, 60, seg(t, tsl + 0.1, tsl + 0.45))

def s9(t):
    tc = wt(9, 'crazy'); tdc = wt(9, 'decisions'); tw = wt(9, 'working'); s = S(9)
    ta = wt(9, 'argue')
    pawn(1420, FLOOR, 282, 'white', 1, hdx=10 * math.sin(t * 9) * (ta < t < tdc + 0.5), arm=0.5 + 0.3 * math.sin(t * 7), arm_side=-1)
    pawn(520, FLOOR, 300, 'you', 1, arm=0.5 + 0.35 * math.sin(t * 6), arm_side=1, hdy=-6 * abs(math.sin(t * 5)))
    k, a = pop(t, S(9) + 0.1)
    with at(720, 340, k * (1 + 0.06 * math.sin(t * 6))): bulb(720, 330 + 8 * math.sin(t * 3), 62, a, 1, t)
    k2, a2 = pop(t, tdc - 0.1)
    if a2 > 0:
        with at(960, 340, k2):
            line([(960, 440), (960, 350), (880, 250)], WHITE, a2, 7); line([(960, 350), (1040, 250)], BLUE_L, a2, 7, glow=True)
    k3, a3 = pop(t, tw - 0.1)
    if a3 > 0:
        with at(1200, 340, k3): gear(1200, 340, 66, t, a3, seg(t, tw + 0.1, tw + 0.4))
    for x, t0 in ((720, tc), (960, tdc), (1200, tw)): ring(x, 340, 90, t, t0)

def s10(t):
    tb = wt(10, 'bad'); tm = wt(10, 'moving'); s = S(10)
    slump = eo(seg(t, tb - 0.1, tb + 0.3))
    pawn(700, FLOOR, 330 - 50 * slump, 'you', 1 - 0.4 * slump, hdy=10 * slump)
    lean = eo(seg(t, tm - 0.4, tm))
    pawn(980 - 60 * lean, FLOOR, 310, 'white', 1, arm=0.5 * lean, arm_side=-1)
    gear(1360, 330, 90, (t - s) * (1.0 + 2.5 * seg(t, tm - 0.2, tm + 0.2)), 1)
    if t > tb: text('BAD WEEK', 700, 290, 36, GREY, seg(t, tb, tb + 0.2) * (1 - seg(t, tm, tm + 0.3)), 0.12)
    ring(1360, 330, 120, t, tm)

def s11(t):
    tc = wt(11, 'carries'); ta = wt(11, 'alone'); s = S(11)
    # left: one grey pawn alone under a huge block (sinks); right: YOU + FRIEND lift it together
    sink = eo(seg(t, tc, tc + 0.5))
    pawn(520, FLOOR, 260 - 50 * sink, 'grey', 1, hdx=4 * math.sin(t * 30) * (t > tc))
    P.c.rectangle(400, FLOOR - 260 + 50 * sink - 120, 240, 110)
    if not P.glow: rgba((0.25, 0.25, 0.25), 1); P.c.fill_preserve()
    rgba(GREY, 1); P.c.set_line_width(3); P.c.stroke()
    lift = eo(seg(t, ta - 0.1, ta + 0.4))
    duo(1220, 1460, 290, t)
    by = FLOOR - 290 - 120 - 20 * lift
    P.c.rectangle(1180, by, 320, 110)
    if not P.glow: rgba(BLUE, 0.85); P.c.fill_preserve()
    rgba(BLUE_L, 1); P.c.set_line_width(3); P.c.stroke()
    ring(1340, by + 55, 200, t, ta)

def s12(t):
    tsk = wt(12, 'skills'); th = wt(12, 'hunger'); tb = wt(12, 'big'); s = S(12)
    gro = eo(seg(t, th, tb + 0.4))
    building(1180, FLOOR, 240, lerp(120, 440, gro), 1, gro)
    building(1440, FLOOR, 180, lerp(80, 320, gro), seg(t, th + 0.2, th + 0.5), seg(t, tb, E(12)))
    duo(560, 800, 320, t, bounce=6 * (t > tb))
    k, a = pop(t, tsk)
    with at(560, 240, k): text('$', 560, 240, 56, BLUE_L, a, 0, glow=True)
    with at(800, 240, k): checkbox(800, 240, 46, seg(t, tsk + 0.1, tsk + 0.4), a)
    if t > th: link(600, 760, FLOOR - 190, t, seg(t, th, th + 0.2))
    ring(1180, FLOOR - 220, 260, t, tb)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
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
