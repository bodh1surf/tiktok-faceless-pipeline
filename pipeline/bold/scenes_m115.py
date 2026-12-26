"""m115 A ranger was struck by lightning seven times - 16:9, It Really Happened 5. True: Roy Sullivan."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def fl(t, n=5.0): return max(0, math.sin(t * n)) ** 8
def s0(t):      # bolt after bolt
    f = fl(t + .28); storm(flash=f); person(430 + 40 * t, F, 520, 'run', look='ranger', mood=-1); bolt(890, 440, 480, .8 + .2 * f); n = 2 + int(5.01 * seg(t, 0, 1.4)); text(str(n), 1420, 440, 400, GOLD, 1, outline=18); text('TIMES', 1420, 680, 150, WHITE, 1, outline=11)
def s1(t):      # the ranger at work
    storm(); lookout(1400, F, 540); person(lerp(260, 720, seg(t, S(1), S(2))), F, 590, 'walk', look='ranger', mood=1); signpost(1040, F, 330, 'PARK', 1, 1)
def s2(t):      # tower, then truck
    k = Q.u(t, 2, 'second', .2, .2); f = fl(t); storm(flash=.7 * f)
    if k <= 0: lookout(1300, F, 540); person(lerp(1100, 560, eo(seg(t, S(2), S(2) + 1.6))), F, 580, 'run', look='ranger', face=-1, mood=-1); bolt(780, 420, 300, .3 + .7 * f)
    else: j = 6 * math.sin(t * 30); pickup(860 + j, F, 900, 1, 1, roll=t * 6); bolt(960, 330, 300, .4 + .6 * f); text('2', 1580, 440, 330 * k, GOLD, k, outline=17)
def s3(t):      # hair on fire, wet towel
    office(); w = Q.u(t, 3, 'wet', .4, .3); u = seg(t, S(3), Q(3, 'wet')); frect(1190, F - 230, 360, 230, 8, (.42, .30, .20), 1); sink(1370, F - 230, 340, 1, t); h = person(lerp(420, 900, eio(u)), F, 520, 'run' if w <= 0 else 'stand', look='ranger', to='cheer' if w > 0 else None, u=.35 + .1 * math.sin(t * 7), mood=-1 if w <= 0 else 1)
    if h and w < 1: flame(h[2][0] - 6, h[2][1] - 34, 140 * (1 - w), 1, t)
    if h and w > 0: x, y = h[2]; P.quiet += 1; towel(x, y, 150, w); P.quiet -= 1; [ln(x - 78 + 26 * i, y + 104 + (t * 200 + i * 40) % 150, x - 78 + 26 * i, y + 128 + (t * 200 + i * 40) % 150, (.56, .80, .96), w, 8) for i in range(3)]
def s4(t):      # a can of water, always
    storm(flash=.4 * fl(t, 3)); c = Q.u(t, 4, 'water', .4, .2); pickup(1400, F, 800, 1, -1); person(400, F, 560, 'stand', look='ranger', to='carry', u=.8, mood=1); jerry(750, F, 380 * (.5 + .5 * c), 1); stage_glow(750, F - 190, 330, GOLD, .6 * c)
def s5(t):      # the record book
    hall(); g = Q.u(t, 5, 'most', .4, .2); u = eo(seg(t, S(5), S(5) + .4)); person(420, F, 590, 'stand', look='ranger', to='cheer', u=.3 + .15 * math.sin(t * 5), mood=1); tome(1020, F, 390 * u, 1, 'WORLD|RECORDS', (.18, .34, .58)); [bolt(1440 + 165 * (i % 3), 330 + 180 * (i // 3), 185, Q.u(t, 5, 'most', .3, .3 - .1 * i)) for i in range(7)]; stage_glow(1020, F - 280, 420, GOLD, .6 * g)
def s6(t):      # bear, trout, bolt
    b = Q.u(t, 6, 'bear', .5, .3); f = fl(t); storm(flash=.5 * f * (b <= 0))
    if b <= 0: h = person(560, F, 590, 'stand', look='ranger', to='carry', u=.7); rod(700, F - 330, 420, -120, F - 20); bolt(1000, 330, 260, .3 + .7 * f); text('7', 1560, 430, 420, GOLD, 1, outline=18)
    else: h = person(440, F, 465, 'stand', look='ranger', to='refuse', u=.8, mood=-1); flame(h[2][0], h[2][1] - 34, 130, 1, t) if h else None; x = lerp(1950, 1330, b); bear(x, F, 760, 1, t); fish(880 + 16 * math.sin(t * 9), F - 300 + 10 * math.sin(t * 13), 300, 1, .15 * math.sin(t * 9), t)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): storm(flash=.3); person(330, F, 480, 'stand', look='ranger', to='cheer', u=.6, mood=-1); bolt(600, F - 330, 260); flame(330, F - 480, 120, 1, 1)
