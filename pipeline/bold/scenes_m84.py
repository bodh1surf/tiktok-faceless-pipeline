"""m84 Your commute costs six work weeks - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def road(t, spd=1.0):
    street()
    for i in range(10): frect(((i * 260 - t * 420 * spd) % (W + 260)) - 130, F + 90, 140, 14, 4, (.62, .60, .46), 1)
def heads(x, y, w, face, you=True, wave=0.0, t=0.0, a=1.0):
    """driver (and a waving passenger) seen through the windows."""
    dx, dy, r = x + face * .10 * w, y - .325 * w, .052 * w
    circle(dx, dy, r, CYAN_E if you else (.70, .62, .55), a); ln(dx + face * .02 * w, dy + r, dx + face * .09 * w, dy + r * 1.7, (.22, .22, .25), a, w * .02)
    if wave:
        px = x - face * .17 * w; circle(px, dy, r * .95, (.92, .78, .62), a)
        ln(px, dy + r, px + face * .03 * w * math.sin(t * 8), y - .55 * w, (.92, .78, .62), a, w * .022)
def ride(x, y, w, face, t, wave=1):
    """open-top car: full viewer figure at the wheel and a passenger beside."""
    P.c.save(); P.c.rectangle(0, 0, W, y - .22 * w); P.c.clip()
    person(x + face * .10 * w, y + .0 * w, w * .78, 'sit', 'you', face=face)
    if wave: person(x - face * .17 * w, y + .0 * w, w * .70, 'stand', look='friend', face=face, to='cheer', u=.5 + .5 * math.sin(t * 6))
    P.c.restore()
def jam(x, y, w, col, you=False, t=0.0, wave=0.0):
    car2(x, y, w, col); heads(x, y, w, 1, you, wave, t)
CARS = [(.78, .34, .30), (.30, .52, .78), (.55, .60, .32), (.62, .44, .70)]
def s0(t):
    road(t * .3, .3)
    for i, xx in enumerate((330, 760, 1190, 1620)): jam(xx, F + 30, 400, CARS[i], i == 1, t)
    k, a = pop(t, .3)
    with at(960, 440, k): text('5.75 WEEKS', 960, 440, 190, GOLD, a, outline=14)
def s1(t):
    road(t); car2(560, F + 30, 700, CARS[1]); ride(560, F + 30, 700, 1, t); u = Q.u(t, 1, 'twenty', .6)
    clock(520, 330 + 0, 80, 6.28 * seg(t, S(1) + .3, S(1) + 4.0), 1, WHITE, 1.0) if False else None
    with at(1450, 430, 1): clock(1450, 430, 120, 6.28 * seg(t, S(1) + .3, S(1) + 4.0), 1, WHITE, 1.0)
    text('28 MIN', 1450, 680, 150, GOLD, u, outline=12)
def s2(t):
    road(t, .6); p = seg(t, S(2) + .2, S(2) + 3.0); face = 1 if p < .5 else -1
    building(1620, F, 300, 6, 1, name='WORK'); x = lerp(500, 1300, eio(min(1, p * 2))) if p < .5 else lerp(1300, 500, eio((p - .5) * 2))
    car2(x, F + 30, 560, face=face, roll=t * 9); ride(x, F + 30, 560, face, t, 0); k, a = Q.pop(t, 2, 'fifty')
    with at(800, 360, k): text('55 MIN A DAY', 800, 360, 120, GOLD, a, outline=12)
def s3(t):
    road(t, .4); n = int(1 + 8 * seg(t, S(3) + .3, Q(3, 'thirty') + .3))
    for i in range(min(n, 8)):
        for j in range(5): ln(230 + i * 200 + j * 30, 320, 230 + i * 200 + j * 30, 420, WHITE, 1, 14)
        ln(220 + i * 200, 410, 370 + i * 200, 330, WHITE, 1, 14)
    xx = lerp(420, 620, seg(t, S(3), S(4))); car2(xx, F + 30, 480, roll=t * 9); ride(xx, F + 30, 480, 1, t, 1)
    clock(1060, 640, 95, 6.28 * seg(t, S(3), S(4)) * 3, 1, WHITE, 1.0)
    k2, a2 = Q.pop(t, 3, 'thirty'); text('230 H', 1450, 640, 210 * k2, GOLD, a2, outline=14)
def s4(t):
    road(t, .3); ln(1300, F, 1300, 330, GREY, 1, 18); box(1300, 480, 760, 340, WHITE, 1, 10, (.07, .22, .16), 20)
    k, a = Q.pop(t, 4, 'six'); text('230 H', 1300, 420, 150, WHITE, 1, outline=8); text('/ 40 = 5.75', 1300, 550, 130, GOLD, a, outline=10)
    person(480, F, 520, 'stand', 'you', to='point', u=eo(seg(t, S(4) + .3, S(4) + .9)))
def s5(t):
    road(t, .0); car2(640, F + 30, 720); ride(640, F + 30, 720, 1, 0, 0)
    ln(1300, F, 1300, 400, WHITE, 1, 20); box(1300, 520, 200, 300, WHITE, 1, 10, (.80, .25, .22), 18); box(1300, 470, 130, 90, WHITE, 1, 6, (.12, .16, .20), 8)
    for i in range(6):
        q = (t * .7 + i / 6) % 1; x = lerp(1180, 760, q); y = 540 - 200 * math.sin(q * math.pi) * .6 + 200 * q; cal_page(x, y, 110, math.sin(q * math.pi), q * 5)
def s6(t):
    road(t, .5); u = Q.u(t, 6, 'home', .8); building(1500, F, 280, 5, 1, name='WORK'); k, a = pop(t, Q(6, 'home') - .1)
    frect(480, F - 380, 360, 380, 8, (.78, .60, .44), a); poly([(440, F - 380), (660, F - 520), (880, F - 380)], WHITE, a, 8, (.62, .28, .24), True)
    xx = 1000 + 200 * (1 - u); car2(xx, F + 30, 440, roll=t * 9); ride(xx, F + 30, 440, 1, t, 0); text('1 DAY', 1130, 330, 100, GOLD, a, outline=9)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
def cover(F, T): street(); stage_glow(540, F - 240, 460, GOLD, .45); car2(540, F + 30, 940); ride(540, F + 30, 940, 1, 0, 1)
