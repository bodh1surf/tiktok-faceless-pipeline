"""m122 She washed laundry for seventy-five years - 9:16, People You Know 11."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
ME = 'oseola'

def sheets(y, a=1.0, t=0.0, n=4):
    ln(-20, y, W + 20, y, (.55, .50, .45), a, 6)
    for i in range(n):
        x = 160 + i * 250; sw = 6 * math.sin(t * 1.6 + i); cols = ((.93, .93, .96), (.78, .88, .96), (.96, .88, .80), (.90, .95, .88))
        poly([(x, y), (x + 190, y), (x + 190 + sw, y + 260), (x + sw, y + 262)], cols[i % 4], a, 0, cols[i % 4])
        circle(x + 20, y, 8, (.60, .30, .30), a); circle(x + 170, y, 8, (.60, .30, .30), a)
def buggy(x, y, w, a=1.0, coins=0):
    h = w * .55; frect(x - w * .5, y - h * .85, w, h * .5, h * .2, (.90, .60, .70), a); circle(x - w * .3, y - h * .12, h * .16, (.30, .30, .34), a); circle(x + w * .3, y - h * .12, h * .16, (.30, .30, .34), a)
    ln(x + w * .5, y - h * .75, x + w * .85, y - h * 1.1, (.30, .30, .34), a, 8)
    for i in range(coins): circle(x - w * .3 + (i % 5) * w * .15, y - h * .95 - (i // 5) * h * .12, w * .06, GOLD, a)
def bed(x, y, w, a=1.0):
    frect(x - w / 2, y - w * .30, w, w * .16, 8, (.55, .55, .62), a); frect(x - w / 2, y - w * .46, w, w * .20, 14, (.92, .92, .96), a); frect(x - w / 2 + 14, y - w * .54, w * .24, w * .12, 10, WHITE, a)
    ln(x - w / 2 + 12, y - w * .14, x - w / 2 + 12, y, (.45, .45, .5), a, 10); ln(x + w / 2 - 12, y - w * .14, x + w / 2 - 12, y, (.45, .45, .5), a, 10)
def s0(t):
    farm(); k, a = pop(t, .3); sheets(620, 1, t, 4); person(300, F, 540, 'stand', look=ME, to='carry', u=.8)
    with at(760, 1000, k): text('75', 760, 1000, 260, GOLD, a, outline=16); text('YEARS', 760, 1170, 110, WHITE, a, outline=10)
    ring(800, 1100, 120, t, 1.2, .7, GOLD)
def s1(t):
    classroom(''); k, a = Q.pop(t, 1, 'sixth'); person(250, F, 520, 'stand', look='oseolakid', to='carry', u=.7); bed(690, F, 440 * k, a); text('6', 690, 640, 200, GOLD, a, outline=14)
def s2(t):
    livingroom(); k, a = Q.pop(t, 2, 'buggy'); person(250, F, 520, 'stand', look=ME, to='point', u=.7); buggy(740, F - 10, 460 * k, a, int(10 * seg(t, S(2) + .5, S(2) + 2.5)))
def s3(t):
    street(); k, a = Q.pop(t, 3, 'car'); p = 160 + 20 * t; person(p, F, 540, 'walk', look=ME, to='carry', u=.8); basket(p + 200, F - 140, 200, 1)
    text('NO CAR', 560, 590, 120, WHITE, a, outline=10); car2(800, F + 10, 300 * k, (.50, .55, .62)); cross(800, F - 130, 120 * eo(seg(t, S(3) + .4, S(3) + 1.2)), 1, RED, 1, 20)
def s4(t):
    campus(); k, a = Q.pop(t, 4, 'university'); person(250, F, 520, 'stand', look=ME, to='point', u=.7); cheque(760, 700, 440 * k, a, '$150,000', -.06); building(800, F - 10, 340, 5, a, (.30, .22, .38))
def s5(t):
    campus(); k, a = Q.pop(t, 5, 'sixth'); person(300, F, 520, 'stand', look=ME, to='carry', u=.7); basket(760, F - 140, 280, 1); diploma(760, F - 520, 320 * k, a, 0, 'GRADUATE', '') if False else None
    frect(640, F - 480, 240 * k, 24, 4, GOLD, a); poly([(680, F - 480), (840, F - 480), (760, F - 540)], GOLD, a, 0, GOLD); text('6th GRADE', CX, 700, 120, WHITE, a, outline=10)
def s6(t):
    office(); k, a = Q.pop(t, 6, 'counts'); stage_glow(760, F - 300, 480, GOLD, .5 * a); person(250, F, 520, 'stand', look=ME, to='point', u=.7)
    jar(820, F - 150, 220, 280, .1 + .7 * seg(t, S(6), S(6) + 2.5), 1, WHITE, GOLD); coin(820, 760 + 280 * eo(seg(t, S(6) + .3, S(6) + 1.3)), 56, 1)
def cover(F, T):
    farm(); stage_glow(CX, F - 500, 520, GOLD, .4); sheets(T - 60, 1, 0, 4); person(CX, F, 640, 'stand', look=ME, to='carry', u=.8)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
