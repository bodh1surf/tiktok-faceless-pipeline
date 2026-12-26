"""m251 Ten bestsellers - 16:9, Started Late 14. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

COLS = ((.24, .46, .56), (.62, .28, .34), (.36, .50, .30), (.72, .50, .22), (.40, .32, .56))
def s0(t):      # ten novels
    livingroom(); n = 1 + int(9.99 * eo(seg(t, 0, 1.5))); [novel(850 + 180 * (i % 5), 370 + 265 * (i // 5), 155, 1, .03 * math.sin(t * 4 + i), COLS[i % 5], 'NOVEL') for i in range(n)]; person(420, F, 600, 'stand', look='wesley', to='cheer', u=.4 + .25 * math.sin(t * 6), mood=1); sparkles(t, 18, GOLD, .7)
def s1(t):      # throws pages in the bin
    livingroom(); g = Q.u(t, 1, 'threw', .3, .1); basketbin(1150, F, 260); person(560, F, 600, 'stand', look='wesley', to='carry', u=.6 + .25 * math.sin(t * 6), mood=-1); [ball(lerp(760, 1150, q), 520 - 230 * math.sin(math.pi * q) + 60 * q, 44) for q in ((t * .9 + i / 3) % 1 for i in range(3))]; [ball(1080 + 75 * i, F - 268 - 20 * (i % 2), 46) for i in range(3)]; papers(1560, F - 60, 300); sparkles(t, 18, GOLD, .7)
def ball(x, y, r):
    if P.glow: return
    path(P.c, [(x + r * (1 if k % 2 else .82) * math.cos(k * .7), y + r * (1 if k % 2 else .82) * math.sin(k * .7)) for k in range(9)], (.95, .94, .90), 1); path(P.c, [(x - r * .4, y - r * .2), (x + r * .1, y + r * .1), (x + r * .4, y - r * .3)], (.70, .70, .68), 1, 5)
def basketbin(x, y, w):
    if P.glow: return
    path(P.c, [(x - w * .5, y - w), (x + w * .5, y - w), (x + w * .38, y), (x - w * .38, y)], (.52, .56, .62), 1); [path(P.c, [(x - w * .5 + w * .2 * i, y - w), (x - w * .38 + w * .152 * i, y)], (.36, .40, .46), 1, 7) for i in range(6)]; path(P.c, [(x - w * .53, y - w), (x + w * .53, y - w)], (.72, .76, .82), 1, 16)
def s2(t):      # no good
    livingroom(); g = Q.u(t, 2, 'good', .3, .1); person(560, F, 600, 'stand', look='wesley', to='slump', u=.45 + .25 * math.sin(t * 5), mood=-1); desk(1180, F, 520); typewriter(1180, F - 175, 330, 1, t); grade(1620, 440, 260 * max(.4, g), g, 'F', .06 * math.sin(t * 5)) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s3(t):      # jewellery then knitting
    livingroom(); a_ = Q.u(t, 3, 'jewelry', .3, .1); b_ = Q.u(t, 3, 'knitted', .3, .1); person(380, F, 600, 'stand', look='wesley', to='carry', u=.65 + .2 * math.sin(t * 8), mood=0); necklace(860, 470, 360, 1, t); saletag(1060, 640, 260, '', 'SOLD', a_, .04) if a_ > 0 else None; knitting(1450, 520, 400, max(.25, b_), t); sparkles(t, 18, GOLD, .7)
def s4(t):      # one novel
    office(); g = eb(Q.u(t, 4, 'novel', .35, .2)); stage_glow(1060, 480, 330, GOLD, .6); novel(1060, 500, 280 * max(.6, g), 1, .03 * math.sin(t * 4), COLS[0], 'NOVEL'); person(560, F, 600, 'stand', look='wesley', to='cheer', u=.3 + .4 * g + .12 * math.sin(t * 9), mood=1); person(1570, F, 600, 'stand', look='boss', face=-1, to='point', u=.5 + .25 * math.sin(t * 6), mood=1); sparkles(t, 18, GOLD, .7)
def s5(t):      # three million copies
    mall(); k, a = Q.pop(t, 5, 'three'); n = int(min(18, 3 + (t - S(5)) * 9)); [novel(900 + 150 * (i % 6), 700 - 150 * (i // 6), 120, 1, .05 * math.sin(i), COLS[i % 5], 'NOVEL') for i in range(n) if not (a > 0 and i >= 12)]; text('3 MILLION', 1270, 350, fit('3 MILLION', 880, 220) * max(.4, k), GOLD, a, outline=18); person(420, F, 600, 'stand', look='wesley', to='cheer', u=.45 + .3 * math.sin(t * 8), mood=1); sparkles(t, 18, GOLD, .7)
def s6(t):      # red coffin
    livingroom(); g = Q.u(t, 6, 'red', .3, .1); stage_glow(1160, F - 150, 330, RED, .3 + .3 * g); redcoffin(1160, F, 860, 1); [starp(960 + 230 * i, F - 190, 40 * (.6 + .5 * math.sin(t * 7 + i * 2)), g) for i in range(3)]; person(430, F, 600, 'stand', look='wesley', to='point', u=.5 + .25 * math.sin(t * 6), mood=1); sparkles(t, 18, GOLD, .7)
def starp(x, y, r, a):
    if a > .01 and r > 2 and not P.glow: path(P.c, [(x, y - r), (x + r * .2, y - r * .2), (x + r, y), (x + r * .2, y + r * .2), (x, y + r), (x - r * .2, y + r * .2), (x - r, y), (x - r * .2, y - r * .2)], WHITE, a)
def s7(t):      # coffee table, guest shocked
    livingroom(); g = Q.u(t, 7, 'coffee', .3, .15); redcoffin(960, F, 800, 1, max(.02, g), t); person(320, F, 600, 'stand', look='wesley', to='cheer', u=.4 + .25 * math.sin(t * 6), mood=1); person(1610, F, 590, 'stand', look='woman', face=-1, to='refuse', u=.4 + .35 * g + .12 * math.sin(t * 9), mood=-1); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): livingroom(); redcoffin(650, F, 660, 1, 1, 0); person(220, F, 560, 'stand', look='wesley', to='cheer', u=.45, mood=1)
