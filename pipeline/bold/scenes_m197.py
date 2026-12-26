"""m197 Her first app at eighty - 16:9, Started Late 11. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def scr(t, u): return lambda w, h: (hinastand(0, h * .28, w * .84, u, 1, t), frect(-w * .30, h * .32, w * .60, h * .08, 10, ACC, 1))
def s0(t):      # her and her app
    livingroom(); stage_glow(1130, 500, 340, ACC, .5); smartphone(1130, 490, 500, 1, .04 * math.sin(t * 3), scr(t, .3 + .7 * ((t * .5) % 1))); person(560, F, 600, 'stand', look='wakamiya', to='cheer', u=.4 + .2 * math.sin(t * 7), mood=1); k = eb(seg(t, .5, .9)); text('80+', 1560, 480, 270 * max(.01, k), GOLD, 1, outline=18)
def s1(t):      # the bank
    office(); k, a = Q.pop(t, 1, 'sixty'); person(560, F, 590, 'stand', look='wakamiya', to='point', u=.4 + .15 * math.sin(t * 8), mood=0); desk(900, F, 520); [(coin_stack(780 + 120 * i, F - 160, 3 + i % 2, 46)) for i in range(3)]; text('60', 1450, 430, 360 * max(.01, k), GOLD, a, outline=20)
def s2(t):      # a computer
    livingroom(); g = Q.u(t, 2, 'computer', .3, .15); desk(1160, F, 700); monitor(1160, F - 150, 460 * max(.05, g), g, 'HELLO', '', ACC, t) if g > 0 else gift(1160, F - 150, 260); person(560, F, 600, 'stand', look='wakamiya', to='cheer' if g > 0 else 'carry', u=.45 + .25 * math.sin(t * 7), mood=1)
def s3(t):      # beat young people
    livingroom(); g = Q.u(t, 3, 'beat', .3, .1); person(560, F, 590, 'stand', look='wakamiya', to='cheer' if g > 0 else 'phone', u=.7 + .25 * math.sin(t * 8) * g, mood=1); person(1360, F, 580, 'stand', look='student2', face=-1, to='slump' if g > 0 else 'phone', u=.7 if g <= 0 else .4 + .1 * math.sin(t * 5), mood=-1 if g > 0 else 1); medal(960, 470, 220 * max(.02, g), g, '1') if g > 0 else smartphone(960, 480, 380, 1, .06 * math.sin(t * 4), scr(t, 1))
def s4(t):      # make it yourself
    office(); g = Q.u(t, 4, 'herself', .3, .1); person(430, F, 590, 'stand', look='wakamiya', to='cheer' if g > 0 else 'talk', u=.4 + .2 * math.sin(t * 8), mood=-1 if g > 0 else 1); desk(1200, F, 420, laptop=True); person(1550, F, 590, 'stand', look='engineer', face=-1, to='point', u=.45 + .2 * math.sin(t * 6), mood=1); bubble('YOU DO IT', 1130, 360, 480, 160, g, tail=1) if g > 0 else None
def s5(t):      # the game
    livingroom(); u = eio(seg(t, S(5) + .2, Q(5, 'place') + .1)); person(360, F, 590, 'stand', look='wakamiya', to='point', u=.5 + .2 * math.sin(t * 6), mood=1); hinastand(1130, F, 820, u, 1, t); tick(1680, 400, 110, seg(t, Q(5, 'place'), Q(5, 'place') + .3), ACC, 1, 30) if t > Q(5, 'place') else None
def s6(t):      # the hug
    hall(seats=False); g = Q.u(t, 6, 'hug', .4, .2); person(lerp(560, 850, g), F, 570, 'stand', look='wakamiya', to='cheer', u=.3 + .1 * math.sin(t * 6), mood=1); person(lerp(1360, 1000, g), F, 610, 'stand', look='grandad', face=-1, to='carry', u=.6 + .1 * math.sin(t * 5), mood=1); [heart(1400 + 130 * i, 420 + 60 * (i % 2) + 14 * math.sin(t * 5 + i), 120 * max(.01, g), g) for i in range(3)]; sparkles(t, 20, GOLD, .8)
def s7(t):      # wings
    sky(1, .5); g = Q.u(t, 7, 'wings', .4, .15); y = F - 10 - 90 * g + 14 * math.sin(t * 3); wings_(960, y - 390, 330 * max(.02, g), t); stage_glow(960, 480, 380, GOLD, .7 * g); person(960, y, 560, 'stand', look='wakamiya', to='cheer', u=.4 + .2 * math.sin(t * 5), mood=1)
def wings_(x, y, w, t):
    if P.glow or w < 10: return
    f = .22 * math.sin(t * 6)
    for s in (-1, 1): [path(P.c, [(x + s * 20, y + 34 * i), (x + s * w * .5, y - w * (.62 + f) + 60 * i, x + s * w * (1.15 - .16 * i), y - w * (.50 + f) + 74 * i, x + s * w * (1.28 - .20 * i), y - w * (.16 + f * .5) + 78 * i), (x + s * w * .8, y + 60 * i, x + s * w * .4, y + 60 + 44 * i, x + s * 20, y + 60 + 34 * i)], ((.97, .98, 1), (.88, .92, .98), (.78, .85, .95))[i], 1) for i in (2, 1, 0)]
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): livingroom(); smartphone(690, F - 270, 500, 1, .04, scr(1, 1)); person(270, F, 550, 'stand', look='wakamiya', to='cheer', u=.45, mood=1)
