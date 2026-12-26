"""m101 She traded her dad's sandwich every day - 16:9, People You Know 9."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):
    canteen(); u = eo(seg(t, .3, 1.0)); person(390, F, 520, 'sit', look='girl', to='carry', u=.7); person(1530, F, 520, 'sit', look='kid', face=-1, to='carry', u=.7, mood=1); y = table(960, F, 960, 190); stage_glow(lerp(760, 1130, u), y - 120, 330, GOLD, .5); sandwich(lerp(760, 1130, u), y - 130 * math.sin(u * math.pi) * (u < 1), 330); chips(lerp(1180, 720, u), y, 120)
def s1(t):      # dad builds it, higher and higher
    kitchen(); u = eo(seg(t, S(1) + .3, Q(1, 'biggest') + .3)); person(400, F, 590, 'stand', look='dad', to='carry', u=.7 + .15 * math.sin(t * 6), mood=1); y = table(1010, F, 760, 200); stage_glow(1000, y - 150, 400, GOLD, .5 * u); sandwich(1000, y - 5 * abs(math.sin(t * 6)), 220 + 180 * u, 1, .015 * math.sin(t * 6)); person(1620, F, 400, 'stand', look='girl', face=-1, to='think', u=.6); lunchbox(705, y, 140, 1, 1)
def s2(t):      # out goes the sandwich, back come chips, then a cookie
    canteen(); person(360, F, 540, 'sit', look='girl', to='slump' if t < Q(2, 'swapped') - .3 else 'carry', u=.6, mood=-1 if t < Q(2, 'swapped') else 1); person(1560, F, 540, 'sit', look='friend', face=-1, to='carry', u=.8, mood=1); y = table(960, F, 1000, 190)
    a = eio(seg(t, Q(2, 'swapped') - .1, Q(2, 'chips'))); sandwich(lerp(680, 1290, a), y - 110 * math.sin(a * math.pi), 290); b = Q.u(t, 2, 'chips', .5, .2); c = Q.u(t, 2, 'cookie', .5, .2)
    if b > 0: chips(lerp(1240, 660, b), y, 150)
    if c > 0: cookie(lerp(1200, 900, c), y, 170)
def s3(t):      # six kids, one sandwich
    canteen(); y = F - 190; L = (('kid', 280, 1), ('friend', 470, 1), ('student2', 665, 1), ('student', 1260, -1), ('mom', 1440, -1), ('waitress', 1650, -1)); w = [math.sin(t * 9 + i) for i in range(6)]
    for i, (l, x, f) in enumerate(L): k, a = pop(t, S(3) + .1 * i); person(x + 12 * w[i], F, 500, 'stand', look=l, face=f, to='push', u=.55 + .2 * w[i], a=a, mood=1)
    table(960, F, 1240, 190); stage_glow(960, y - 130, 380, GOLD, .6); sandwich(960 + 22 * math.sin(t * 11), y, 330, 1, .05 * math.sin(t * 12))
def s4(t):      # years later, she tells him
    kitchen(); u = Q.u(t, 4, 'never', .3); person(420, F, 580, 'stand', look='woman', to='talk', u=.5 + .4 * math.sin(t * 4)); person(1480, F, 580, 'stand', look='dad', face=-1, to='think', u=.5); y = table(960, F, 480, 200); sandwich(960, y - 6 * abs(math.sin(t * 4)), 250)
    if u > 0: bubble('I NEVER ATE ONE', 890, 310, 560 * (.8 + .2 * u), 140, u)
def s5(t):      # he knew
    kitchen(); e = Q.u(t, 5, 'empty', .4, .2); person(380, F, 590, 'stand', look='dad', to='cheer', u=.25 + .25 * abs(math.sin(t * 6)), mood=1); y = table(1120, F, 1040, 200); lunchbox(860, y, 330, 1, 1); stage_glow(1390, y - 130, 360, GOLD, .5 * (1 - .4 * e)); sandwich(1390, y - 9 * abs(math.sin(t * 6)), 340); cross(860, y - 110, 130, e, RED, 1, 40) if e > 0 else None
def s6(t):      # the table full of friends
    canteen(); f = Q.u(t, 6, 'friends', .6, .5); X = (250, 480, 1440, 1670); person(720, F, 540, 'sit', look='girl', mood=1, to='cheer', u=.3 + .2 * math.sin(t * 6)); person(1200, F, 520, 'sit', look='kid', face=-1, mood=1, to='cheer', u=.3 * f)
    for i, (x, l) in enumerate(zip(X, ('friend', 'student2', 'student', 'mom'))): k, a = pop(t, S(6) + .5 + .3 * i); person(x, F, 520, 'sit' if False else 'stand', look=l, face=1 if x < 960 else -1, to='cheer', u=.35 + .2 * math.sin(t * 6 + i), a=a, mood=1)
    y = table(960, F, 760, 190); stage_glow(960, y - 100, 460, GOLD, .6); sandwich(960, y, 270 + 8 * math.sin(t * 4)); heart(960, 330, 60 * f + 5 * math.sin(t * 5), f) if f > 0 else None
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): canteen(); person(230, F, 470, 'stand', look='girl', to='carry', u=.8, mood=1); y = table(690, F, 620, 170); stage_glow(700, y - 120, 380, GOLD, .6); sandwich(700, y, 360)
