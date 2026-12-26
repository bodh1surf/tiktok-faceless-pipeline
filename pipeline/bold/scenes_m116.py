"""m116 An Italian bank lends money against cheese - 16:9, The Real Price 10."""
from bkit import *
from people import *
from props import *
import bkit as _bk
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
RIND = (.88, .70, .30)

def cheese(x, y, w, a=1.0, rot=0.0, gold=False):
    """wheel of parmesan seen from the side, standing on y, w wide, centred on x."""
    h = w * .46; c = RIND if not gold else GOLD
    oval(x, y - h * .5, w * .5, h * .5, tuple(v * .8 for v in c), a); frect(x - w * .5, y - h * .95, w, h * .90, h * .25, c, a)
    oval(x, y - h * .95, w * .5, h * .10, tuple(min(1, v * 1.12) for v in c), a)
    for i in range(3): ln(x - w * .4, y - h * (.3 + .22 * i), x + w * .4, y - h * (.3 + .22 * i), tuple(v * .82 for v in c), a, max(3, w * .012))
def rack(x, y, w, rows, cols, a=1.0, t=1.0):
    cw = w / cols
    for r in range(rows):
        frect(x - w / 2 - 8, y - r * cw * .62 - 6, w + 16, 12, 3, (.45, .32, .20), a)
        for c in range(cols):
            if (r * cols + c) < t * rows * cols: cheese(x - w / 2 + cw * (c + .5), y - r * cw * .62 - 6, cw * .92, a)
def vault(x, y, r, a=1.0, openp=0.0):
    circle(x, y, r * 1.08, (.30, .32, .36), a); circle(x, y, r, (.55, .58, .64), a); circle(x, y, r * .72, (.42, .45, .50), a)
    for i in range(3): ln(x, y, x + r * .6 * math.cos(i * 2.094 + openp * 3), y + r * .6 * math.sin(i * 2.094 + openp * 3), (.85, .86, .90), a, max(8, r * .06))
    circle(x, y, r * .14, (.85, .86, .90), a)
def s0(t):
    office(); k, a = pop(t, .3); rack(1350, F - 20, 760, 3, 4, 1); person(430, F, 540, 'stand', 'you', to='carry', u=.8); notebook(700, F - 330, 170, 1, 1, .1)
    text('BANK', 800, 340, 110, WHITE, a, outline=9)
    for i, c in enumerate(((.10, .55, .25), (.95, .95, .95), (.82, .15, .18))): frect(930 + i * 44, 300, 44, 80, 0, c, a)
    text('?', 1500, 350, 150, GOLD, a, outline=11); ring(1500, 370, 100, t, 1.2, .7, GOLD)
def s1(t):
    office(); k, a = Q.pop(t, 1, 'wheels'); person(380, F, 540, 'push', look='man', to='carry', u=.6)
    cheese(900 + 20 * math.sin(t * 2), F, 320 * k, a); calendar(1500, 540, 360 * k, a) if False else None; text('1+ YEAR', 1500, 520, 130, GOLD, a, outline=10)
def s2(t):
    office(); k, a = Q.pop(t, 2, 'bills'); cheese(1100, F, 420, 1); [bill(1000 + i * 90, F - 230 - i * 70, 200 * k, a, -.3 + i * .15, '$') for i in range(4)] if False else None
    for i in range(4): _bk.bill(980 + i * 110, F - 360 - 50 * i, 190 * k, a, ACC, -.25 + i * .15, '')
    person(430, F, 520, 'stand', 'you', to='point', u=.7)
def s3(t):
    office(); k, a = Q.pop(t, 3, 'collateral'); cheese(1100, F, 460, 1); stamp('COLLATERAL', 1100, F - 280, 380 * k, 1.0, -.14); person(430, F, 540, 'stand', look='boss', to='carry', u=.7)
def s4(t):
    office(); k, a = Q.pop(t, 4, 'warehouses'); rack(1180, F - 20, 1200, 3, 6, 1, seg(t, S(4) + .4, S(4) + 3.0)); person(250, F, 480, 'stand', 'you', to='point', u=.7)
    text('100,000s', 1180, 330, 100, GOLD, a, outline=10)
def s5(t):
    office(); k, a = Q.pop(t, 5, 'sells'); cheese(1100, F, 420, 1); person(480, F, 540, 'stand', look='boss', to='carry', u=.7); desk(1620, F, 300)
    text('SOLD', 1600, 420, 150, ACC, a, outline=11)
def s6(t):
    office(); k, a = Q.pop(t, 6, 'vault'); stage_glow(1150, F - 250, 480, GOLD, .5 * a); vault(1150, F - 270, 170, 1, seg(t, S(6), S(6) + 2)); cheese(1150, F - 60, 300 * k, a, 0, True); person(420, F, 540, 'stand', 'you', to='point', u=.7)
def cover(F, T):
    office(); stage_glow(540, F - 400, 520, GOLD, .4); vault(540, F - 520, 330, 1, 0); cheese(540, F - 120, 520, 1, 0, True); person(170, F, 540, 'stand', 'you', to='point', u=.7)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
