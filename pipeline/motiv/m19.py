"""m19 "The kid nobody saw at school" (our script; hook beat from @motivxmab 11.7K).
YOU = the kid (glowing cyan, starts faint); others grey."""
import math
from engine import *
from m01 import card, xmark, star, paper, qmark
from m02 import clockface
from m03 import tray
from m16 import laptop
from m04 import bubble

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

CROWD = (1050, 1250, 1450, 1650)

def crowd(t, a=1.0, h=250):
    for i, x in enumerate(CROWD):
        pawn(x - 130 * (i % 2 == 0) * 0 , FLOOR, h + 20 * (i % 2), 'grey', a, hdx=-8 * math.sin(t * 2 + i))

def s0(t):
    tn = wt(0, 'nobody'); ts = wt(0, 'surprise')
    crowd(t)
    fl = 0.35 + 0.65 * seg(t, 0.4, 0.55) * (0.6 + 0.4 * math.sin(t * 14)) if t < ts else 1.0
    pawn(560, FLOOR, 360, 'you', fl)
    ring(560, FLOOR - 180, 210, t, 1.2)
    if t > ts - 0.2: ring(560, FLOOR - 180, 210, t, ts - 0.1)

def s1(t):
    ta = wt(1, 'awards'); tg = wt(1, 'group'); tp = wt(1, 'picked')
    pawn(400, FLOOR, 320, 'you', 0.6)
    k, a = pop(t, ta - 0.2)
    with at(780, 360, 1.4 * k): star(780, 360, 70, a * 0.35)
    xmark(780, 360, 70, 70, seg(t, ta - 0.05, ta + 0.3))
    for i in range(3):
        x = 1150 + 150 * i; pawn(x, FLOOR, 230, 'grey', seg(t, tg - 0.3, tg))
    if t > tg:
        u = eo(seg(t, tg, tg + 0.4)); P.c.new_path(); P.c.arc(1300, FLOOR - 115, 260 * u, 0, 2 * math.pi)
        rgba(GREY, 0.8); P.c.set_line_width(3); P.c.stroke()
    pill('PICKED LAST', 1300, 270, t, tp - 0.1, 34, WHITE)

def s2(t):
    tl = wt(2, 'lunch'); ta = wt(2, 'alone')
    c = P.c
    line([(560, FLOOR - 110), (1600, FLOOR - 110)], BLUE_L, seg(t, S(2), tl), 5)
    for x in (620, 1540): line([(x, FLOOR - 110), (x, FLOOR)], BLUE_L, seg(t, S(2), tl), 4)
    for i, x in enumerate((760, 900, 1040, 1180)):
        pawn(x - 250 * eo(seg(t, ta - 0.3, ta + 0.3)), FLOOR, 220, 'grey', 0.8, hdx=-10)
    pawn(1560, FLOOR, 280, 'you', 0.75)
    k, a = pop(t, tl - 0.1)
    with at(1360, FLOOR - 150, k): tray(1360, FLOOR - 150, seg(t, tl, E(2)), a)
    for i in range(5):
        k2, a2 = pop(t, wt(2, 'every') + 0.12 * i)
        text(['MON', 'TUE', 'WED', 'THU', 'FRI'][i], 820 + 150 * i, 300, 34, WHITE if i < 4 else BLUE_L, a2, 0.1)

def s3(t):
    tt = wt(3, 'teachers'); ty = wt(3, 'yearbook'); tn = wt(3, 'tiny')
    pawn(430, FLOOR, 320, 'you', 0.7)
    k, a = pop(t, tt)
    with at(760, 330, 1.5 * k):
        card(760, 330, 240, 130, a); text('HELLO, I AM', 760, 300, 22, WHITE, a, 0.1); text('???', 760, 350, 44, BLUE_L, a, 0.1, glow=True)
    k, a = pop(t, ty - 0.2)
    if a > 0:
        for r in range(3):
            for cc in range(4):
                x, y = 1120 + cc * 120, 270 + r * 120
                tiny = r == 2 and cc == 3
                s = 100 if not tiny else 100 * (1 - 0.8 * seg(t, tn - 0.2, tn + 0.2))
                P.c.rectangle(x - s / 2, y - s / 2, s, s); rgba(GREY if not tiny else CYAN_E, a); P.c.set_line_width(3); P.c.stroke()
        ring(1480, 510, 60, t, tn)

def house(x, a=1.0, lit=1.0):
    line([(x - 220, FLOOR), (x - 220, FLOOR - 230), (x + 220, FLOOR - 230), (x + 220, FLOOR)], WHITE, a * 0.7, 3, fill=((0.05, 0.06, 0.07), 1.0))
    line([(x - 260, FLOOR - 230), (x, FLOOR - 340), (x + 260, FLOOR - 230)], WHITE, a * 0.7, 3)
    P.c.rectangle(x - 60, FLOOR - 190, 120, 90)
    if not P.glow: rgba(CYAN_E, 0.25 * lit * a); P.c.fill_preserve()
    rgba(CYAN_E, a * lit); P.c.set_line_width(3); P.c.stroke()

def s4(t):
    th = wt(4, 'home'); tb = wt(4, 'building')
    house(1250, 1, seg(t, th, th + 0.3))
    pawn(560, FLOOR, 340, 'you', 0.7 + 0.3 * seg(t, tb - 0.2, tb + 0.2))
    k, a = pop(t, tb - 0.1)
    with at(820, 430, 1.3 * k): laptop(820, 430, a)
    ring(560, FLOOR - 170, 200, t, tb)

def s5(t):
    tc = wt(5, 'code'); tv = wt(5, 'video')
    pawn(420, FLOOR, 330, 'you', 1)
    k, a = pop(t, tc - 0.2)
    with at(800, 380, 1.6 * k):
        laptop(800, 380, a)
    text('</>', 800, 250, 60, CYAN_E, a, 0.05, glow=True)
    for i in range(6):
        k2, a2 = pop(t, tv - 0.3 + 0.25 * i)
        x, y = 1150 + 150 * (i % 3), 300 + 150 * (i // 3)
        with at(x, y, k2):
            card(x, y, 120, 90, a2)
            line([(x - 15, y - 22), (x + 22, y), (x - 15, y + 22)], WHITE, a2, 3, close=True)

def appicon(x, y, a=1.0, cracked=0.0, lab='', col=None):
    card(x, y, 170, 170, a)
    text(lab, x, y + 125, 40, col or WHITE, a, 0.06, glow=col is not None)
    if cracked > 0:
        line([(x - 30, y - 85), (x - 5, y - 30), (x - 35, y + 10), (x + 10, y + 50), (x - 5, y + 85)], WHITE, a, 4)
        xmark(x, y, 40, 40, cracked)

def s6(t):
    tf = wt(6, 'first'); tb = wt(6, 'broken'); ts = wt(6, 'second'); tt = wt(6, 'ten')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, tf - 0.2)
    with at(800, 360, 1.3 * k): appicon(800, 360, a, seg(t, tb, tb + 0.4), 'BROKEN' if t > tb else '')
    k, a = pop(t, ts - 0.2)
    n = int(10 * seg(t, tt - 0.2, tt + 0.3))
    with at(1300, 360, 1.3 * k): appicon(1300, 360, a, 0, f'{n}' if t > tt - 0.2 else '')

def s7(t):
    tt = wt(7, 'third'); th = wt(7, 'thousand')
    pawn(420, FLOOR, 330, 'you', 1)
    k, a = pop(t, S(7))
    n = int(10000 * eo(seg(t, tt, th + 0.2)) ** 2)
    with at(1050, 360, 1.6 * k): appicon(1050, 360, a, 0, f'{n:,}', BLUE_L)
    for i, x in enumerate((1450, 1600)):
        with at(x, 420, 0.7): appicon(x, 420, 0.5, 0, '')
    ring(1050, 360, 140, t, th)

def s8(t):
    tn = wt(8, 'never'); tj = wt(8, 'job')
    pawn(500, FLOOR, 380, 'you', 1)
    for i, x in enumerate((950, 1150, 1350, 1550)):
        xx = lerp(x + 300, x, eo(seg(t, S(8) + 0.1 * i, tn + 0.4 + 0.1 * i)))
        pawn(xx, FLOOR, 240, 'grey', 1, hdx=-12)
        k, a = pop(t, tj - 0.3 + 0.1 * i)
        with at(xx - 70, FLOOR - 120, k): paper(xx - 70, FLOOR - 120, 60, 80, a, -0.1)
        k3, a3 = pop(t, tj - 0.2 + 0.12 * i)
        bubble(xx - 10, FLOOR - 330, ['HIRING?', 'JOB?', 'HELP?', 'JOB?'][i], a3, k3, grey=True)

def s9(t):
    ti = wt(9, 'invisible'); tc = wt(9, 'curse'); tw = wt(9, 'work')
    pawn(620, FLOOR, 340, 'you', 0.7 + 0.3 * seg(t, tw - 0.2, tw + 0.3))
    with at(900, 450, 1.2): laptop(900, 450, 1)
    k, a = pop(t, ti - 0.1)
    with at(1300, 340, k): clockface(1300, 340, 90, t * 4, a)
    pill('NOBODY WATCHING', 1300, 500, t, tw, 30, WHITE)

def s10(t):
    ts = wt(10, 'sees'); tp = wt(10, 'stop')
    px = lerp(480, 1020, eio(seg(t, S(10), tp + 0.3)))
    for i, x in enumerate((1350, 1500, 1650)):
        pawn(x, FLOOR, 230, 'grey', 0.9, hdx=-14 * seg(t, tp - 0.3, tp + 0.2))
    for i, x in enumerate((640, 780, 920)):
        hh = 320 * (1 - eo(seg(px, x - 140, x - 50)))
        lean = 120 * eo(seg(px, x - 140, x - 50))
        if hh > 4: line([(x - 20, FLOOR), (x - 20 + lean, FLOOR - hh), (x + 20 + lean, FLOOR - hh), (x + 20, FLOOR)], GREY, 1, 4, close=True, fill=((0.12, 0.12, 0.12), 1.0))
        else: line([(x - 20, FLOOR - 8), (x + 300, FLOOR - 8)], GREY, 0.8, 10)
    pawn(px, FLOOR, 360, 'you', 1)
    ring(1020, FLOOR - 180, 200, t, tp + 0.25)

def s11(t):
    tg = wt(11, 'good'); tb = wt(11, 'building')
    crowd(t, 1 - 0.5 * seg(t, tg, tg + 0.4))
    pawn(560, FLOOR, 360 + 40 * seg(t, tg, tg + 0.4), 'you', 1)
    ring(560, FLOOR - 190, 220, t, tg)
    k, a = pop(t, tb - 0.1)
    with at(820, 470, k): laptop(820, 470, a)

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
