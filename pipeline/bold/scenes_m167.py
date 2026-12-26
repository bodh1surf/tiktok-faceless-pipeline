"""m167 The ox and the crowd - 16:9, What People Really Do 17. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

CROWD = ('driver', 'woman', 'boss', 'cook', 'dad', 'gran')
def s0(t):      # one ox, a lot of guesses
    fair(); ox(960, F, 690, 1, t); [person(x, F, 520, 'stand', look=l, face=f, to='think', u=.55 + .1 * math.sin(t * 4 + x), mood=0) for x, l, f in ((170, 'driver', 1), (380, 'woman', 1), (1590, 'boss', -1), (1790, 'cook', -1))]
def s1(t):      # cards, and a prize
    fair(); g = Q.u(t, 1, 'prize', .3, .1); [person(x, F, 560, 'stand', look=l, to='carry', u=.75 + .1 * math.sin(t * 8 + x), mood=1) for x, l in ((260, 'driver'), (740, 'woman'), (1220, 'dad'))]; [guesscard(x, 470 + 8 * math.sin(t * 4 + x), 240, s) for x, s in ((490, '900'), (970, '1,350'), (1450, '1,100'))]; medal(1740, 480, 200 * max(.02, g), g, '1')
def s2(t):      # too low, too high
    fair(); h = Q.u(t, 2, 'high', .3, .1); l_ = Q.u(t, 2, 'low', .3, .1); guesscard(400, 330, 420 * max(.02, l_), '600', l_, -.05 + .02 * math.sin(t * 4)); guesscard(1520, 330, 420 * max(.02, h), '2,100', h, .05 + .02 * math.sin(t * 4)); ox(960, F, 560, 1, t)
    [person(x, F, 240, 'cheer', look=l, face=f, mood=1) for x, l, f in ((330, 'driver', 1), (1590, 'gran', -1))]
def s3(t):      # Galton adds them up
    office(); n = min(26, 6 + int((t - S(3)) * 9)); person(560, F, 600, 'stand', look='galton', to='point', u=.7 + .15 * math.sin(t * 8), mood=1); desk(1180, F, 760); [frect(960 + 9 * math.sin(i * 2.3), F - 172 - 15 * i, 300, 13, 3, (.95, .92, .82) if i % 2 else (.82, .76, .62), 1) for i in range(n)]; [guesscard(1480 + 60 * math.sin(i * 2), 290 + 160 * i, 260, s, 1, .1 * math.sin(t * 3 + i)) for i, s in enumerate(('980', '1,240', '1,410'))]
def s4(t):      # the average
    office(); u = eio(seg(t, S(4), Q(4, 'pounds'))); person(400, F, 590, 'stand', look='galton', to='point', u=.8 + .1 * math.sin(t * 5), mood=1); guesscard(1160, 460, 900, f'{int(lerp(980, 1197, u)):,}', 1, .01 * math.sin(t * 3))
def s5(t):      # the ox
    fair(); u = eio(seg(t, S(5), Q(5, 'pounds'))); stage_glow(660, 520, 420, GOLD, .6 * (u >= 1)); ox(640, F, 720, 1, t); text(f'{int(lerp(1040, 1197, u)):,}', 1440, 400, 330, GOLD, 1, outline=20); text('POUNDS', 1440, 640, 170, WHITE, 1, outline=13)
def s6(t):      # wrong alone, right together
    fair(); g = Q.u(t, 6, 'right', .3, .15); [person(210 + 215 * i, F, 540, 'cheer' if g > 0 else 'stand', look=CROWD[i % 6] if i < 6 else ('student', 'nurse')[i - 6], mood=1 if g > 0 else -1) for i in range(8)]; [cross(210 + 215 * i, 250, 60, 1, RED, 1 - g, 20) for i in range(8)] if g < 1 else None
def s7(t):      # who do you trust
    fair(); g = Q.u(t, 7, 'everyone', .3, .1); person(960, F, 590, 'stand', kind='you', to='think', u=.65 + .1 * math.sin(t * 4)); person(400, F, 590, 'stand', look='galton', to='point', u=.6, mood=0); [person(1330 + 130 * i, F, 520 - 20 * (i % 2), 'cheer' if g > 0 else 'stand', look=l, face=-1, mood=1) for i, l in enumerate(('driver', 'woman', 'boss', 'cook'))]
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): fair(); ox(480, F, 780, 1, 1)
