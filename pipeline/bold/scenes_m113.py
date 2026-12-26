"""m113 She waited sixty years to go to space - 16:9, It Really Happened 4. True: Wally Funk."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # she looks up at the rocket
    launchpad(); person(480, F, 590, 'stand', look='pilot', to='cheer', u=.3 + .12 * math.sin(t * 5), mood=1); rocket(1500, F, 520); n = 41 + int(19.01 * eo(seg(t, 0, 1.3))); text(str(n), 950, 420, 360, GOLD, 1, outline=17); text('YEARS', 950, 640, 150, WHITE, 1, outline=11)
def s1(t):      # 21, tests passed
    hospital(); p = Q.u(t, 1, 'passed', .3); person(480, F, 590, 'stand', look='pilot', to='cheer' if p > 0 else 'stand', u=.4 + .1 * math.sin(t * 6), mood=1); y = 500
    with at(1230, y, 1, .02 * math.sin(t * 3)): box(1230, y, 560, 480, (.70, .66, .55), 1, 8, CREAM, 16); text('AGE', 1130, 370, 130, INK, 1); text('21', 1370, 370, 170, RED, 1); [(tick(1060 + 170 * i, 590, 70 * p, p, (.16, .56, .36), 1, 24)) for i in range(3)]
def s2(t):      # ten hours thirty-five in the tank
    hospital(); d = Q.u(t, 2, 'ten', .4, .1); m = int(635 * eo(seg(t, S(2) + .3, Q(2, 'minutes') + .2))); tank(620, F, 760, 430, 1, t); person(620 + 14 * math.sin(t * 1.4), F - 60 + 10 * math.sin(t * 2), 380, 'stand', look='pilot', to='cheer', u=.12 + .05 * math.sin(t * 2), mood=0); tankfront(620, F, 760, 430, 1, t); text(f'{m // 60}:{m % 60:02d}', 1430, 430, 300, GOLD, 1, outline=16); text('HOURS ALONE', 1430, 650, 125, WHITE, 1, outline=10)
def s3(t):      # third best
    hall(); k = Q.u(t, 3, 'third', .4, .2); stage_glow(1240, F - 320, 330, GOLD, .7 * k); xs = ((960, 250, '1', 'student2'), (680, 180, '2', 'cook'), (1240, 120, '3', 'pilot'))
    for x, h, s, l in xs: frect(x - 135, F - h, 270, h, 8, (.50, .38, .24) if s != '3' else (.80, .58, .20), 1); text(s, x, F - h / 2 + 4, 100, WHITE, 1); person(x, F - h, 380 if s != '3' else 420, 'stand', look=l, to='cheer', u=.2 + (.5 * abs(math.sin(t * 5)) if s == '3' else 0), mood=1)
    k2, a = Q.pop(t, 3, 'best'); text('3RD', 1620, 440, 250 * k2, GOLD, a, outline=15)
def s4(t):      # cancelled, then no, no, no
    n = Q.u(t, 4, 'nasa', .3, .2); office(); person(420, F, 590, 'stand', look='pilot', to='slump', u=.6 + .1 * math.sin(t * 3), mood=-1)
    if n <= 0: folder(1180, 500, 640, 1, 'ASTRONAUTS'); stamp('CANCELLED', 1180, 540, 600, Q.u(t, 4, 'cancelled', .25))
    else: [(letter(860 + 360 * i, 500, 310, k, .06 * (i - 1) + .02 * math.sin(t * 3 + i), 'NASA:', 'NO')) for i, k in enumerate((n, Q.u(t, 4, 'turned', .3), Q.u(t, 4, 'three', .3))) if k > 0]
def s5(t):      # eighty-two, lift off
    launchpad(sky=.8); e = Q.u(t, 5, 'eighty', .3); f = t > Q(5, 'finally') - .3; q = seg(t, Q(5, 'finally') - .1, S(6)); person(520, F, 590, 'stand', look='granny', to='cheer', u=.3 + .3 * abs(math.sin(t * 6)), mood=1) if not f else None
    rocket(1400 if not f else 960, F - 200 * q * q, 520, 1, 1.0 * f, t); text('82', 930 if not f else 540, 420, 360 * e, GOLD, e, outline=17)
    if f: [circle(960 + (i - 5) * 66, F + 6, 60 + 40 * q + 10 * math.sin(t * 9 + i), (.62, .54, .58) if i % 2 else (.70, .62, .65), 1) for i in range(11)]; [person(x, F + 24, 430, 'stand', look=l, face=fc, to='cheer', u=.4 + .4 * abs(math.sin(t * 6 + x)), mood=1) for x, l, fc in ((1480, 'cook', -1), (1700, 'student2', -1), (190, 'mom', 1))]
def s6(t):      # sixty years, ten minutes
    space(); m = Q.u(t, 6, 'ten', .4, .2); person(960, F - 40 + 22 * math.sin(t * 2), 480, 'stand', look='granny', to='cheer', u=.55 + .15 * math.sin(t * 3), mood=1); text('60', 400, 420, 330, WHITE, 1, outline=16); text('YEARS', 400, 640, 140, WHITE, 1, outline=11); circle(960, F + 620, 720, (.24, .50, .78), 1)
    if m > 0: text('10', 1530, 420, 330 * m, GOLD, m, outline=16); text('MINUTES', 1530, 640, 140 * m, GOLD, m, outline=11)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): launchpad(sky=.8); person(260, F, 520, 'stand', look='granny', to='cheer', u=.4, mood=1); rocket(640, F, 600)
