"""m88 Five dollars did what twenty did - 16:9, new kit."""
from bkit import *
from people import *
from props import *
import bkit as _bk
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):
    campus(); u = eo(seg(t, 0, .5)); person(520, F, 560, 'stand', 'you', to='carry', u=u)
    k, a = Q.pop(t, 0, 'five'); k2, a2 = Q.pop(t, 0, 'twenty')
    with at(1000, F - 150, 1): envelope(1000, F - 150, 330, 1, WHITE, 0); text('$5', 1000, F - 150, 120, GOLD, 1, outline=9)
    with at(1480, F - 150, k2): envelope(1480, F - 150, 330, a2 * .9, WHITE, 0); text('$20', 1480, F - 150, 120, GREY, a2, outline=9)
    ring(1000, F - 150, 190, t, 1.2, .7, GOLD)
def s1(t):
    campus(); o = Q.u(t, 1, 'envelope', .6); person(330, F, 440, 'stand', 'you', to='carry', u=.5)
    envelope(1000, F - 90, 460, 1, WHITE, o); k, a = Q.pop(t, 1, 'five'); k2, a2 = Q.pop(t, 1, 'twenty')
    with at(860, F - 330, k): _bk.bill(860, F - 330, 280, a, ACC, -.15, '$5')
    with at(1220, F - 300, k2): _bk.bill(1220, F - 300, 280, a2, ACC, .12, '$20')
def s2(t):
    park(night=.5); clock(960, 400, 120, 6.28 * seg(t, S(2), S(2) + 5), 1, WHITE, 1.0); stage_glow(960, 400, 300, GOLD, .3)
    person(420, F, 500, 'stand', 'you', to='point', u=.7); person(1500, F, 500, 'stand', look='friend', face=-1)
    k, a = Q.pop(t, 2, 'yourself'); k2, a2 = Q.pop(t, 2, 'someone')
    with at(700, 620, k): text('ME', 700, 620, 150, WHITE, a, outline=11)
    with at(1130, 620, k2): text('THEM', 1130, 620, 150, GOLD, a2, outline=11)
def s3(t):
    park(night=.7); stage_glow(960, F - 300, 600, GOLD, .5 * Q.u(t, 3, 'others', .6)); person(520, F, 560, 'stand', 'you', to='carry', u=.8)
    person(1400, F, 560, 'stand', look='man', face=-1, to='carry', u=.6); k, a = Q.pop(t, 3, 'others'); x = lerp(700, 1150, eo(seg(t, Q(3, 'others'), Q(3, 'others') + .8)))
    mug(x, F - 300, 220, 1)
    for i in range(4):
        q = (t * .5 + i / 4) % 1; heart(1000 + 120 * math.sin(i * 2), F - 380 - 90 * q, 70, math.sin(q * math.pi) * a)
def s4(t):
    campus(); cx = 1000; ln(cx, F, cx, F - 330, WHITE, 1, 16); ln(cx - 380, F - 330, cx + 380, F - 330, WHITE, 1, 14)
    for sx in (-380, 380): ln(cx + sx, F - 330, cx + sx, F - 250, GREY, 1, 8); frect(cx + sx - 130, F - 250, 260, 22, 8, GREY, 1)
    k, a = Q.pop(t, 4, 'five'); k2, a2 = Q.pop(t, 4, 'twenty')
    with at(cx - 380, F - 330, k): _bk.bill(cx - 380, F - 330, 300, a, ACC, 0, '$5')
    with at(cx + 380, F - 330, k2): _bk.bill(cx + 380, F - 330, 300, a2, ACC, 0, '$20')
    stage_glow(cx, F - 330, 520, GOLD, .35 * a2); person(330, F, 480, 'stand', 'you', to='point', u=.6)
def s5(t):
    park(night=.3); person(520, F, 600, 'stand', look='woman', to='point', u=.8); k, a = Q.pop(t, 5, 'giving')
    x = lerp(800, 1300, eo(seg(t, S(5) + .3, S(5) + 1.5))); coin(x, F - 330, 90 * k, 1)
    person(1500, F, 520, 'stand', look='kid', face=-1, to='carry', u=.4)
    for i in range(5):
        q = (t * .45 + i / 5) % 1; heart(1050 + 160 * math.sin(i * 2.3), F - 440 - 150 * q, 90, math.sin(q * math.pi) * Q.u(t, 5, 'lift', .5))
def s6(t):
    campus(); stage_glow(960, F - 240, 520, GOLD, .5); k, a = Q.pop(t, 6, 'coffee'); mug(1000, F, 400 * k, a)
    heart(1000, F - 160, 110, a, (.92, .30, .32)); person(430, F, 540, 'stand', 'you', to='carry', u=.7)
    with at(1000, 520, k): tick(1000, 540, 130, 1, ACC, a, 50)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
def cover(F, T): campus(); stage_glow(540, F - 260, 480, GOLD, .5); envelope(540, F - 200, 560, 1, WHITE, 0); text('$5', 540, F - 200, 220, GOLD, 1, outline=14)
