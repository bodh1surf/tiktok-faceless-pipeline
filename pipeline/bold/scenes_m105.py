"""m105 Nobody knew the janitor's name - 16:9, People You Know 11."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

C5 = (.34, .50, .62)
def row(op=0.0, inside=None, x0=30, n=12, w=155, h=400): lockers(n, x0, F, w, h, 1, op, inside)
def snack(i, x, y, w): apple(x + w * .10, y, w * .42)

def s0(t):      # they walk past him
    hallway(); row(); w = math.sin(t * 4); person(880, F, 580, 'stand', look='janitor', to='carry', u=.7 + .1 * w); mop(1050 + 34 * w, F, 420, 1, -.12 + .06 * w); [person(x, F + 40, 430, 'walk', look=l, a=min(seg(x, 90, 200), 1 - seg(x, 1720, 1830))) for x, l in (((i * 620 + 300 + t * 300) % 1860, l) for i, l in enumerate(('student', 'girl', 'student2')))]; k, a = pop(t, .15); text('?', 1090, 300, 150 * k, GOLD, a, outline=13)
def s1(t):      # the wrench, year after year
    hallway(); op = [0] * 12; op[6] = .5 + .1 * math.sin(t * 5); row(op); person(830, F, 580, 'stand', look='janitor', to='point', u=.75 + .1 * math.sin(t * 9)); wrench(1020, F - 330, 190, 1, .5 * math.sin(t * 9)); b = Q.u(t, 1, 'kids', .3, .1); n = 1 + int(19 * eo(seg(t, S(1), S(1) + 1.6)))
    if b <= 0: text(str(n), 1560, 420, 280, GOLD, 1, outline=16); text('YEARS', 1560, 610, 130, WHITE, 1, outline=11)
    else: [person(lerp(-150 - 260 * i, 2050 - 260 * i, seg(t, Q(1, 'kids') - .1, S(2) + .9)), F + 40, 430, 'walk', look=l) for i, l in enumerate(('girl', 'student', 'friend'))]
def s2(t):      # stuck: she tugs, he opens it. Empty: he leaves a snack
    hallway(); o = Q.u(t, 2, 'opened', .4); e = Q.u(t, 2, 'left', .5, .1); tug = math.sin(t * 16) * (1 - o); person(1600 + 12 * tug, F - o * 40 * abs(math.sin(t * 7)), 440, 'push' if o < .5 else 'cheer', look='girl', face=-1, mood=1 if o > .5 else -1); person(480, F, 590, 'stand', look='janitor', to='point', u=.85, mood=1 if e > 0 else None); lockers(2, 760 + 5 * tug, F, 330, 480, 1, [.0, o], lambda i, x, y, w: (apple(x + 40, y, 150 * e), sandwich(x + 20, F - 12, 200 * e)) if e > 0 else None); stage_glow(1255, F - 260, 330, GOLD, .5 * e)
def s3(t):      # one girl sees
    hallway(); s = Q.u(t, 3, 'saw', .4, .3); row(0, None, 30, 7); person(420, F, 580, 'stand', look='janitor', face=-1, to='carry', u=.8); apple(262, F - 330 + 10 * math.sin(t * 5), 90); x = lerp(1700, 1290, eo(seg(t, S(3) + .1, S(3) + 1.6))); person(x, F, 460, 'walk' if x > 1300 else 'stand', look='girl', face=-1, to='point' if s > 0 else 'think', u=.6); stage_glow(1290, F - 330, 330, GOLD, .5 * s); k, a = Q.pop(t, 3, 'saw'); text('!', 1560, 420, 280 * k, GOLD, a, outline=15)
def s4(t):      # silence, then every door at once
    hallway(); c = Q(4, 'every') - .1; op = [eb(seg(t, c + .03 * i, c + .35 + .03 * i)) for i in range(12)]; op = [min(1, v) for v in op]; row(op, lambda i, x, y, w: letter(x + 14, y - 60 + 6 * math.sin(t * 5 + i), w * .62, 1, .08 * math.sin(i), '')); stage_glow(960, F - 220, 700, GOLD, .5 * seg(t, c, c + .4)); jx = lerp(330, 960, seg(t, S(4), c - .1)); person(jx, F + 30, 580, 'stand' if t > c - .1 else 'walk', look='janitor', to='cheer' if t > c else 'carry', u=.5 if t > c else .6, mood=1 if t > c else -1); mop(jx + 190, F + 30, 400, 1, .15)
def s5(t):      # four hundred notes in the air
    hallway(); row(.9); v = eo(seg(t, S(5), S(5) + 1.0))
    for i in range(22): r = random.Random(i); q = (t * .22 + r.random()) % 1; x = 90 + r.random() * 1740; x += (260 if x > 960 else -260) * (abs(x - 960) < 330); x = cl(x, 90, 1830); letter(x + 30 * math.sin(t * 2 + i), lerp(300, F - 40, q), 130, min(1, 6 * q * (1 - q)), .5 * math.sin(t * 2 + i), '')
    text(str(int(400 * v)), 960, 450, 320, GOLD, 1, outline=18); text('NOTES', 960, 670, 160, WHITE, 1, outline=12)
def s6(t):      # thank you, Walter
    hallway(); row(); k, a = pop(t, S(6)); stage_glow(1150, 520, 480, GOLD, .7); letter(1170, 530, 640 * k, a, .02 * math.sin(t * 3), 'THANK YOU', 'WALTER'); person(470, F, 590, 'stand', look='janitor', to='cheer', u=.35 + .2 * math.sin(t * 5), mood=1)
def s7(t):      # you ask
    hallway(); row(); g = Q.u(t, 7, 'name', .3, .2); person(460, F, 590, 'stand', 'you', to='carry', u=.8); person(1330, F, 590, 'stand', look='worker', face=-1, to='carry', u=.8 * g, mood=1 if g > 0 else None); stage_glow(890, F - 300, 330, GOLD, .6 * g); bubble("WHAT'S YOUR NAME?", 890, 300, 610, 140, eo(seg(t, S(7), S(7) + .3)))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): hallway(); lockers(8, 20, F, 130, 360, 1, [0, 0, 0, 0, 1, 0, 0, 0], lambda i, x, y, w: apple(x + 12, y, 70)); person(330, F, 520, 'stand', look='janitor', to='carry', u=.8); mop(490, F, 400, 1, -.1); stage_glow(600, F - 200, 260, GOLD, .5)
