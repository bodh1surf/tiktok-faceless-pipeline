"""m86 Ten percent stopped - 16:9, What People Really Do 1."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

D = 1300      # the doorway
def crowd(t, n, t0, a=1.0):
    """ten students in a row, the first n stop and turn green."""
    for i in range(10):
        x = 215 + i * 165; k, q = pop(t, t0 + .06 * i); on = i < n and t > t0 + .7 + .08 * i
        if on: stage_glow(x, F - 150, 130, ACC, .5)
        with at(x, F, k): x += 0 if i < n else 230 * max(0, t - t0 - .7); person(x, F, 330, 'stand' if on else 'run' if n < 5 else 'walk', 'white' if on else 'dim', a=q * a * (1 - seg(x, 1740, 1840)), look='student' if on else None, to='cheer', u=.6 * on)

def s0(t):      # one stops, the rest run past
    d = 640; campus(dx=d); person(d, F - 12, 470, 'huddle', look='poor', face=-1)
    for i in range(4): x = 100 + (t * 520 + i * 270) % 1080; person(x, F + 26, 500, 'run', look=('student', 'student2')[i % 2], a=min(seg(x, 100, 190), 1 - seg(x, 1090, 1180)))
    k, a = pop(t, .1)
    with at(1510, 440, k): text('10%', 1510, 420, 310, GOLD, a, outline=18); text('STOPPED', 1510, 650, 130, WHITE, a, outline=12)
def s1(t):      # the task: cross campus, give this talk
    campus(dx=3000); u = Q.u(t, 1, 'give', .5, .2); person(330, F, 580, 'stand', look='boss', to='point', u=.8); p = seg(t, S(1) + .5, S(2)); x = lerp(700, 1180, p); person(x, F, 560, 'walk' if p > 0 else 'stand', look='student'); papers(x + 130, F - 330, 90)
    signpost(1560, F, 420, 'TALK', 1); k, a = pop(t, Q(1, 'good') - .15)
    if a > 0: bubble('GOOD SAMARITAN', 730, 310, 600 * k, 140 * k, a)
def s2(t):      # the man in the doorway
    campus(dx=D); w = max(0, math.sin(t * 7)); person(D + 6 * w, F - 12, 500, 'huddle', look='poor', face=-1); x = lerp(160, 640, seg(t, S(2), S(3))); person(x, F + 10, 560, 'walk', look='student'); papers(x + 130, F - 330, 85); u = Q.u(t, 2, 'coughing', .3, .7); lampglow(D, F - 250, 420, .6)
    if u > 0: bubble('COUGH!', D - 330, 360, 330 * (.9 + .1 * w), 140, u, tail=1)
def s3(t):      # two groups, two clocks
    campus(dx=3000); b = Q.u(t, 3, 'others', .4, .2); w = math.sin(t * 14)
    circle(330, 480, 150, (.16, .05, .05), 1); clock(330 + 4 * w, 480, 150, t * 9, 1, RED, 9); person(690, F, 560, 'run', look='student'); papers(850, F - 330, 80); k, a = Q.pop(t, 3, 'late'); text('LATE!', 330, 700, 130 * k, RED, a, outline=10)
    if b > 0: ln(960, TOP + 10, 960, F, GREY, b, 8); circle(1640, 480, 150 * b, (.05, .14, .09), b); clock(1640, 480, 150 * b, t * .8, b, ACC, .5); person(1210, F, 560, 'walk', look='student2', a=b, mood=1); papers(1345, F - 330, 80, b); text('TIME', 1640, 700, 130 * b, ACC, b, outline=10)
def s4(t):      # with time: he kneels down to help
    campus(dx=D); u = eo(seg(t, S(4) + .2, S(4) + 1.4)); person(D, F - 12, 500, 'huddle', look='poor', face=-1); x = lerp(350, D - 400, u); person(x, F + 10, 560, 'walk' if u < .97 else 'kneel', look='student2', to='carry', u=0 if u < .97 else .4); mug(D - 235, F - 175, 85, seg(u, .97, 1), t=t); k, a = Q.pop(t, 4, 'sixty')
    with at(480, 420, k): text('63%', 505, 420, 340, ACC, a, outline=18)
def s5(t):      # in a hurry: nine of ten run by
    campus(dx=3000); crowd(t, 1, S(5) + .02); k, a = Q.pop(t, 5, 'ten', .15); text('10%', 960, 350, 165 * k, RED, a, outline=16)
def s6(t):      # only the clock is different
    campus(dx=3000); c = Q.u(t, 6, 'only', .4, .2); w = math.sin(t * 14)
    for x, l, f in ((420, 'student', 1), (1500, 'student', -1)): person(x, F, 540, 'walk' if c <= 0 else 'stand', look=l, face=f, to='point', u=.9 * c)
    r = 215 * (.75 + .25 * c); circle(960, 530, r, (.12, .10, .05), 1); clock(960 + 4 * w * c, 530, r, t * (3 + 9 * c), 1, RED if int(t * 2.5) % 2 and c else GOLD, 9); [ring(960, 530, r + 40, t, 1.2, .5 * c, GOLD)]
def s7(t):      # you rush past, stop, come back
    campus(dx=D); c = Q(7, 'late') - 1.0; b = eio(seg(t, c, c + .8)); x = lerp(300, 780, eo(seg(t, S(7), S(7) + 1.0))); x = lerp(x, D - 330, b); person(D, F - 12, 500, 'huddle' if b < .97 else 'sit', look='poor', face=-1)
    person(x, F + 10, 560, 'run' if t < S(7) + .7 else 'walk' if b < .97 else 'stand', 'you', to='carry', u=0 if b < .97 else 1); mug(D - 170, F - 330, 95, seg(b, .97, 1), t=t); circle(420, 450, 130, (.12, .10, .05), 1); clock(420, 450, 130, t * (6 if b < .5 else .5), 1, RED if b < .5 else ACC, 6)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): campus(dx=790); person(790, F - 12, 440, 'huddle', look='poor', face=-1); person(300, F, 500, 'run', look='student')
