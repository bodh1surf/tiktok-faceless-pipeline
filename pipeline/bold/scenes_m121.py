"""m121 Eric the Eel - 16:9, It Really Happened 8. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

BLUE_ = (.36, .74, .96)
def crowd_roar(t, k=1.0): [text('!', x, 300 + 20 * math.sin(t * 9 + x), 1, GOLD, 0) for x in (300,)]
def lane(x, t, h=300, mood=1): swimmer(x, F + 40, h, 'swim', t)
def s0(t):      # one slow swimmer, one clock
    pool(); u = seg(t, 0, 2.6); lane(520 + 330 * u, t, 330); text(f'1:{int(lerp(20, 52, eo(u))):02d}', 1430, 380, 290, GOLD, 1, outline=16); k, a = Q.pop(t, 0, 'won'); text('1ST', 1430, 620, 170 * k, ACC, a, outline=13)
def s1(t):      # eight months
    lake(); n = Q.u(t, 1, 'eight', .3, .1); person(420, F, 580, 'stand', look='swim', to='cheer', u=.25 + .15 * math.sin(t * 4), mood=1); cal_stack(1300, 480, 420, 8, 1, 'MONTH', str(max(1, int(8 * seg(t, S(1) + .3, Q(1, 'eight') + .1))))); stage_glow(1300, 480, 330, GOLD, .5 * n)
def s2(t):      # the hotel pool at dawn
    pool(tiny=True); text('HOTEL', 360, F - 320, 1, GOLD, 0); oval(1130, F + 20, 420, 74, (.86, .88, .90), 1); oval(1130, F + 20, 392, 60, BLUE_, 1); [ln(900 + 130 * i + 14 * math.sin(t * 2 + i), F + 16 + 22 * (i % 2), 980 + 130 * i + 14 * math.sin(t * 2 + i), F + 16 + 22 * (i % 2), (.85, .95, 1), .7, 6) for i in range(4)]; swimmer(1050 + 130 * math.sin(t * 1.1), F + 24, 230, 'swim', t); k, a = Q.pop(t, 2, 'five'); k = k if a > 0 else 0; text('5 AM', 1560, 330, 200 * max(.01, k), GOLD, a, outline=14); sign(360, 330, 430, 'HOTEL', 1, col=(.24, .30, .44), ink=(1, .88, .58)); person(700, F, 1, 'stand')
def s3(t):      # the pool is enormous
    pool(); g = Q.u(t, 3, 'olympic', .5, .2); p = person(330, F - 126, 400, 'stand', look='swim', to='refuse', u=.75, mood=-1); arrow(560, 470, 1800, 470, g, GOLD, 1, 20, 54); text('50 METERS', 1180, 350, 190, GOLD, g, outline=14)
def block(x): frect(x - 80, F - 190, 160, 76, 8, (.86, .88, .92), 1); frect(x - 92, F - 206, 184, 20, 6, (.30, .52, .80), 1)
def s4(t):      # two go early
    pool(); j = seg(t, Q(4, 'early') - .7, Q(4, 'early') + .1); d = Q.u(t, 4, 'disqualified', .3, .1)
    for i, (x, l) in enumerate(((420, 'swim2'), (960, 'swim'), (1500, 'swim2'))):
        block(x)
        if l == 'swim' or j <= 0: person(x, F - 206, 340, 'stand', look=l, to='tuck' if False else 'dive', u=.25 + .08 * math.sin(t * 3 + i), mood=0)
        elif j < 1: c = P.c; c.save(); c.translate(x + 200 * j, F - 330 - 120 * math.sin(math.pi * j) + 230 * j); c.rotate(.9 * j); person(0, 130, 340, 'dive', look=l); c.restore()
        else: swimmer(x + 210 + 30 * (t - Q(4, 'early')), F + 50, 210, 'swim2', t)
        if d > 0 and l == 'swim2': cross(x, F - 330, 150, d, RED, 1, 30)
def s5(t):      # alone with the whole crowd
    pool(); u = seg(t, S(5), S(6)); g = Q.u(t, 5, 'roared', .3, .2); swimmer(lerp(420, 1240, u), F + 60 + 16 * math.sin(t * 5), 330, 'swim', t * .62); [person(x, F - 126, 330, 'stand', look=l, to='cheer' if g > 0 else 'stand', u=.6 + .35 * math.sin(t * 8 + i), mood=1) for i, (x, l) in enumerate(((1430, 'nurse'), (1600, 'friend'), (1770, 'woman'), (150, 'student2')))]; ln(300, 300, 1640, 300, (.3, .36, .44), 1, 24); ln(300, 300, 300 + 1340 * (.62 + .36 * u), 300, GOLD, 1, 24)
def s6(t):      # slowest and first
    pool(); w = Q.u(t, 6, 'won', .25, .1); scoreboard(1240, 400, 1040, [('1', 'ERIC', '1:52.72')], 1, 0 if w > 0 else -1, 'SLOWEST EVER'); person(340, F - 126, 500, 'stand', look='swim', to='cheer', u=.25 + (.6 + .15 * math.sin(t * 8)) * w, mood=1); k, a = Q.pop(t, 6, 'won'); text('HE WON', 1240, 640, 190 * k, ACC, a, outline=14)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): pool(); swimmer(1000, F + 40, 400, 'swim', 1.2)
