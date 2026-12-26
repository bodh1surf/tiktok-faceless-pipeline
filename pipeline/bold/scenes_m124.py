"""m124 He charges ten thousand yen to do nothing - 16:9, People You Know 12."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def bench(x, y, w, a=1.0):
    frect(x - w / 2, y - w * .30, w, w * .06, 4, (.55, .38, .22), a); frect(x - w / 2, y - w * .17, w, w * .06, 4, (.55, .38, .22), a)
    frect(x - w / 2 + 14, y - w * .44, w - 28, w * .05, 4, (.55, .38, .22), a); frect(x - w / 2 + 14, y - w * .36, w - 28, w * .05, 4, (.55, .38, .22), a)
    for sx in (-1, 1): ln(x + sx * w * .42, y - w * .30, x + sx * w * .42, y, (.30, .30, .34), a, 10)
def seesaw(x, y, w, a=1.0, tilt=0.0):
    poly([(x - w * .08, y), (x + w * .08, y), (x, y - w * .16)], (.40, .40, .46), a, 0, (.40, .40, .46))
    ex = w * .5 * math.cos(tilt); ey = w * .5 * math.sin(tilt); ln(x - ex, y - w * .16 + ey, x + ex, y - w * .16 - ey, (.85, .60, .25), a, 14)
    return (x - ex, y - w * .16 + ey), (x + ex, y - w * .16 - ey)
def tally(x, y, n, a=1.0):
    for i in range(n):
        gx = i // 5; k = i % 5; bx = x + gx * 70
        if k < 4: ln(bx + k * 12, y, bx + k * 12, y + 60, WHITE, a, 5)
        else: ln(bx - 6, y + 50, bx + 54, y + 10, WHITE, a, 5)
def s0(t):
    park(); k, a = pop(t, .3); bench(560, F, 460, 1); person(560, F - 50, 440, 'sit', look='man', to='carry', u=.4)
    sign(1250, 560, 360 * k, 'RENT ME', a, (.95, .92, .80), RED); text('¥10,000', 1250, 760, 120, GOLD, a, outline=10); ring(1250, 700, 220, t, 1.2, .7, GOLD)
def s1(t):
    street(); k, a = Q.pop(t, 1, 'rents'); person(520, F, 540, 'stand', look='man', to='carry', u=.7); sign(1100, 540, 420 * k, 'FOR RENT', a, (.95, .92, .80), RED)
    text('JAPAN', 1500, 640, 130, WHITE, a, outline=10)
def s2(t):
    street(); k, a = Q.pop(t, 2, 'wave'); train(1250, F, 520 * k, a) if False else None
    frect(900, F - 380, 900 * k, 300, 24, (.70, .74, .80), a); [frect(960 + i * 220, F - 330, 160, 130, 12, (.20, .26, .36), a) for i in range(3)]
    person(520, F, 540, 'stand', look='man', to='cheer', u=.7); text('BYE!', 1300, 380, 120, GOLD, a, outline=10)
def s3(t):
    park(); k, a = Q.pop(t, 3, 'client'); p1, p2 = seesaw(960, F - 30, 820, 1, .25 * math.sin(t * 2.4)); person(p1[0] + 40, p1[1] + 6, 330, 'sit', look='man', face=1); person(p2[0] - 40, p2[1] + 6, 330, 'sit', look='woman', face=-1)
def s4(t):
    office(); k, a = Q.pop(t, 4, 'thousand'); person(380, F, 540, 'stand', look='man', to='point', u=.7); text('4,000', 1250, 420, 210, GOLD, a, outline=14); text('JOBS', 1250, 560, 110, WHITE, a, outline=10); tally(1000, 650, int(40 * seg(t, S(4) + .4, S(4) + 3.5)), a)
def s5(t):
    office(); k, a = Q.pop(t, 5, 'times'); n = int(270 * eo(seg(t, S(5) + .4, S(5) + 3.0))); person(380, F, 540, 'stand', look='man', to='carry', u=.7); person(900, F, 520, 'stand', look='woman', face=-1, to='point', u=.5)
    text(str(n), 1500, 480, 260, GOLD, a, outline=16); text('TIMES', 1500, 650, 110, WHITE, a, outline=10)
def s6(t):
    park(); k, a = Q.pop(t, 6, 'person'); stage_glow(960, F - 200, 520, GOLD, .5 * a); bench(960, F, 640, 1); person(840, F - 50, 440, 'sit', look='man', to='carry', u=.4); person(1100, F - 50, 440, 'sit', look='woman', face=-1, to='carry', u=.4)
def cover(F, T):
    park(); stage_glow(540, F - 300, 520, GOLD, .4); bench(540, F, 700, 1); person(540, F - 50, 520, 'sit', look='man', to='carry', u=.4)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
