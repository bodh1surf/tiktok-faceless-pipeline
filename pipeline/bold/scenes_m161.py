"""m161 He drank the bacteria - 16:9, It Really Happened 19. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

GERM = (.46, .76, .36)
def s0(t):      # the cup and the germs
    lab(); u = eio(seg(t, .3, 1.4)); person(700, F, 600, 'stand', look='doctor', to='think', u=.35 + .6 * u, mood=1); beaker(860 - 40 * u, 560 - 150 * u, 170, 1, .7 - .3 * u, (.62, .66, .30), t, -.9 * u); [germ(1330 + 190 * math.cos(t * .8 + i * 1.26), 470 + 120 * math.sin(t * 1.1 + i * 1.26), 74 + 12 * (i % 2), 1, t + i) for i in range(5)]
def s1(t):      # germs against stress
    hospital(); g = Q.u(t, 1, 'germs', .3, .1); o = Q.u(t, 1, 'other', .3, .1); person(300, F, 590, 'stand', look='doctor', to='point', u=.75 + .1 * math.sin(t * 6), mood=1); stomach(840, 480, 330, 1, .7, t); [germ(840 + 220 * math.cos(t + i * 2.1), 480 + 130 * math.sin(t * 1.2 + i * 2.1), 58, g, t + i) for i in range(3)]; [person(x, F, 580, 'stand', look=l, face=-1, a=max(.001, o), to='refuse', u=.45 + .2 * math.sin(t * 7 + x), mood=-1) for x, l in ((1370, 'engineer'), (1650, 'boss'))]
def s2(t):      # healthy animals
    lab(); h = Q.u(t, 2, 'healthy', .3, .1); person(360, F, 590, 'stand', look='doctor', to='think' if h > 0 else 'point', u=.7 + .06 * math.sin(t * 5), mood=-1 if h > 0 else 0); [piglet(x, F - abs(34 * math.sin(t * 6 + i)) * h, 330, t + i, 1 if i == 0 else -1) for i, x in enumerate((900, 1380))]; [germ(1140 + 130 * math.sin(t * 2 + i * 3), 330 + 40 * math.cos(t * 2 + i), 50, 1 - h, t) for i in range(2)]; [tick(x, 380, 90, h, ACC, h, 26) for x in (900, 1380)] if h > 0 else None
def piglet(x, y, w, t, face=1):
    if P.glow: return
    col = (.95, .66, .66)
    with on_(x, y, 0, face * w, w) as c: [path(c, [(dx, -.28), (dx + .02 * math.sin(t * 6 + i), -.04)], shade(col, .86 if i % 2 else 1), 1, .10) for i, dx in enumerate((-.26, -.14, .12, .24))]; path(c, [(-.40, -.36), (-.52, -.42, -.46, -.52, -.56, -.50)], col, 1, .03); shape_e(-.04, -.38, .36, .23, col, 1); shape_e(.32, -.50, .19, .18, col, 1); shape_e(.49, -.47, .07, .08, shade(col, .84), 1); [shape_e(.50, -.49 + .05 * i, .013, .016, (.4, .2, .2), 1) for i in range(2)]; path(c, [(.20, -.62), (.16, -.80), (.34, -.66)], shade(col, .84), 1); shape_e(.36, -.54, .020, .026, (.1, .06, .06), 1)
def s3(t):      # broth, then down it goes
    lab(); d = eio(seg(t, Q(3, 'drank') - .35, Q(3, 'drank') + .5)); person(640, F, 600, 'stand', look='doctor', to='think', u=.35 + .6 * d, mood=0); beaker(lerp(830, 790, d), lerp(600, 410, d), 200, 1, .8 - .5 * d, (.62, .52, .28), t, -.9 * d); stage_glow(1400, 470, 300, ACC, .4); stomach(1400, 470, 360, 1, .15 + .5 * d, t); [germ(1400 + 60 * (i - 1), lerp(150, 470, (t * .6 + i / 3) % 1), 40, d, t + i) for i in range(3)] if d > 0 else None
def s4(t):      # nobody told her
    kitchen(); g = Q.u(t, 4, 'wife', .3, .1); person(520, F, 590, 'stand', look='doctor', to='refuse', u=.35 + .1 * math.sin(t * 6), mood=0); beaker(760, F, 150, 1, .15, (.62, .52, .28), t); person(1260, F, 580, 'stand', look='woman', face=-1, to='cheer' if g > 0 else 'stand', u=.55 + .3 * math.sin(t * 11), mood=-1 if g > 0 else 0); text('?!', 1600, 400, 330 * max(.01, g), RED, g, outline=18)
def s5(t):      # bad breath
    livingroom(); b = Q.u(t, 5, 'mother', .3, .1); person(560, F, 590, 'stand', look='doctor', to='slump', u=.4 + .15 * math.sin(t * 3), mood=-1); [puff(700 + 420 * q, 320 + 30 * math.sin(q * 9 + i), 50 + 90 * q, (.62, .78, .34), .7 * math.sin(math.pi * q)) for i, q in ((i, (t * .45 + i / 7) % 1) for i in range(7))] if not P.glow and b > 0 else None; person(1370 + 90 * Q.u(t, 5, 'bad', .3, .1), F, 560, 'stand', look='gran', face=-1, to='refuse', u=.4 + .5 * b, mood=-1)
def s6(t):      # the camera sees them
    hospital(); g = Q.u(t, 6, 'proved', .3, .1); person(420, F, 590, 'stand', look='nurse', to='point', u=.8 + .1 * math.sin(t * 5), mood=1); screen(1180, 430, t, g)
def screen(x, y, t, g):
    if P.glow: return
    frect(x - 330, y - 190, 660, 400, 16, (.10, .11, .14), 1); frect(x - 306, y - 166, 612, 352, 10, (.52, .16, .17), 1); [shape_e(x + 210 * math.cos(i * 1.05), y + 10 + 110 * math.sin(i * 1.05), 90, 52, (.66, .24, .24), 1) for i in range(6)]; shape_e(x, y + 10, 120, 70, (.24, .06, .08), 1); [germ(x + (i - 1) * 190, y + 10 + 60 * math.sin(t * 2 + i * 2), 70, 1, t + i) for i in range(3)]; ring(x, y, 180, t, Q(6, 'proved'), .8, GOLD)
def s7(t):      # tablets, then Stockholm
    hall(seats=False); g = Q.u(t, 7, 'nobel', .35, .15); stage_glow(1050, 450, 380, GOLD, .7 * g); person(560, F, 600, 'stand', look='doctor', to='cheer' if g > 0 else 'think', u=.55 + .2 * math.sin(t * 7), mood=1); pills(1050, 560, 1 - g); medal(1050, 480, 330 * max(.02, g), g, '1'); person(1560, F, 590, 'stand', look='officer', face=-1, a=max(.001, g), to='cheer', u=.4 + .15 * math.sin(t * 6), mood=1); sparkles(t, 20, GOLD, .7) if g > 0 else None
def pills(x, y, a):
    if a <= .02 or P.glow: return
    frect(x - 110, y - 210, 220, 300, 26, (.90, .55, .22), a); frect(x - 122, y - 250, 244, 66, 12, (.95, .95, .93), a); frect(x - 110, y - 110, 220, 120, 0, (.97, .96, .92), a); [frect(x - 80 + 60 * i, y - 74, 44, 44, 20, ((.86, .30, .30), (.34, .60, .80), (.94, .78, .30))[i], a) for i in range(3)]
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): lab(); person(300, F, 540, 'stand', look='doctor', to='think', u=.9, mood=1); beaker(430, F - 330, 150, 1, .5, (.62, .66, .30), 1, -.8); [germ(x, F - y, 80, 1, i) for i, (x, y) in enumerate(((640, 420), (860, 300), (680, 160)))]
