"""m78 This mom kept one receipt - 16:9 story, bold look, second-audit objects and clothes."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):
    kitchen(); u = eo(seg(t, 0, .5)); stage_glow(980, 500, 420, GOLD, .35 * u)
    receipt(980, F + 6 * math.sin(t * 3), 285); person(560, F, 560, 'stand', look='mom', to='carry', u=.4 + .6 * u)
    k, a = pop(t, .25)
    with at(1500, 430, k): text('40', 1500, 400, 380, GOLD, a, outline=14); text('YEARS', 1500, 640, 130, WHITE, a, outline=10)
def s1(t):
    kitchen(); y = table(1120, F, 860, 200); person(480, F, 560, 'walk' if t < S(1) + .5 else 'stand', look='man', to='carry', u=eo(seg(t, S(1) + .5, S(1) + 1)))
    o = Q.u(t, 1, 'cookie', .7, .3); stage_glow(1100, 430, 380, GOLD, .4 * o); tin(1090, y, 400, 1, o); mug(780, y, 130, t=t)
def s2(t):
    kitchen(); receipt(560, F, 295); ring(560, F - 140, 150, t, Q(2, 'ninety'), .8, GOLD); k, a = Q.pop(t, 2, 'pair')
    circle(560, F - 140, 150, GOLD, eo(seg(t, S(2) + .3, S(2) + .7)), 9)
    if a <= 0: text(f'${9.95 * eo(seg(t, S(2) + .1, Q(2, "ninety"))):.2f}', 1290, 500, 400, GOLD, 1, outline=16)
    stage_glow(1290, 620, 420, RED, .35 * a)
    with at(1290, F, k): shoes(1290, F, 760 + 14 * math.sin(t * 3), RED, a)
def s3(t):
    street(); a1 = Q.pop(t, 3, 'two')[1]; e = Q.u(t, 3, 'nothing', .3)
    building(610, F, 290, 7, 1, name='DAY JOB'); building(1230, F, 290, 7, max(.35, a1), (.32, .20, .34), name='NIGHT JOB')
    p = eio(seg(t, S(3) + .2, Q(3, 'nothing'))); person(lerp(470, 1010, p), F, 440, 'walk' if p < 1 else 'slump', look='mom'); person(200, F, 270, 'cheer', look='kid', to='stand', u=.5 + .5 * math.sin(t * 5))
    if e > 0:
        with at(1590, F, .7 + .3 * e): wallet(1590, F, 420, e)
def s4(t):
    bedroom(night=True, bed_x=1500); w = math.sin(t * 9); shoes(1020, F, 640, RED); person(560, F, 640, 'kneel', look='mom', to='push', u=.12 + .10 * w)
    frect(765 + 46 * w, F - 300 + 10 * w, 130, 70, 18, (.55, .75, .92))
    for i in range(6): q = (t * .8 + i / 6) % 1; tick_ = math.sin(q * math.pi); r = random.Random(i); X, Y = 780 + r.random() * 520, F - 330 + r.random() * 160; [ln(X - d[0] * 22 * tick_, Y - d[1] * 22 * tick_, X + d[0] * 22 * tick_, Y + d[1] * 22 * tick_, WHITE, tick_, 6) for d in ((1, 0), (0, 1))]
def s5(t):
    street(); p = seg(t, S(5), S(6)); x = lerp(420, 1060, p); y = 5 * abs(math.sin(t * 9)); van(x, F - y, 800, roll=t * 7); tin(x - 150, F - y - 432, 210)
    n = 1 + int(5.99 * seg(t, S(5) + .1, Q(5, 'times') + .2)); k = 1 + .10 * (1 - seg(t % .28, 0, .28))
    text(f'x{n}', 1660, 430, 330 * k, GOLD, 1, outline=14); text('MOVES', 1660, 640, 120, WHITE, 1, outline=9)
def s6(t):
    kitchen(); y = table(960, F, 520, 200); person(430, F, 560, 'stand', look='man', to='talk', u=eo(seg(t, S(6), S(6) + .4))); person(1480, F, 540, 'stand', look='mom', face=-1); receipt(960, y, 175)
    k, a = Q.pop(t, 6, 'why')
    with at(690, 330, k): text('?', 700, 340, 330, GOLD, a, outline=14)
def s7(t):
    if t < Q(7, 'day') - .3:      # she laughs, with him, over the open tin
        kitchen(); y = table(880, F, 580, 200); w = abs(math.sin(t * 9)); tin(850, y, 350, 1, 1); person(420, F, 570, 'stand', look='man', mood=1); person(1500, F, 560, 'talk', look='mom', face=-1, to='cheer', u=.35 + .3 * w, mood=1)
        bubble('HA HA!', 1235, 330 - 10 * w, 340, 145, eo(seg(t, S(7) + .1, S(7) + .3)), tail=1); return
    livingroom(night=1.0); u = Q.u(t, 7, 'day', .5); person(480, F, 560, 'talk', look='mom', to='cheer', u=.5 + .5 * abs(math.sin(t * 5)))
    stage_glow(1230, 540, 480, GOLD, .5 * u); x = lerp(1900, 1130, eo(seg(t, Q(7, 'day') - .3, Q(7, 'day') + 1.0)))
    if u > 0: person(x, F - 28, 420, 'run' if t < Q(7, 'day') + 1 else 'cheer', look='kid', face=-1); shoes(x + 10, F + 6, 250, RED, 1, -1)
    k, a = Q.pop(t, 7, 'could')
    with at(1560, 420, k): tick(1560, 430, 150, 1, ACC, a, 54)
def s8(t):
    kitchen(); person(420, F, 540, 'stand', look='dad'); person(1500, F, 520, 'stand', look='mom', face=-1); b = Q.u(t, 8, 'keep', .5)
    for i in range(6): q = (t * .22 + i / 6) % 1; receipt(640 + i * 130, 330 + 480 * q, 74, math.sin(q * math.pi) * .5 * (t > Q(8, 'keep')), rot=.25 * math.sin(t + i))
    if b > 0: stage_glow(960, 500, 460, GOLD, .5 * b); receipt(960, F, 270 * (.7 + .3 * b), b)
    else: k, a = Q.pop(t, 8, 'tell'); text('$ ?', 960, 480, 330 * k, GOLD, a, outline=14)
def s9(t):
    livingroom(night=.6); person(480, F, 560, 'stand', 'you', to='phone', u=eo(seg(t, S(9), S(9) + .4))); phone_call(930, F, 270, 1, 'MOM', t, t > Q(9, 'remember') - .2)
    b = Q.u(t, 9, 'remember', .5, .2); person(1500, F, 540, 'phone', look='mom', face=-1, a=max(.02, b))
    if b > .3:
        k, a = Q.pop(t, 9, 'buying')
        with at(1500, F, k): shoes(1240, F, 230, RED, a)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
def cover(F, T): kitchen(); stage_glow(700, F - 260, 420, GOLD, .5); receipt(330, F, 270); shoes(730, F, 560, RED)
