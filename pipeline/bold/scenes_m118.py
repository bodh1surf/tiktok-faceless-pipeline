"""m118 A fly cut airport spills by eighty percent - 9:16, What People Really Do 20."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
PORC = (.90, .92, .94)

def fly(x, y, s, a=1.0, wing=0.0):
    oval(x, y, s * .5, s * .35, (.06, .06, .08), a); oval(x - s * .35, y - s * .3, s * .35, s * .18, (.55, .60, .70), a * .8); oval(x + s * .35, y - s * .3, s * .35, s * .18, (.55, .60, .70), a * .8)
def urinal(x, y, w, a=1.0, f=1.0):
    """wall urinal, y = its bottom; w wide"""
    h = w * 1.6; frect(x - w * .5, y - h, w, h, w * .30, PORC, a); frect(x - w * .36, y - h * .82, w * .72, h * .62, w * .22, (.62, .65, .70), a)
    frect(x - w * .06, y - h * 1.06, w * .12, h * .08, 4, (.60, .62, .66), a)
    fly(x, y - h * .50, w * .22 * f, a)
def s0(t):
    bareroom(); k, a = pop(t, .3); person(230, F, 520, 'stand', 'you', to='point', u=.8); urinal(730, F - 240, 300 * k, a)
    with at(CX, 575, k): text('-80%', CX, 575, 170, GOLD, a, outline=14)
    ring(730, F - 640, 150, t, 1.2, .7, GOLD)
def s1(t):
    airport(); k, a = Q.pop(t, 1, 'airport'); person(230, F, 520, 'stand', 'you', to='point', u=.7); fly(780, F - 330, 120 * k, a)
    sign(700, 800, 480 * k, 'SCHIPHOL', a, (.10, .30, .55), WHITE, 0); text('AMSTERDAM', 700, 980, 90, GOLD, a, outline=8)
def s2(t):
    bareroom(); k, a = Q.pop(t, 2, 'aimed'); person(230, F, 520, 'stand', 'you', to='point', u=.7); urinal(740, F - 240, 300, 1)
    arrow(420, F - 640, 600, F - 640, k, ACC, 1, 18); oval(740, F + 10, 200, 26, (.55, .60, .65), .35 * k)
def s3(t):
    bareroom(); k, a = Q.pop(t, 3, 'cleaning'); person(230, F, 520, 'stand', 'you', to='point', u=.7)
    mop(740, F - 20, 480 * k, a); cross(740, F - 300, 240, eo(seg(t, S(3) + .6, S(3) + 1.4)), RED, 1, 28); coin(CX, 650, 90 * k, a)
def s4(t):
    bareroom(); k, a = Q.pop(t, 4, 'target'); person(230, F, 520, 'stand', 'you', to='point', u=.7); urinal(740, F - 240, 300, 1)
    for i, r in enumerate((150, 100, 52)): circle(740, F - 640, r * k, (.85, .20, .22) if i % 2 == 0 else WHITE, .55 * a)
def s5(t):
    bareroom(); k, a = Q.pop(t, 5, 'mess'); person(230, F, 520, 'stand', 'you', to='point', u=.7); v = 100 - 80 * eo(seg(t, S(5) + .3, S(5) + 2.4))
    text(f'{int(v)}%', 740, 680, 230, GOLD if v > 25 else ACC, 1, outline=16); fly(740, 940, 90 * k, a)
def s6(t):
    bareroom(); k, a = Q.pop(t, 6, 'bug'); stage_glow(CX, 760, 560, GOLD, .5 * a); person(220, F, 520, 'stand', 'you', to='point', u=.7)
    frect(CX - 230, 560, 460 * k, 340 * k, 14, (.93, .90, .80), a); fly(CX + 10, 730, 150 * k, a)
def cover(F, T):
    bareroom(); stage_glow(CX, F - 500, 520, GOLD, .4); urinal(CX + 40, F - 100, 300, 1); person(220, F, 600, 'stand', 'you', to='point', u=.8)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
