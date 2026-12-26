"""m263 The beer bottle temple - 16:9, It Really Happened 43. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def mk(x, t, h=570, face=1, to='carry', m=1, u=None): return person(x, F, h, 'stand', look='monk', face=face, to=to, u=.6 + .2 * math.sin(t * 6 + x) if u is None else u, mood=m)
def s0(t):      # temple of bottles rises
    park(); bottletemple(1100, F, 640, 1, .35 + .65 * eo(seg(t, 0, 1.3)), t); mk(420, t, 590); beerbottle(560, 640, 190, 1, .1 * math.sin(t * 6)); sparkles(t, 18, GOLD, .7)
def s1(t):      # litter
    park(); g = Q.u(t, 1, 'litter', .3, .1); mk(420, t, 580, 1, 'refuse', -1, .45 + .3 * math.sin(t * 7)); [beerbottle(700 + 118 * i, F + 26 * (i % 2), 200, 1, (1.5, -1.45, 0, 1.5, .2, -1.5, 1.45, 0)[i], i % 3 == 1) for i in range(8)]; sparkles(t, 18, GOLD, .7)
def s2(t):      # people bring empties
    park(); u = eio(seg(t, S(2), Q(2, 'empties'))); mk(400, t, 580, 1, 'cheer', 1, .4 + .3 * math.sin(t * 7)); [(person(x - 120 * u, F, 570, 'walk' if u < 1 else 'stand', look=l, face=-1, mood=1), crate2(x - 290 - 120 * u, 560 + 8 * math.sin(t * 7 + x), 230)) for x, l in ((1300, 'woman'), (1740, 'worker'))]; sparkles(t, 18, GOLD, .7)
def crate2(x, y, w):
    if P.glow: return
    [beerbottle(x - w * .32 + w * .21 * i, y + w * .22, w * .66, 1, 0, i % 2 == 1) for i in range(4)]; frect(x - w * .5, y, w, w * .36, 6, (.60, .40, .24), 1); frect(x - w * .5, y + w * .14, w, w * .04, 0, (.44, .28, .16), 1)
def s3(t):      # 1.5 million
    park(); k, a = Q.pop(t, 3, 'one'); n = int(34 * eo(seg(t, S(3), S(3) + 1.3))); [beerbottle(790 + 64 * (i % 15) + 20 * (i // 15), F - 0 - 118 * (i // 15), 170, 1, 0, i % 3 == 1) for i in range(min(30, n))]; text('1.5 MILLION', 1240, 370, fit('1.5 MILLION', 860, 210) * max(.4, k), GOLD, a, outline=18); mk(420, t, 580, 1, 'cheer', 1, .45 + .35 * math.sin(t * 8)); sparkles(t, 18, GOLD, .7)
def s4(t):      # tower, bedroom, toilet
    park(); a_ = Q.u(t, 4, 'water', .25, .1); b_ = Q.u(t, 4, 'bedrooms', .25, .1); c_ = eb(Q.u(t, 4, 'toilets', .3, .15)); bottletemple(520, F, 440, 1, 1, t); tower(960, F, a_); hut(1290, F, 270, b_); (stage_glow(1640, F - 130, 210, GOLD, .6), toilet(1640, F, 270 * max(.4, c_), c_)) if c_ > 0 else None; mk(190, t, 540); sparkles(t, 18, GOLD, .7)
def wall(x, y, w, h, n, m):
    r = w / n / 2; [circle(x - w / 2 + r * (2 * i + 1), y - r - 2 * r * j, r * .85, ((.24, .62, .36), (.24, .62, .36), (.58, .36, .18))[(i + 2 * j) % 3], 1) for i in range(n) for j in range(m)]
def tower(x, y, a):
    if a <= 0 or P.glow: return
    [ln(x + s_ * 70, y, x + s_ * 50, y - 220, (.66, .62, .54), a, 16) for s_ in (-1, 1)]; frect(x - 90, y - 400, 180, 190, 4, (.12, .26, .18), a); wall(x, y - 214, 172, 180, 6, 6); path(P.c, [(x - 110, y - 398), (x, y - 470), (x + 110, y - 398)], (.86, .40, .22), a)
def hut(x, y, w, a):
    if a <= 0 or P.glow: return
    frect(x - w / 2, y - w * .72, w, w * .72, 4, (.12, .26, .18), a); wall(x, y - 4, w * .98, 0, 8, 5); frect(x - w * .13, y - w * .50, w * .26, w * .50, 4, (.10, .10, .10), a); path(P.c, [(x - w * .62, y - w * .70), (x, y - w * 1.08), (x + w * .62, y - w * .70)], (.86, .40, .22), a)
def s5(t):      # caps mosaic
    hall(seats=False) if False else livingroom(window=False); mosaic(1130, 500, 480, 1, t); mk(560, t, 590, 1, 'point', 1, .6 + .25 * math.sin(t * 7)); [cap(790 + 30 * math.sin(i * 2), 470 + 60 * i, t) for i in range(0)]; sparkles(t, 18, GOLD, .7)
def cap(x, y, t): None
def s6(t):      # keep building
    park(); g = Q.u(t, 6, 'stop', .3, .1); bottletemple(1250, F, 620, 1, .55 + .10 * ((t * 1.3) % 1), t); ladder(900, F); mk(760, t, 560, 1, 'point', 1, .55 + .35 * math.sin(t * 9)); beerbottle(905, 500 + 14 * math.sin(t * 9), 170, 1, .1); mk(300, t, 570, 1, 'carry', 1); crate2(470, 590, 210); sparkles(t, 18, GOLD, .7)
def ladder(x, y):
    if P.glow: return
    [ln(x + s_ * 34, y, x + 110 + s_ * 34, y - 430, (.72, .54, .32), 1, 13) for s_ in (-1, 1)]; [ln(x - 34 + 110 * k, y - 430 * k, x + 34 + 110 * k, y - 430 * k, (.72, .54, .32), 1, 11) for k in (.12, .28, .44, .60, .76, .92)]
def s7(t):      # empty beer holds up the roof
    park(); g = Q.u(t, 7, 'roof', .35, .2); roof(1050, 420 - 10 * math.sin(t * 2) * (1 - g)); [beerbottle(700 + 140 * i, F, 330, 1, 0, i % 3 == 1) for i in range(6)]; mk(370, t, 590, 1, 'cheer', 1, .4 + .3 * math.sin(t * 7)); sparkles(t, 18, GOLD, .7)
def roof(x, y):
    if P.glow: return
    path(P.c, [(x - 470, y + 34), (x - 260, y - 20, x - 120, y - 80, x, y - 170), (x + 120, y - 80, x + 260, y - 20, x + 470, y + 34)], (.82, .36, .22), 1); path(P.c, [(x - 470, y + 34), (x + 470, y + 34)], GOLD, 1, 14)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): park(); bottletemple(690, F, 560, 1, 1, 0); person(210, F, 550, 'stand', look='monk', to='carry', u=.8, mood=1); beerbottle(350, F - 190, 190, 1, .05)
