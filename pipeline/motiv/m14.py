"""m14 "The kid who never raised his hand" (our script; hook beat from @motivxmab 39.7K "fear").
YOU = the quiet kid (glowing cyan); classmates/colleagues grey. Wall of FEAR -> door at the end."""
import math
from engine import *
from m01 import qmark, star, xmark, card, door, desk
from m03 import bulb, table
from m04 import bubble
from m10 import arrow_up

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

def wall(x, a=1.0, shake=0.0, t=0.0, crack=0.0, h=380, w=300):
    """tall dark brick wall labelled FEAR standing on the floor."""
    if a <= 0.01: return
    dx = shake * 6 * math.sin(t * 40)
    c = P.c; x0, y0 = x - w / 2 + dx, FLOOR - h
    c.rectangle(x0, y0, w, h)
    if not P.glow: rgba((0.10, 0.10, 0.11), a); c.fill_preserve()
    rgba(WHITE, 0.8 * a); c.set_line_width(3); c.stroke()
    for r in range(1, int(h // 54)):
        y = y0 + r * 54; line([(x0, y), (x0 + w, y)], GREY, 0.5 * a, 2)
        off = 0 if r % 2 else w / 2
        line([(x0 + off + w / 4, y - 54), (x0 + off + w / 4, y)], GREY, 0.35 * a, 2)
    text('FEAR', x + dx, y0 + h * 0.42, 60, WHITE, a, 0.12)
    if crack > 0:
        pts = [(x + dx, y0), (x + dx - 20, y0 + h * 0.25), (x + dx + 18, y0 + h * 0.45), (x + dx - 12, y0 + h * 0.7), (x + dx + 6, FLOOR)]
        n = max(2, int(len(pts) * crack + 0.999))
        line(pts[:n], CYAN_E, crack, 5, glow=True)

def light_beyond(x, t, a=1.0, top=FLOOR - 380):
    """glow + sun peeking over the top of the wall (the future)."""
    c = P.c; r = 80 + 6 * math.sin(t * 2); cy = top + 30
    c.new_path(); c.arc(x, cy, r, 0, 2 * math.pi); rgba(CYAN_E, 0.55 * a); c.fill()
    for i in range(10):
        ang = i * math.pi / 5 + t * 0.3
        if math.sin(ang) > 0.2: continue
        line([(x + math.cos(ang) * (r + 20), cy + math.sin(ang) * (r + 20)),
              (x + math.cos(ang) * (r + 45), cy + math.sin(ang) * (r + 45))], CYAN_E, 0.8 * a, 4, glow=True)

def classroom(t, you_x=1450, a=1.0, ticks=0.0, arm=0.0, dim=1.0, turn=0.0):
    """back-row YOU at right, grey classmates at desks, a board at left."""
    c = P.c; c.rectangle(260, 250, 320, 190)
    if not P.glow: rgba((0.05, 0.07, 0.08), a); c.fill_preserve()
    rgba(WHITE, 0.8 * a); c.set_line_width(3); c.stroke()
    text('2 + 2 = ?', 420, 320, 40, WHITE, a, 0.06); line([(300, 380), (540, 380)], GREY, 0.6 * a, 3)
    for i, x in enumerate((720, 920, 1120)):
        desk(x, FLOOR, 200, a); pawn(x, FLOOR, 220, 'grey', a, hdx=turn * 14)
    desk(you_x, FLOOR, 220, a)
    pawn(you_x, FLOOR, 300, 'you', a * dim, arm=arm, arm_side=-1)

def s0(t):
    light_beyond(1250, t)
    wall(1250, 1, shake=seg(t, 0.35, 0.6) * (1 - seg(t, 0.9, 1.1)), t=t)
    pawn(620, FLOOR, 340, 'you', 1, hdx=6 * math.sin(t * 2))
    ring(620, FLOOR - 170, 200, t, 0.05)
    k, a = pop(t, 1.2)
    with at(900, 330, k): qmark(900, 330, 90, a)

def s1(t):
    classroom(t)
    tk = wt(1, 'answer')
    for i in range(3):
        k, a = pop(t, tk - 0.35 + 0.12 * i)
        x = 1250 + i * 90; y = 270 - 20 * i
        with at(x, y, k): line([(x - 22, y), (x - 6, y + 18), (x + 24, y - 22)], BLUE_L, a, 7, glow=True)
    ring(1450, FLOOR - 160, 180, t, S(1) + 0.1)

def s2(t):
    tn = wt(2, 'never'); th = wt(2, 'hand'); to = wt(2, 'once')
    up = seg(t, S(2), th) * (1 - seg(t, th, th + 0.35))
    classroom(t, arm=0.7 * eo(up))
    xmark(1290, 270, 55, 55, seg(t, to - 0.25, to + 0.1))

def s3(t):
    tw = wt(3, 'wrong'); tl = wt(3, 'laughed')
    classroom(t, turn=eo(seg(t, S(3), S(3) + 0.4)))
    k, a = pop(t, tw - 0.15)
    with at(1290, 280, k): text('WRONG?', 1290, 280, 48, BLUE_L, a, 0.08, glow=True)
    for i, x in enumerate((720, 920, 1120)):
        k, a = pop(t, tl - 0.15 + 0.1 * i)
        with at(x, 320, 1.4 * k): bubble(x, 320, 'HA', a, 1, grey=True)

def s4(t):
    tq = wt(4, 'quiet'); tc = wt(4, 'credit')
    u = seg(t, tc - 0.4, tc)
    c = P.c
    for i, x in enumerate((720, 920, 1120)):
        desk(x, FLOOR, 200); pawn(x, FLOOR, 220 + (30 if i == 0 else 0), 'grey' if i else 'white', 1, arm=(eo(u) if i == 0 else 0), arm_side=1)
    desk(1450, FLOOR, 220)
    pawn(1450, FLOOR, 300, 'you', 1 - 0.55 * seg(t, tq, tq + 0.5))
    k, a = pop(t, tc - 0.1)
    with at(760, 260, k): star(760, 260, 50, a)

def s5(t):
    ty = wt(5, 'years'); td = wt(5, 'different')
    u = eio(seg(t, td - 0.3, td + 0.3))
    for i, x in enumerate((720, 920, 1120)):
        pawn(x, FLOOR, 220 + 40 * u, 'grey', 1)
    pawn(1450, FLOOR, 300 + 60 * u, 'you', 1)
    k, a = pop(t, ty - 0.1)
    with at(960, 260, k):
        card(960, 260, 300, 90, a); text('10 YEARS', 960, 260, 40, WHITE, a, 0.1)
    pill('SAME FEAR', 1200, 300, t, wt(5, 'fear') - 0.1, 40, BLUE_L, glow=True, out=td - 0.2)

def meeting(t, bulb_on=1.0, bulb_x=None, arm=0.0, a=1.0):
    table(960, 560, 900, a)
    for i, x in enumerate((640, 860, 1080)):
        pawn(x, FLOOR - 80, 230, 'grey', a, hdx=3 * math.sin(t * 2 + i))
    pawn(1360, FLOOR - 40, 330, 'you', a, arm=arm, arm_side=1)

def s6(t):
    ti = wt(6, 'idea'); tw = wt(6, 'hand')
    meeting(t, arm=0.35 * (0.5 + 0.5 * math.sin(t * 6)) * seg(t, tw - 0.2, tw))
    on = 0.6 + 0.4 * math.sin(t * 14) if t > tw else 1.0
    k, a = pop(t, ti - 0.15)
    with at(1150, 250, k): bulb(1150, 250, 46, a, on, t)

def s7(t):
    tf = wt(7, 'first'); tp = wt(7, 'promoted')
    u = eio(seg(t, S(7), tf + 0.2))
    meeting(t)
    bx, by = lerp(1150, 640, u), lerp(250, 225, u) - 40 * math.sin(math.pi * u)
    bulb(bx, by, 46, 1, 1, t)
    k, a = pop(t, tp - 0.15)
    with at(560, 330, k): arrow_up(560, 330, 1.1, a)
    pill('PROMOTED', 900, 290, t, tp - 0.05, 36, WHITE)

def calendar(x, y, label, a=1.0, rot=0.0):
    if a <= 0.01: return
    with at(x, y, 1, rot):
        note_box(x, y, 220, 160); c = P.c; c.rectangle(x - 110, y - 80, 220, 160)
        if not P.glow: rgba((0.08, 0.08, 0.09), a); c.fill_preserve()
        rgba(WHITE, a); c.set_line_width(3); c.stroke()
        c.rectangle(x - 110, y - 80, 220, 40); rgba(BLUE, 0.8 * a); c.fill()
        for dx in (-60, 60): line([(x + dx, y - 95), (x + dx, y - 65)], WHITE, a, 5)
        text(label, x, y + 20, 30, WHITE, a, 0.08)

def s8(t):
    tn = wt(8, 'next'); tv = wt(8, 'never')
    pawn(560, FLOOR, 320, 'you', 1)
    n = int((t - S(8)) / 0.45)
    for i in range(min(n + 1, 6)):
        t0 = S(8) + i * 0.45
        u = seg(t, t0 + 0.35, t0 + 0.75)
        with at(1150, 340, 1.5): calendar(1150, 340 + 300 * eo(u) ** 2, 'NEXT TIME', 1 - u, 0.5 * u)
    xmark(1150, 340, 150, 120, seg(t, tv - 0.1, tv + 0.25))

def s9(t):
    tp = wt(9, 'protected'); ts = wt(9, 'small')
    u = eo(seg(t, ts - 0.3, ts + 0.2))
    light_beyond(1150, t, 0.6 * (1 - u), top=FLOOR - 380 - 90 * u)
    wall(1150, 1, h=380 + 90 * u, w=300 + 60 * u)
    pawn(760, FLOOR, 330 * (1 - 0.45 * u), 'you', 1)
    ring(1150, FLOOR - 260, 260, t, ts)

def s10(t):
    tr = wt(10, 'remember'); ts = wt(10, 'spoke')
    pawn(560, FLOOR, 330, 'you', 1)
    fade = 1 - seg(t, tr - 0.3, tr + 0.1)
    k, a = pop(t, S(10) + 0.05)
    with at(1000, 320, 1.6 * k): bubble(1000, 320, 'WRONG ANSWER', a * fade, 1, grey=True)
    xmark(1000, 320, 200, 70, seg(t, S(10) + 0.3, S(10) + 0.6) * fade)
    k2, a2 = pop(t, tr - 0.1)
    with at(900, 330, 1.7 * k2): bubble(900, 330, 'I THINK...', a2, 1)
    ring(900, 330, 150, t, ts)
    for i, x in enumerate((1250, 1450, 1650)):
        pawn(x, FLOOR, 230, 'grey', 1, hdx=-12 * eo(seg(t, tr, tr + 0.4)))

def heartline(x0, x1, y, t, a=1.0):
    pts = []
    for i in range(80):
        x = lerp(x0, x1, i / 79); ph = ((x - x0) / 240 - t * 2.2) % 1
        dy = -70 if 0.45 < ph < 0.5 else (50 if 0.5 < ph < 0.55 else 0)
        pts.append((x, y + dy))
    line(pts, CYAN_E, a, 4, glow=True)

def stop_sign(x, y, r, a=1.0):
    pts = [(x + r * math.cos(math.pi / 8 + i * math.pi / 4), y + r * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]
    line(pts, WHITE, a, 4, close=True, fill=((0.55, 0.08, 0.08), 0.9))
    text('STOP', x, y, 34, WHITE, a, 0.06)

def s11(t):
    tp = wt(11, 'pounding'); ts = wt(11, 'stop')
    pawn(560, FLOOR, 330, 'you', 1, hdy=-4 * abs(math.sin(t * 9)))
    heartline(760, 1700, 470, t, seg(t, S(11), S(11) + 0.3))
    k, a = pop(t, ts - 0.2)
    with at(1250, 280, k): stop_sign(1250, 280, 90, a)
    xmark(1250, 280, 110, 110, seg(t, ts + 0.15, ts + 0.45))

def s12(t):
    td = wt(12, 'door'); tw = wt(12, 'walk')
    cr = seg(t, S(12), td)
    o = eo(seg(t, td, td + 0.5))
    light_beyond(1250, t)
    if o < 1: wall(1250, 1 - o, crack=cr, t=t)
    door(1250, 170, 300, o, openu=o)
    x = lerp(620, 1250, eio(seg(t, tw, tw + 1.2)))
    pawn(x, FLOOR, 340, 'you', 1)
    ring(1250, FLOOR - 150, 220, t, td)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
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
