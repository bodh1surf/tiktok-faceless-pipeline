"""m120 Photos of eyes made people pay nearly triple - 9:16, What People Really Do 21."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def eyes(x, y, w, a=1.0, look=0.0):
    h = w * 1.15; frect(x - w / 2, y - h / 2, w, h, 10, (.12, .13, .18), a); frect(x - w / 2 + 10, y - h / 2 + 10, w - 20, h - 20, 6, (.85, .78, .64), a)
    for s in (-1, 1):
        ex = x + s * w * .22; ey = y - h * .04; oval(ex, ey, w * .17, w * .10, WHITE, a); circle(ex + look * w * .05, ey, w * .065, (.25, .30, .45), a); circle(ex + look * w * .05, ey, w * .03, (.02, .02, .04), a)
        ln(ex - w * .17, ey - w * .13, ex + w * .17, ey - w * .13, (.20, .14, .10), a, max(5, w * .03))
def flowers(x, y, w, a=1.0):
    h = w * 1.15; frect(x - w / 2, y - h / 2, w, h, 10, (.12, .13, .18), a); frect(x - w / 2 + 10, y - h / 2 + 10, w - 20, h - 20, 6, (.82, .92, .96), a)
    for i, c in enumerate(((.90, .35, .45), (.98, .80, .25), (.60, .40, .85))):
        fx = x + (i - 1) * w * .26; ln(fx, y + h * .35, fx, y + h * .02, (.25, .55, .30), a, max(4, w * .02))
        for k in range(5): an = k * 1.257; circle(fx + math.cos(an) * w * .07, y + h * .0 + math.sin(an) * w * .07, w * .055, c, a)
        circle(fx, y, w * .04, (.98, .90, .40), a)
def hbox(x, y, w, a=1.0):
    h = w * .9; frect(x - w / 2, y - h, w, h, 12, (.45, .30, .18), a); frect(x - w * .28, y - h * .78, w * .56, h * .08, 3, (.06, .05, .05), a)
def stack(x, y, n, a=1.0, w=90):
    for i in range(n): oval(x, y - i * 14, w * .5, w * .15, GOLD if i % 2 == 0 else (.85, .68, .15), a)
def s0(t):
    office(); k, a = pop(t, .3); person(230, F, 520, 'stand', 'you', to='carry', u=.8); coin(430, F - 330, 62, 1, GOLD, '£')
    eyes(760, 800, 360 * k, a, math.sin(t * 2)); hbox(760, F - 20, 260, 1)
    with at(CX, 600, k): pass
    text('x2.76', 770, 1060, 150, GOLD, a, outline=11)
def s1(t):
    office(); k, a = Q.pop(t, 1, 'honesty'); person(230, F, 520, 'stand', 'you', to='carry', u=.7); hbox(700, F - 20, 300 * k, a); kettle(960, F - 100, 160, a) if False else None
    mug(900, F - 120, 150, a); mug(830, F - 40, 140, a)
def s2(t):
    office(); k, a = Q.pop(t, 2, 'switched'); person(230, F, 520, 'stand', 'you', to='point', u=.7); u = seg(t, S(2) + 1.5, S(2) + 2.0)
    (flowers if u < .5 else eyes)(740, 800, 340, 1); hbox(740, F - 20, 240, 1)
def s3(t):
    office(); k, a = Q.pop(t, 3, 'times'); person(230, F, 520, 'stand', 'you', to='point', u=.7)
    stack(600, F - 40, 3, 1); stack(860, F - 40, int(3 + 6 * eo(seg(t, S(3) + .5, S(3) + 2.0))), 1); text('x3', 860, 640, 200, GOLD, a, outline=14)
    eyes(860, 860, 220, 1)
def s4(t):
    office(); k, a = Q.pop(t, 4, 'same'); person(230, F, 520, 'stand', 'you', to='point', u=.7); mug(540, F - 120, 170, 1); mug(720, F - 120, 170, 1); mug(900, F - 120, 170, 1)
    text('SAME', 720, 640, 120, WHITE, a, outline=12)
def s5(t):
    office(); k, a = Q.pop(t, 5, 'watching'); person(230, F, 520, 'stand', 'you', to='point', u=.7); eyes(760, 800, 360, 1, -.8 + .4 * math.sin(t * 2)); hbox(760, F - 20, 260, 1)
def s6(t):
    office(); k, a = Q.pop(t, 6, 'eyes'); stage_glow(760, F - 300, 480, GOLD, .5 * a); person(230, F, 520, 'stand', 'you', to='carry', u=.7); hbox(760, F - 20, 280, 1)
    u = seg(t, S(6) + .4, S(6) + 1.6); coin(760, 860 + 380 * eo(u), 62, 1, GOLD, '£')
def cover(F, T):
    office(); stage_glow(CX, F - 500, 520, GOLD, .4); eyes(CX + 80, F - 560, 400, 1); hbox(CX + 80, F - 20, 300, 1); person(170, F, 560, 'stand', 'you', to='carry', u=.8)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
