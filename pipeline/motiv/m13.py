"""m13 "The guy with headphones on the bus" (our script). YOU = the learner with headphones (glowing cyan); other passengers grey."""
import math
from engine import *
from m01 import qmark, coin_stack, star, xmark, card, paper, hourglass
from m02 import headphones, clockface
from m03 import bulb, checkbox
from m04 import bubble, phone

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

def bus_window(x0, x1, t, a=0.5):
    """road dashes sliding past at floor level (no boxes near heads)."""
    for i in range(int((x1 - x0) // 160)):
        lx = x0 + ((i * 160 - t * 320) % (x1 - x0))
        line([(lx, FLOOR + 40), (lx + 70, FLOOR + 40)], BLUE_L, a * 0.6, 3)

def seat(x, a=1.0):
    line([(x - 70, FLOOR - 160), (x - 70, FLOOR), ], WHITE, a * 0.5, 3)
    line([(x - 70, FLOOR - 70), (x + 60, FLOOR - 70)], WHITE, a * 0.5, 3)

def note(x, y, a=1.0):
    c = P.c; c.new_path(); c.arc(x, y, 16, 0, 2 * math.pi); rgba(BLUE_L, a); c.fill()
    line([(x + 14, y), (x + 14, y - 60), (x + 40, y - 46)], BLUE_L, a, 5)

def book(x, y, s, a=1.0):
    c = P.c; w, h = 70 * s, 90 * s
    for sx in (-1, 1):
        c.new_path(); c.move_to(x, y - h / 2 + 8 * s); c.line_to(x + sx * w, y - h / 2); c.line_to(x + sx * w, y + h / 2); c.line_to(x, y + h / 2 + 8 * s); c.close_path()
        if not P.glow: rgba(BLUE, 0.35 * a); c.fill_preserve()
        rgba(BLUE_L, a); c.set_line_width(3); c.stroke()

def waves(x, y, t, a=1.0):
    for i in range(3):
        u = (t * 1.2 + i / 3) % 1
        P.c.new_path(); P.c.arc(x, y, 30 + 60 * u, -0.6, 0.6); rgba(BLUE_L, a * (1 - u)); P.c.set_line_width(3); P.c.stroke()

def you_hp(x, h=320, a=1.0):
    pawn(x, FLOOR, h, 'you', a); headphones(x, FLOOR, h, 1.0)

def opening(t):
    bus_window(300, 1700, t)
    seat(620); seat(1300)
    you_hp(620, 330)
    pawn(1300, FLOOR, 250, 'grey', 1)

def s0(t):
    opening(t)
    ring(620, FLOOR - 170, 200, t, 0.05)
    k, a = pop(t, 0.05)
    u = seg(t, 1.2, 1.5)
    if a * (1 - u) > 0:
        with at(880, 300, k): note(880, 320, a * (1 - u))
    xmark(890, 300, 110, 110, seg(t, 0.4, 0.6) * (1 - u))
    k2, a2 = pop(t, 1.2)
    with at(890, 300, k2): book(890, 300, 1.0, a2)

def s1(t):
    tl = wt(1, 'learning')
    opening(t)
    waves(700, 260, t)
    for i in range(3):
        k, a = pop(t, tl - 0.2 + 0.12 * i)
        with at(880 + i * 120, 300 - 20 * i, k): book(880 + i * 120, 300 - 20 * i, 0.6, a)

def s2(t):
    tsc = wt(2, 'scrolling'); tsl = wt(2, 'sleeping'); tw = wt(2, 'window')
    bus_window(300, 1700, t)
    for x in (900, 1200, 1500): seat(x)
    you_hp(560, 300)
    pawn(900, FLOOR, 240, 'grey', 1)
    k, a = pop(t, tsc - 0.1)
    with at(1050, 290, k): phone(1050, 290, 60, 100, a)
    pawn(1200, FLOOR, 240, 'grey', 1)
    if t > tsl - 0.1:
        for i in range(3):
            u = (t * 0.5 + i / 3) % 1
            text('Z', 1270 + 25 * i, 330 - 50 * u, 28 + 6 * i, WHITE, seg(t, tsl - 0.1, tsl + 0.2) * (1 - u), 0)
    pawn(1500, FLOOR, 240, 'grey', 1, hdx=-12 * eo(seg(t, tw - 0.2, tw + 0.2)))

def s3(t):
    tf = wt(3, 'fine'); tl = wt(3, 'long'); tb = wt(3, 'break')
    bus_window(300, 1700, t * 2)
    for x in (1050, 1300, 1550): pawn(x, FLOOR, 230, 'grey', 0.9)
    k, a = pop(t, tl - 0.1)
    with at(700, 320, k): clockface(700, 320, 70, t * 4, a)
    you_hp(520, 300 + 20 * seg(t, tb, tb + 0.3))

def s4(t):
    tth = wt(4, 'third'); tb = wt(4, 'book')
    bus_window(200, 1800, t)
    you_hp(560, 320)
    waves(640, 260, t)
    for i in range(3):
        k, a = pop(t, tth - 0.2 + 0.12 * i)
        with at(1000 + i * 60, 330 - i * 30, k): book(1000 + i * 60, 330 - i * 30, 0.9, a * (0.5 + 0.25 * i))
    pill('BOOK 3', 1060, 500, t, tb - 0.05, 34, BLUE_L, glow=True)

def s5(t):
    tf = wt(5, 'forty'); tb = wt(5, 'back'); td = wt(5, 'days')
    pawn(460, FLOOR, 280, 'you', 1); headphones(460, FLOOR, 280, 1)
    line([(820, 440), (1640, 440)], WHITE, 0.8, 4)
    text('HOME', 780, 500, 34, WHITE, 1, 0.08); text('WORK', 1680, 500, 34, BLUE_L, 1, 0.08, glow=True)
    u = (seg(t, S(5), tb) if t < tb else 1 - seg(t, tb, td))
    bx = lerp(860, 1600, eio(u))
    c = P.c; rrect(bx - 60, 400, 120, 50, 12)
    if not P.glow: rgba(BLUE, 0.5); c.fill_preserve()
    rgba(BLUE_L, 1); c.set_line_width(3); c.stroke()
    pill('45 MIN THERE', 1230, 330, t, tf - 0.05, 30, WHITE, out=tb - 0.1)
    pill('45 MIN BACK', 1230, 330, t, tb - 0.05, 30, WHITE)
    for i, d in enumerate(('MON', 'TUE', 'WED', 'THU', 'FRI')):
        k, a = pop(t, td - 0.3 + 0.07 * i)
        with at(970 + i * 130, 600, k):
            card(970 + i * 130, 600, 115, 80, a); text(d, 970 + i * 130, 600, 30, WHITE, a, 0.06)

def s6(t):
    ts = wt(6, 'seven'); tw = wt(6, 'week')
    bus_window(200, 1800, t)
    you_hp(560, 320)
    v = 7.5 * eo(seg(t, ts - 0.2, ts + 0.6))
    k, a = pop(t, ts - 0.25)
    with at(1200, 340, k):
        card(1200, 340, 380, 200, a); text(f'{v:.1f} HRS', 1200, 320, 60, BLUE_L, a, 0.04, glow=True)
        text('EVERY WEEK', 1200, 395, 30, WHITE, a * seg(t, tw - 0.1, tw + 0.1), 0.1)

def s7(t):
    ty = wt(7, 'year'); tth = wt(7, 'three'); tb = wt(7, 'bus')
    pawn(420, FLOOR, 280, 'you', 1); headphones(420, FLOOR, 280, 1)
    line([(640, 560), (1760, 560)], WHITE, 0.5, 2)
    n = int(48 * eo(seg(t, S(7), tth + 0.5)))
    for i in range(n):
        x = 650 + (i % 24) * 46; y = 540 - (i // 24) * 30
        P.c.rectangle(x, y - 22, 40, 24); rgba(CYAN_E, 0.75); P.c.fill()
    text('1 YEAR', 1200, 600, 30, WHITE, seg(t, S(7), S(7) + 0.3), 0.1)
    k, a = pop(t, tth - 0.2)
    with at(1200, 330, k):
        card(1200, 330, 380, 180, a); text('300+ HRS', 1200, 310, 60, BLUE_L, a, 0.04, glow=True)
        text('A YEAR', 1200, 375, 30, WHITE, a, 0.1)

def s8(t):
    tb = wt(8, 'bus'); ttr = wt(8, 'traffic'); ts = wt(8, 'seat')
    bus_window(200, 1800, t)
    for i in range(5):
        x = 500 + i * 260 + 60 * math.sin(t * 0.8)
        seat(x, 1); pawn(x, FLOOR, 220, 'grey', 0.9)
    pill('SAME SEAT', 1000, 250, t, ts - 0.05, 32, WHITE)

def s9(t):
    tsm = wt(9, 'smarter')
    c = P.c; c.rectangle(1000, FLOOR - 330, 220, 330); rgba(WHITE, 0.3); c.set_line_width(3); c.stroke()
    u = eio(seg(t, S(9) + 0.2, tsm + 0.2))
    for x in (1350, 1550): pawn(x, FLOOR, 230, 'grey', 0.8)
    you_hp(lerp(1110, 700, u), 300 + 30 * u)
    ring(lerp(1110, 700, u), FLOOR - 170, 200, t, tsm)

def s10(t):
    td = wt(10, 'dead'); tc = wt(10, 'class')
    bus_window(200, 1800, t)
    u = seg(t, tc - 0.15, tc + 0.15)
    c = P.c; x0, y0, w, h = 950, 200, 520, 300
    rrect(x0, y0, w, h, 24)
    if not P.glow: rgba((0.03, 0.05, 0.07), 1); c.fill_preserve()
    rgba(WHITE, 0.85); c.set_line_width(4); c.stroke()
    if u < 1:   # town sliding past the bus window
        c.save(); rrect(x0, y0, w, h, 24); c.clip()
        gy = y0 + h * 0.78
        line([(x0, gy), (x0 + w, gy)], WHITE, 0.7 * (1 - u), 3)
        for i in range(6):
            bx = x0 + ((i * 130 - t * 300) % (w + 130)) - 65
            bh = 60 + 45 * ((i * 7) % 3)
            c.rectangle(bx, gy - bh, 80, bh); rgba(BLUE_L, 0.9 * (1 - u)); c.set_line_width(3); c.stroke()
            for r in range(int(bh // 30)):
                c.rectangle(bx + 14, gy - bh + 12 + r * 30, 18, 12); c.rectangle(bx + 48, gy - bh + 12 + r * 30, 18, 12)
                rgba(CYAN_E, 0.6 * (1 - u)); c.fill()
        for i in range(4):
            px = x0 + ((i * 150 - t * 700) % (w + 150)) - 75
            line([(px, gy + 34), (px + 70, gy + 34)], WHITE, 0.8 * (1 - u), 5)
        c.restore()
    if u > 0:
        text('CLASS', x0 + w / 2, y0 + 80, 56, WHITE, u, 0.12)
        bulb(x0 + w / 2, y0 + 175, 42, u, 1.0, t)
    ring(x0 + w / 2, y0 + h / 2, 160, t, tc)
    you_hp(600, 320)

def s11(t):
    words = ('languages', 'money', 'history', 'sales')
    bus_window(200, 1800, t)
    you_hp(900, 320)
    for i, w in enumerate(words):
        t0 = wt(11, w); k, a = pop(t, t0 - 0.1)
        x, y = ((480, 300), (1320, 300), (480, 520), (1320, 520))[i]
        x += 12 * math.sin(t * 2 + i); y += 10 * math.cos(t * 2 + i)
        with at(x, y, k):
            if i == 0: bubble(x, y, 'HOLA', a, 1)
            elif i == 1:
                if a > 0: coin_stack(x, y + 50, 3, a)
            elif i == 2: paper(x, y, 80, 100, a)
            else: text('SALES', x, y, 34, BLUE_L, a, 0.08, glow=True)

def s12(t):
    th = wt(12, 'hours'); tth = wt(12, 'throwing')
    k, a = pop(t, S(12) + 0.05)
    with at(900, 360, 1.6 * k, 0.12 * math.sin(t * 2.2)): hourglass(900, 360, a)
    u = seg(t, tth, E(12))
    for i in range(6):
        y = 480 + ((t * 2 + i / 6) % 1) * 120 * (1 - u)
        P.c.new_path(); P.c.arc(900 + 6 * math.sin(i), y, 5, 0, 2 * math.pi); rgba(CYAN_E, 0.8 * (1 - u)); P.c.fill()
    c = P.c; c.rectangle(1150, 430, 120, 150); rgba(BLUE_L, u); c.set_line_width(3); c.stroke()
    c.rectangle(1155, 580 - 140 * u, 110, 140 * u); rgba(CYAN_E, 0.5 * u); c.fill()
    pawn(560, FLOOR, 300, 'you', 1, hdy=-6 * abs(math.sin(t * 3)))

def s13(t):
    th = wt(13, 'headphones'); tp = wt(13, 'play'); tc = wt(13, 'changes')
    opening(t)
    headphones(1300, FLOOR, 250, seg(t, th, th + 0.4))
    k, a = pop(t, tp - 0.1)
    with at(880, 300, k): book(880, 300, 1.0, a)
    ring(620, FLOOR - 170, 200, t, tc)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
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
