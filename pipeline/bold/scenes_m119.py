"""m119 Eddie the Eagle - 16:9, It Really Happened 7. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # he is already in the air
    snowhill(); u = seg(t, 0, 2.4); skijumper(person, lerp(980, 1180, u), 640 - 50 * math.sin(math.pi * (.3 + .7 * u)), 400, 1, -.20 + .22 * u + .03 * math.sin(t * 9), air=True); k, a = Q.pop(t, 0, 'last'); text('LAST', 1600, 320, 210 * (k if t > .3 else 1), GOLD, 1, outline=15)
def s1(t):      # plastering a wall, dreaming of a medal
    bareroom(); g = Q.u(t, 1, 'olympics', .4, .3); u = seg(t, S(1), S(2)); frect(860, 300, 640, 470, 6, (.52, .42, .36), 1); w = 90 + 520 * u; frect(870, 310, w, 450, 6, (.90, .88, .84), 1); y = 520 + 150 * math.sin(t * 5); p = person(560 + 250 * u, F, 580, 'stand', look='worker', to='point', u=.75 + .18 * math.sin(t * 5), mood=1); hx, hy = p[0] if p else (700, 500); frect(hx - 8, hy - 60, 26, 120, 4, (.72, .76, .82), 1); frect(hx - 34, hy - 12, 34, 24, 8, (.60, .40, .24), 1); bucket(330, F, 170, 1)
    if g > 0: stage_glow(1690, 500, 250, GOLD, .7 * g); medal(1690, 500 + 8 * math.sin(t * 4), 200 * g, g)
def s2(t):      # asleep in the car, old boots outside
    lot(night=1.0, store=False); b = Q.u(t, 2, 'boots', .4, .5); car2(680, F, 1000); sleeper(t)
    if b > 0: q = pop(t, Q(2, 'boots') - .5)[0]; shoes(1530, F, 330 * q, (.42, .40, .46), b); sign(1530, 420, 420, '2ND HAND', b, rot=.05 * math.sin(t * 3))
def sleeper(t): c = P.c; c.save(); c.rectangle(652, 400, 170, 103); c.clip(); person(690, 745, 420, 'sit', look='skier', to='slump', u=.5, mood=0); c.restore(); [text('Z', 820 + 90 * q, 470 - 170 * q, 60 + 60 * q, WHITE, math.sin(q * math.pi), outline=8) for q in ((t * .45 + i / 3) % 1 for i in range(3))]
def s3(t):      # no rivals at all: 0, then him
    snowhill(); m = Q.u(t, 3, 'jumping', .3, .1); n = Q.u(t, 3, 'no', .2, .1); person(1050, F, 560, 'stand', look='skier', to='think' if m <= 0 else 'cheer', u=.6 if m <= 0 else .35 + .1 * math.sin(t * 6), mood=-1 if m <= 0 else 1)
    if m <= 0: sign(1560, 440, 480, 'DOWNHILL', 1, ink=(.16, .2, .3)); cross(1560, 440, 150, Q.u(t, 3, 'missed', .3, 0), RED, 1, 26)
    else: text('0', 1540, 400, 330 * (1 + .25 * (1 - n) * (n > 0)), GOLD, 1, outline=16); text('BRITISH JUMPERS', 1540, 620, 84, WHITE, 1, outline=10)
def s4(t):      # both results
    snowhill(jump=False); r2 = Q.u(t, 4, 'both', .3, .1); scoreboard(1220, 460, 1060, [('', '70 M HILL', 'LAST'), ('', '90 M HILL', 'LAST' if r2 > 0 else '')], 1, 1 if r2 > 0 else 0, 'RESULTS'); person(360, F, 580, 'stand', look='skier', to='refuse', u=.55 + .12 * math.sin(t * 5), mood=0)
def s5(t):      # the world loves him
    snowhill(jump=False); k = Q.u(t, 5, 'world', .4, .2); [person(x, F, 400, 'stand', look=l, face=1 if x < 960 else -1, to='cheer', u=.55 + .4 * math.sin(t * 7 + i), mood=1) for i, (x, l) in enumerate(((150, 'mom'), (380, 'friend'), (600, 'student'), (1320, 'cook'), (1550, 'kid'), (1780, 'woman')))]; stage_glow(960, 480, 420, GOLD, .5 * k); person(960, F, 580, 'stand', look='skier', to='cheer', u=.45 + .2 * math.sin(t * 6), mood=1)
    for i in range(7): q = (t * .5 + i / 7) % 1; heart((265, 490, 770, 1150, 1435, 1665, 265)[i] + 12 * math.sin(t * 3 + i), 375 - 110 * q, 76, min(1, 5 * q * (1 - q)))
def s6(t):      # the new rule is about him
    office(); b = Q.u(t, 6, 'banned', .12, .06); person(420, F, 580, 'stand', look='skier', to='refuse', u=.5 + .14 * math.sin(t * 5), mood=1); u = eo(seg(t, S(6), S(6) + .4)); c = P.c; c.save(); c.translate(1230, 470 + 500 * (1 - u)); c.rotate(.03 * math.sin(t * 2)); frect(-330, -290, 660, 590, 10, (.95, .94, .89), 1); text('NEW RULES', 0, -205, 130, (.14, .15, .2), 1); [frect(-270, -90 + 62 * i, (540, 480, 520, 380, 500)[i], 18, 6, (.70, .70, .70), 1) for i in range(5)]; c.restore()
    if b > 0: stamp('BANNED', 1230, 520, 620, 1 + .5 * (1 - b))
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): snowhill(jump=False); skijumper(person, 480, F - 130, 360, 1, -.12, air=True)
