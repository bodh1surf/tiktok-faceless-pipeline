"""m103 The bus driver always waited for him - 16:9, People You Know 10."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):
    street(); dx = bus(1130, F, 1150, 1, 1); stage_glow(dx, F - 220, 260, GOLD, .5); person(dx, F - 50, 380, 'stand', look='driver', face=-1, to='point', u=.7, mood=1); x = lerp(130, 560, seg(t, 0, 2.2)); person(x, F + 10, 430, 'run', look='kid')
def s1(t):      # the clock says go, his arm says wait
    street(); dx = bus(1260, F, 1000, 1, 1); u = Q.u(t, 1, 'held', .4, .2); person(dx, F - 46, 350, 'stand', look='driver', face=-1, to='refuse', u=.8 * u); circle(300, 480, 170, (.96, .95, .90), 1); clock(300, 480, 170, 7.5 + t * .3, 1, RED if u <= 0 else ACC, 6); x = lerp(-60, 640, eo(seg(t, S(1) + .2, S(2)))); person(max(120, x), F + 14, 400, 'run', look='kid')
    if Q.u(t, 1, 'minute', .3) > 0: text('+1', 640, 420, 230 * Q.u(t, 1, 'minute', .3), ACC, 1, outline=14)
def s2(t):      # just go
    street(); w = math.sin(t * 8); person(960, F, 580, 'stand', look='driver', to='refuse', u=.75, mood=None); person(360, F, 570, 'stand', look='boss', to='point', u=.7 + .2 * w, mood=-1); person(1560, F, 570, 'stand', look='man', face=-1, to='point', u=.7 - .2 * w, mood=-1); k, a = pop(t, S(2) + .3); bubble('GO!', 640, 320, 260 * k, 140 * k, a); k, a = pop(t, S(2) + .8); bubble('JUST GO!', 1290, 320, 340 * k, 140 * k, a, tail=1)
def s3(t):      # that kid is going somewhere
    street(); dx = bus(1330, F, 1080, 1, 1); u = Q.u(t, 3, 'somewhere', .5, .2); person(dx - 210, F, 520, 'stand', look='driver', face=-1, to='point', u=.8, mood=1); person(520, F, 400, 'cheer' if u > 0 else 'stand', look='kid', mood=1, to='stand', u=.4 + .3 * math.sin(t * 6)); stage_glow(520, F - 190, 340, GOLD, .7 * u)
    if u > 0: P.quiet += 1; [sparkles_(520, F - 460, t, u)]; P.quiet -= 1; paperplane(560 + 60 * math.sin(t * 2), 400 - 30 * u, 200 * u, u, -.15)
def sparkles_(x, y, t, a): [circle(x + 150 * math.cos(i * 1.3 + t), y + 60 * math.sin(i * 2.1 + t), 6, GOLD, a) for i in range(6)]
def paperplane(x, y, w, a, rot):
    with at(x, y, 1, rot): poly([(x - w * .5, y - w * .18), (x + w * .5, y), (x - w * .28, y + w * .06)], WHITE, a, 0, (.95, .95, .92)); poly([(x - w * .28, y + w * .06), (x + w * .5, y), (x - w * .20, y + w * .24)], WHITE, a, 0, (.72, .75, .80))
def s4(t):      # an old man runs for his gate
    airport(); u = seg(t, S(4), S(5)); x = lerp(260, 900, u); g = Q.u(t, 4, 'closing', .4, .1); door(1560, F, 280, 480, 1, WHITE, 1 - .7 * seg(t, Q(4, 'gate'), S(5)), True); text('GATE 7', 1560, 262, 100, GOLD, 1, outline=9); person(x, F, 580, 'run', look='grandad', mood=-1); suitcase(x - 170, F, 170, 1, rot=-.25)
    if g > 0: text('CLOSING', 1140, 420, 130 * g, RED, g, outline=10)
def s5(t):      # the plane is still there, the captain at the door
    street(); dx, sy = jet(1080, F - 60, 1300); c = Q.u(t, 5, 'captain', .5, .3); stage_glow(dx, sy - 150, 330, GOLD, .7 * c); person(dx, sy, 330, 'stand', look='captain', face=-1, to='cheer', u=.3 * c + .2 * abs(math.sin(t * 6)), a=max(.02, c), mood=1); [frect(dx - 100 - 62 * i, sy + (F - sy) * i / 5, 72, (F - sy) * (1 - i / 5) + 4, 0, (.52, .56, .62), 1) for i in range(5)]; person(lerp(80, 520, seg(t, S(5), S(6))), F, 470, 'run', look='grandad')
def s6(t):      # take your time, Ray
    airport(plane=False); b = Q.u(t, 6, 'take', .3); person(1230, F, 590, 'stand', look='captain', face=-1, to='carry', u=.8, mood=1); person(560, F, 580, 'stand', look='grandad', to='cheer' if b > 0 else 'slump', u=.3 + .1 * math.sin(t * 6) if b > 0 else .4, mood=1 if b > 0 else None); suitcase(330, F, 180); door(1600, F, 280, 500, 1, WHITE, 1, True); stage_glow(900, F - 250, 420, GOLD, .5 * b)
    if b > 0: bubble('TAKE YOUR TIME, RAY', 900, 300, 660 * (.8 + .2 * b), 140, b, tail=1)
def s7(t):      # you hold a door
    livingroom(night=.6, window=False); door(1180, F, 320, 520, 1, WHITE, 1, True); stage_glow(1180, F - 260, 380, GOLD, .6); person(1440, F, 580, 'stand', 'you', face=-1, to='point', u=.8); person(lerp(120, 860, eo(seg(t, S(7) + .2, S(7) + 2.6))), F, 560, 'run', look='woman', mood=1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): street(); dx = bus(620, F, 860, 1, 1); stage_glow(dx, F - 180, 240, GOLD, .6); person(dx, F - 40, 290, 'stand', look='driver', face=-1, to='point', u=.7, mood=1); person(190, F + 14, 340, 'run', look='kid')
