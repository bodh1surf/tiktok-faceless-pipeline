"""m112 She climbed Everest at seventy-three - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def flag(x, y, h, a=1.0, col=(.85, .20, .22), t=0.0):
    ln(x, y, x, y - h, (.80, .80, .82), a, max(5, h * .03)); w = h * .5
    poly([(x, y - h), (x + w, y - h * .9 + 6 * math.sin(t * 5)), (x, y - h * .72)], col, a, 0, col)
def axe(x, y, L, a=1.0, rot=-1.0):
    ex, ey = x + L * math.cos(rot), y + L * math.sin(rot); ln(x, y, ex, ey, (.55, .38, .22), a, 9); ln(ex - 40, ey + 12, ex + 40, ey - 12, (.80, .82, .86), a, 12)
def peaks(x, y, w, a=1.0):
    poly([(x - w / 2, y), (x - w * .1, y - w * .42), (x + w * .05, y - w * .30), (x + w * .22, y - w * .52), (x + w / 2, y)], (.80, .84, .90), a, 0, (.80, .84, .90))
    poly([(x + w * .22, y - w * .52), (x + w * .14, y - w * .36), (x + w * .24, y - w * .33), (x + w * .30, y - w * .38)], WHITE, a, 0, WHITE)
def s0(t):
    snowhill(a=1.0, jump=False); k, a = pop(t, .3); person(520, F, 560, 'stand', look='hiker', to='point', u=.8); flag(700, F - 20, 380, 1, (.85, .20, .22), t)
    with at(1450, 460, k): text('73', 1450, 460, 400, GOLD, a, outline=20)
    ring(1450, 450, 240, t, 1.2, .7, GOLD)
def s1(t):
    office(); k, a = Q.pop(t, 1, 'government'); desk(1000, F, 480); person(900, F, 520, 'sit', look='woman', to='carry', u=.7); chair(900, F, 1, 1)
    frect(1120 - 170 * k, F - 390, 340 * k, 220 * k, 6, (.95, .94, .88), a); [ln(1120 - 130 * k, F - 350 + i * 36 * k, 1120 + 130 * k, F - 350 + i * 36 * k, GREY, a, 6) for i in range(3)]; stamp('APPROVED', 1120, F - 260, 360 * k, 1.0, -.14); peaks(1580, 540, 360 * k, a)
def s2(t):
    snowhill(a=1.0, jump=False); k, a = Q.pop(t, 2, 'climbing'); person(540, F, 540, 'walk', look='hiker', u=.8); axe(760, F - 160, 330 * k, a, -1.0)
    shoes(1300, F - 30, 220 * k, a) if False else None; text('AGE 28', 1400, 480, 130, WHITE, a, outline=10)
def s3(t):
    snowhill(a=1.0, jump=False); k, a = Q.pop(t, 3, 'oldest'); person(480, F, 540, 'stand', look='hiker', to='cheer', u=.8); flag(1000, F - 40, 420 * k, a, (.85, .20, .22), t)
    with at(1480, 450, k): text('63', 1480, 450, 380, GOLD, a, outline=20)
def s4(t):
    snowhill(a=1.0, jump=False); k, a = Q.pop(t, 4, 'again'); u = eo(seg(t, S(4) + .6, S(4) + 1.6)); person(460, F, 540, 'stand', look='hiker', to='point', u=.8)
    flag(980, F - 40, 400, 1, (.85, .20, .22), t); flag(1180, F - 40, 400 * u, u, (.20, .50, .85), t); text('10 YEARS', 1560, 520, 100, WHITE, a, outline=10)
def s5(t):
    snowhill(a=1.0, jump=False); k, a = Q.pop(t, 5, 'record'); stage_glow(1100, F - 300, 460, GOLD, .5 * a); person(480, F, 500, 'stand', look='hiker', to='point', u=.8)
    medal(1100, F - 250, 260 * k, a, '73'); flag(1500, F - 40, 380, 1, (.85, .20, .22), t)
def s6(t):
    office(); k, a = Q.pop(t, 6, 'view'); stage_glow(1100, F - 400, 520, GOLD, .4 * a); person(420, F, 540, 'stand', look='woman', to='point', u=.8)
    frect(900, 400, 760, 360, 12, (.10, .14, .22), 1); peaks(1280, 740, 740 * k, a); frect(1260, 400, 12, 360, 0, (.30, .32, .38), 1)
def cover(F, T):
    snowhill(a=1.0, jump=False); stage_glow(CX, F - 400, 520, GOLD, .4); person(380, F, 560, 'stand', look='hiker', to='point', u=.8); flag(760, F - 20, 480, 1)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
