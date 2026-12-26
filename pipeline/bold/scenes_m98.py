"""m98 Owning a mug doubled its price - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def tag(x, y, w, s, a=1.0, col=GOLD, rot=0.0, fs=.36):
    with at(x, y, 1, rot): box(x, y, w, w * .46, col, a, 7, (.10, .10, .13), 12); text(s, x, y, w * fs, col, a, outline=0)
def s0(t):
    classroom(''); k, a = pop(t, .3); y = table(960, F, 900, 170)
    mug(960, y, 330 * k, 1); tag(1500, 560, 330, '$5.25', a); tag(450, 560, 420, '$2.25-2.75', a, GREY, 0, .17)
    ring(960, y - 250, 190, t, 1.2, .7, GOLD)
def s1(t):
    classroom(''); person(330, F, 520, 'stand', look='woman', to='carry', u=.6); k, a = Q.pop(t, 1, 'mug')
    x = lerp(520, 960, eo(seg(t, S(1) + .6, S(1) + 1.5))); mug(x, F - 250, 200 * k, 1)
    person(1060, F, 520, 'stand', 'you', face=-1, to='carry', u=.7); person(1560, F, 500, 'stand', look='friend', face=-1, to='slump', u=Q.u(t, 1, 'nothing', .6))
def s2(t):
    classroom(''); k, a = Q.pop(t, 2, 'owners'); k2, a2 = Q.pop(t, 2, 'buyers'); person(380, F, 520, 'stand', 'you', to='carry', u=.7); person(1540, F, 520, 'stand', look='friend', face=-1, to='carry', u=.7)
    mug(700, F - 150, 280, 1); mug(1220, F - 150, 280, 1)
    with at(700, 400, k): tag(700, 400, 280, 'SELL', a, GOLD)
    with at(1220, 400, k2): tag(1220, 400, 280, 'BUY', a2, ACC)
def s3(t):
    classroom(''); k, a = Q.pop(t, 3, 'five'); stage_glow(960, F - 300, 600, GOLD, .4 * a); person(330, F, 520, 'stand', 'you', to='carry', u=.7)
    mug(900, F, 370, 1)
    with at(1450, 450, k): tag(1450, 450, 520, '$5.25', a, GOLD)
def s4(t):
    classroom(''); k, a = Q.pop(t, 4, 'offered'); person(1560, F, 520, 'stand', look='friend', face=-1, to='carry', u=.6); mug(900, F, 370, 1)
    s = 1 - .3 * eo(seg(t, S(4) + .5, S(4) + 2.5))
    with at(450, 480, s): tag(450, 480, 600, '$2.25-2.75', a, GREY, 0, .16)
    coin(1180, F - 260, 70, a); coin(1260, F - 200, 55, a)
def s5(t):
    classroom(''); k, a = Q.pop(t, 5, 'double'); mug(520, F, 380, 1); mug(1280, F, 380, 1)
    with at(520, 420, 1): tag(520, 420, 440, '$2.25-2.75', 1, GREY, 0, .17)
    with at(1280, 420, k): tag(1280, 420, 300, '$5.25', a, GOLD)
    text('×2', 900, 300, 130, GOLD, a, outline=11); person(900, F, 340, 'stand', 'you', to='carry', u=.7)
def s6(t):
    classroom(''); k, a = Q.pop(t, 6, 'worth'); person(430, F, 560, 'stand', 'you', to='cheer', u=.7)
    for i, (f, x) in enumerate(((lambda x, y, w, a: shoes(x, y, w, RED, a), 920), (lambda x, y, w, a: mug(x, y, w, a), 1250), (lambda x, y, w, a: books(x, y, w, 4, a), 1580))):
        f(x, F, 260, 1); tag(x, F - 330, 240, '$$$', a, GOLD)
def s7(t):
    classroom(''); k, a = Q.pop(t, 7, 'stranger'); person(380, F, 520, 'stand', 'you', to='point', u=.7); person(1480, F, 540, 'stand', look='man', face=-1, to='carry', u=.7)
    mug(900, F, 360, 1); u = eo(seg(t, S(7) + .8, S(7) + 2.0)); tag(1180, 330, 520 * (1 - .3 * u), '$2.25-2.75', a, GREY, 0, .16)
    coin(1180, F - 250, 70 * k, 1)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
def cover(F, T): classroom(''); stage_glow(540, F - 260, 480, GOLD, .5); mug(540, F, 700, 1); tag(540, F - 850, 460, '$5.25', 1, GOLD)
