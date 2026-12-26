"""m287 The tree that bleeds - 16:9, It Really Happened 50. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
def s0(t):      # red runs from the cut
    socotra(1, t, 1); dragontree(1050, F, 600, 1, t, .5 + .5 * eo(seg(t, 0, 1.4))); st(420, t, 'hiker', 580, 1, 'refuse', -1); sparkles(t, 26, GOLD, .8)
def s1(t):      # where it grows
    socotra(1, t, 1); [dragontree(x, F, h, 1, t + x) for x, h in ((760, 470), (1240, 560))]; g = Q.u(t, 1, 'socotra', .3, .1); signpost(1620, F, 360, 'SOCOTRA', max(.3, g)); st(320, t, 'socotri', 580, 1, 'cheer'); sparkles(t, 26, GOLD, .8)
def trunk(x, t, u):      # the cut, close up
    if P.glow: return
    c = P.c; path(c, [(x - 170, H + 20), (x - 150, 520, x - 140, 420, x - 190, 300), (x + 190, 300), (x + 140, 420, x + 150, 520, x + 170, H + 20)], (.62, .54, .48), 1); [ln(x - 110 + 62 * i, 330 + 40 * (i % 2), x - 112 + 62 * i, 700 + 30 * (i % 3), (.50, .43, .38), 1, 9) for i in range(4)]; path(c, [(x - 146, 560), (x + 140, 480)], (.58, .06, .08), 1, 46)
    for i, k in enumerate((-90, -30, 30, 90)): L = (90 + 70 * ((i * 2) % 3)) * u + 14 * math.sin(t * 3 + i); y0 = 520 - k * .28; ln(x + k, y0, x + k, y0 + L, (.84, .10, .12), 1, 26); circle(x + k, y0 + L, 19, (.90, .16, .16), 1); circle(x + k - 5, y0 + L - 5, 5, (1, .7, .7), 1)
def s2(t):      # close up
    socotra(1, t, 1); trunk(1130, t, eo(seg(t, S(2) + .2, S(2) + 1.8))); st(480, t, 'socotri', 580, 1, 'carry', 1, .6 + .15 * math.sin(t * 6)); resin(700, 570, 210); sparkles(t, 26, GOLD, .8)
def s3(t):      # what it is used for
    livingroom(window=False); table(1180, F, 960, 150); a_, b_, c_ = (eb(Q.u(t, 3, w, .35, .15)) for w in ('medicine', 'pottery', 'nail')); [f(x, F - 152, h * max(.02, k), 1) if k > 0 else None for f, x, h, k in ((medicine, 860, 250, a_), (claypot, 1180, 270, b_), (nailpolish, 1500, 250, c_))]; st(390, t, 'islewife', 590, 1, 'point'); sparkles(t, 26, GOLD, .8)
def s4(t):      # a third grows nowhere else
    socotra(1, t, 1); k, a = Q.pop(t, 4, 'thirty-seven'); st(330, t, 'hiker', 580, 1, 'cheer'); big('37%', 1130, 420, 640, 300, k, a); n = int(8 * eo(seg(t, S(4), S(5)))); [(dragontree(760 + 130 * i, F, 210, 1, t + i) if i % 8 in (0, 3, 6) else plant(760 + 130 * i, F, 90, 1, 1)) for i in range(8)]; sparkles(t, 26, GOLD, .8)
def s5(t):      # the plaque
    socotra(1, t, 1); g = eb(Q.u(t, 5, 'heritage', .4, .2)); dragontree(1560, F, 540, 1, t); plaque(980, F, max(.5, g)); [st(x, t, l, 580, 1, 'cheer') for x, l in ((230, 'socotri'), (520, 'woman'))]; sparkles(t, 26, GOLD, .8)
def plaque(x, y, k):
    if P.glow: return
    frect(x - 30, y - 220, 60, 220, 0, (.44, .32, .24), 1); frect(x - 235 * k, y - 215 - 235 * k, 470 * k, 235 * k, 14, (.30, .22, .14), 1); frect(x - 220 * k, y - 215 - 220 * k, 440 * k, 205 * k, 8, GOLD, 1); text('WORLD', x, y - 215 - 150 * k, 84 * k, INK, 1); text('HERITAGE', x, y - 215 - 62 * k, 84 * k, INK, 1)
def s6(t):      # you beside it
    socotra(1, t, 1); dragontree(1180, F, 600, 1, t, 1); person(480, F, 610, 'stand', kind='you', to='think', u=.5 + .25 * math.sin(t * 4)); sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): socotra(1, 0, 1); dragontree(590, F, 600, 1, 0, 1); person(170, F, 500, 'stand', look='hiker', to='refuse', u=.6, mood=-1)
