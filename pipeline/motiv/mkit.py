"""mkit: shared scene kit for motivxmab videos m20+.
Usage in a scenes file:  from mkit import *   ...define s0..sN...   SCENES = [...]; register(SCENES)"""
import math
from engine import *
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

def _draw(i, t, dx):
    c = P.c; z, (fx, fy) = _cam(i, t)
    c.save(); c.translate(dx, 0); c.translate(960, 470); c.scale(z, z); c.translate(-fx, -fy)
    floor()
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
