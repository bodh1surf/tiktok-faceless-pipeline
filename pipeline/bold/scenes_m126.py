"""m126 People rented a pineapple for the evening - 16:9, The Real Price 11."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
PINE = (.95, .72, .18)

def pineapple(x, y, h, a=1.0, rot=0.0, brown=0.0):
    """pineapple standing on y, h tall (crown included)."""
    bc = tuple(c * (1 - .55 * brown) + (.30, .20, .10)[i] * .55 * brown for i, c in enumerate(PINE))
    oval(x, y - h * .32, h * .22, h * .32, bc, a)
    for i in range(4):
        ln(x - h * .20 + i * h * .13, y - h * .60, x - h * .08 + i * h * .08, y - h * .06, tuple(c * .8 for c in bc), a, max(3, h * .014)); ln(x + h * .20 - i * h * .13, y - h * .60, x + h * .08 - i * h * .08, y - h * .06, tuple(c * .8 for c in bc), a, max(3, h * .014))
    for i in range(7): an = -2.4 + i * .8; poly([(x - h * .05, y - h * .62), (x + h * .05, y - h * .62), (x + math.cos(an) * h * .24 + 0, y - h * .62 + math.sin(an) * h * .30 - h * .12)], (.30, .62, .30), a, 0, (.30, .62, .30))
def dinner(a=1.0):
    table(960, F - 20, 900, 190, a); candle(560, F - 230, 140, a, 0); candle(1360, F - 230, 140, a, 0)
def s0(t):
    livingroom(); k, a = pop(t, .3); dinner(1); person(430, F, 540, 'stand', look='lincoln', to='carry', u=.8); pineapple(960, F - 200, 280 * k, a)
    text('?', 1500, 440, 180, GOLD, a, outline=12); ring(1500, 450, 130, t, 1.2, .7, GOLD)
def s1(t):
    livingroom(); k, a = Q.pop(t, 1, 'expensive'); pineapple(900, F - 10, 480, 1); saletag(1350, 520, 300 * k, '£££', '', a) if False else None
    sign(1380, 520, 380 * k, '£££', a, (.95, .92, .80), RED); person(380, F, 520, 'stand', 'you', to='point', u=.7)
def s2(t):
    farm(); k, a = Q.pop(t, 2, 'greenhouses'); frect(700, 480, 1000 * k, 300, 8, (.62, .82, .86), a * .6); [ln(700 + i * 200, 480, 700 + i * 200, 780, WHITE, a, 6) for i in range(6)]
    [pineapple(780 + i * 220, F - 10, 260 * k, a) for i in range(4)]; person(300, F, 500, 'stand', 'you', to='point', u=.7)
def s3(t):
    livingroom(); k, a = Q.pop(t, 3, 'centerpiece'); dinner(1); pineapple(960, F - 200, 280 * k, a); person(330, F, 520, 'stand', look='lincoln', to='carry', u=.7); person(1620, F, 520, 'stand', look='woman', face=-1, to='carry', u=.7)
def s4(t):
    livingroom(); k, a = Q.pop(t, 4, 'nobody'); dinner(1); pineapple(960, F - 200, 280, 1)
    for x, lk, f in ((340, 'lincoln', 1), (640, 'woman', 1), (1280, 'boss', -1), (1580, 'man', -1)): person(x, F, 470, 'stand', look=lk, face=f, to='carry', u=.3)
    cross(960, 460, 110 * eo(seg(t, S(4) + .5, S(4) + 1.3)), 1, RED, 1, 18)
def s5(t):
    street(); k, a = Q.pop(t, 5, 'next'); x = 1700 - 700 * eo(seg(t, S(5) + .3, S(5) + 3.0)) + 700 * 0; frect(x - 260, F - 180, 520, 120, 10, (.50, .34, .20), a); circle(x - 170, F - 40, 50, (.25, .25, .28), a); circle(x + 170, F - 40, 50, (.25, .25, .28), a)
    pineapple(x, F - 160, 300, 1); person(420, F, 520, 'stand', 'you', to='point', u=.7); text('BACK TOMORROW', 1280, 340, 90, WHITE, a, outline=9)
def s6(t):
    livingroom(); k, a = Q.pop(t, 6, 'rotted'); stage_glow(960, F - 240, 480, GOLD, .4 * a); dinner(1); pineapple(960, F - 200, 280, 1, 0, eo(seg(t, S(6) + .3, S(6) + 3.0))); person(430, F, 520, 'stand', 'you', to='point', u=.7)
def cover(F, T):
    livingroom(); stage_glow(540, F - 360, 520, GOLD, .4); pineapple(540, F - 40, 680, 1); person(160, F, 560, 'stand', look='lincoln', to='carry', u=.8)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
