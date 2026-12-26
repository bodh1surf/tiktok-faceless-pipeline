"""m114 The Big Mac index started as a joke - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def burger(x, y, w, a=1.0, rot=0.0):
    """burger standing on y, w wide, centred on x."""
    h = w * .55
    oval(x, y - h * .86, w * .50, h * .22, (.90, .62, .24), a); circle(x - w * .18, y - h * 1.0, w * .018, (.96, .90, .70), a); circle(x + w * .05, y - h * 1.03, w * .018, (.96, .90, .70), a); circle(x + w * .22, y - h * .98, w * .018, (.96, .90, .70), a)
    frect(x - w * .48, y - h * .70, w * .96, h * .12, h * .06, (.35, .70, .30), a); frect(x - w * .46, y - h * .60, w * .92, h * .12, h * .04, (.98, .80, .22), a)
    frect(x - w * .45, y - h * .50, w * .90, h * .20, h * .10, (.40, .22, .12), a); frect(x - w * .48, y - h * .32, w * .96, h * .10, h * .05, (.85, .30, .25), a)
    oval(x, y - h * .12, w * .50, h * .16, (.88, .58, .22), a)
def tag(x, y, w, s, a=1.0, col=GOLD, fs=None):
    frect(x - w / 2, y - w * .24, w, w * .48, 8, (.10, .11, .15), a); frect(x - w / 2 + 6, y - w * .24 + 6, w - 12, w * .48 - 12, 6, col, a)
    text(s, x, y, fs or w * .30, (.10, .10, .12), a, outline=0)
def s0(t):
    diner(); k, a = pop(t, .3); person(430, F, 540, 'stand', 'you', to='carry', u=.8); receipt(620, F - 330, 150, 1, '$9.95', .1)
    burger(1250, F - 10, 620 * k, a); text('?', 1250, 400, 200, GOLD, a, outline=12); ring(1250, 420, 160, t, 1.2, .7, GOLD)
def s1(t):
    office(); k, a = Q.pop(t, 1, 'currencies'); person(420, F, 540, 'stand', 'you', to='point', u=.7); newspaper(1150, F - 360, 440 * k, a, 'THE ECONOMIST', .04)
    for i, c in enumerate(('$', '£', '€', '¥')): text(c, 1600, 380 + i * 110, 100, GOLD, a, outline=8)
def s2(t):
    diner(); k, a = Q.pop(t, 2, 'priced'); burger(960, F - 10, 560, 1)
    for i, (s, x) in enumerate((('$5', 430), ('$6', 1500), ('$2', 960))): tag(x, 450 + 90 * (i == 2), 240 * (.85 + .15 * eo(seg(t, S(2) + .3 + .5 * i, S(2) + .9 + .5 * i))), s, 1, GOLD, 78)
    person(180, F, 480, 'stand', 'you', to='point', u=.7)
def s3(t):
    office(); k, a = Q.pop(t, 3, 'cheap'); burger(560, F - 10, 420, 1); burger(1360, F - 10, 420, 1); tag(560, 480, 220, '$6', 1); tag(1360, 480, 220, '$2', a, ACC)
    text('CHEAP?', 960, 340, 130, GOLD, a, outline=10); person(190, F, 420, 'stand', 'you', to='point', u=.6)
def s4(t):
    diner(); k, a = Q.pop(t, 4, 'sixty'); burger(520, F - 10, 380, 1); burger(1400, F - 10, 520, 1)
    tag(520, 440, 300 * k, '67c', a, ACC); tag(1400, 440, 300 * k, '$6+', a, GOLD); person(960, F, 420, 'stand', 'you', to='point', u=.7)
def s5(t):
    office(); k, a = Q.pop(t, 5, 'textbooks'); person(420, F, 540, 'stand', 'you', to='carry', u=.7); tome(1150, F - 150, 300 * k, a); burger(1150, F - 120, 200 * k, a); books(1650, F - 20, 280, 4, a)
def s6(t):
    diner(); k, a = Q.pop(t, 6, 'burgernomics'); stage_glow(960, F - 300, 560, GOLD, .5 * a); burger(960, F - 10, 440, 1); person(260, F, 500, 'stand', 'you', to='point', u=.7)
    text('BURGERNOMICS', 1000, 470, 110, GOLD, a, outline=11)
def cover(F, T):
    diner(); stage_glow(540, F - 320, 520, GOLD, .4); burger(540, F - 10, 800, 1); person(150, F, 560, 'stand', 'you', to='point', u=.7)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
