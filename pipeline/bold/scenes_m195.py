"""m195 Four words - 16:9, The Real Price 13. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

WR = ('A', 'DIAMOND', 'IS', 'FOREVER')
def s0(t):      # the billboard
    street(); billboard(1150, F, 740, 1, '', lambda x, y, w: (diamondring(x - w * .27, y + 10, w * .34, 1, t), [text(q, x + w * .18, y - w * .17 + w * .115 * i, w * .115, INK, 1) for i, q in enumerate(WR)] if not P.glow else None)); person(420, F, 600, 'stand', look='gerety', to='point', u=.5 + .2 * math.sin(t * 6), mood=1)
    sparkles(t, 18, GOLD, .7)
def s1(t):      # sales slump
    office(); g = Q.u(t, 1, 'ads', .4, .1); person(350, F, 590, 'stand', look='boss', to='slump' if g <= 0 else 'point', u=.35 + .2 * math.sin(t * 5), mood=-1 if g <= 0 else 1); diamondring(690, 560, 220, 1, t); monitor(1290, F, 760, 1, 'ADS' if g > 0 else '', '', GOLD, t, True)
    sparkles(t, 18, GOLD, .7)
def s2(t):      # one night, one line
    bedroom(bed_x=-900); person(560, F, 590, 'stand', look='gerety', to='point', u=.4 + .1 * math.sin(t * 12), mood=0); pad(1180, 500, 560, t)
    sparkles(t, 18, GOLD, .7)
def pad(x, y, w, t):
    if P.glow: return
    with on_(x, y, -.03): frect(-w * .5, -w * .46, w, w * .92, 8, (.97, .94, .82), 1); frect(-w * .5, -w * .46, w, w * .09, 8, (.70, .26, .26), 1); [text(q, 0, -w * .25 + w * .20 * i, w * .19, INK, k) for i, (q, cw) in enumerate(zip(WR, ('diamond', 'diamond', 'is', 'forever'))) for k in (Q.u(t, 2, cw, .15, .3 if i == 0 else .1),) if k > 0]
    pencil(x + w * .36 + 26 * math.sin(t * 11), y + w * .30 + 12 * math.sin(t * 14), 230, 1, -.7)
def s3(t):      # the men in the office
    office(); g = Q.u(t, 3, 'mean', .3, .1); person(330, F, 590, 'stand', look='gerety', to='carry', u=.8, mood=0 if g <= 0 else -1); letter_(620, 470, 300, t); [person(x, F, 580, 'stand', look=l, face=-1, to='refuse', u=.45 + .25 * math.sin(t * 6 + x), mood=-1) for x, l in ((1080, 'boss'), (1350, 'major'), (1620, 'dad'))]
    sparkles(t, 18, GOLD, .7)
def letter_(x, y, w, t):
    if P.glow: return
    with on_(x, y, .04 * math.sin(t * 4)): frect(-w * .5, -w * .40, w, w * .80, 6, (.97, .94, .82), 1); text('FOREVER', 0, 0, fit('FOREVER', w * .84, w * .30), INK, 1)
def s4(t):      # eight in ten brides
    hall(seats=False); k = Q.u(t, 4, 'eight', .8, .2); n = 8 * k; [(person(190 + 172 * i, F, 460, 'stand', look='elsie' if i % 2 else 'girl', to='cheer' if i < n else None, u=.35 + .15 * math.sin(t * 6 + i), mood=1 if i < n else 0), diamondring(190 + 172 * i, 268, 100 * eb(cl(n - i)), 1, t + i) if n > i else None) for i in range(10)]
def s5(t):      # how much to spend
    livingroom(); a_, b = Q.pop(t, 5, 'one'), Q.pop(t, 5, 'three'); person(400, F, 590, 'stand', look='man', to='slump' if b[1] > 0 else 'think', u=.4 + .2 * math.sin(t * 5), mood=-1 if b[1] > 0 else 0); wallet(760, 600, 260, 1, 0); m = 3 if b[1] > 0 else 1; [cal_page(1120 + 250 * i, 460, 230, 1, .04 * math.sin(t * 4 + i), 'PAY', str(i + 1)) for i in range(m)] if a_[1] > 0 else diamondring(1300, 480, 300, 1, t)
    sparkles(t, 18, GOLD, .7)
def s6(t):      # who decided
    street(); g = Q.u(t, 6, 'cost', .3, .1); person(480, F, 610, 'stand', kind='you', to='think', u=.5 + .15 * math.sin(t * 4)); diamondring(1100, 510, 380, 1, t, .04 * math.sin(t * 3)); saletag(1520, 520, 360 * max(.02, g), '', '$?', g, .06 * math.sin(t * 4)) if g > 0 else None
    sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): street(); stage_glow(500, F - 280, 330, (.5, .8, 1), .4); diamondring(500, F - 260, 520, 1, 1)
