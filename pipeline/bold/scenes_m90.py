"""m90 Buffett made ninety-nine percent after fifty - 9:16, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
BX, BW, BT = 760, 170, 700          # bar centre x, width, top y
def bar(frac, a=1.0, glow=0.0):
    bh = F - BT
    if not P.glow:
        rrect(BX - BW / 2, BT, BW, bh, 26); rgba((.12, .12, .14), a); P.c.fill_preserve(); rgba(WHITE, a * .5); P.c.set_line_width(5); P.c.stroke()
    h = max(10, bh * frac)
    rrect(BX - BW / 2, F - h, BW, h, 26); rgba(GOLD, a); P.c.fill()
    if glow: stage_glow(BX, F - h, 260, GOLD, glow)
def age(n, a=1.0, col=WHITE, k=1.0):
    with at(300, 960, k): text(str(int(n)), 300, 960, 330, col, a, outline=18); text('AGE', 300, 1170, 110, GREY, a, outline=8)
def kidfig(x=BX - 150, h=270): person(x, F, h, 'stand', look='man', face=1)
def s0(t):
    k, a = Q.pop(t, 0, 'ninety'); age(50, 1, WHITE, pop(t, .4)[0]); j = seg(t, 1.2, 1.5); bar(.03 + .0 * j)
    kidfig(); k2, a2 = pop(t, .9)
    with at(BX, BT - 90, k2): text('?', BX, BT - 90, 260, GOLD, a2, outline=16)
    ring(BX, BT - 100, 150, t, 1.2, .7, GOLD)
def s1(t):
    age(50, 1); bar(.03); papers(CX - 90, 1060, 400, 1, -.06); k, a = Q.pop(t, 1, 'math')
    with at(300, 1380, 1): pass
    pencil(CX + 20, 1010 + 18 * math.sin(t * 5), 420, 1, -.7)
def s2(t):
    age(50, 1); k, a = Q.pop(t, 2, 'billion'); bar(.03)
    with at(CX, 1540, k): text('$84B', CX, 1540, 230, GOLD, a, outline=16)
    coin_stack(300, 1360, 9, 60, a)
def s3(t):
    n = lerp(0, 11, eo(seg(t, S(3), S(3) + .6))) if t < Q(3, 'eleven') + .4 else 11
    age(n, 1, GOLD); bar(.005); kid = person(BX - 250, F, 300, 'stand', look='kid', face=1, to='carry', u=.8)
    k, a = Q.pop(t, 3, 'stock'); 
    with at(300, 1300, k): papers(250, 1230, 150, a, .1)
def s4(t):
    n = 30 if t < Q(4, 'forty') else 40
    age(n, 1, WHITE, pop(t, Q(4, 'thirty') if t < Q(4, 'forty') else Q(4, 'forty'))[0]); bar(.006)
    text('FLAT', CX, 1540, 220, RED, Q.pop(t, 4, 'flat')[1], outline=14)
def s5(t):
    age(50, 1); bar(.03, 1, .6 * Q.u(t, 5, 'sliver', .5)); k, a = Q.pop(t, 5, 'sliver')
    with at(CX, 1540, k): text('99%', CX, 1540, 280, GOLD, a, outline=18)
    ring(BX, F - 14, 120, t, 1.2, .8, GOLD)
def s6(t):
    u = eo(seg(t, S(6) + .3, S(6) + 3.0)); age(lerp(65, 90, u), 1, WHITE); bar(lerp(.03, 1, u), 1, .3)
    k, a = Q.pop(t, 6, 'billion')
    with at(CX, 1540, k): text('+$81B', CX, 1540, 220, GOLD, a, outline=16)
def s7(t):
    age(90, 1, GOLD); bar(1, 1, .8); ring(BX, BT, 220, t, 1.2, .7, GOLD); sparkles(t, 18, GOLD)
    k, a = Q.pop(t, 7, 'long')
    with at(CX, 1540, k): text('STAY LONG', CX, 1540, 150, WHITE, a, outline=14)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(18 * math.sin(t * 2.1), 10 * math.sin(t * 1.6)); P.c.scale(1 + .015 * math.sin(t * 1.3), 1 + .015 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
