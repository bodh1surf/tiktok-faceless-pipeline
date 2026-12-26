"""m90 Buffett made ninety-nine percent after fifty - 9:16, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
FB = F - 130
BX, BW, BT = 830, 150, 940          # bar centre x, width, top y
PX, PH = 250, 800                   # the person: x and height
def bar(frac, a=1.0, glow=0.0):
    bh = FB - BT
    if not P.glow:
        rrect(BX - BW / 2, BT, BW, bh, 26); rgba((.12, .12, .14), a); P.c.fill_preserve(); rgba(WHITE, a * .5); P.c.set_line_width(5); P.c.stroke()
    h = max(10, bh * frac)
    rrect(BX - BW / 2, FB - h, BW, h, 26); rgba(GOLD, a); P.c.fill()
    if glow: stage_glow(BX, FB - h, 260, GOLD, glow)
def age(n, a=1.0, col=WHITE, k=1.0):
    with at(BX, 700, k): text(str(int(n)), BX, 670, 210, col, a, outline=14); text('AGE', BX, 855, 90, GREY, a, outline=7)
def call(txt, a, k, size=150, col=GOLD):
    with at(580, 1010, k): text(txt, 580, 1010, size, col, a, outline=12)
def man(dx=0, **kw): person(PX + dx, FB, PH, 'stand', look='man', face=1, **kw)
def s0(t):
    k, a = Q.pop(t, 0, 'ninety'); age(50, 1, WHITE, pop(t, .4)[0]); bar(.03)
    man(to='think', u=.6); k2, a2 = pop(t, .9)
    call('?', a2, k2, 330); ring(BX, BT + 40, 100, t, 1.2, .7, GOLD)
def s1(t):
    age(50, 1); bar(.03); k, a = Q.pop(t, 1, 'math'); man(to='carry', u=.8)
    papers(430, 1080, 230, 1, -.08); pencil(470, 1040 + 12 * math.sin(t * 5), 260, 1, -.8)
def s2(t):
    age(50, 1); k, a = Q.pop(t, 2, 'billion'); bar(.03); man(to='point', u=.7); call('$84B', a, k, 120)
def s3(t):
    n = lerp(0, 11, eo(seg(t, S(3), S(3) + .6))) if t < Q(3, 'eleven') + .4 else 11
    age(n, 1, GOLD); bar(.005); person(PX, FB, PH * .8, 'stand', look='kid', face=1, to='carry', u=.9)
    k, a = Q.pop(t, 3, 'stock'); papers(PX + 190, FB - 330, 200, a, .1)
def s4(t):
    n = 30 if t < Q(4, 'forty') else 40
    age(n, 1, WHITE, pop(t, Q(4, 'thirty') if t < Q(4, 'forty') else Q(4, 'forty'))[0]); bar(.006)
    man(to='slump', u=.8); call('FLAT', Q.pop(t, 4, 'flat')[1], 1, 120, RED)
def s5(t):
    age(50, 1); bar(.03, 1, .3 * Q.u(t, 5, 'sliver', .5)); k, a = Q.pop(t, 5, 'sliver'); man(to='think', u=.7)
    call('99%', a, k, 150); ring(BX, FB - 14, 100, t, 1.2, .8, GOLD)
def s6(t):
    u = eo(seg(t, S(6) + .3, S(6) + 3.0)); age(lerp(65, 90, u), 1, WHITE); bar(lerp(.03, 1, u), 1, .3)
    k, a = Q.pop(t, 6, 'billion'); man(60, to='cheer', u=u); call('+$81B', a, k, 88)
def s7(t):
    age(90, 1, GOLD); bar(1, 1, .8); ring(BX, BT, 150, t, 1.2, .7, GOLD); sparkles(t, 18, GOLD)
    k, a = Q.pop(t, 7, 'long'); man(60, to='cheer', u=1)
    with at(580, 950, k): text('STAY', 580, 950, 100, WHITE, a, outline=10); text('LONG', 580, 1060, 100, WHITE, a, outline=10)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(18 * math.sin(t * 2.1), 10 * math.sin(t * 1.6)); P.c.scale(1 + .015 * math.sin(t * 1.3), 1 + .015 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
def cover(F, T):
    person(300, F, 640, 'stand', look='man', to='cheer', u=1); stage_glow(780, T + 300, 380, GOLD, .6)
    rrect(690, T + 80, 190, F - T - 80, 28); rgba(GOLD, 1); P.c.fill()
