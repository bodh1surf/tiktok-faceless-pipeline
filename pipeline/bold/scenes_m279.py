"""m279 The city a week away - 16:9, It Really Happened 46. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
def s0(t):      # a couple look at a lone ship, seven days out
    farisle(1, t, 0, .8, 1010); st(190, t, 'islander', 580); st(520, t, 'islewife', 560, 1, 'cheer'); steamship(1610 + 40 * math.sin(t), F - 26, 300, t); k, a = pop(t, .55); big('7 DAYS', 1560, 400, 520, 190, k, a); sparkles(t, 26, GOLD, .8)
def steamship(x, y, w, t):
    if P.glow: return
    y += 6 * math.sin(t * 2.2); [puff(x + 20 - 30 * i, y - w * .52 - 16 * i, 22 + 9 * i, (.80, .82, .86), .6 - .14 * i) for i in range(4)]; frect(x - w * .04, y - w * .50, w * .13, w * .24, 4, (.86, .34, .26), 1); frect(x - w * .24, y - w * .30, w * .46, w * .15, 6, (.94, .94, .92), 1); [circle(x - w * .18 + w * .11 * i, y - w * .22, w * .026, (.24, .40, .56), 1) for i in range(4)]; path(P.c, [(x - w * .5, y - w * .17), (x + w * .5, y - w * .17), (x + w * .38, y + w * .04), (x - w * .42, y + w * .04)], (.22, .30, .46), 1)
def s1(t):      # the island itself
    farisle(1, t, 0, 1, 1180); st(360, t, 'islander', 590, 1, 'point'); g = Q.u(t, 1, 'volcanic', .3, .1); stage_glow(1180, 470, 330, GOLD, .4 * g); sparkles(t, 26, GOLD, .8)
def s2(t):      # everyone who lives there
    farisle(1, t, 0, .8, 1380); k, a = Q.pop(t, 2, 'two'); [st(x, t, l, h, f, 'cheer') for x, l, h, f in ((190, 'islander', 560, 1), (430, 'islewife', 550, 1), (660, 'kid', 400, 1), (1690, 'fisher', 560, -1))]; big('250', 1180, 460, 560, 330, k, a); sparkles(t, 26, GOLD, .8)
def s3(t):      # no airport, a ship brings people
    farisle(1, t, 0, .62, 1500); g = Q.u(t, 3, 'airport', .3, .1); jumbo(760, 420, 380, 1, .05 * math.sin(t * 3)); cross(760, 420, 150, g, RED, 1, 34) if g > 0 else None; steamship(lerp(900, 1130, seg(t, Q(3, 'ship') - .5, S(4))), F - 24, 440, t); st(290, t, 'fisher', 580, 1, 'refuse' if t < Q(3, 'ship') else 'cheer', 0); sparkles(t, 26, GOLD, .8)
def s4(t):      # how tall
    farisle(1, t, 0, 1.05, 1180); k, a = Q.pop(t, 4, 'two'); g = eo(Q.u(t, 4, 'two', .6, .1)); st(290, t, 'hiker', 580, 1, 'point'); ln(700, F - 20, 700, F - 20 - 430 * g, GOLD, g, 14) if g > 0 else None; big('2,000+ M', 1190, 640, 640, 190, k, a); sparkles(t, 26, GOLD, .8)
def s5(t):      # the eruption
    u = eo(Q.u(t, 5, 'eruption', .8, .2)); farisle(1, t, max(.05, u), .74, 1230); [person(lerp(560, 300, seg(t, S(5), S(6))) + 230 * i, F, 560, 'run', look=l, face=-1, mood=-1) for i, l in enumerate(('islewife', 'islander'))]; sparkles(t, 26, GOLD, .8)
def s6(t):      # rowing home
    y = farisle(1, t, 0, .8, 1350); u = eio(seg(t, S(6), Q(6, 'home') + .3)); k, a = Q.pop(t, 6, 'two'); big('2 YEARS', 330, 400, 460, 150, k, a); boat(lerp(860, 1040, u), F + 60, 620, 1, t, lambda x, y: [person(x + 130 * i - 70, y, 440, 'stand', look=l, to='cheer', u=.45 + .35 * math.sin(t * 7 + i), mood=1) for i, l in enumerate(('islander', 'islewife'))]); sparkles(t, 26, GOLD, .8)
def s7(t):      # would you
    farisle(1, t, .30 + .1 * math.sin(t * 2), .74, 1230); g = Q.u(t, 7, 'volcano', .3, .1); person(420, F, 610, 'stand', kind='you', to='think', u=.5 + .25 * math.sin(t * 4)); cottage(800, F, 230); sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): farisle(1, 0, 0, .80, 640); person(170, F, 540, 'stand', look='islander', to='point', u=.7, mood=1)
