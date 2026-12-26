"""m106 Half of them never saw the gorilla - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
BALL = (.95, .55, .15)

def gorilla(x, y, h, a=1.0, thump=0.0, col=(.16, .13, .12)):
    """gorilla standing on y, h tall; thump 0..1 beats its chest."""
    oval(x - h * .26, y - h * .30, h * .09, h * .27, col, a); oval(x + h * .26, y - h * .30, h * .09, h * .27, col, a)
    oval(x - h * .12, y - h * .10, h * .09, h * .10, col, a); oval(x + h * .12, y - h * .10, h * .09, h * .10, col, a)
    oval(x, y - h * .45, h * .28, h * .30, col, a); oval(x, y - h * .78, h * .14, h * .12, col, a); oval(x, y - h * .74, h * .09, h * .06, (.30, .25, .22), a)
    circle(x - h * .05, y - h * .80, h * .015, WHITE, a); circle(x + h * .05, y - h * .80, h * .015, WHITE, a)
    if thump > 0: ln(x - h * .26, y - h * .45, x - h * .04, y - h * .50 + h * .04 * math.sin(thump * 30), col, a, h * .07); circle(x - h * .04, y - h * .50, h * .05, col, a)
def passers(t, y=F):
    xs = (360, 700, 1060, 1420); ks = ('doctor', 'rocker', 'actor', 'galton')
    for i, (x, k) in enumerate(zip(xs, ks)): person(x, y, 310, 'stand', look=k, face=1 if i < 2 else -1, to='carry', u=.5)
    q = (t * .9) % 3; i = int(q); u = q - i; xa = xs[i]; xb = xs[i + 1]
    circle(lerp(xa, xb, u), F - 170 - 90 * math.sin(u * math.pi), 26, BALL, 1)
def s0(t):
    hallway(); k, a = pop(t, .3); passers(t); gorilla(1800, F, 380, .75, 0, (.05, .05, .06))
    with at(960, 405, k): text('50%', 960, 410, 120, GOLD, a, outline=11)
    ring(1800, F - 260, 140, t, 1.2, .7, GOLD)
def s1(t):
    hallway(); passers(t); k, a = Q.pop(t, 1, 'count'); n = int(1 + 12 * seg(t, S(1) + .5, S(1) + 4.5))
    with at(960, 405, k): text(f'PASSES: {n}', 960, 400, 90, WHITE, a, outline=9)
def s2(t):
    hallway(); k, a = Q.pop(t, 2, 'gorilla'); u = eo(seg(t, Q(2, 'gorilla') - .2, Q(2, 'gorilla') + .8)); xs = (230, 520, 1400, 1690)
    for x, lk in zip(xs, ('man', 'woman', 'kid', 'friend')): person(x, F, 340, 'stand', look=lk, face=1 if x < 900 else -1)
    gorilla(960, F, 560 * k, a, eo(seg(t, Q(2, 'chest') - .1, Q(2, 'chest') + 2)))
def s3(t):
    hallway(); k, a = Q.pop(t, 3, 'half'); 
    for i in range(6): person(260 + i * 280, F, 270, 'stand', look=('man', 'woman', 'kid', 'friend', 'boss', 'woman')[i], face=1, a=(1 if i < 3 else .22))
    with at(960, 405, k): text('HALF NEVER SAW IT', 960, 410, 90, GOLD, a, outline=9)
def s4(t):
    hallway(); k, a = Q.pop(t, 4, 'sure'); person(480, F, 520, 'stand', 'you', to='think', u=.6 + .4 * math.sin(t * 5))
    box(1150, 520, 560, 330, WHITE, 1, 8, (.08, .09, .12), 14); arrow(1300, 520, 1000, 520, eo(seg(t, S(4) + .5, S(4) + 1.5)), WHITE, 1, 18); text('TAPE', 1150, 640, 70, GREY, 1, outline=6)
    text('?', 760, 330, 160, GOLD, a, outline=10)
def s5(t):
    hallway(); k, a = Q.pop(t, 5, 'looking'); stage_glow(700, F - 300, 460, WHITE, .5 * a); person(700, F, 420, 'stand', look='friend', face=1, to='carry', u=.6)
    circle(900, F - 330, 30, BALL, 1); gorilla(1300, F, 420, .55, 0, (.04, .04, .05)); person(380, F, 480, 'stand', 'you', to='point', u=.7)
def s6(t):
    hallway(); k, a = Q.pop(t, 6, 'counting'); person(430, F, 520, 'stand', 'you', to='carry', u=.7); box(700, F - 330, 220, 140, WHITE, 1, 8, (.08, .09, .12), 12); text(str(int(t * 3) % 100), 700, F - 330, 90, ACC, 1, outline=0)
    gorilla(lerp(2000, 1100, eo(seg(t, S(6) + .3, S(6) + 3.0))), F, 480, 1, 0)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
def cover(F, T): hallway(); stage_glow(540, F - 300, 480, GOLD, .4); gorilla(540, F, 700, 1, 0)
