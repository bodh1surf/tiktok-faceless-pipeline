"""m139 The dyed wine - 16:9, What People Really Do 12. True: papers in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # the white wine turns red while you watch
    lab(); d = seg(t, .15, 1.7); wineglass(960, F, 570, 1, mixcol(WHITEWINE, REDWINE, seg(d, .25, 1)), .58, t, dye=d); [person(x, F, h, 'stand', look=l, face=f, to='think' if d < .9 else 'refuse', u=.6 + .1 * math.sin(t * 5 + x), mood=0) for x, h, l, f in ((270, 560, 'student', 1), (530, 520, 'cook', 1), (1390, 540, 'student2', -1), (1650, 560, 'woman', -1))]
def s1(t):      # words for white, words for red
    lab(); r = Q.u(t, 1, 'red', .3, .1); wineglass(430, F, 480, 1, WHITEWINE, .6, t); wineglass(1500, F, 480, r, REDWINE, .6, t); person(960, F, 580, 'stand', look='student', to='think', u=.6 + .1 * math.sin(t * 4), mood=1, face=-1 if r <= 0 else 1)
    for w, f, x, y, z in (('honey', honey, 190, 430, 170), ('lemon', lemon, 690, 400, 180), ('cherry', cherries, 1250, 430, 190), ('raspberry', raspberry, 1750, 440, 180)): k, a = Q.pop(t, 1, w); f(x, y + 8 * math.sin(t * 3 + x), z * max(.01, k), a)
def s2(t):      # smell, write
    classroom(board=''); g = Q.u(t, 2, 'wrote', .3, .2)
    for i, (x, l) in enumerate(((330, 'student'), (840, 'cook'), (1350, 'student2'))): wineglass(x + 150, F - 175, 230, 1, WHITEWINE if i != 1 else REDWINE, .55, t + i); desk(x + 190, F, 300); person(x, F, 540, 'stand', look=l, to='point' if g <= 0 else 'talk', u=.55 + .2 * math.sin(t * 5 + i * 2), mood=0); notebook(x + 285, F - 210, 130, g, seg(t, Q(2, 'wrote') - .2, S(3)), .05) if g > 0 else None
def s3(t):      # someone dyes it
    lab(); d = seg(t, Q(3, 'dyed') - .5, Q(3, 'dyed') + .7); stage_glow(850, 470, 330, REDWINE, .6 * d); wineglass(850, F, 410, 1, mixcol(WHITEWINE, REDWINE, seg(d, .3, 1)), .5, t, dye=d); [wineglass(x, F, 410, 1, WHITEWINE, .5, t + x) for x in (1230, 1560)]; drip(850, 440, t, d); person(620, F, 590, 'stand', look='engineer', to='point', u=.95, mood=1)
def drip(x, y, t, d): frect(x - 18, y - 210, 36, 70, 16, (.80, .30, .32), 1); frect(x - 9, y - 145, 18, 90, 4, (.80, .88, .94), 1); frect(x - 7, y - 110, 14, 52, 3, REDWINE, 1); [circle(x, y - 48 + 130 * q * q, 10, REDWINE, 1) for q in ((t * 2.4) % 1,) if 0 < d < .9]
def s4(t):      # a nose finds nothing
    lab(); n = Q.u(t, 4, 'no', .2, .05); wineglass(1480, F, 540, 1, REDWINE, .55, t); bighead(400, 460, 250, 1, None, 1, mood=0)
    [ln(1330 - 560 * q, 430 + 34 * math.sin(q * 16 - t * 5) + 60 * i, 1330 - 560 * q - 34, 430 + 34 * math.sin(q * 16 - .9 - t * 5) + 60 * i, (.92, .70, .78), (1 - n) * .8 * math.sin(math.pi * q), 9) for i in range(2) for q in (j / 12 for j in range(13))]; k, a = Q.pop(t, 4, 'smell'); text('NO SMELL', 1000, 290, 140 * k, GOLD, a, outline=13)
def s5(t):      # red words come out anyway
    lab(); g = Q.u(t, 5, 'described', .3, .1); person(560, F, 580, 'stand', look='student', to='talk', u=.6 + .3 * math.sin(t * 7), mood=1); wineglass(330, F, 420, 1, REDWINE, .55, t); person(1700, F, 560, 'stand', look='cook', face=-1, to='talk', u=.5 + .3 * math.sin(t * 6), mood=1)
    for i in range(5): q = (t * .42 + i / 5) % 1; (cherries if i % 2 else raspberry)(lerp(760, 1520, q), 440 - 80 * math.sin(math.pi * q) + 14 * math.sin(t * 4 + i), 150, g * min(1, 6 * q * (1 - q)))
def s6(t):      # eyes against nose
    lab(); e = Q.u(t, 6, 'eyes', .25, .1); o = Q.u(t, 6, 'overruled', .25, .1); bighead(860, 470, 270, 1, None, 1, mood=0, eyes=1 + .9 * e); wineglass(1500, F, 480, 1, REDWINE, .55, t); tick(1200, 620, 60, 1 - e, ACC, 1 - e, 18) if e < 1 else None; [ln(1090, 520 + 8 * i, 1400, 440 + 40 * i, GOLD, o * (.5 + .5 * math.sin(t * 9 + i)), 10) for i in range(3)]; person(300, F, 540, 'stand', look='engineer', to='point', u=.7 + .1 * math.sin(t * 5), mood=1)
def s7(t):      # your glass
    diner(name=''); w = Q.u(t, 7, 'taste', .3, .1); table(1130, F, 620); person(560, F, 580, 'stand', kind='you', to='think', u=.65 + .1 * math.sin(t * 4)); [wineglass(x, F - 150, 400, 1, mixcol(WHITEWINE, REDWINE, .5 + .5 * math.sin(t * 2.4 + i * 2.1)), .55, t) for i, x in enumerate((950, 1310))]; k, a = Q.pop(t, 7, 'else'); text('?', 1650, 400, 330 * k, GOLD, a, outline=16)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): lab(); wineglass(300, F, 500, 1, WHITEWINE, .58, 1); wineglass(720, F, 500, 1, REDWINE, .58, 1)
