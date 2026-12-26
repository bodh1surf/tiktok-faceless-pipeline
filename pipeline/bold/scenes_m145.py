"""m145 Lost in the mall - 16:9, What People Really Do 15. True: papers in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

CARDS = ((.86, .46, .42), (.40, .62, .80), (.50, .72, .54), (.94, .74, .32))
def card(x, y, w, i, t, a=1.0, rot=0.0, fake=False):
    """a short childhood story on a card, with a little picture."""
    if a <= .01: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); h = w * 1.35; frect(-w / 2, -h / 2, w, h, 12, (.95, .93, .87), a)
    if not P.glow:
        frect(-w * .42, -h * .44, w * .84, h * .50, 6, tuple(v * .55 for v in CARDS[i]), a); c.save(); c.rectangle(-w * .42, -h * .44, w * .84, h * .50); c.clip()
        if i == 0: cake(0, h * .05, w * .50, a, t)
        elif i == 1: dog(0, h * .05, w * .55, a, t)
        elif i == 2: circle(w * .22, -h * .30, w * .09, (1, .86, .42), a); person(-w * .12, h * .08, h * .40, 'run', look='kid', mood=1)
        else: [frect(-w * .42 + w * .30 * q, -h * .36, w * .24, h * .22, 3, CARDS[q], a) for q in range(3)]; person(0, h * .06, h * .30, 'stand', look='kid', mood=-1)
        c.restore(); [frect(-w * .38, h * (.13 + .09 * j), w * (.76, .66, .72, .44)[j], h * .035, 3, (.68, .67, .64), a) for j in range(4)]
    c.restore()
def crowd(t, a=1.0): [person((x + sp * t) % (W + 300) - 150, F, 640, 'walk', look=l, face=1 if sp > 0 else -1, a=a, mood=0) for x, l, sp in ((200, 'boss', 120), (1500, 'woman', -100), (900, 'man', 90), (1800, 'mom', -130))]
def s0(t):      # a lost child, then the picture breaks
    mall(); n = Q.u(t, 0, 'never', .25, .1); crowd(t, .92 * (1 - n)); stage_glow(960, F - 150, 260, GOLD, .5 * (1 - n)); person(960, F + 40, 340, 'stand', look='kid', to='refuse', u=.5 + .25 * math.sin(t * 7), mood=-1); k, a = Q.pop(t, 0, 'never'); stamp('NEVER HAPPENED', 960, 400, 1000, k) if a > 0 else None
def s1(t):      # four stories
    livingroom(); person(360, F, 580, 'stand', look='student', to='carry', u=.6 + .1 * math.sin(t * 4), mood=1); [card(750 + 300 * i, 500 + 8 * math.sin(t * 3 + i), 260, i, t, eo(seg(t, S(1) + .3 + .35 * i, S(1) + .6 + .35 * i)), .04 * math.sin(t * 2 + i * 2)) for i in range(4)]
def s2(t):      # three real ones, from the family
    livingroom(); f = Q.u(t, 2, 'families', .3, .2); [card(690 + 330 * i, 470, 270, i, t, 1, .03 * math.sin(t * 2 + i)) for i in range(3)]; [tick(690 + 330 * i, 610, 80, Q.u(t, 2, 'true', .3, .1 - .12 * i), ACC, 1, 26) for i in range(3)] if t > Q(2, 'true') - .1 else None; person(230, F, 580, 'stand', look='mom', a=max(.001, f), to='cheer', u=.3 + .1 * math.sin(t * 5), mood=1); person(1760, F, 580, 'stand', look='dad', a=max(.001, f), face=-1, to='cheer', u=.3 + .1 * math.sin(t * 5 + 1), mood=1)
def s3(t):      # the fourth
    m = t > Q(3, 'said') + .1; g = Q.u(t, 3, 'made', .25, .1)
    if not m: livingroom(); person(420, F, 580, 'stand', look='engineer', to='point', u=.75 + .1 * math.sin(t * 5), mood=1); card(1080, 480, 400, 3, t, 1, .03 * math.sin(t * 3)); stamp('FAKE', 1330, 600, 360, 1 + .4 * (1 - g)) if g > 0 else None
    else: mall(); crowd(t + 3); stage_glow(960, F - 150, 260, GOLD, .5); person(960 + 40 * math.sin(t * 2), F + 40, 340, 'stand', look='kid', to='refuse', u=.5 + .25 * math.sin(t * 7), mood=-1, face=1 if math.sin(t * 2.4) > 0 else -1)
def s4(t):      # one in four remembers it
    office(); g = Q.u(t, 4, 'four', .3, .1); r = Q.u(t, 4, 'remembered', .3, .1); [person(x, F, 540, 'stand', look=l, to='cheer' if i == 2 and g > 0 else 'refuse', u=.3 + .1 * math.sin(t * 5 + i), mood=1 if i == 2 and g > 0 else 0) for i, (x, l) in enumerate(((330, 'student'), (680, 'cook'), (1030, 'student2'), (1380, 'woman')))]; stage_glow(1030, 440, 260, GOLD, .7 * g)
    if r > 0: card(1690, 470, 330 * r, 3, t, r, .04 * math.sin(t * 3)); [circle(1150 + 110 * i, 330 + 20 * i, 14 + 8 * i, WHITE, r) for i in range(3)]
def s5(t):      # they throw out a real one
    livingroom(); g = Q.u(t, 5, 'real', .25, .1); p_ = Q.u(t, 5, 'five', .3, .1); [card(650 + 330 * i, 440 + 8 * math.sin(t * 3 + i), 260, i, t, 1, .03 * math.sin(t * 2 + i)) for i in range(4)]; person(260, F, 580, 'stand', look='cook', to='think' if p_ <= 0 else 'point', u=.7 + .1 * math.sin(t * 5), mood=0); cross(980, 440, 150, g, RED, 1, 32) if g > 0 else None; tick(980, 680, 60, 1, ACC, g, 20) if g > 0 else None; k, a = Q.pop(t, 5, 'five'); text('5 OF 24', 1480, 690, 120 * k, GOLD, a, outline=11)
def s6(t):      # your oldest one
    bedroom(); o = Q.u(t, 6, 'oldest', .3, .1); person(560, F, 580, 'stand', kind='you', to='think', u=.65 + .1 * math.sin(t * 4)); c = P.c; w = 380; x, y = 1220, 470; frect(x - w * .62, y - w * .56, w * 1.24, w * 1.18, 8, (.95, .94, .90), 1); frect(x - w * .54, y - w * .48, w * 1.08, w * .84, 4, (.50, .62, .66), 1)
    if not P.glow: c.save(); c.rectangle(x - w * .54, y - w * .48, w * 1.08, w * .84); c.clip(); person(x, y + w * .34, w * .72, 'stand', look='kid', to='cheer', u=.5 + .2 * math.sin(t * 5), mood=1, a=1 - .75 * o); c.restore()
    text('?', x, y - 10, 280 * max(.01, o), GOLD, o, outline=16)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): mall(); person(250, F, 560, 'stand', look='boss'); person(840, F, 560, 'stand', look='woman', face=-1); stage_glow(540, F - 120, 230, GOLD, .5); person(540, F + 20, 320, 'stand', look='kid', to='refuse', u=.6, mood=-1)
