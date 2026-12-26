"""m84 Your commute costs six work weeks - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def road(t, spd=1.0):
    street()
    for i in range(10): frect(((i * 260 - t * 420 * spd) % (W + 260)) - 130, F + 90, 140, 14, 4, (.62, .60, .46), 1)
def s0(t):
    road(t); car2(760, F + 30, 880, roll=t * 9); k, a = pop(t, .3)
    with at(1400, 430, k): text('5.75', 1400, 400, 330, GOLD, a, outline=14); text('WEEKS', 1400, 640, 120, WHITE, a, outline=10)
    ring(1400, 440, 260, t, 1.2, .7, GOLD)
def s1(t):
    road(t); car2(560, F + 30, 700, roll=t * 9); u = Q.u(t, 1, 'twenty', .6)
    clock(1400, 520, 200, t * 0 + 6.28 * seg(t, S(1) + .3, S(1) + 4.0), 1, WHITE, 1.0) if 'clock' in globals() else None
    text('28', 1400, 520, 220, GOLD, u, outline=12); text('MIN', 1400, 700, 100, WHITE, u, outline=9)
def s2(t):
    road(t, .6); p = seg(t, S(2) + .2, S(2) + 3.0); face = 1 if p < .5 else -1
    building(1620, F, 300, 6, 1, name='WORK'); x = lerp(500, 1300, eio(min(1, p * 2))) if p < .5 else lerp(1300, 500, eio((p - .5) * 2))
    car2(x, F + 30, 660, face=face, roll=t * 9); k, a = Q.pop(t, 2, 'fifty')
    with at(960, 400, k): text('55', 960, 420, 300, GOLD, a, outline=14); text('MIN A DAY', 960, 600, 100, WHITE, a, outline=9)
def s3(t):
    road(t, .4); n = int(1 + 8 * seg(t, S(3) + .3, Q(3, 'thirty') + .3)); k = 1 + .08 * (1 - seg(t % .3, 0, .3))
    for i in range(min(n, 8)): 
        for j in range(5): ln(230 + i * 200 + j * 30, 330, 230 + i * 200 + j * 30, 520, WHITE, 1, 14)
        ln(220 + i * 200, 510, 370 + i * 200, 340, WHITE, 1, 14)
    car2(lerp(300, 1500, seg(t, S(3), S(4))), F + 30, 380, roll=t * 9); k2, a2 = Q.pop(t, 3, 'thirty'); text('230 H', 960, 680, 300 * k2, GOLD, a2, outline=14)
def s4(t):
    road(t, .3); ln(1300, F, 1300, 330, GREY, 1, 18); box(1300, 480, 760, 340, WHITE, 1, 10, (.07, .22, .16), 20)
    k, a = Q.pop(t, 4, 'six'); text('230 H', 1300, 420, 150, WHITE, 1, outline=8); text('/ 40 = 5.75', 1300, 550, 130, GOLD, a, outline=10)
    receipt(480, F, 260, eo(seg(t, S(4) + .3, S(4) + .8)), total='$0')
def s5(t):
    road(t, .0); car2(640, F + 30, 720)
    ln(1300, F, 1300, 400, WHITE, 1, 20); box(1300, 520, 200, 300, WHITE, 1, 10, (.80, .25, .22), 18); box(1300, 470, 130, 90, WHITE, 1, 6, (.12, .16, .20), 8)
    for i in range(6):
        q = (t * .7 + i / 6) % 1; x = lerp(1180, 760, q); y = 540 - 200 * math.sin(q * math.pi) * .6 + 200 * q; cal_page(x, y, 110, math.sin(q * math.pi), q * 5)
def s6(t):
    road(t, .5); u = Q.u(t, 6, 'home', .8); building(1400, F, 280, 5, 1, name='WORK'); x = lerp(1020, 660, u); k, a = pop(t, Q(6, 'home') - .1)
    livingroom(night=0) if False else None
    frect(560, F - 380, 360, 380, 8, (.78, .60, .44), a); poly([(520, F - 380), (740, F - 520), (960, F - 380)], WHITE, a, 8, (.62, .28, .24), True)
    car2(1000 + 200 * (1 - u), F + 30, 440, roll=t * 9); text('1 DAY', 960, 330, 110, GOLD, a, outline=9)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
def cover(F, T): street(); stage_glow(900, F - 200, 500, GOLD, .4); car2(700, F + 30, 900)
