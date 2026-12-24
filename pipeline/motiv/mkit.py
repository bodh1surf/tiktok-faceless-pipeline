"""mkit: shared scene kit for motivxmab videos m20+.
Usage in a scenes file:  from mkit import *   ...define s0..sN...   SCENES = [...]; register(SCENES)"""
import math
from engine import *
from engine import _T as E_T
from m01 import card, xmark, star, paper, qmark, coin_stack, door, hourglass, bar
from m02 import clockface, spotlight
from m03 import tray
from m04 import bubble, phone
from m08 import dumbbell
from m11 import sun
from m12 import wallet, tag
from m13 import book
from m14 import calendar
from m15 import bill
from m16 import laptop, target, bolt
from m17 import jar, counter
from m18 import future, walker, shoe, openbook, briefcase, school
from m19 import house, appicon, crowd

TAIL = 1.0
LOOP_AT = 0.5
T = {}
SCENES = []

def register(sc):
    SCENES[:] = sc

def init(cfg, words, timing):
    _FIT.clear(); T['w'] = words; T['st'] = [x['start'] for x in timing]; T['end'] = timing[-1]['end']

def wt(li, w, n=0):
    k = 0
    for x in T['w'][li]:
        if x['w'].strip('.,?!:"\'').lower() == w:
            if k == n: return x['s']
            k += 1
    return T['st'][li]

def S(li): return T['st'][li]
def E(li): return T['st'][li + 1] if li + 1 < len(T['st']) else T['end'] + 1.0

def pops(t, items):
    """items: [(t0, x, y, k, fn)] -> pop each fn(x, y, a) at t0 scaled by k."""
    for t0, x, y, k, fn in items:
        kk, a = pop(t, t0)
        if a > 0:
            with at(x, y, k * kk): fn(x, y, a)

def stamp(label, x, y, t, t0, col=BLUE_L, size=44):
    k, a = pop(t, t0, 0.18)
    if a <= 0: return
    with at(x, y, 1.6 - 0.6 * k if t - t0 < 0.18 else 1.0, -0.12):
        hw = max(60, text_w(label, size, 0.12) / 2 + 30); line([(x - hw, y - 45), (x + hw, y - 45), (x + hw, y + 45), (x - hw, y + 45)], col, a, 5, close=True)
        text(label, x, y, size, col, a, 0.12, glow=True)

def lightbulb(x, y, r, a=1.0, lit=1.0, col=BLUE_L):
    """round glass bulb with a screw base; (x, y) = centre of the glass."""
    if a <= 0.01: return
    c = P.c; c.new_path(); c.arc(x, y, r, math.pi * 0.75, math.pi * 2.25)
    c.line_to(x + r * .38, y + r * 1.15); c.line_to(x - r * .38, y + r * 1.15); c.close_path()
    rgba(col, a * (0.15 + 0.55 * lit) * (0.6 if P.glow else 1)); c.fill_preserve(); rgba(col, a); c.set_line_width(max(3, r * .1)); c.stroke()
    for q in (1.32, 1.55): line([(x - r * .32, y + r * q), (x + r * .32, y + r * q)], WHITE, a, max(3, r * .12))

def cup_trophy(x, y, a=1.0, s=1.0, col=(0.96, 0.72, 0.18)):
    """gold cup with two handles, stem and plinth, so it reads as a trophy."""
    if a <= 0.01: return
    with at(x, y, s):
        c = P.c
        if not P.glow:
            for d in (-1, 1):
                c.new_path(); c.arc(x + d * 72, y - 52, 30, 0, 2 * math.pi); rgba(col, a); c.set_line_width(9); c.stroke()
        c.new_path(); c.move_to(x - 74, y - 100); c.line_to(x + 74, y - 100)
        c.curve_to(x + 70, y - 10, x + 40, y + 14, x + 12, y + 20); c.line_to(x - 12, y + 20); c.curve_to(x - 40, y + 14, x - 70, y - 10, x - 74, y - 100); c.close_path()
        rgba(col, a * (0.4 if P.glow else 1)); c.fill()
        line([(x, y + 18), (x, y + 55)], col, a, 16); line([(x - 48, y + 66), (x + 48, y + 66)], WHITE, a, 22)
        text('1', x, y - 48, 62, (0.12, 0.09, 0.02), a, 0)

def okay(x, y, t, t0, col=BLUE_L):
    """fake-acceptance beat ("and that's fine"): a tick badge that nods. Replaces the THAT'S FINE stamp, which only repeated the caption."""
    k, a = pop(t, t0, 0.18)
    if a <= 0: return
    with at(x, y, 1.25 * k, 0.10 * math.sin((t - t0) * 7) * math.exp(-(t - t0))):
        c = P.c; c.new_path(); c.arc(x, y, 78, 0, 2 * math.pi)
        rgba(col, a * (0.10 if P.glow else 0.22)); c.fill_preserve(); rgba(col, a); c.set_line_width(7); c.stroke()
        rgba(WHITE, a); 
        if not P.glow: symbol('\u2713', x, y, 105)

def door2(x, label, a=1.0, lit=0.0, col=BLUE_L):
    line([(x - 90, FLOOR), (x - 90, FLOOR - 300), (x + 90, FLOOR - 300), (x + 90, FLOOR)], WHITE, a * 0.8, 4,
         fill=((0.05 + 0.25 * lit, 0.07 + 0.35 * lit, 0.09 + 0.4 * lit), 1.0))
    text(label, x, FLOOR - 340, 30, col, a, 0.1)

TR_A, TR_B = 0.22, 0.23

def _cam(i, t):
    if i == len(SCENES): return 1.0, (960, 470)
    s, e = S(i), E(i)
    u = seg(t, s - 0.25, e + 0.25); d = 1 if i % 2 else -1
    return 1.0 + 0.12 * u, (960 + d * 140 * (u - 0.5) - 45 * math.sin(t * 1.6 + i), 470 - 22 * math.sin(t * 1.1 + i))

# ---------- auto layout guard: every scene is measured once and shrunk/shifted so its art stays inside the
# frame and below the caption band through the whole camera move ----------
SAFE = (50, 196, 1870, 1010)            # x0, y0, x1, y1 in frame pixels (caption band ends at y 180)
_FIT = {}

def _ink(i, t):
    """ink box of scene i at time t in scene coordinates."""
    import cairo
    keep, g, mm, lg, tt = P.c, P.glow, P.measure, P.log, E_T[0]
    r = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None); P.c = cairo.Context(r); P.glow = False; P.measure = True; P.log = None; E_T[0] = t
    try: SCENES[i](t)
    finally: P.c, P.glow, P.measure, P.log, E_T[0] = keep, g, mm, lg, tt
    x, y, w, h = r.ink_extents()
    return (x, y, x + w, y + h) if w > 0 and h > 0 else None

def scene_fit(i):
    """(k, dx, dy): scale about (960, FLOOR) then shift, so scene i stays inside SAFE. (1, 0, 0) when it already does."""
    if i in _FIT: return _FIT[i]
    s, e = S(i), E(i); n = 14; pts = []
    for q in range(n + 1):
        t = s + (e - s) * q / n; b = _ink(i, t)
        if b: pts.append((b, _cam(i, t)))
    def over(k, dx, dy):
        l = r = u = d = 0.0
        for (x0, y0, x1, y1), (z, (fx, fy)) in pts:
            m = lambda x, y: (960 + z * (960 + (x - 960) * k + dx - fx), 470 + z * (FLOOR + (y - FLOOR) * k + dy - fy))
            a, b = m(x0, y0); c, f = m(x1, y1)
            l = max(l, SAFE[0] - a); u = max(u, SAFE[1] - b); r = max(r, c - SAFE[2]); d = max(d, f - SAFE[3])
        return l, u, r, d
    best = (1.0, 0.0, 0.0)
    if pts and max(over(*best)) > 0:
        k = 1.0
        while k > 0.5:
            dx = dy = 0.0
            for _ in range(6):
                l, u, r, d = over(k, dx, dy); dx += (l - r) / 2 if l and r else (l - r); dy += (u - d) / 2 if u and d else (u - d)
            if max(over(k, dx, dy)) <= 1: break
            k -= 0.02
        best = (k, dx, dy)
    _FIT[i] = best; return best

def _draw(i, t, dx):
    c = P.c; z, (fx, fy) = _cam(i, t)
    c.save(); c.translate(dx, 0); c.translate(960, 470); c.scale(z, z); c.translate(-fx, -fy)
    k, ox, oy = scene_fit(0 if i == len(SCENES) else i)
    c.translate(0, oy); floor()
    c.translate(960 + ox, FLOOR); c.scale(k, k); c.translate(-960, -FLOOR)
    if i == len(SCENES): SCENES[0](0.5)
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
