"""m82 The quiet kid now signs the checks - 16:9 story, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def resume(x, y, w, a=1.0, rot=0.0):
    with at(x, y, 1, rot):
        box(x, y - w * .7, w, w * 1.4, (.72, .70, .64), a, 5, (.95, .94, .90), 8); circle(x - w * .22, y - w * 1.05, w * .1, (.5, .5, .55), a)
        for i in range(5): ln(x - w * .35, y - w * .8 + i * w * .17, x + w * (.35 - .12 * (i % 2)), y - w * .8 + i * w * .17, (.45, .45, .48), a, 6)
def s0(t):
    office(); u = eo(seg(t, 0, .5)); y = F; desk(1330, y, 520); chair(1040, y, 1, -1)
    person(1040, F, 540, 'sit', look='boss', face=-1, to='carry', u=.5); pencil(1250, F - 190, 260, 1, -.3)
    person(480, F, 560, 'stand', 'you', to='carry', u=u); resume(640, F - 250, 170, 1, .05)
    k, a = pop(t, .4)
    with at(800, 500, k): tick(800, 520, 150, 1, ACC, a, 50)
    ring(1250, F - 190, 160, t, 1.2, .7, GOLD)
def s1(t):
    classroom(''); xs = (420, 820)
    for x in xs: desk(x, w=300); person(x - 120, F, 400, 'sit', look='kid', to='talk', u=.5 + .5 * math.sin(t * 6))
    desk(1560, w=300); person(1440, F, 400, 'sit', look='friend', to='slump', u=.9)
    k, a = Q.pop(t, 1, 'nobody')
    with at(500, 360, k): bubble('HA HA', 500, 360, 330, 120, a, tail=-1)
def s2(t):
    classroom(''); person(430, F, 560, 'stand', look='woman', to='carry', u=.6, face=1); person(1490, F, 560, 'stand', look='friend', to='carry', u=.6, face=-1)
    u = Q.u(t, 2, 'handed', .6); x = lerp(560, 1360, eo(seg(t, Q(2, 'handed'), Q(2, 'handed') + .8)))
    stage_glow(960, F - 300, 520, GOLD, .35 * Q.u(t, 2, 'pencil', .5)); k, a = Q.pop(t, 2, 'pencil')
    with at(x, F - 300, k): pencil(x, F - 300, 820, a, -.12)
def s3(t):
    office(); person(520, F, 560, 'sit', look='woman', to='slump', u=.8); chair(520, F, 1, 1)
    for i in range(4):
        k, a = pop(t, S(3) + .3 + .25 * i)
        with at(1000 + i * 8, F - 90 - i * 26, k): resume(1000 + i * 8, F - 60 - i * 40, 200, a, .05 * i)
    k0, a0 = pop(t, S(3) + 1.2)
    with at(1000, F - 300, k0): cross(1000, F - 300, 150, 1, RED, a0, 40)
    k, a = Q.pop(t, 3, 'glass'); building(1560, F, 340, 6, a, (.34, .50, .62), name='')
def s4(t):
    office(); o = eo(seg(t, S(4) + .2, S(4) + .9)); door(1500, F, 300, 520, 1, WHITE, o, True)
    person(500, F, 560, 'stand', look='woman', face=1, to='think', u=.5)
    p = eo(seg(t, S(4) + .7, S(4) + 2.2)); person(lerp(1500, 960, p), F, 560, 'walk' if p < .98 else 'stand', look='boss', face=-1, a=o)
def s5(t):
    office(); stage_glow(960, F - 300, 600, GOLD, .45); person(330, F, 540, 'stand', look='boss', to='point', u=.6); person(1590, F, 540, 'stand', look='woman', face=-1, to='think', u=.5)
    k, a = Q.pop(t, 5, 'pencil')
    with at(960, F - 300, k): pencil(960, F - 300, 1000, a, -.1)
def s6(t):
    office(); y = table(960, F, 700, 190); person(430, F, 560, 'stand', look='boss', to='point', u=.4); person(1490, F, 560, 'stand', look='woman', face=-1, to='carry', u=.6)
    x = lerp(1250, 700, eo(seg(t, S(6) + .5, S(6) + 1.5))); resume(x, y - 10, 200, 1); pencil(960, y - 12, 220, 1, .1)
    k, a = Q.pop(t, 6, 'afternoon'); tick(960, 430, 200 * k, 1, ACC, a, 60)
def s7(t):
    livingroom(night=.8); stage_glow(960, F - 300, 680, GOLD, .5); k, a = Q.pop(t, 7, 'kind')
    with at(960, F - 300, k): pencil(960, F - 260, 600, a, -1.3)
    person(430, F, 430, 'stand', look='boss'); person(1490, F, 430, 'stand', look='woman', face=-1)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
def cover(F, T): office(); stage_glow(540, F - 260, 460, GOLD, .5); person(260, F, 560, 'stand', look='kid', to='carry', u=.6); pencil(700, F - 300, 760, 1, -.25)
