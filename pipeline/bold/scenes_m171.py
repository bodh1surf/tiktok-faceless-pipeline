"""m171 The three million dollar tuna - 16:9, The Real Price 7. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # the fish and the price
    fishmarket(); stage_glow(900, 500, 420, GOLD, .5); tuna(860, 560, 1050, 1, .015 * math.sin(t * 4), t); person(1640, F, 590, 'stand', look='tunaking', face=-1, to='cheer', u=.5 + .2 * math.sin(t * 7), mood=1); text('$3,000,000', 830, 285, 200, GOLD, eo(seg(t, Q(0, 'three') - .3, Q(0, 'three') + .1)), outline=14)
def s1(t):      # six hundred pounds
    fishmarket(); g = Q.u(t, 1, 'six', .3, .1); tuna(1130, 540, 1000, 1, .015 * math.sin(t * 4), t); person(330, F, 580, 'stand', look='worker', to='point', u=.8 + .1 * math.sin(t * 5), mood=0); text('600 LB', 1130, 280, 200 * max(.01, g), GOLD, g, outline=14)
def s2(t):      # forty against five thousand
    fishmarket(); f, v = Q.u(t, 2, 'forty', .3, .1), Q.u(t, 2, 'five', .3, .1); sushi(480, 520, 300 * max(.02, f), f); text('$40', 480, 660, 180 * max(.01, f), WHITE, f, outline=13); sushi(1330, 460, 420 * max(.02, v), v); text('$5,000', 1330, 630, 280 * max(.01, v), GOLD, v, outline=17); person(840, F, 580, 'stand', look='woman', to='cheer' if v > 0 else 'think', u=.5 + .3 * math.sin(t * 8), mood=-1)
def s3(t):      # the sushi king
    diner(name='SUSHI', nx=1300); person(600, F, 610, 'stand', look='tunaking', to='carry', u=.8 + .06 * math.sin(t * 5), mood=1); table(1240, F, 760); [sushi(1000 + 240 * i, F - 150, 190) for i in range(3)]
def s4(t):      # he always wins
    fishmarket(); g = Q.u(t, 4, 'every', .3, .1); tuna(1180, 610, 700, 1, .01 * math.sin(t * 4), t); person(520, F, 600, 'stand', look='tunaking', to='cheer', u=.6 + .3 * abs(math.sin(t * 6)), mood=1); text('8 OF 9', 1180, 310, 250 * max(.01, g), GOLD, g, outline=16); [person(x, F, 560, 'stand', look=l, face=-1, to='slump', u=.3, mood=-1) for x, l in ((1700, 'boss'),)]
def s5(t):      # the normal price
    diner(name=''); g = Q.u(t, 5, 'normal', .3, .1); table(1060, F, 820); tuna(960, 440, 560, 1, .02 * math.sin(t * 4), t); knife(1160, 400 + 60 * abs(math.sin(t * 7)), 300); person(360, F, 600, 'stand', look='tunaking', to='point', u=.7 + .15 * math.sin(t * 7), mood=1); [sushi(840 + 210 * i, F - 150, 150) for i in range(3)]; person(1700, F, 570, 'stand', look='girl', face=-1, to='cheer', u=.4 * g, mood=1)
def knife(x, y, l):
    if P.glow: return
    path(P.c, [(x, y - l * .5), (x + 34, y - l * .44), (x + 30, y + l * .2), (x, y + l * .2)], (.86, .89, .93), 1); frect(x + 2, y - l * .82, 26, l * .36, 8, (.34, .22, .16), 1)
def s6(t):      # in every paper
    street(); w = Q.u(t, 6, 'world', .4, .2); [note(lerp(420, 900, q), 640 - 260 * math.sin(math.pi * q), 150, 1 - q, .4 * math.sin(t * 4 + i), '20') for i, q in ((i, (t * .7 + i / 5) % 1) for i in range(5))] if w <= 0 else None; person(320, F, 600, 'stand', look='tunaking', to='cheer', u=.4 + .2 * math.sin(t * 6), mood=1)
    [newspaper(860 + 400 * i, 480 + 12 * math.sin(t * 4 + i), 330 * max(.02, eb(cl(w * 1.6 - .25 * i))), 1, 'TUNA KING', .05 * (i - 1)) for i in range(3)] if w > 0 else None
def s7(t):      # a little too much
    fishmarket(); g = Q.u(t, 7, 'little', .3, .1); person(700, F, 610, 'stand', look='tunaking', to='think', u=.6 + .08 * math.sin(t * 4), mood=1); wallet(1280, 560, 420, 1, 0); bubble('OOPS', 1010, 270, 330, 150, g, tail=-1) if g > 0 else None
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): fishmarket(); stage_glow(520, F - 300, 330, GOLD, .5); tuna(500, F - 290, 900, 1, 0)
