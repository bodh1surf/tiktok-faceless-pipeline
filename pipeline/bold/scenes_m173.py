"""m173 The square watermelon - 16:9, The Real Price 8. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # ninety dollars, not for eating
    livingroom(); n = Q.u(t, 0, 'eat', .25, .1); stage_glow(960, 560, 330, ACC, .4); pedestal(960, F, 480, 170); watermelon(960, F - 170, 330, 1, 1, .03 * math.sin(t * 5)); person(430, F, 590, 'stand', look='man', to='cheer' if n <= 0 else 'refuse', u=.4 + .15 * math.sin(t * 7), mood=1 if n <= 0 else -1); text('$90', 1480, 440, 330, GOLD, 1, outline=20); cross(960, F - 335, 230, n, RED, 1, 40) if n > 0 else None
    sparkles(t, 18, GOLD, .7)
def s1(t):      # inside clear boxes
    farm(); g = Q.u(t, 1, 'square', .4, .2); person(330, F, 580, 'stand', look='planter', to='point', u=.75 + .1 * math.sin(t * 5), mood=1); [(watermelon(x, F, 150 + 14 * math.sin(t * 2 + x), 1, 0), glassbox(x, F, 280 * max(.02, eb(cl(g * 1.5 - .2 * i)))) if g > 0 else None) for i, x in enumerate((780, 1140, 1500))]
def s2(t):      # it fills the box
    farm(); u = eio(seg(t, S(2) + .1, Q(2, 'cube') + .1)); watermelon(1060, F, lerp(200, 440, u), 1, u ** 2); glassbox(1060, F, 460); person(480, F, 590, 'stand', look='planter', to='cheer', u=.3 + .5 * u, mood=1)
    sparkles(t, 18, GOLD, .7)
def s3(t):      # it fits the fridge
    kitchen(); g = eio(seg(t, Q(3, 'fits') - .1, Q(3, 'fridge') + .1)); o = eo(seg(t, S(3) + .2, S(3) + .7)); fridge(1130, F, 580, 1, max(.12, o)); wx, wy = lerp(700, 1130, g), lerp(560, F - 176, g); watermelon(wx, wy, 190, 1, 1); person(440, F, 590, 'stand', look='woman', to='carry', u=.8, mood=1); watermelon(1660 + 30 * math.sin(t * 2), F, 260, 1, 0, .3 * math.sin(t * 2))
def s4(t):      # picked too early
    farm(); g = Q.u(t, 4, 'ripe', .3, .2); person(420, F, 590, 'stand', look='planter', to='carry', u=.7 + .1 * math.sin(t * 5), mood=0); watermelon(900, F, 340, 1, 1); slice_(1440, 560, 480 * max(.02, g), .15 * math.sin(t * 3)) if g > 0 else None
    sparkles(t, 18, GOLD, .7)
def slice_(x, y, w, rot):
    if P.glow or w < 4: return
    with on_(x, y, rot, w) as c: path(c, [(-.5, -.10), (-.40, .44, .40, .44, .5, -.10)], (.24, .46, .22), 1); path(c, [(-.44, -.10), (-.34, .36, .34, .36, .44, -.10)], (.93, .95, .84), 1); path(c, [(-.36, -.10), (-.28, .27, .28, .27, .36, -.10)], (.96, .84, .80), 1); [shape_e(-.20 + .10 * i, .02 + .05 * (i % 2), .014, .022, (.93, .90, .80), 1) for i in range(5)]
def s5(t):      # for show
    livingroom(); g = Q.u(t, 5, 'ornament', .3, .1); frect(700, F - 260, 1000, 24, 6, (.46, .33, .22), 1); vase(860, F - 260); watermelon(1190, F - 260, 230, 1, 1); clock(1510, F - 360, 92, t, 1, WHITE, 1); stage_glow(1190, F - 370, 260, GOLD, .5); person(400, F, 590, 'stand', look='man', to='cheer', u=.35 + .12 * math.sin(t * 5), mood=1); saletag(1200, F - 120, 330 * max(.02, g), '', '$90', g, .04 * math.sin(t * 4)) if g > 0 else None
    sparkles(t, 18, GOLD, .7)
def vase(x, y):
    if P.glow: return
    [ (ln(x, y - 120, x + dx, y - 250 + abs(dx) * .4, (.30, .50, .28), 1, 7), circle(x + dx, y - 256 + abs(dx) * .4, 24, k, 1)) for dx, k in ((-54, (.90, .44, .50)), (0, GOLD), (54, (.72, .50, .84)))]; path(P.c, [(x - 34, y - 140), (x - 80, y - 60, x - 50, y, x - 40, y), (x + 40, y), (x + 50, y, x + 80, y - 60, x + 34, y - 140)], (.34, .52, .70), 1)
def s6(t):      # lost the watermelon
    kitchen(); g = Q.u(t, 6, 'lost', .3, .1); fridge(1300, F, 580, 1, 1, lambda x, y, w: watermelon(x, y, w)); tick(1080, 330, 100, 1 if t > Q(6, 'fridge') else 0, ACC, 1, 28) if t > Q(6, 'fridge') else None; person(560, F, 600, 'stand', kind='you', to='refuse' if g > 0 else 'think', u=.45 + .12 * math.sin(t * 6))
    sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): livingroom(); stage_glow(500, F - 260, 300, ACC, .4); pedestal(500, F, 560, 160); watermelon(500, F - 160, 360, 1, 1)
